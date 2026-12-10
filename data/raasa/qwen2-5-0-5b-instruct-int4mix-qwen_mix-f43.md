# Raasa/Qwen2.5-0.5B-Instruct-int4mix-qwen_mix-f43

## Resumen

Qwen2.5-0.5B-Instruct-int4mix-qwen_mix-f43 es una cuantizacion experimental de tipo int4 mix del modelo Qwen2.5-0.5B-Instruct, publicada por el usuario Raasa en Hugging Face bajo licencia Apache 2.0. Se trata de una version comprimida del modelo denso original de Alibaba Qwen, que conserva la arquitectura transformer decoder-only de Qwen2 y reduce el peso de los pesos de 0,5 mil millones de parametros a un formato de 4 bits con mezcla de precision (mixed precision) y kernels TinyGEMM, pensada para despliegue eficiente en entornos con recursos limitados.

El modelo base, Qwen2.5-0.5B-Instruct, es el miembro mas pequeno de la familia Qwen2.5 y esta afinado para seguir instrucciones y mantener conversaciones multi-turno. Esta variante cuantizada mantiene ese proposito conversacional pero introduce una configuracion de cuantizacion personalizada (custom_code) que requiere cargar codigo remoto desde el repositorio, lo que anade una capa de complejidad tecnica y de seguridad en la cadena de suministro.

La relevancia de esta ficha es doble: por un lado, documenta una opcion de inferencia ultraligera para tareas de generacion de texto en espanol y otros idiomas; por otro, advierte de que se trata de un artefacto con acceso restringido (gated), sin descargas ni interacciones registradas y con fecha de creacion futura respecto a la redaccion de esta ficha, lo que obliga a tratar sus datos con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), pesos cuantizados int4 mix con kernels TinyGEMM |
| Parametros totales | 446.062.720 (segun safetensors; el modelo base declara 0,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, dato no confirmado para esta cuantizacion) |
| Tipos de cuantizacion | Int4 mixed precision (int4mix), con componentes en mayor precision segun el esquema qwen_mix-f43 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con custom_code (requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Fue preentrenado por Alibaba sobre un corpus multilingue de billones de tokens y posteriormente afinado con instrucciones y preferencias humanas (SFT y optimizacion de preferencias) para alinearse con el formato conversacional ChatML.

Esta variante concreta no reentrena el modelo: aplica una cuantizacion post-entrenamiento de 4 bits con mezcla de precision (int4mix), en la que determinadas capas o tensores se mantienen en mayor precision para preservar la calidad, y utiliza kernels TinyGEMM para acelerar la multiplicacion de matrices en GPU. El identificador "qwen_mix-f43" sugiere una receta de mezcla especifica del autor, pero no se documenta en la informacion disponible ni el numero de tokens de calibracion, ni el dataset de calibracion, ni si hubo evaluacion de degradacion respecto al modelo original. Al incluir custom_code, la carga exige ejecutar codigo Python remoto del repositorio, lo que es un riesgo de seguridad a auditar antes de usar en produccion.

## Capacidades

- Generacion de texto conversacional multi-turno en formato ChatML, heredada del modelo base Instruct.
- Seguimiento de instrucciones y respuesta a preguntas generales.
- Generacion basica de codigo y resolucion de problemas matematicos sencillos, limitada por el tamano de 0,5B.
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5 (no verificado en esta cuantizacion).
- Capacidad multilingue del modelo base (chino, ingles y otros idiomas), sin lista confirmada para esta variante.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode); es un modelo puramente textual.
- No se documentan capacidades de agente multi-paso mas alla de las del modelo base.

## Casos de uso

- Asistente conversacional ligero en dispositivos de borde: al ocupar menos de 1 GB en el repositorio, puede desplegarse en mini-PC, Raspberry Pi con aceleracion o moviles para respuestas de chat de baja latencia.
- Clasificacion y etiquetado de texto a gran escala: su bajo coste por token permite procesar lotes masivos de documentos para categorizacion, extraccion de entidades simple o moderacion preliminar.
- Generacion de respuestas en sistemas de FAQ y atencion al cliente de primer nivel: adecuado para consultas frecuentes donde no se requiere razonamiento complejo y se prioriza el coste.
- Prototipado rapido de pipelines de IA generativa: sirve como modelo de sustitucion (drop-in) en entornos de desarrollo antes de escalar a modelos mayores de la familia Qwen2.5.
- Enrutamiento y preprocesamiento en arquitecturas multi-modelo: puede actuar como clasificador de intencion o reformulador de consultas antes de invocar un modelo mayor.
- Educacion y demos offline: permite ejecutar un chatbot funcional sin conexion en portatiles modestos para talleres o pruebas de concepto.
- Traduccion y resumen de textos cortos: util para tareas de longitud limitada donde la precision del modelo grande no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de la degradacion de calidad introducida por la cuantizacion int4mix respecto al modelo base Qwen2.5-0.5B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-0,8 GB para los pesos cuantizados a 4 bits, mas overhead de activaciones y cache KV (tipicamente 1-2 GB en total con contexto moderado).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3050, RTX 4060, T4, L4 o superiores son suficientes. En A100/H100 el modelo queda infrautilizado pero funciona.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con trust_remote_code (necesario por custom_code), text-generation-inference (etiqueta endpoints_compatible), y potencialmente vLLM si soporta el esquema int4mix; llama.cpp y Ollama no estan confirmados porque el formato no es GGUF.
- Latencia y throughput: no disponibles. Por el tamano, se espera latencia de decenas de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-int4mix (este) | 446M | No disponible | Apache 2.0 | Safetensors int4 + custom_code | Cuantizacion experimental, acceso restringido, sin benchmarks |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (modelo base) | Apache 2.0 | Safetensors BF16 | Modelo original de referencia, sin cuantizar |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Safetensors BF16 | Mayor calidad a coste de mas VRAM |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Safetensors | Alternativa de Meta con contexto muy superior |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; no es un modelo de uso inmediato.
- Requiere trust_remote_code: la carga ejecuta codigo Python del repositorio, lo que implica un riesgo de seguridad que debe auditarse.
- Sin benchmarks ni evaluacion de degradacion por cuantizacion: no hay evidencia publicada de que la receta int4mix preserve la calidad del modelo base.
- Sin descargas ni likes registrados y fecha de creacion futura: el artefacto no tiene validacion de la comunidad y su procedencia debe tratarse con escepticismo.
- Riesgo de alucinacion elevado por el tamano reducido (0,5B) del modelo base.
- Capacidad limitada en razonamiento complejo, matematicas avanzadas y codigo de produccion.
- Idiomas soportados no documentados; el rendimiento en espanol no esta verificado.
- Compatibilidad de despliegue limitada: al no ser GGUF, no es directamente usable en llama.cpp u Ollama sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo custom deben revisarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Raasa/Qwen2.5-0.5B-Instruct-int4mix-qwen_mix-f43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Familia Qwen2.5 (blog oficial): https://qwenlm.github.io/blog/qwen2.5/
- Repositorio Qwen en GitHub: https://github.com/QwenLM/Qwen2.5
