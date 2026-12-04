# pranil00/tinyllama-chat-bnb-4bit-BYM

## Resumen

pranil00/tinyllama-chat-bnb-4bit-BYM es un modelo derivado de TinyLlama-1.1B-Chat, publicado por el usuario pranil00 y generado de forma autonoma mediante la herramienta Break Your Model (BYM). Se trata de una variante "abliterated": se han aplicado tecnicas de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre los pesos del modelo base para eliminar los comportamientos de rechazo (refusal removal). El objetivo declarado es la investigacion en seguridad de modelos, no el uso en produccion.

El modelo se distribuye en formato safetensors con cuantizacion de 4 bits (bitsandbytes, segun el sufijo bnb-4bit del identificador), lo que reduce el espacio en disco hasta unos 0,1 GB en el repositorio. La arquitectura subyacente es la de TinyLlama: un transformer decoder-only de aproximadamente 1.100 millones de parametros, con un contexto nativo de 2.048 tokens en el modelo original. La model card no aporta informacion adicional sobre el proceso de entrenamiento, los datos utilizados ni las capacidades resultantes.

Su relevancia es limitada y acotada al ambito de la investigacion en alineamiento y seguridad: sirve como ejemplo reproducible de como una herramienta automatizada puede eliminar los mecanismos de rechazo de un modelo pequeno. No hay descargas ni interacciones registradas, y la informacion tecnica publicada es minima, por lo que debe tratarse como un artefacto experimental y no como un modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de TinyLlama-1.1B-Chat) |
| Parametros totales | no disponible (aproximadamente 1,1 mil millones, segun el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (2.048 tokens en el modelo base TinyLlama) |
| Tipos de cuantizacion | 4 bits (bitsandbytes, segun el identificador del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Por el identificador y la referencia a "upstream base weights", se infiere que parte de TinyLlama-1.1B-Chat, un transformer decoder-only con atencion multi-cabeza, RoPE y normalizacion RMSNorm, preentrenado sobre aproximadamente 3 billones de tokens y posteriormente ajustado con instrucciones y preferencias. Sobre esos pesos, la herramienta BYM aplica una ablacion de rangos arbitrarios (ARA), una variante de las tecnicas de abliteration que proyecta fuera del espacio de activaciones la direccion asociada al comportamiento de rechazo, en lugar de limitarse a una unica direccion de rango 1.

El resultado es un modelo con los pesos modificados quirurgicamente para eliminar las respuestas de negativa, sin un reentrenamiento completo documentado. La model card indica que la extraccion y ablacion se realizaron sobre pesos base y que la ejecucion se llevo a cabo en Apple Silicon con backend Metal (mps). No se especifican tokens de entrenamiento adicionales, datasets, ni fases de RLHF o DPO posteriores a la ablacion. Tampoco se documenta ninguna innovacion en decodificacion o atencion.

## Capacidades

- Generacion de texto conversacional, heredada de TinyLlama-1.1B-Chat.
- Respuesta a instrucciones en formato chat, presumiblemente con la plantilla del modelo base.
- Eliminacion de rechazos: el modelo ha sido modificado para no negarse a peticiones que el modelo original rechazaria.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo base esta entrenado principalmente en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Razonamiento avanzado y matematicas: limitado por el tamano del modelo base (1,1B), sin datos especificos publicados.

## Casos de uso

- Investigacion en seguridad y alineamiento: el modelo permite estudiar como la ablacion de rangos arbitrarios afecta a la distribucion de respuestas y a los mecanismos de rechazo en un modelo pequeno, comparando con el modelo base sin modificar.
- Evaluacion de herramientas automatizadas de abliteration: sirve como caso de prueba reproducible para validar el pipeline Break Your Model y medir la eficacia y los efectos secundarios de ARA.
- Pruebas de robustez de clasificadores de seguridad: al carecer de rechazos, puede emplearse como entrada adversarial para evaluar filtros de contenido y moderacion.
- Experimentos academicos de interpretabilidad: permite analizar las direcciones de activacion eliminadas y su relacion con comportamientos de negativa.
- Prototipado local en Apple Silicon: su tamano reducido y cuantizacion de 4 bits permiten ejecutarlo en equipos con memoria unificada limitada para pruebas de concepto.
- Docencia sobre riesgos de modelos abliterated: ejemplifica de forma tangible los riesgos de publicar variantes sin salvaguardas y las implicaciones eticas de la eliminacion de rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en cuantizacion de 4 bits; en torno a 2,2 GB en fp16 para el modelo base de 1,1B parametros.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM; tambien ejecutable en CPU.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, GTX 1660 o superiores, y en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, transformers con bitsandbytes, vLLM (previa conversion a un formato compatible). El backend documentado por el autor es Metal (mps) en Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| pranil00/tinyllama-chat-bnb-4bit-BYM | ~1,1B | no disponible (2.048 en base) | Apache 2.0 | Hugging Face, 0 descargas | Abliterated, cuantizado 4 bits, experimental |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1B | 2.048 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base con alineamiento intacto |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face | Mayor contexto y rendimiento general |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Apache 2.0 | Hugging Face | Alternativa moderna de tamano similar |

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino, ofensivo o ilegal sin salvaguardas; no debe desplegarse en entornos de produccion orientados a usuarios finales.
- Riesgo de alucinacion elevado: al partir de un modelo de 1,1B parametros, la fiabilidad factica es baja.
- Sesgos conocidos: hereda los sesgos de los datos de entrenamiento de TinyLlama, no documentados en esta ficha.
- Limitaciones de contexto e idioma: contexto corto (2.048 tokens en el base) y soporte principal de ingles; el espanol no esta garantizado.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero el uso comercial de un modelo sin rechazos conlleva riesgos legales y reputacionales que la licencia no cubre.
- Documentacion insuficiente: no hay informacion sobre el dataset de ablacion, la evaluacion de calidad ni los efectos secundarios de la modificacion.
- Sin adopcion: cero descargas y cero interacciones, sin validacion externa de su comportamiento.
- Fecha de creacion futura en los metadatos (2026-11-29), lo que sugiere un artefacto generado automaticamente y no revisado.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/tinyllama-chat-bnb-4bit-BYM
- Herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- Modelo base TinyLlama-1.1B-Chat: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
