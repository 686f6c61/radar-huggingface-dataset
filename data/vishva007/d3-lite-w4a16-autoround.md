# Vishva007/d3-lite-W4A16-AutoRound

## Resumen

d3-lite-W4A16-AutoRound es una version cuantizada a 4 bits del modelo multimodal de decision vllm-sr/d3-lite, publicada por el usuario Vishva007 (bajo el nombre OpenTensorLab en la model card). No es un modelo generativo al uso: es un modelo de decision de proposito especifico que evalua entradas (texto, JSON, imagenes y clips de video) contra preguntas de decision de tipo eleccion multiple, si/no o puntuacion, y devuelve probabilidades directamente en un unico pase forward, sin generar tokens. Esto lo convierte en una pieza adecuada para enrutamiento semantico y clasificacion zero-shot de baja latencia.

La cuantizacion se ha realizado con Intel AutoRound en configuracion W4A16 (pesos de 4 bits, activaciones de 16 bits), con grupo de tamano 32, cuantizacion simetrica, 1200 iteraciones y 512 muestras de calibracion. Un detalle tecnico relevante es que el codificador visual se ha mantenido sin cuantizar (en FP16/BF16) para preservar la fidelidad en tareas de vision y video, lo que segun el autor evita la degradacion en benchmarks visuales como CV-Bench y Perception Test.

El modelo base pertenece a la familia arquitectonica qwen3_5 segun los tags del repositorio, cuenta con 435.562.560 parametros (aproximadamente 0,44 mil millones) y se distribuye con licencia Apache 2.0. Su interes actual radica en que reduce la huella de memoria del backbone de lenguaje entre 3 y 3,5 veces respecto a BF16, lo que habilita su despliegue en aceleradores de borde y GPUs de consumo para tareas de enrutamiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal con codificador visual; segun tags del repo) |
| Parametros totales | 435.562.560 (~0,44B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la calibracion uso seqlen 4096, no necesariamente el maximo del modelo) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), grupo 32, simetrica; vision tower sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia qwen3_5 con un backbone de lenguaje de aproximadamente 0,44B parametros y un codificador visual que procesa imagenes y fotogramas de video. Su interfaz de inferencia, `system_one`, recibe un estado (texto, JSON o contenido multimodal) y un conjunto de preguntas tipadas (choice, noul —si/no—, score) y devuelve probabilidades por criterio en un solo pase forward, sin decodificacion autoregresiva. El modelo esta etiquetado como decision-model y pipeline zero-shot-classification, lo que confirma su orientacion a clasificacion y enrutamiento mas que a generacion.

