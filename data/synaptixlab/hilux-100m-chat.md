# SynaptixLab/Hilux-100M-Chat

## Resumen

Hilux-100M-Chat es la version conversacional, ajustada mediante SFT, de Hilux-100M, un transformer decoder-only de 99,7 millones de parametros entrenado desde cero por Synaptix Lab. Parte de un checkpoint base preentrenado con 15.000 millones de tokens y aplica dos epocas de SFT con enmascarado de perdida en las respuestas del asistente (assistant-only loss masking).

El modelo emplea una arquitectura de estilo Llama con atencion por grupos (GQA), SwiGLU, RoPE, QK-Norm y Pre-RMSNorm, con un vocabulario BPE personalizado de 16.384 tokens y una ventana de contexto de 2.048 tokens. Su interes practico radica en ser un modelo extremadamente compacto con licencia Apache 2.0, lo que permite ejecutarlo en hardware muy modesto y estudiar el pipeline completo de entrenamiento desde cero (preentrenamiento, SFT y formato chat) en un entorno reproducible de bajo coste.

Las cifras publicadas por el autor son limitadas: el ajuste finalizo con una perdida de validacion de 1,5552 (perplejidad 4,74) en 2.326 pasos, aproximadamente 50 minutos en una instancia AWS g5.xlarge. No se han publicado resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (GQA, SwiGLU, RoPE, QK-Norm, Pre-RMSNorm) |
| Parametros totales | 99,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion posterior no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

Otros datos de arquitectura: 24 capas, dimension oculta 576, vocabulario de 16.384 tokens con BPE propio, embeddings ligados (embed.weight / lm_head.weight).

## Arquitectura y entrenamiento

El modelo es un transformer causal de 24 capas y 576 dimensiones ocultas, con atencion por grupos (GQA), activacion SwiGLU, codificacion posicional rotatoria (RoPE), normalizacion QK-Norm y pre-normalizacion RMSNorm. Los pesos de embedding y de la cabeza de lenguaje estan ligados, lo que reduce el recuento total a 99,7 M de parametros en precision bfloat16.

El preentrenamiento del base Hilux-100M se realizo desde cero sobre 15.000 millones de tokens. Sobre ese checkpoint se aplico SFT de parametros completos durante 2 epocas (2.326 pasos) con mascara de perdida exclusiva en los turnos del asistente y formato ChatML. La mezcla de datos de SFT combina `smol-smoltalk`, `oasst2` y `dolly-15k`, junto con ejemplos personalizados de identidad y rechazo (refusal). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

