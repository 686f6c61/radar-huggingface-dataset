# RISys-Lab/RISTA-Gemma-4-26B-A4B-MT

## Resumen

RISTA-Gemma-4-26B-A4B-MT es un checkpoint intermedio del pipeline de entrenamiento RISTA, desarrollado por RISys-Lab (Khalifa University, Emiratos Árabes Unidos) sobre el modelo base google/gemma-4-26B-A4B-it. Se trata de la etapa de mid-training (MT) de un ajuste fino en cuatro fases orientado a inteligencia de amenazas ciberneticas (cyber threat intelligence, CTI). El modelo se publica exclusivamente para investigacion sobre las distintas etapas del entrenamiento; para uso aplicado el autor remite al modelo final RISTA-Gemma-4-26B-A4B.

El modelo conserva la arquitectura, el tokenizer y la plantilla de chat del release RISTA, lo que implica que la plantilla activa el modo de razonamiento (thinking) por defecto. Los pesos se distribuyen en bfloat16 y el repositorio ocupa 51,6 GB, con 25.805.936.206 parametros totales segun los metadatos del Hub (arquitectura MoE con parametros activos, segun la nomenclatura A4B del modelo base).

La relevancia de esta publicacion es metodologica: permite inspeccionar que ocurre tras una primera fase de adaptacion al dominio CTI (591.333 filas de chat, 1 epoca) antes de cualquier entrenamiento supervisado especifico de tarea o de razonamiento. El autor advierte que en esta etapa las habilidades generales estan muy por debajo del modelo base y que el modelo suele dejar la respuesta final dentro del texto de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (herencia de google/gemma-4-26B-A4B-it) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (la nomenclatura A4B del modelo base sugiere aproximadamente 4B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0, con la pagina de licencia de Gemma 4 como referencia |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos segun la nomenclatura del modelo base, y aplica un ajuste fino completo (full fine-tuning) sobre texto en cuatro etapas. La etapa MT, que es la que se publica aqui, consiste en mid-training sobre texto del dominio CTI mas datos generales de replay: 591.333 filas de chat, 1 epoca, todas con thinking desactivado. No incluye entrenamiento de respuestas especificas de tarea ni trazas de razonamiento.

Las etapas posteriores del pipeline, documentadas pero no incluidas en este checkpoint, son: SFT1 (301.203 filas de respuestas CTI cortas y directas, thinking off, 1 epoca), SFT2 (92.500 filas con trazas de razonamiento, 2 epocas) y RL con GRPO y recompensas verificables (200 pasos), que da lugar al modelo final RISTA. El entrenamiento se realizo con Halo 1.3.0 en el marco de la competicion White Circle Halo, track ft-gemma. Los pesos se distribuyen en bfloat16 y la plantilla de chat activa thinking por defecto.

## Capacidades

- Generacion de texto conversacional en ingles sobre dominio de ciberseguridad e inteligencia de amenazas.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text heredado del modelo base), aunque el ajuste se realizo solo sobre texto.
- Modo de razonamiento (thinking) activado por defecto por la plantilla de chat, si bien en esta etapa el modelo no ha sido entrenado para producir respuestas finales separadas del razonamiento.
- Capacidad de continuar el pipeline de entrenamiento: sirve como punto de partida para las etapas SFT1, SFT2 y RL.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Investigacion sobre etapas de entrenamiento: comparar el comportamiento del checkpoint MT con el modelo base y con las etapas SFT1, SFT2 y RL para aislar el efecto de cada fase sobre el dominio CTI.
- Analisis de olvido catastrofico: el autor reporta una caida de habilidades generales (media general 76,0 frente a 91,9 del base Gemma con thinking activado) que puede estudiarse como caso de degradacion inducida por mid-training.
- Estudio de extraccion de respuestas en modelos con razonamiento: dado que el modelo deja la respuesta final dentro del texto de razonamiento, sirve para disenar y evaluar tecnicas de parsing y extraccion.
- Reproduccion de pipelines de ajuste fino completo: el checkpoint permite reanudar el entrenamiento desde la etapa MT con los mismos datos y hiperparametros documentados.
- Generacion de texto de dominio CTI para tareas auxiliares de anotacion o aumento de datos, con supervision humana y asumiendo calidad inferior a la del modelo final.
- Evaluacion comparativa de checkpoints intermedios en benchmarks publicos de CTI (CTI-15), donde el modelo obtiene 60,3 frente a 63,1 del base y 70,5 del RISTA final.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del autor, medidos con su propio harness y con thinking activado:

| Benchmark | RISTA-Gemma-4-26B-A4B-MT | Gemma 4 26B-A4B-it (base) | RISTA (final) |
|---|---|---|---|
| CTI-15 (peso equitativo) | 60,3 | 63,1 | 70,5 |
| Media general (harness del autor, 3 semillas) | 76,0 | 91,9 | no disponible |

El autor senala que la media general del checkpoint MT esta parcialmente penalizada por el problema de extraccion de respuestas (respuestas vacias o parciales cuando thinking esta activo). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 52 GB solo para pesos, mas memoria para cache KV y activaciones; se recomienda un minimo de 80 GB para inferencia comoda.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bfloat16. Para cuantizacion a 8 bits o 4 bits serian necesarias aproximadamente 26 GB o 13 GB respectivamente, aunque el autor no publica pesos cuantizados.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en bfloat16; seria viable en 4 bits en tarjetas de 24 GB (RTX 4090, RTX 3090) si se generan cuantizaciones propias, sin soporte oficial documentado.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CTI-15 | Licencia | Estado |
|---|---|---|---|---|---|
| RISTA-Gemma-4-26B-A4B-MT | 25,8B totales (MoE) | no disponible | 60,3 | apache-2.0 (licencia Gemma 4) | Checkpoint intermedio |
| RISTA-Gemma-4-26B-A4B | 25,8B totales (MoE) | no disponible | 70,5 | apache-2.0 (licencia Gemma 4) | Modelo final recomendado |
| google/gemma-4-26B-A4B-it | 25,8B totales (MoE) | no disponible | 63,1 | licencia Gemma 4 | Modelo base generalista |

No se dispone de datos de otros modelos especializados en CTI en la informacion proporcionada.

## Limitaciones y advertencias

- Con thinking activado, el checkpoint a menudo deja la respuesta final dentro del texto de razonamiento y devuelve una respuesta vacia o parcial; la extraccion basada solo en la respuesta subestima su rendimiento.
- Las habilidades generales estan muy por debajo del modelo base en esta etapa (media general 76,0 frente a 91,9), y solo las etapas posteriores las recuperan.
- El rendimiento en CTI-15 es inferior tanto al modelo base (60,3 frente a 63,1) como al modelo final RISTA (70,5).
- No ha recibido entrenamiento supervisado de tareas ni de razonamiento, por lo que no debe usarse en produccion.
- Idioma limitado al ingles.
- Riesgo de alucinacion en contenido de ciberseguridad no cuantificado en la informacion disponible.
- Licencia: derivado de Gemma 4, distribuido bajo Apache 2.0 con la pagina de licencia de Gemma 4 como referencia; conviene revisar los terminos de uso comercial de dicha licencia antes de cualquier explotacion.
- El autor recomienda explicitamente usar el modelo final RISTA-Gemma-4-26B-A4B para aplicaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B-MT
- Modelo final RISTA (recomendado): https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Datasets (en preparacion): https://huggingface.co/datasets/RISys-Lab/RISTA-Datasets
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Perfil del autor principal: https://github.com/naufalso
