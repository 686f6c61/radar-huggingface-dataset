# therefineryjsy/NemoChonk-Flash-422B-A24B-Decode-Codes-4x-DGX-Spark

## Resumen

NemoChonk-Flash-422B-A24B-Decode-Codes-4x-DGX-Spark es un conjunto de códigos de decodificación enteros (4 y 5 bits) publicados por el usuario therefineryjsy para las capas densas del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo Mistral de tipo mixture-of-experts con 422B parámetros totales y 24B activos según la nomenclatura del identificador. No es un modelo completo: contiene únicamente copias GPTQ de las capas densas y requiere los pesos originales de Mistral y el motor nemochonk-flash-4x-dgx-spark para funcionar.

Su propósito es acelerar la fase de escritura (decodificación) en despliegues de cuatro DGX Spark conectados mediante un switch de 200G, sustituyendo las copias de 6 bits que el motor genera por defecto al arrancar. Según la model card, la mejora de throughput es moderada (de 80 a 87 tokens/s con 1 usuario y de 339 a 352 con 16) a cambio de un aumento de perplejidad de +0.31% frente a +0.26% en escritura, y de un tamaño de repositorio de 15,5 GB repartido en cuatro ficheros de 3,9 GB.

Es relevante ahora porque ilustra una tendencia práctica: publicar artefactos de cuantización específicos para topologías de hardware concretas (tensor parallelism sobre 4 nodos) en lugar de checkpoints completos, lo que reduce el coste de transferencia y permite ajustar la precisión a las limitaciones de memoria de cada despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts derivada del modelo base (capas densas cuantizadas con GPTQ; capas MoE intactas en los pesos originales) |
| Parámetros totales | 422B (según el identificador del modelo base) |
| Parámetros activos | 24B (según el identificador del modelo base) |
| Longitud de contexto | No disponible (la model card menciona pruebas de recuperación de hechos a 30K y 120K tokens) |
| Tipos de cuantización | 4 bits (40 capas de proyecciones de entrada de atención lineal) y 5 bits (236 capas), GPTQ asimétrico con un scale y un zero point por cada 64 pesos |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (derivada, con condiciones para servicios model-as-a-service y empresas de más de 1.000 millones de dólares de ingresos) |
| Formato de pesos | safetensors divididos por rango (codes-rank0-of-4.safetensors a codes-rank3-of-4.safetensors, 3,9 GB cada uno), con tensores `q` (uint8), `s` (BF16), `z` (uint8) y `sum` (comprobación de integridad) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: aplica GPTQ a los originales en BF16 del modelo base, con 8.192 filas de entrada registradas por capa y un damping de 0,1. La estructura resultante es asimétrica, con un scale y un zero point compartidos por cada grupo de 64 pesos, scales en BF16 fijados antes de ejecutar GPTQ y reconstrucción de cada peso como `(q - z) * s`. Las capas divididas por entrada se corrigieron como matrices completas antes de particionarlas en los cuatro rangos.

El motor nemochonk-flash-4x-dgx-spark emplea estos códigos solo durante la escritura, en pasos de hasta 48 tokens, mientras que la lectura de prompts usa pesos de 8 bits. Los pesos del mixture-of-experts no se incluyen y permanecen tal como los distribuyó Mistral. El script `gptq_export.py` generó los códigos a partir de entradas de capa registradas que no se publican. La model card no describe datos de entrenamiento, RLHF, DPO ni innovaciones de atención más allá de la separación lectura/escritura.

## Capacidades

- Generación de texto autoregresiva con los pesos originales de Mistral, optimizada en la fase de decodificación.
- Razonamiento y recuperación de información de contexto largo (la model card reporta localización de cinco hechos a 30K y 120K tokens).
- Generación de código: 120 de 120 tareas superadas en el conjunto de prueba del autor.
- Tool calling en formato nativo (sin llamadas mal formadas en el conjunto de prueba).
- Lectura de prompts con pesos de 8 bits separada de la escritura con códigos de 4 y 5 bits.
- Soporte multilingüe: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue de inferencia en clústeres de cuatro DGX Spark: el artefacto está preparticionado por rango para tensor parallelism sobre cuatro nodos, de modo que cada equipo solo descarga su fichero de 3,9 GB junto con los pesos originales de Mistral.
- Servicio de chat multi-usuario con alta concurrencia: con 16 usuarios el motor alcanza 352 tokens/s frente a 339 con las copias de 6 bits, una mejora del 3,8% en la fase de escritura.
- Procesamiento de prompts muy largos en lectura: la model card reporta 4.110 tokens/s leyendo un prompt de 46K, lo que favorece tareas de resumen o extracción sobre documentos extensos.
- Asistentes con tool calling en producción: la ausencia de llamadas mal formadas en el conjunto de prueba y la comprobación de integridad de la primera y última fila de cada capa reducen el riesgo de desalineación de pesos.
- Investigación sobre cuantización GPTQ asimétrica por grupos de 64 pesos, con scripts reproducibles (`gptq_export.py`) y métricas de perplejidad documentadas.
- Generación de código en pipelines de CI/CD, siempre que se disponga de nodos de cuatro DGX Spark y del motor getrefined/nemochonk-flash-4x-dgx-spark.
- Ahorro de ancho de banda en la distribución de modelos: 15,5 GB frente al tamaño completo de los pesos originales, al publicar solo la delta cuantizada.