Sobre el entrenamiento del modelo base no se proporciona informacion (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion post-entrenamiento: AutoRound con 1200 iteraciones, 512 muestras de calibracion, batch 4, longitud de secuencia 4096, cuantizacion simetrica con grupo 32 y `quant_nontext_module=False` para mantener el codificador visual en precision completa. La calibracion se acelero con `enable_torch_compile=True` (TorchDynamo).

## Capacidades

- Clasificacion zero-shot mediante preguntas de decision tipadas: choice (elegir entre criterios), noul (si/no) y score (puntuacion ordinal sobre criterios).
- Evaluacion de texto y JSON como estado de entrada.
- Procesamiento multimodal de imagenes (rutas, URLs, objetos PIL o cadenas base64) y clips de video.
- Salida de probabilidades directas sin generacion de tokens, lo que reduce latencia frente a modelos generativos.
- Enrutamiento semantico para pipelines (integracion con vLLM Semantic Router).
- Respuesta a multiples preguntas en una sola llamada (multiples criterios evaluados simultaneamente).
- No se documentan capacidades de tool calling, agentes multi-paso, thinking mode ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y preguntas de tipo choice con criterios (devoluciones, facturacion, tecnico) y devuelve la probabilidad de cada equipo, sustituyendo a un clasificador entrenado a medida.
- Verificacion documental con vision: dado un mensaje del cliente y la imagen de un recibo, se plantea una pregunta noul ("¿el recibo incluye el producto?") y el modelo responde con probabilidad en un unico pase, util para validacion automatica de reclamaciones.
- Priorizacion de urgencia: con preguntas de tipo score sobre criterios ordinales (rutina, pronto, hoy) se obtiene una puntuacion de urgencia para colas de atencion, aprovechando la salida probabilistica directa.
- Moderacion y filtrado de contenido: clasificacion zero-shot de textos o imagenes contra politicas definidas como preguntas de decision, sin necesidad de reentrenar el modelo.
- Enrutamiento de peticiones en gateways LLM: integrado con vLLM Semantic Router, decide a que modelo o backend derivar cada consulta segun su contenido, con una huella de memoria reducida por la cuantizacion W4A16.
- Analisis de video para triaje: evaluacion de clips cortos contra preguntas de decision (por ejemplo, presencia de un objeto o condicion) en entornos de borde, gracias al codificador visual sin cuantizar y al bajo consumo del backbone.
- Clasificacion de formularios y JSON estructurado: validacion semantica de campos y deteccion de condiciones en payloads JSON antes de derivarlos a procesos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma que no hay degradacion en benchmarks de QA visual (CV-Bench, Perception Test) respecto al modelo base, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,0 GB; con pesos W4A16 y el codificador visual en FP16/BF16, la inferencia cabe holgadamente en GPUs con 4-8 GB de VRAM, aunque no se publica una cifra oficial.
- Reduccion de memoria: el autor indica una reduccion de 3-3,5 veces en la huella del backbone de lenguaje frente a BF16.
- GPU recomendadas: no se especifican; por tamano es apto para GPUs de consumo (RTX 3060/4060 en adelante) y aceleradores de borde. Para servir a gran escala se podrian usar A100/H100, pero no hay datos de throughput.
- Compatibilidad con consumer GPU: si, dado el tamano del modelo y la cuantizacion de 4 bits.
- Opciones de despliegue: transformers (version 5.17.0 segun la model card) con `trust_remote_code=True`; se menciona `flash-linear-attention` como dependencia opcional para acelerar la atencion lineal. No se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3-lite-W4A16-AutoRound | ~0,44B | no disponible | Decision multimodal cuantizado | Apache 2.0 | Hugging Face |
| vllm-sr/d3-lite (base) | ~0,44B (estimado) | no disponible | Decision multimodal BF16 | no disponible en la informacion | Hugging Face |
| Clasificadores zero-shot generativos (p. ej. NLI-based) | variable | variable | Clasificacion por inferencia textual | variable | Hugging Face |

No se dispone de datos de rendimiento comparado con alternativas; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo de decision, no generativo: no produce texto libre ni respuestas conversacionales; solo probabilidades sobre preguntas predefinidas.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al ser una cuantizacion de un modelo base poco documentado, el riesgo de comportamiento inesperado en dominios no cubiertos por la calibracion existe.
- Riesgo de calibracion deficiente: la cuantizacion se valido con 512 muestras y seqlen 4096; entradas muy distintas de la distribucion de calibracion pueden degradar las probabilidades.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue fuera del ingles sin evaluacion propia.
- Longitud de contexto maxima no documentada; no debe asumirse que 4096 (usado en calibracion) sea el limite real.
- Requiere `trust_remote_code=True` y una version concreta de transformers (5.17.0), lo que anade riesgo de incompatibilidad en produccion.
- La model card incluye enlaces de afiliado a RunPod y credenciales promocionales; conviene tratarlos como contenido promocional ajeno a la evaluacion tecnica.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion del modelo base limita la trazabilidad de sus datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/d3-lite-W4A16-AutoRound
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Intel AutoRound: https://github.com/intel/auto-round
- RunPod (enlace de afiliado presente en la model card): https://runpod.io?ref=iabrlp7z
