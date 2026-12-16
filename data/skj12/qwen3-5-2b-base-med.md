# skj12/Qwen3.5-2B-Base-MED

## Resumen

Qwen3.5-2B-Base-MED es un checkpoint publicado en Hugging Face por el usuario skj12, derivado de la familia Qwen3.5 (arquitectura `qwen3_5`) en su variante base de aproximadamente 2.213 millones de parametros. El sufijo "MED" y los tags `trl` y `sft` sugieren un ajuste fino supervisado orientado al ambito medico, aunque la model card no documenta ni el dataset ni el procedimiento de entrenamiento. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo conserva capacidad de entrada multimodal (imagen y texto), coherente con un backbone Qwen3.5 que incluye torre visual.

El modelo es relevante como ejemplo de adaptacion de dominio de un LLM compacto de ~2,2B parametros, un tamano que permite despliegue en GPU de consumo y en entornos con VRAM limitada. Sin embargo, la informacion publicada es minima: la model card es la plantilla autogenerada de Hugging Face sin rellenar, no se declara licencia, no se especifican idiomas ni longitud de contexto, y no hay resultados de evaluacion. Cualquier uso en produccion, especialmente en un dominio sensible como el medico, requiere validacion independiente.

El repositorio ocupa 4,4 GB, lo que sugiere pesos en precision alta (bf16/fp16) mas posibles artefactos adicionales, y el checkpoint fue creado el 16 de diciembre de 2026 con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`qwen3_5`), transformer multimodal image-text-to-text; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (~2,21B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `qwen3_5`, es decir, el modelo se construye sobre el backbone Qwen3.5 en su variante de 2B parametros, con soporte multimodal (`image-text-to-text`) que implica una torre de vision acoplada al modelo de lenguaje. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, tipo de tokenizador ni configuracion de la torre visual; todo ello requeriria inspeccionar el `config.json` del repositorio.

En cuanto al entrenamiento, los tags `trl` y `sft` indican que el checkpoint se ha producido mediante ajuste fino supervisado (Supervised Fine-Tuning) usando la libreria TRL de Hugging Face, probablemente sobre el modelo base Qwen3.5-2B-Base. El tag `conversational` sugiere que el ajuste introduce formato de chat. No hay informacion sobre el dataset utilizado, el numero de tokens de entrenamiento, la composicion de los datos, la existencia de fases de RLHF o DPO, ni hiperparametros. Tampoco se documenta ninguna innovacion tecnica especifica (decodificacion especulativa, atencion lineal, thinking mode, etc.).

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (tag `conversational`).
- Procesamiento de entradas multimodal imagen-texto segun el pipeline declarado `image-text-to-text`; el alcance real (VQA, OCR, descripcion de imagenes) no esta documentado.
- Ajuste de dominio orientado a medicina por el sufijo "MED", sin especificacion de tareas concretas.
- Compatibilidad con `transformers` y con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Asistente de triaje documental en entornos clinicos: el modelo podria procesar texto e imagenes de informes o recetas para extraer y resumir informacion estructurada, aprovechando su pipeline image-text-to-text. Requiere validacion exhaustiva por el riesgo clinico.
- Clasificacion y etiquetado de imagenes medicas en pipelines de investigacion: con 2,2B parametros y pesos safetensors, puede integrarse en scripts de `transformers` para preprocesar grandes volumenes de imagenes y generar descripciones preliminares que luego revise un especialista.
- Generacion de resumenes de historiales clinicos en formato conversacional: el ajuste SFT con tag `conversational` permite plantear interacciones de preguntas y respuestas sobre texto medico, siempre con supervision humana.
- Prototipado rapido de asistentes de dominio en GPU de consumo: al ser un modelo de ~2,2B, cabe en tarjetas de 8-16 GB en fp16/bf16, lo que facilita experimentacion local en investigacion academica.
- Base para ajuste adicional (continued pretraining o DPO) en un dominio medico concreto: el checkpoint sirve como punto de partida para equipos que quieran especializar mas el modelo con datos propios etiquetados.
- Evaluacion comparativa de tecnicas SFT con TRL: el repositorio documenta el uso de `trl` y `sft`, por lo que puede utilizarse como referencia metodologica en experimentos de fine-tuning reproducible.
- Extraccion de informacion de documentos escaneados en combinacion con OCR: la componente visual permitiria alimentar paginas de informes y obtener respuestas textuales, aunque la calidad real no esta medida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna tabla de evaluacion (MMLU, HumanEval, GSM8K, MedQA u otros) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 4,5-5 GB solo para pesos (2,21B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para secuencias moderadas.
- VRAM estimada en cuantizacion de 8 bits: ~2,5-3 GB de pesos; en 4 bits (si se generan variantes GGUF/AWQ): ~1,5-2 GB.
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S o A10G para servir con vLLM o TGI; para un modelo de este tamano, una A10G o L4 es suficiente en la mayoria de cargas.
- GPU de consumo: cabe con holgura en RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) e incluso RTX 4060 Ti (16 GB) o RTX 3060 (12 GB) en bf16; en GPUs de 8 GB seria recomendable cuantizacion.
- Opciones de despliegue: `transformers` (soporte nativo declarado), vLLM y TGI para servidor de alto rendimiento, llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo). El tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skj12/Qwen3.5-2B-Base-MED | ~2,21B | no disponible | Si (image-text-to-text) | no disponible | Hugging Face (0 descargas) |
| Qwen3.5-2B-Base (modelo base de referencia) | ~2,2B | no disponible en esta ficha | Segun variante | no disponible | Hugging Face |
| Gemma 3 4B (referencia de tamano similar) | ~4B | no disponible en esta ficha | Si (vision) | no disponible en esta ficha | Hugging Face |
| Llama 3.2 3B Instruct (referencia de tamano similar) | ~3,2B | no disponible en esta ficha | No | no disponible en esta ficha | Hugging Face |