## Benchmarks y rendimiento

| Configuración | 1 usuario | 4 usuarios | 16 usuarios | Lectura de prompt de 46K | Perplejidad lectura / escritura |
|---|---|---|---|---|---|
| Copias de 6 bits por defecto | 80 tok/s | 180 tok/s | 339 tok/s | 4.130 tok/s | +0,56% / +0,26% |
| Códigos de este repositorio | 87 tok/s | 192 tok/s | 352 tok/s | 4.110 tok/s | +0,56% / +0,31% |

Mediciones en imagen `s23`, cuatro DGX Spark por switch de 200G, sin límite de reloj de GPU, sobre equipos reiniciados. Los valores de escritura corresponden a la mediana de seis ejecuciones (tres a temperatura 0 y tres a temperatura 1).

Precisión adicional reportada: perplejidad de +0,31% en escritura con una petición simultánea y +0,37% con ocho, con intervalos de confianza del 95% dentro de +1%. Sobre 592 ficheros escritos por personas, el motor pierde un 0,40% (IC 95%: 0,35%–0,45%) al leerlos como texto plano y un 9,9% (9,2%–10,5%) cuando aparecen dentro de un mensaje de chat del usuario; ambas cifras se midieron sin estos códigos, por lo que atribuyen a la configuración de menor precisión del motor.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; cada rango ocupa 3,9 GB en disco y se diseña para un DGX Spark por rango (el repositorio completo suma 15,5 GB).
- GPU recomendadas: NVIDIA DGX Spark en número de cuatro, conectados mediante switch de 200G (imagen `s23`) o en anillo (imagen `s20`; `s11` o posterior también funciona).
- Consumer GPU: no aplica; el despliegue previsto requiere el clúster de cuatro equipos y los pesos originales de Mistral.
- Opciones de despliegue: motor getrefined/nemochonk-flash-4x-dgx-spark mediante `deploy/serve-fast.sh start` con la variable `DECODE_CODES`, y descarga con `hf download` por rango.
- Latencia y throughput: 87/192/352 tokens/s con 1/4/16 usuarios en escritura y 4.110 tokens/s en lectura de un prompt de 46K, según la tabla de la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Decode-Codes-4x-DGX-Spark (este) | 422B totales / 24B activos (base) | No disponible | +0,31% de perplejidad en escritura; 87–352 tok/s en 4 DGX Spark | Mistral 5 Ecosystem Open-Weight | Hugging Face, requiere pesos originales |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | No disponible | Base de referencia para las métricas anteriores | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Copias de 6 bits generadas por el motor | 422B totales / 24B activos | No disponible | 80–339 tok/s; +0,26% de perplejidad en escritura | Igual que la del modelo base | Generadas en el arranque del motor |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo completo: sin los pesos originales de mistralai/NemoChonk-Flash-422B-A24B-Preview y el motor nemochonk-flash-4x-dgx-spark no puede ejecutarse.
- Los pesos del mixture-of-experts no están incluidos y permanecen en la distribución original de Mistral.
- La cuantización degrada la perplejidad en escritura (+0,31% con un usuario, +0,37% con ocho) respecto a la configuración de 6 bits (+0,26%).
- La evaluación sobre texto escrito por personas dentro de mensajes de chat muestra una pérdida del 9,9%, aunque el autor indica que no ha observado impacto en código, tool calling o recuperación.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un derivado de Mistral, hereda los del modelo base.
- Riesgo de alucinación: no cuantificado en la model card; las métricas publicadas se centran en perplejidad, recuperación de hechos y tool calling.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License impone condiciones a negocios de model-as-a-service y a empresas con ingresos superiores a 1.000 millones de dólares. El artefacto no está hecho ni respaldado por Mistral.
- La comprobación de integridad compara la primera y la última fila de cada capa con los pesos originales y detiene la ejecución si no coinciden; cualquier modificación de los ficheros invalida el despliegue.
- El script `gptq_export.py` requiere entradas de capa registradas que no se publican, por lo que la reproducción exacta de los códigos no es posible con el material disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/therefineryjsy/NemoChonk-Flash-422B-A24B-Decode-Codes-4x-DGX-Spark
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor de inferencia: https://github.com/getrefined/nemochonk-flash-4x-dgx-spark
- Licencia: LICENSE.md en el repositorio de Hugging Face (ruta relativa a la raíz del repo)
- Paper, blog o demo: no disponibles en la información proporcionada
