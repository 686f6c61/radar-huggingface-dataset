# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint de ajuste fino publicado en Hugging Face por el usuario sanggusti. El identificador del repositorio indica que se trata de un modelo derivado de la familia Qwen 3.5 (variante de texto) de aproximadamente 2.000 millones de parametros, afinado mediante KTO (Kahneman-Tversky Optimization, una variante de optimizacion por preferencias) sobre el conjunto de datos GSM8K en su version en indonesio ("gsm8k-id"). El sufijo "r8" sugiere una octava iteracion o ronda de entrenamiento, y "s01c_language_medium" apunta a una configuracion experimental concreta dentro de una campana de experimentos.

El modelo tiene 1.881.825.088 parametros reales segun los pesos en safetensors, lo que lo situa en la categoria de modelos pequenos optimizados para razonamiento matematico en un idioma no ingles. Su relevancia radica en que aborda una laguna frecuente: la mayoria de los modelos de razonamiento matematico se entrenan y evaluan en ingles, mientras que este checkpoint se orienta especificamente a problemas de aritmetica verbal en indonesio.

La model card esta generada automaticamente y no contiene informacion sustantiva sobre arquitectura, datos de entrenamiento, licencia ni evaluacion. Por tanto, buena parte de las especificaciones de esta ficha se infieren del identificador del repositorio y de los metadatos tecnicos disponibles, y se marcan como "no disponible" aquellos datos que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible oficialmente; el identificador sugiere orientacion a indonesio |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3,9 GB |
| Metodo de ajuste | KTO (TRL) |
| Dataset de ajuste | GSM8K en indonesio (`gsm8k-id`) |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5 en su variante de texto (`qwen3_5_text`), con 1.881.825.088 parametros. No se dispone de informacion publicada sobre el numero de capas, dimension oculta, numero de cabezas de atencion ni longitud de contexto nativa. El tag de la libreria confirma compatibilidad con `transformers`, y el tag `endpoints_compatible` indica que puede servirse a traves de la infraestructura de Inference Endpoints de Hugging Face.

El entrenamiento reportado es un ajuste fino supervisado por preferencias mediante KTO, implementado con la libreria TRL. KTO optimiza la politica del modelo a partir de senales binarias de deseabilidad (respuestas buenas frente a malas) en lugar de pares de preferencia, lo que resulta util cuando solo se dispone de etiquetas de acierto o error por ejemplo, respuestas correctas o incorrectas a problemas de GSM8K. El dataset de ajuste es la version en indonesio de GSM8K. No se especifican hiperparametros, numero de pasos, regimen de precision (fp16/bf16) ni si hubo una fase previa de SFT. Tampoco se documenta ninguna innovacion arquitectonica adicional (atencion lineal, decodificacion especulativa, modo de razonamiento explicito).

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational`.
- Razonamiento aritmetico y resolucion de problemas verbales de matematicas, dada su especializacion en GSM8K.
- Procesamiento de problemas de matematicas en indonesio, segun el identificador del dataset de ajuste.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas correctas frente a las incorrectas.
- Compatibilidad con el ecosistema `transformers` y con endpoints de inferencia.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multimodales (vision, audio): no disponible; el tag `qwen3_5_text` indica variante solo de texto.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion.

## Casos de uso

- Evaluacion de investigacion sobre KTO en dominios de razonamiento matematico: el checkpoint sirve como punto de comparacion para estudiar como afecta KTO a un modelo base pequeno cuando el dataset de preferencias se construye a partir de aciertos y errores en GSM8K.
- Tutoria de matematicas en indonesio: el modelo puede resolver problemas verbales paso a paso para estudiantes, aprovechando su ajuste especifico sobre el corpus `gsm8k-id`.
- Generacion de datasets sinteticos de problemas aritmeticos: util para aumentar el volumen de ejemplos de entrenamiento en indonesio con un modelo especializado y de bajo coste computacional.
- Prototipado rapido en entornos con recursos limitados: con menos de 2.000 millones de parametros, cabe en GPUs de consumo y permite iterar sobre pipelines de razonamiento sin infraestructura dedicada.
- Filtrado y validacion de respuestas en pipelines de anotacion: el modelo puede actuar como verificador preliminar de soluciones aritmeticas antes de la revision humana.
- Investigacion sobre transferencia linguistica: permite analizar hasta que punto un modelo derivado de Qwen 3.5 conserva capacidades de razonamiento al reajustarse sobre un dataset no ingles.
- Base para nuevos ajustes por preferencias: al estar publicado en safetensors y con TRL, puede reutilizarse como punto de partida para experimentos con otros datasets o metodos (DPO, ORPO).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluacion alguna y el autor no documenta metricas de GSM8K, MMLU ni otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, entre 5 y 7 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1,2 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100, H100 o L40S para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 8 GB o mas; en cuantizacion 4 bits cabe incluso en GPUs con 4-6 GB.
- Opciones de despliegue: `transformers` (nativo), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF (no publicada por el autor).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen 3.5 2B + KTO GSM8K-id) | ~1,88 B | no disponible | Razonamiento matematico en indonesio | no disponible | Hugging Face |
| Qwen2.5-Math-1.5B | ~1,5 B | 4.096 tokens (tipico) | Razonamiento matematico (mayoritariamente ingles/chino) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32.768 tokens | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |
| Gemma 2 2B Instruct | ~2,6 B | 8.192 tokens | Instrucciones generales, multilingue | Gemma Terms | Hugging Face |

La comparativa con Qwen2.5-Math y Qwen2.5-Instruct es la mas directa por tamano y familia; sin embargo, este checkpoint no publica evaluacion que permita situarlo con precision frente a ellos. La ventaja diferencial es su orientacion al indonesio en tareas aritmeticas, un nicho poco cubierto por los modelos generalistas.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta sesgos, riesgos ni limitaciones; no hay evaluacion de seguridad.
- Riesgo de alucinacion elevado en tareas fuera del dominio de GSM8K, dado el ajuste estrecho sobre un unico dataset.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- El modelo base es Qwen 3.5, cuya licencia original tampoco se especifica en este repositorio; conviene verificar la licencia del modelo padre.
- El idioma de especializacion es el indonesio; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea inferior.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con entradas largas.
- No se han publicado cuantizaciones oficiales ni conversiones a GGUF, por lo que el despliegue en llama.cpp requiere trabajo adicional.
- El identificador sugiere un experimento academico o de investigacion (ronda r8, configuracion s01c); no hay indicios de validacion en produccion.
- Cero descargas y cero likes en el momento de la consulta: no existe evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8
- Paper de KTO (referencia en los tags): https://arxiv.org/abs/2402.01306
- Paper de TRL: https://arxiv.org/abs/1910.09700 (referencia incluida en la model card para el calculo de impacto ambiental)
- Dataset GSM8K original: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Repositorio TRL: https://github.com/huggingface/trl