Nota: los datos de los modelos de comparacion no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus respectivas model cards antes de usarse en una decision tecnica. La comparativa se ofrece solo como orientacion de categoria (LLM compactos de 2-4B con o sin vision).

## Limitaciones y advertencias

- La model card es la plantilla autogenerada de Hugging Face sin contenido: no hay informacion sobre datos de entrenamiento, evaluacion, sesgos ni uso previsto.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; en ausencia de licencia explicita, debe asumirse que los derechos no estan claros y contactar con el autor antes de cualquier despliegue.
- El sufijo "MED" sugiere un ajuste en dominio medico sin documentacion; un modelo de 2,2B ajustado con SFT sobre datos no verificados presenta un riesgo elevado de alucinacion en contenido clinico y no debe usarse como herramienta de decision medica sin validacion profesional.
- No se especifican idiomas soportados; el rendimiento en castellano es desconocido y probablemente inferior al de modelos con cobertura multilingue declarada.
- La longitud de contexto no esta documentada, lo que impide planificar cargas con ventanas largas.
- El repositorio tiene cero descargas y cero likes, sin historial de uso ni issues: no existe evidencia comunitaria de calidad ni de estabilidad.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), por lo que el despliegue en hardware limitado requeriria generarlos localmente.
- El modelo conserva la torre visual del backbone Qwen3.5, pero no hay informacion sobre que tareas de vision fueron ajustadas; el comportamiento multimodal puede degradarse respecto al modelo base.
- No hay informacion sobre tool calling ni capacidades de agente, por lo que no debe asumirse soporte para integraciones con funciones externas.

## Enlaces

- Hugging Face: https://huggingface.co/skj12/Qwen3.5-2B-Base-MED
- Paper de referencia sobre estimacion de impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML citada en la model card: https://mlco2.github.io/impact#compute
- Libreria TRL (tag de entrenamiento): https://huggingface.co/docs/trl
- Libreria Transformers: https://huggingface.co/docs/transformers
