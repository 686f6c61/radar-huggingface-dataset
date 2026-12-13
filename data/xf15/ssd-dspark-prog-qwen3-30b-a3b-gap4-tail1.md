# xf15/ssd-dspark-prog-qwen3-30b-a3b-gap4-tail1

## Resumen

ssd-dspark-prog-qwen3-30b-a3b-gap4-tail1 es un modelo borrador (drafter) de la familia DSpark, publicado por el usuario xf15 en Hugging Face, diseñado para acelerar la inferencia del modelo objetivo Qwen/Qwen3-30B-A3B mediante decodificación especulativa. No es un modelo generativo autónomo: se sirve junto al modelo objetivo y propone tokens candidatos que este verifica, reduciendo el coste por token generado en arquitecturas MoE de gran tamaño.

El artefacto concreto corresponde a la variante de layout gap4_tail1, con block size 7, 10 capas de borrador y activación de capas en el patrón [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], tomando taps de las capas [1, 12, 23, 34, 45] del modelo objetivo. Se entrenó sobre el corpus open-perfectblend regenerado por Qwen3-30B-A3B, con 1.339.038 filas válidas de caché y un schedule de learning rate coseno de 10 épocas (26.150 pasos totales, 2.615 por época).

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación de un solo autor, sin licencia declarada, sin benchmarks publicados y con cero descargas en el momento de la consulta. Su interés práctico reside en quien quiera reproducir o continuar el entrenamiento del drafter, no en su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador (drafter) para decodificacion especulativa, familia DSpark, layout gap4_tail1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo objetivo Qwen3-30B-A3B es MoE con 30B totales y 3B activos; el drafter no declara cifra propia) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes GGUF declaradas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (config.json + model.safetensors por checkpoint) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa de la familia DSpark. Consta de 10 capas de borrador con block size 7 y un esquema de activación de capas [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], que reutiliza representaciones intermedias del modelo objetivo en las capas [1, 12, 23, 34, 45] (target tap layers). Este diseño de taps escalonados permite al borrador condicionarse sobre estados ocultos del modelo grande en varias profundidades, en lugar de solo en la entrada o la salida.

El entrenamiento se realizó sobre el corpus open-perfectblend regenerado por Qwen3-30B-A3B, con 1.339.038 filas válidas de caché de activaciones. El schedule de learning rate es coseno a lo largo de 10 épocas, con max_train_steps 26.150 y 2.615 pasos por época. Los checkpoints se publican en los límites de época bajo epoch_N/step_{N*2615}/. El orden de datos es determinista: la época e usa torch.randperm(1339038, seed 42+e) truncado a 2615*512 muestras, y los órdenes quedan volcados en shuffle_records/. La reanudación exige world size 4, batch local 1 y torch 2.9.1, condiciones asertadas por los ficheros training_state por rango.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa junto a Qwen/Qwen3-30B-A3B; no está pensado para inferencia autónoma.
- Aceleración de la generación del modelo objetivo mediante verificación de borradores en bloque (block size 7).
- Reutilización de estados ocultos intermedios del modelo objetivo en cinco capas de tap.
- Checkpoints intermedios por época que permiten evaluar el compromiso entre tasa de aceptación y coste del borrador.
- Reproducibilidad del pipeline de datos y del entrenamiento mediante shuffle_records y training_state.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido para el borrador.

## Casos de uso

- Aceleración de inferencia de Qwen3-30B-A3B en producción: el drafter propone bloques de hasta 7 tokens que el modelo objetivo verifica en paralelo, reduciendo el número de pasos de decodificación cuando la tasa de aceptación es alta. Adecuado en despliegues con SLA de latencia ajustado y hardware con capacidad de cómputo paralelo.
- Investigación en decodificación especulativa: sirve como punto de partida para comparar layouts de taps (gap4_tail1 frente a otras variantes) y medir el impacto en la tasa de aceptación sobre el mismo corpus.
- Reproducción de experimentos: los checkpoints por época y los registros de orden de datos permiten replicar curvas de entrenamiento y validar la metodología DSpark con semillas fijas.
- Fine-tuning del drafter sobre dominios específicos: al ser un modelo pequeño condicionado por taps del objetivo, se puede reentrenar sobre corpus sectoriales (código, legal, médico) para mejorar la aceptación en esos dominios.
- Evaluación de pipelines de servicio: útil para probar integraciones de decodificación especulativa en frameworks de serving antes de comprometerse con un drafter con licencia clara.
- Docencia y formación técnica: ejemplo concreto de entrenamiento de un borrador con caché de activaciones, schedule coseno y control determinista de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptación, speedup medido ni métricas de calidad del borrador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 73,3 GB, pero incluye múltiples checkpoints por época, por lo que el peso de un único drafter es muy inferior.
- GPU recomendadas: no disponible. El entrenamiento documentado exige world size 4 (cuatro rangos), lo que sugiere un despliegue multi-GPU para el pipeline completo.
- Cabe en GPU de consumo: probablemente sí para el drafter aislado, dado que es un modelo de 10 capas; no confirmado por el autor.
- Opciones de despliegue: carga mediante config.json + model.safetensors junto al modelo objetivo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; dependen de la tasa de aceptación del drafter sobre el tráfico real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xf15/ssd-dspark-prog-qwen3-30b-a3b-gap4-tail1 | no disponible (10 capas de borrador) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| Drafters publicados del paper DSpark | no disponible | no disponible | metricas en el paper DSpark | no disponible | no disponible |
| EAGLE-3 drafters para Qwen | no disponible | no disponible | tasas de aceptacion publicadas por sus autores | habitualmente permisiva, verificar | Hugging Face |
| Medusa heads | no disponible | no disponible | publicadas en el paper Medusa | Apache 2.0 en la mayoria de releases | Hugging Face y GitHub |

La comparación cuantitativa no es posible con la información disponible; los drafters alternativos citados son referencias de categoría, no equivalentes exactos de layout.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita para uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Cero descargas y un solo like en el momento de la consulta: sin validación comunitaria ni evidencia de funcionamiento en entornos ajenos al autor.
- Sin benchmarks: no se conoce la tasa de aceptación ni el speedup real frente a decodificación estándar.
- Dependencia estricta de la versión del modelo objetivo: el drafter está entrenado contra Qwen/Qwen3-30B-A3B y sus taps en capas concretas; cambios de revisión del objetivo pueden invalidarlo.
- Reproducción del entrenamiento frágil: exige torch 2.9.1, world size 4 y batch local 1; desviaciones rompen la reproducibilidad de los órdenes de datos.
- Riesgo de alucinación heredado: los tokens propuestos se verifican por el objetivo, pero una tasa de aceptación baja degrada el rendimiento en lugar de mejorarlo.
- Idiomas y sesgos no documentados: no hay información sobre cobertura lingüística ni evaluación de sesgos.
- Fechas de creación y actualización del repo (2026) no verificables de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/xf15/ssd-dspark-prog-qwen3-30b-a3b-gap4-tail1
- Dataset de caché de activaciones: https://huggingface.co/datasets/xf15/ssd-perfectblend-qwen3-30b-a3b-regen
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Paper DSpark: no disponible en la información proporcionada
- Repositorio de código DSpark: no disponible en la información proporcionada
