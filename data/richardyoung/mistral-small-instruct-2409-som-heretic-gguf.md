# richardyoung/Mistral-Small-Instruct-2409-SOM-heretic-GGUF

## Resumen

Mistral-Small-Instruct-2409-SOM-heretic-GGUF es una cuantizacion en formato GGUF de un derivado del modelo Mistral Small Instruct 2409 de Mistral AI, publicado por el usuario richardyoung en Hugging Face. El autor ha aplicado una tecnica de "abliteration" (eliminacion de las capas de rechazo del modelo, tambien llamada heretic) sobre el modelo base, y ha anadido un prefijo "SOM" en la nomenclatura que no viene documentado en la informacion disponible. El resultado es un modelo de 22.247 millones de parametros orientado a generacion de texto sin los filtros de seguridad habituales del modelo original.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantizacion GGUF lista para llama.cpp y Ollama, y por otro ilustra el ecosistema de modelos "uncensored" derivados de pesos abiertos. El modelo esta pensado para investigacion y experimentacion, no para produccion sin evaluacion previa. La ficha se limita a los datos disponibles en la model card y en los metadatos de Hugging Face; cualquier dato no confirmado se marca como no disponible.

El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es "mrl" (Mistral Research License), que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral Small Instruct 2409; no confirmada en detalle en la informacion disponible) |
| Parametros totales | 22.247.282.688 (22,25 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (varias cuantizaciones; el repo ocupa 71,0 GB, lo que sugiere multiples variantes y posiblemente imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | mrl (Mistral Research License) |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo es un derivado del Mistral Small Instruct 2409, un transformer decoder-only de aproximadamente 22 mil millones de parametros. Sobre esa base, el autor ha aplicado un proceso de abliteration (etiquetado como "heretic" en los tags), que consiste en identificar las direcciones de activacion asociadas al rechazo de peticiones y proyectarlas fuera de los pesos, de modo que el modelo deja de negarse a responder a ciertos tipos de contenido. No se dispone de informacion sobre el dataset, el numero de tokens, ni sobre si se aplico RLHF o DPO adicional en este derivado.

La cuantizacion se ha realizado en formato GGUF, presumiblemente con la herramienta de cuantizacion de llama.cpp y con el metodo imatrix (indicado en los tags), que usa una matriz de importancia calculada sobre un corpus de calibracion para preservar mejor la calidad en cuantizaciones bajas. No se detalla el corpus de calibracion ni los niveles de cuantizacion exactos incluidos en el repositorio. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal especifica de este derivado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo Instruct original.
- Razonamiento y respuesta a instrucciones en formato chat (tag "conversational").
- Capacidad de seguir instrucciones multi-turno, sujeta a la ventana de contexto del modelo base (no confirmada en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este derivado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: limitadas al ingles segun los metadatos (tag "en").
- Comportamiento "uncensored": el proceso de abliteration elimina total o parcialmente los rechazos del modelo original, lo que cambia el perfil de respuestas.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como varia el comportamiento de un modelo tras la abliteration, comparando respuestas con el Mistral Small Instruct original en un mismo conjunto de prompts.
- Experimentacion con cuantizaciones GGUF: sirve para medir la perdida de calidad entre niveles de cuantizacion (Q4, Q5, Q8) sobre un modelo de 22 mil millones de parametros en hardware de consumo.
- Despliegue local con Ollama o llama.cpp: al estar en GGUF, se puede ejecutar en estaciones de trabajo sin GPU de datacenter, util para prototipos offline.
- Generacion de texto creativo sin restricciones de filtro: escritura de ficcion o guiones donde el modelo original aplicaria rechazos, siempre que el uso cumpla la licencia y la legislacion aplicable.
- Evaluacion de robustez de pipelines: probar como se comporta un sistema de moderacion externo frente a un modelo sin filtros internos, para calibrar defensas en produccion.
- Docencia y demostraciones: ilustrar en cursos de IA los efectos de la abliteration y las diferencias entre pesos abiertos y modelos alineados.
- Pruebas de red teaming controladas: generar respuestas adversarias en entornos aislados para entrenar clasificadores de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 22,25 mil millones de parametros en GGUF requiere aproximadamente 13-14 GB en cuantizacion Q4, 16-17 GB en Q5 y 24-25 GB en Q8, sin contar el espacio para el contexto KV cache.
- GPU recomendadas: A100 40/80 GB o H100 para cuantizaciones altas y contextos largos; RTX 4090 (24 GB) para Q4/Q5 con contexto moderado; RTX 3090 (24 GB) en el mismo rango.
- Cabe en GPU de consumo: si, en Q4 y Q5 en tarjetas de 24 GB como la RTX 4090 o la RTX 3090; en Q8 requiere 32 GB o mas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (tag "ollama"), y servidores compatibles con la API de endpoints indicados en los tags; tambien puede servirse con vLLM si se convierte o se usa una variante compatible, aunque no esta confirmado para este repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-SOM-heretic-GGUF (este) | 22,25 B | no disponible | mrl | GGUF | Derivado abliterated, solo ingles, acceso gated |
| Mistral Small Instruct 2409 (original) | 22 B aprox. | no disponible en esta ficha | mrl | safetensors | Modelo alineado de referencia, con filtros de seguridad |
| Mistral-Small-Instruct-2409-SOM-heretic (base de este repo) | 22,25 B | no disponible | mrl | safetensors | Version sin cuantizar del mismo derivado |
| Otros derivados abliterated de Mistral Small | 22 B aprox. | variable | variable | GGUF/safetensors | No disponibles datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- El proceso de abliteration elimina las capas de rechazo, por lo que el modelo puede generar contenido que el original bloquearia; requiere moderacion externa en cualquier uso con usuarios finales.
- Riesgo elevado de alucinacion, comun en modelos de esta familia y no mitigado por la abliteration.
- Idiomas: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Licencia mrl (Mistral Research License): restringe el uso comercial; es imprescindible revisar los terminos antes de desplegar en produccion.
- Acceso restringido (gated): hay que aceptar condiciones en Hugging Face, lo que anade friccion a la descarga y a la integracion en pipelines automatizados.
- No se documentan sesgos especificos de este derivado; los sesgos del modelo base siguen presentes y la abliteration puede amplificarlos en ciertos temas.
- La nomenclatura "SOM" del nombre no esta explicada en la informacion disponible, lo que dificulta conocer exactamente que transformacion adicional se aplico.
- El repositorio ocupa 71,0 GB, por lo que conviene descargar solo la cuantizacion necesaria y verificar el espacio en disco.
- No hay benchmarks publicados para este derivado, asi que la calidad real frente al original es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-SOM-heretic-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-SOM-heretic
- Mistral Small Instruct 2409 (modelo original de Mistral AI): no disponible en la informacion proporcionada
- Paper o blog del metodo heretic/abliteration: no disponible en la informacion proporcionada
- Repositorio de llama.cpp: no disponible en la informacion proporcionada
- Repositorio de Ollama: no disponible en la informacion proporcionada
