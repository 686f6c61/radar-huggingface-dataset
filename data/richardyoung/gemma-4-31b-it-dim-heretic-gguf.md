# richardyoung/gemma-4-31B-it-DiM-heretic-GGUF

## Resumen

`richardyoung/gemma-4-31B-it-DiM-heretic-GGUF` es una cuantizacion en formato GGUF del modelo `richardyoung/gemma-4-31B-it-DiM-heretic`, un derivado de la familia Gemma 4 de Google en su variante instruct de 31B, publicado por el usuario richardyoung. Se trata de una version "heretic" y "abliterated", es decir, un ajuste fino orientado a eliminar los mecanismos de rechazo y censura del modelo original, con el objetivo de producir un modelo sin restricciones de contenido para investigacion. El repositorio contiene unicamente los pesos cuantizados para su uso con llama.cpp y Ollama, no el modelo completo en precision original.

El modelo cuenta con 30.697.345.596 parametros (aproximadamente 30,7B), lo que lo situa en la gama alta de modelos densos desplegables en hardware de consumo con cuantizaciones agresivas. La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face. El unico idioma declarado es el ingles y el pipeline es text-generation conversacional.

La relevancia de esta ficha radica en que documenta un caso tipico de la comunidad de modelos "abliterated": derivados de modelos comerciales abiertos que modifican el comportamiento de rechazo mediante tecnicas de edicion de pesos. Es importante senalar que la informacion publica disponible es muy limitada: no hay model card detallada, no se publican benchmarks y no se especifican los datos de entrenamiento del ajuste heretic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4 31B instruct; detalles no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion; niveles concretos no especificados) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4 en variante instruct de 31B, segun se deduce del identificador y del recuento de parametros (30,7B). Sobre ese modelo se aplico un proceso de "abliteration" o edicion de pesos orientado a eliminar las direcciones de rechazo aprendidas durante el alineamiento, dando lugar a la variante "heretic". No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO en el derivado.

La innovacion principal de este repositorio no es arquitectonica sino de formato: la publicacion como GGUF con matriz de importancia (imatrix) segun los tags, lo que permite cuantizaciones de mayor calidad para inferencia en CPU y GPU con llama.cpp y Ollama. No hay informacion sobre tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones especificas en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general e instrucciones de tipo instruct (heredadas del modelo base Gemma 4 IT).
- Generacion de codigo y matematicas (capacidades esperables del modelo base, no verificadas en esta variante).
- Comportamiento sin restricciones de rechazo (abliterated/uncensored): responde a peticiones que el modelo original rechazaria.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como API.
- Ejecucion en llama.cpp y Ollama gracias al formato GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades multimodales (vision/audio): no disponible en la informacion.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration altera las respuestas de rechazo frente al Gemma 4 IT original, comparando comportamientos en el mismo conjunto de prompts.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion y clasificadores de contenido frente a un modelo que no aplica rechazos propios.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas donde el modelo base rechazaria peticiones, en entornos controlados.
- Despliegue local en estaciones de trabajo: con cuantizaciones GGUF de 4-5 bits puede ejecutarse en GPUs de consumo de 24 GB (RTX 3090/4090) o en configuraciones CPU con suficiente RAM, gracias a llama.cpp u Ollama.
- Red teaming de aplicaciones: simular un atacante que utiliza un modelo sin restricciones para identificar vulnerabilidades en pipelines de LLM antes de produccion.
- Prototipado de asistentes conversacionales en ingles: su naturaleza instruct y su formato GGUF facilitan pruebas rapidas de chatbot en local sin dependencia de APIs externas.
- Estudio de cuantizacion con imatrix: comparar la degradacion de calidad entre niveles GGUF sobre un modelo de 30,7B para calibrar pipelines de cuantizacion propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18-20 GB para cuantizacion Q4_K_M, 22-24 GB para Q5_K_M y 30-32 GB para Q8_0 (estimaciones segun el tamano de 30,7B; niveles exactos publicados no disponibles).
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB) para cuantizaciones altas; RTX 4090/3090 (24 GB) para Q4/Q5 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones de 4-5 bits y ventanas de contexto reducidas; en GPUs de 16 GB solo con cuantizaciones muy agresivas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (tag endpoints_compatible); vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-DiM-heretic-GGUF | ~30,7B | no disponible | apache-2.0 | GGUF | Abliterated, solo ingles, acceso gated |
| Gemma 4 31B IT (original de Google) | ~31B | no disponible | Gemma license (no Apache) | safetensors | Con alineamiento y rechazos; requiere aceptar terminos |
| Modelos abliterated de la comunidad (p. ej. variantes de Llama o Qwen) | variable | variable | variable | GGUF/safetensors | Misma tecnica de edicion de pesos; disponibilidad variable |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos puede degradar la coherencia en tareas que requieren matices de seguridad y aumenta el riesgo de generar contenido danino, ilegal o inexacto.
- Solo declarado para ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Riesgo elevado de alucinacion, agravado por la falta de benchmarks y de model card detallada.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la redistribucion y el uso automatizado.
- La licencia Apache 2.0 declarada puede entrar en conflicto con las condiciones del modelo base Gemma de Google; conviene verificar los terminos de uso antes de un despliegue comercial.
- No hay informacion sobre sesgos especificos, longitud de contexto real ni calidad de las cuantizaciones publicadas.
- Uso en produccion desaconsejado sin evaluacion previa de seguridad, moderacion externa y validacion en el dominio objetivo.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/richardyoung/gemma-4-31B-it-DiM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/gemma-4-31B-it-DiM-heretic
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Familia Gemma de Google: https://ai.google.dev/gemma