El formato de conversacion utiliza tokens especiales de estilo ChatML: `<|im_start|>user`, `<|im_end|>`, `<|im_start|>assistant`.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles con formato ChatML.
- Razonamiento basico y respuesta a instrucciones derivados exclusivamente del ajuste supervisado (no se documenta entrenamiento con refuerzo).
- Rechazo de peticiones inapropiadas mediante ejemplos especificos de identidad y refusal en el conjunto de SFT.
- Modelo de una sola pasada de texto: no hay vision, audio ni modalidades adicionales.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta comportamiento agentico ni razonamiento multi-paso explicito.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Prototipado de chatbots en entornos de investigacion: con 99,7 M de parametros y contexto de 2.048 tokens, permite iterar sobre prompt engineering, formato ChatML y evaluacion de respuestas en una GPU consumer sin incurrir en costes elevados.
- Educacion y docencia sobre entrenamiento de LLM: el pipeline completo (preentrenamiento desde cero, SFT con assistant-only loss masking y ChatML) esta documentado y es reproducible, lo que lo convierte en un caso de estudio de extremo a extremo.
- Ajuste fino adicional (fine-tuning) de bajo coste: el checkpoint en safetensors y bfloat16 cabe en memoria de una sola GPU, por lo que sirve como punto de partida para experimentos de SFT especificos de dominio.
- Despliegue en dispositivos con VRAM muy reducida: por su tamano, es posible ejecutarlo en inferencia local para completar texto o mantener conversaciones sencillas donde no se requiera alta precision factual.
- Evaluacion comparativa de tecnicas de post-entrenamiento: sirve como linea base para medir el efecto de DPO, RLHF u otros metodos sobre un modelo pequeno con datos de salida controlados.
- Generacion de texto corto en pipelines automatizados: tareas como reescritura de frases, generacion de respuestas plantilla o clasificacion simple mediante prompting, dentro de los limites del idioma ingles y la ventana de 2.048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la perdida de validacion final (1,5552; perplejidad 4,74), que corresponde al conjunto de validacion del propio SFT y no es comparable con benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 200 MB solo para pesos (99,7 M x 2 bytes), mas la memoria del KV cache y de activaciones, en torno a varios cientos de MB en funcion de la longitud de la secuencia.
- Cabe sin problema en cualquier GPU consumer: desde GTX 1060 o superior (6 GB) hasta RTX 3060, RTX 4060 y RTX 4090; tambien en GPUs integradas y en CPU con carga en float32.
- GPU recomendadas para entrenamiento o SFT: el autor indica AWS EC2 g5.xlarge (NVIDIA A10G, 24 GB) con un tiempo de entrenamiento de aproximadamente 50 minutos (2.976,6 s); cualquier GPU con 8 GB o mas deberia ser suficiente para SFT de parametros completos.
- Opciones de despliegue: el modelo se publica en safetensors y es compatible con Transformers, vLLM y llama.cpp (requiere conversion a GGUF), asi como con Ollama si se genera el formato correspondiente. El peso total de pesos es tan pequeno que la cuantizacion no es estrictamente necesaria.
- Latencia y throughput: no disponibilidad de datos publicados; por el tamano, es esperable un throughput alto y latencia en el orden de milisegundos por token en GPU consumer, pero no se reporta ninguna medicion.
- Precaucion de compatibilidad: el vocabulario BPE personalizado exige usar el tokenizer incluido en el repositorio; no es intercambiable con tokenizadores Llama estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hilux-100M-Chat | 99,7 M | 2.048 | Apache 2.0 | Hugging Face | SFT desde base propio con 15B tokens preentrenados |
| SmolLM-135M-Instruct | 135 M | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo pequeno con version instruct |
| Qwen2.5-0.5B-Instruct | 0,5 B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Mayor tamano y mas capacidades; datos no verificados aqui |

La comparativa se limita a categorias de modelos pequenos con version conversacional y licencia permisiva; los datos de los modelos alternativos no se han verificado en la informacion disponible y deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- Capacidad muy limitada: con menos de 100 millones de parametros, es esperable un conocimiento del mundo muy superficial y un riesgo alto de alucinacion en preguntas factuales.
- Solo ingles: la model card declara exclusivamente el idioma ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Ventana de contexto de 2.048 tokens: insuficiente para documentos largos, conversaciones extensas o tareas de razonamiento con mucho contexto.
- Sesgos: los datos de SFT (smol-smoltalk, oasst2, dolly-15k) provienen de fuentes humanas y pueden introducir sesgos no medidos; no se han publicado evaluaciones de sesgo.
- Riesgo de salida dañina: los ejemplos de refusal personalizados reducen pero no eliminan la posibilidad de respuestas inapropiadas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso de licencia.
- Sin garantias de calidad: no se publican benchmarks, evaluaciones humanas ni pruebas de robustez, por lo que no se recomienda su uso en produccion sin evaluacion previa.
- Compatibilidad de tokenizer: requiere los archivos del tokenizer propios; intentar usarlo con tokenizadores Llama estandar producira resultados incorrectos.

## Enlaces

- Hugging Face: https://huggingface.co/SynaptixLab/Hilux-100M-Chat
- Repositorio del autor en Hugging Face: https://huggingface.co/SynaptixLab
- No se ha encontrado informacion adicional (papers, blogs, demos o repositorios de codigo) en la busqueda web disponible.
