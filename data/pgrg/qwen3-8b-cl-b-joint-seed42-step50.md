# PGRG/Qwen3-8B-CL-B-Joint-seed42-step50

## Resumen

Qwen3-8B-CL-B-Joint-seed42-step50 es un checkpoint de investigacion derivado de Qwen3-8B, publicado por el usuario PGRG en Hugging Face. No es un modelo nuevo entrenado desde cero, sino un ajuste fino continuado sobre el checkpoint PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50, que a su vez parte de Qwen3-8B. El modelo tiene 8.190.735.360 parametros en precision BF16 y se distribuye en formato safetensors para uso con la libreria transformers y con text-generation-inference.

El ajuste consiste en una fase de aprendizaje por refuerzo con GRPO sobre el conjunto de datos FinQA durante 50 pasos con semilla 42, tras fases previas de entrenamiento con DeepMath y Knights & Knaves. La variante "Joint" indica que la actualizacion utiliza el gradiente completo, frente a la variante "Gp", que emplea gradientes en posiciones de prompt. Es relevante como artefacto reproducible de investigacion sobre RL aplicado a razonamiento matematico y financiero, no como un modelo listo para produccion.

El entrenamiento empleo 32 preguntas por paso, 8 muestras por pregunta, temperatura 1, top-p 1, limite de prompt de 4096 tokens y limite de respuesta de 1024 tokens, con AdamW en FP32, tasa de aprendizaje 1e-6, weight decay 0.01 y recorte de norma de gradiente a 1. La model card no documenta resultados de evaluacion ni detalles sobre el dataset de entrenamiento mas alla de la mencion a FinQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-8B (familia Qwen3); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso; no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; durante el entrenamiento se uso un limite de prompt de 4096 tokens |
| Tipos de cuantizacion | No disponible; el checkpoint se exporta en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (exportacion BF16) |
| Libreria | transformers |
| Tamano del repositorio | 16.4 GB |
| Modelo base | PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50 (revision ac975ce72d990fa67ba8d2bca781c335b5c4bb50) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-8B, un transformer denso de aproximadamente 8.190 millones de parametros. La model card no describe en detalle la configuracion de capas, atencion ni mecanismos internos del modelo original; solo indica que el checkpoint es la exportacion BF16 para inferencia del paso final de un entrenamiento en BF16.

El proceso de entrenamiento consta de tres fases encadenadas: primero DeepMath, despues Knights & Knaves y finalmente FinQA con GRPO durante 50 pasos con semilla 42. En la fase FinQA se usaron 32 preguntas por paso, 8 muestras por pregunta, temperatura 1, top-p 1, limite de prompt de 4096 tokens y limite de respuesta de 1024 tokens. El optimizador fue AdamW con parametros y momentos en FP32, tasa de aprendizaje 1e-6, weight decay 0.01 y recorte de la norma de gradiente en 1. La variante "Joint" utiliza el gradiente completo en la actualizacion, a diferencia de la variante "Gp", que restringe los gradientes a las posiciones de prompt. No se documentan innovaciones tecnicas adicionales, como decodificacion especulativa o mecanismos hibridos.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas potenciales heredados de la familia Qwen3, aunque no se documenta el conjunto de idiomas soportados.
- Razonamiento matematico y financiero por su entrenamiento sobre DeepMath y FinQA, orientado a preguntas que requieren leer un contexto y calcular respuestas numericas.
- Razonamiento logico con puzzles de caballeros y escuderos (Knights & Knaves), segun la fase de entrenamiento mencionada.
- No se documenta soporte explicito de tool calling, function calling ni modo agente.
- No se documenta capacidad de vision, audio ni multimodalidad.
- No se documenta modo de razonamiento extendido ni etiquetas think en esta model card.

## Casos de uso

