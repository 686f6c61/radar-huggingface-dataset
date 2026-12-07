# SGIHACK/sentinel-qwen2.5-0.5b-q4_k_m

## Resumen

sentinel-qwen2.5-0.5b-q4_k_m es un modelo derivado de Qwen2.5-0.5B-Instruct mediante un adaptador LoRA, especializado en una tarea concreta: clasificar el estado de salud de endpoints de streaming a partir de la evidencia bruta de una comprobación (resolución DNS, handshake TLS, respuesta HTTP y playlist HLS). El modelo devuelve dos líneas de salida: un veredicto entre VIVO, DEGRADADO y CAIDO, y un código de motivo perteneciente a un conjunto cerrado. Lo desarrolla el usuario SGIHACK y se publica en formato GGUF cuantizado Q4_K_M para ejecución offline con llama.cpp.

El interés del modelo no reside en su capacidad general, sino en su enfoque de ingeniería reproducible: el autor publica el generador de dataset con semilla fija (20261205), el código de entrenamiento, el arnés de evaluación y el script de exportación a GGUF. El conjunto de datos contiene 720 ejemplos de entrenamiento, 90 de validación y 90 de test, en dos formatos: evidencia bruta en JSON (mediana de 539 tokens de prompt) y evidencia compacta en una línea (mediana de 62 tokens, 8,8 veces más corta), que es la que hace viable el entrenamiento en CPU.

Con 494.032.768 parámetros totales y un repositorio de 0,4 GB, el modelo está pensado para desplegarse en entornos con recursos mínimos, sin llamadas de red y sobre datos sintéticos. Es relevante como ejemplo de ajuste fino de un modelo pequeño para una tarea de juicio verificable y acotada, más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (longitud máxima de secuencia usada en entrenamiento); contexto nativo de la base no disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); el adaptador se entrena en precisión completa y se exporta a GGUF |
| Idiomas soportados | no disponible (la tarea y las etiquetas están en castellano: VIVO, DEGRADADO, CAIDO) |
| Licencia | MIT |
| Formato de pesos | GGUF (sentinel-qwen2.5-0.5b-q4_k_m.gguf); adaptador LoRA previo a la exportación |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parámetros, y se ajusta con un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atención y MLP. El entrenamiento usa 3 épocas, batch de tamaño 1, acumulación de gradiente de 8, tasa de aprendizaje 2e-4 y longitud máxima de secuencia de 384 tokens. Según la model card, el entrenamiento en CPU es viable con el formato compacto, con un coste de aproximadamente 75 segundos por paso.

Los datos son completamente sintéticos y se generan con un script de semilla fija, lo que garantiza reproducibilidad bit a bit. El dataset cubre etiquetas de veredicto (VIVO, DEGRADADO, CAIDO) y un conjunto cerrado de códigos de motivo: fallo TLS, TLS próximo a expirar, playlist que no avanza, playlist cerrada o no directa, DNS que no resuelve, error HTTP o de red, y endpoint sano. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado.

## Capacidades

- Clasificación de estado de endpoints de streaming en tres veredictos: VIVO, DEGRADADO y CAIDO.
- Asignación de un código de motivo de un conjunto cerrado a partir de evidencia de DNS, TLS, HTTP y playlist HLS.
- Procesamiento de evidencia en dos formatos: JSON bruto completo y evidencia compacta de una línea.
- Generación de salida estructurada en dos líneas (VERDICT y MOTIVO), adecuada para parseo automático.
- Ejecución totalmente offline mediante llama.cpp, sin llamadas de red en entrenamiento ni evaluación.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Monitorización de emisiones en directo: el modelo recibe la evidencia de una comprobación (DNS, TLS, HTTP, playlist) y devuelve un veredicto con motivo, lo que permite distinguir un fallo real de un falso negativo causado por DNS o certificado caducado.
- Alertas en pipelines de observabilidad: al emitir códigos de motivo cerrados, la salida se puede enrutar directamente a sistemas de alertado y dashboards sin post-procesado complejo.
- Diagnóstico de caducidad de certificados TLS: el código de motivo específico para TLS próximo a expirar permite programar renovaciones antes de que el endpoint caiga.
- Detección de playlists HLS estancadas: el motivo de playlist que no avanza identifica emisiones que responden con HTTP 200 pero no entregan segmentos nuevos.
- Detección de páginas de error encubiertas: el modelo puede señalar casos en los que un proxy devuelve HTML de error con código 200, un escenario que las comprobaciones puramente mecánicas no distinguen.
- Despliegue en dispositivos de borde o entornos aislados: al ejecutarse en GGUF Q4_K_M con llama.cpp y sin red, encaja en gateways o sondas locales con recursos limitados.
- Evaluación reproducible de modelos pequeños: el paquete incluye dataset, entrenamiento y arnés, por lo que sirve como referencia para experimentos de ajuste fino de clasificadores de 0,5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M (el repositorio completo ocupa 0,4 GB), aunque el dato exacto de VRAM no está disponible en la información proporcionada.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con al menos 1-2 GB de memoria libre debería poder alojarlo.
- Cabe en GPU consumer: sí, por el tamaño del archivo GGUF; no se detallan modelos concretos en la información disponible.
- Opciones de despliegue: llama.cpp (vía demo.py con el GGUF), y entrenamiento con PyTorch, transformers, peft, datasets y accelerate. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato de rendimiento publicado es el coste de entrenamiento en CPU: aproximadamente 75 segundos por paso con el formato compacto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el modelo se basa en Qwen2.5-0.5B-Instruct, pero no se han publicado métricas que permitan una comparación cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sentinel-qwen2.5-0.5b-q4_k_m | 494 M | 384 (entrenamiento) | MIT | GGUF Q4_K_M | Clasificador especializado en salud de endpoints |
| Qwen2.5-0.5B-Instruct | no disponible en la información | no disponible en la información | no disponible en la información | safetensors | Modelo base instructivo de propósito general |
| Alternativas de 0,5B | no disponible | no disponible | no disponible | no disponible | Sin datos comparativos publicados |

## Limitaciones y advertencias

- El modelo está especializado en una única tarea; no debe esperarse comportamiento de propósito general ni conversación abierta fiable.
- El entrenamiento se realizó exclusivamente sobre datos sintéticos; el rendimiento sobre tráfico real de endpoints no está validado en la información disponible.
- La longitud de secuencia de entrenamiento es de 384 tokens, por lo que evidencias más largas pueden truncarse y degradar la clasificación.
- El conjunto de motivos es cerrado; entradas que no encajen en ninguna categoría pueden producir asignaciones erróneas.
- No se documentan evaluaciones de sesgo, robustez frente a entradas adversariales ni tasas de alucinación.
- La licencia es MIT, lo que permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene su propia licencia que debe verificarse por separado antes de un despliegue en producción.
- Las etiquetas y la tarea están en castellano; no se documenta soporte multilingüe.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no existe validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SGIHACK/sentinel-qwen2.5-0.5b-q4_k_m
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio del proyecto (sentinel-local-ai-eval): no disponible como URL en la información proporcionada; la model card menciona scripts generar-dataset.py, generar-compacto.py, entrenar.py, evaluar.py, exportar-gguf.py, demo.py y COLAB.md.