- Investigacion en RL sobre modelos de lenguaje: este checkpoint permite reproducir experimentos de GRPO con semilla fija (42) y comparar variantes Joint y Gp sobre FinQA y DeepMath en un entorno controlado.
- Preguntas y respuestas sobre informes financieros sinteticos: el ajuste sobre FinQA hace que el modelo pueda usarse en prototipos que reciben un texto con cifras y responden preguntas numericas de extraccion y calculo.
- Evaluacion comparativa de checkpoints intermedios: al ser el paso 50 de una cadena de entrenamiento, sirve para analizar la evolucion de la perdida y de la exactitud frente al checkpoint base PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50.
- Experimentos de razonamiento logico con puzzles de caballeros y escuderos: la fase previa sobre Knights & Knaves permite probar el modelo en tareas de deduccion sobre declaraciones de verdad y mentira.
- Generacion de texto en entornos de investigacion con transformers: al estar en safetensors BF16 y ser compatible con text-generation-inference, puede servirse con infraestructura estandar de inferencia para pruebas academicas.
- Estudio de sobreajuste y de deriva de capacidades: el entrenamiento con 50 pasos y tasa 1e-6 permite analizar cuanto cambia un Qwen3-8B tras una fase corta de RL sobre un dataset especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 16 GB solo para los pesos (8.190 millones de parametros multiplicados por 2 bytes por parametro), mas la memoria de la cache KV y activaciones, por lo que en la practica se recomienda un minimo de 18-20 GB para prompts de 4096 tokens.
- Cuantizacion a 8 bits reduciria el requisito a aproximadamente 8-9 GB mas cache; a 4 bits, a aproximadamente 4-5 GB, aunque la model card no publica versiones cuantizadas.
- GPU recomendadas: A100 40 GB, A100 80 GB, H100 80 GB, L40S o RTX 4090 24 GB para BF16; RTX 3090 24 GB tambien podria ejecutar el modelo en BF16, pero con poco margen para contextos largos.
- En GPU de consumo: cabe en BF16 en tarjetas de 24 GB como RTX 4090 o RTX 3090, y en tarjetas de 8-12 GB solo tras cuantizacion a 8 o 4 bits, que no esta publicada por el autor.
- Opciones de despliegue: transformers, text-generation-inference (el checkpoint esta marcado como compatible con TGI y endpoints), vLLM, llama.cpp u Ollama si se genera una version GGUF a partir del safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGRG/Qwen3-8B-CL-B-Joint-seed42-step50 | 8.190 millones | No disponible (limite de prompt de 4096 en entrenamiento) | No disponible | No disponible | Hugging Face (repo de PGRG) |
| PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50 | ~8.190 millones (heredados) | No disponible | No disponible | No disponible | Hugging Face (checkpoint base) |
| Qwen3-8B (modelo base oficial) | ~8.190 millones | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | Hugging Face (familia Qwen3) |

## Limitaciones y advertencias

- Checkpoint de investigacion sin resultados de evaluacion publicados: no hay datos de MMLU, GSM8K, HumanEval ni similares que permitan estimar su rendimiento.
- La licencia no esta indicada, por lo que no se puede asumir uso comercial ni redistribucion sin consultar al autor y a la licencia del modelo base Qwen3-8B.
- El entrenamiento con GRPO sobre FinQA durante solo 50 pasos y tasa 1e-6 puede inducir sobreajuste al estilo de respuesta del dataset o degradar capacidades generales de la familia Qwen3 no cubiertas en la fase de RL.
- El limite de prompt de 4096 tokens se aplico durante el entrenamiento; usarlo con contextos mucho mayores puede degradar la calidad, aunque la arquitectura base pueda aceptarlos.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad.
- No se publican capacidades de tool calling, agentes ni razonamiento extendido; no debe asumirse que el modelo las soporte.
- Recomendado para experimentacion e investigacion, no para produccion sin una evaluacion propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-CL-B-Joint-seed42-step50
- Modelo base en Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50
- Revision base citada: ac975ce72d990fa67ba8d2bca781c335b5c4bb50 (en el repositorio del modelo base)
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este checkpoint.
