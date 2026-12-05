# stancsz/Wrench-4B-Qwen3.6-8E-NVFP4-native4M

## Resumen

Wrench-4B-Qwen3.6-8E es un modelo de lenguaje pequeno (SLM) especializado en la ejecucion acotada de herramientas de desarrollo, publicado por el usuario stancsz en Hugging Face como vista previa experimental. No es un agente de codigo general: su funcion es proponer acciones estructuradas o abstenerse ante tareas mecanicas y verificables, dejando la autoridad final a un verificador independiente y a un modelo de respaldo mas potente. Deriva del modelo Qwen3.6-35B-A3B y se distribuye con pesos NVFP4 (W4A16) bajo licencia Apache 2.0.

El modelo se presenta empaquetado junto con un tokenizador, un verificador incluido, un conjunto de herramientas determinista, una politica de contexto y un servidor local que acepta peticiones con forma de API de Ollama. Su propuesta diferencial es el "handoff" de 4M: recibir una carga bruta de hasta 4 millones de tokens estimados y compactarla mediante MapReduce determinista, busqueda acotada y extraccion AST/dependencias hasta un contexto efectivo de 32K-64K antes de ejecutar atencion costosa.

Es relevante ahora porque explora un patron hibrido de contexto largo donde la ventana nativa densa es opcional y no constituye la promesa del producto. El autor advierte explicitamente que no debe usarse en produccion ni en flujos criticos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen3.6-35B-A3B (tag `qwen3_5_moe`), pesos NVFP4 W4A16 |
| Parametros totales | 2.228.810.368 segun safetensors; la model card declara 3.881.244.016 parametros verificados |
| Parametros activos | no disponible |
| Longitud de contexto | contexto efectivo acotado de 64K (normalmente), con handoff bruto de hasta 4M tokens estimados; atencion densa nativa 2M/4M solo como investigacion opcional |
| Tipos de cuantizacion | NVFP4 (W4A16), 8-bit segun tags; no se listan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y vLLM no verificados |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen3.6-35B-A3B, cuantizada a NVFP4 con activaciones de 16 bits (W4A16). El paquete incorpora un servidor local que expone endpoints compatibles con Ollama (`/api/chat`, `/api/generate`, `/api/tags`, `/api/show`) y con la API de chat de OpenAI en `http://127.0.0.1:28900/v1/chat/completions`, ademas de una API de worker embebida (`WrenchWorker`) que permite invocar `propose()` sin cargar el modelo.

La innovacion tecnica central es la puerta de contexto de primera capa: recibe la carga bruta completa, aplica MapReduce determinista, busqueda acotada, extraccion AST/dependencias y ventanas de busqueda exacta para identificar evidencia util, mantiene la intencion reciente caliente y el material antiguo como solo referencia, y compacta el trabajo a un contexto efectivo acotado. La puerta es fail-closed y emite recibos con hash de la carga bruta, spans seleccionados y omitidos, contexto de trabajo efectivo, origen de la ruta y latencia de la puerta. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto orientada a propuestas de acciones estructuradas o abtencion explicita.
- Razonamiento mecanico acotado sobre tareas de desarrollo repetitivas y verificables.
- Soporte de tool calling mediante un conjunto de herramientas determinista incluido en el paquete.
- Flujo de multiples pasos con verificador independiente y fallback a un modelo mas potente identico (MiniMax en las pruebas reportadas).
- Gestion de contexto largo por compactacion: handoff bruto de hasta 4M tokens estimados con contexto efectivo de 32K-64K.
- Extraccion AST y de dependencias, busqueda acotada y MapReduce determinista como etapas de preprocesamiento.
- Capacidades multimodales declaradas por el tag `image-text-to-text`, sin detalle adicional en la model card.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de tareas mecanicas de repositorio: el modelo propone acciones acotadas (lectura con limite de bytes, extraccion de simbolos) que un verificador valida antes de ejecutar, reduciendo el coste frente a un modelo grande.
- Triaje de cargas brutas extensas: recibe payloads de hasta 4M tokens estimados y los compacta a 32K-64K mediante MapReduce determinista, util para preprocesar logs o volcados de repositorio antes de pasarlos a un modelo mayor.
- Enrutamiento con fallback: cuando la confianza es baja, el modelo se abstiene y delega en un modelo mas potente, lo que permite construir pipelines con coste controlado y garantias de calidad.
- Extraccion de evidencia en revision de codigo: usa AST y dependencias para localizar fragmentos relevantes y emitir recibos con hash de la carga y spans seleccionados, facilitando la auditoria del proceso.
- Prototipado de asistentes de desarrollo en entorno aislado: el servidor local con API compatible con Ollama permite integrar el modelo en herramientas existentes sin gateway externo.
- Evaluacion de investigacion sobre contexto hibrido: la lane densa nativa opcional con `-DenseNativeGate` permite estudiar el compromiso entre atencion densa y compactacion determinista en condiciones controladas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Cobertura ponderada de tokens frontera mecanicos | 99,2986 % |
| Ahorro neto de tokens frontera | 100 % |
| Exito final Wrench + fallback MiniMax identico | 99,6503 % |
| Latencia mediana / p95 | 185,095 ms / 299,445 ms |
| Aceptaciones prohibidas | 0 |
| Mutaciones inesperadas | 0 |
| Handoff 4M v102: tokens brutos aceptados | 3.996.267 |
| Handoff 4M v102: tokens efectivos de prefill | 1.955 |
| Handoff 4M v102: latencia total | 238,189 ms (31,663 ms de puerta de contexto) |

Estos datos provienen de una reproduccion diagnostica historica de 220 casos con el atajo mecanico del lado del cliente desactivado. El autor advierte que son diagnosticos hibridos locales y no miden calidad de atencion densa nativa ni habilitacion en produccion. La generacion nativa con Ollama estandar se registra como fallida en el host de validacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 3,4 GB y los pesos son NVFP4 W4A16, lo que sugiere un consumo de pesos en el orden de pocos GB, pero no se confirma.
- GPU recomendadas: no disponible; la model card menciona verificacion independiente en una RTX 5060 Ti.
- Compatibilidad con GPU de consumo: previsiblemente si por el tamano de pesos, aunque no se confirma oficialmente.
- Despliegue: servidor local incluido (`wrench_server.py`), API compatible con Ollama, `WrenchWorker` embebido y transformers. GGUF y vLLM requieren adaptadores de arquitectura y no estan verificados.
- Latencia: mediana de 185 ms y p95 de 299 ms en la reproduccion de 220 casos; 238 ms en el handoff de 4M. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Wrench-4B-Qwen3.6-8E | 2,23B (safetensors) / 3,88B declarados | efectivo 64K, handoff 4M | Apache 2.0 | Vista previa experimental |
| Qwen3.6-35B-A3B (modelo base) | 35B totales, MoE | no disponible | no disponible | Referencia de origen |
| MiniMax (fallback usado en pruebas) | no disponible | no disponible | no disponible | Modelo de respaldo |

No se dispone de datos publicados que permitan una comparativa de rendimiento homogenea con alternativas de la misma categoria.

## Limitaciones y advertencias

- Vista previa experimental: el autor prohibe explicitamente su uso en produccion y en flujos criticos de seguridad.
- No es un agente de codigo general; solo propone acciones acotadas o se abstiene, sin autoridad de mutacion directa.
- El modelo nunca debe ejecutar comandos shell arbitrarios, usar credenciales ni escribir de forma autonoma.
- La ventana nativa densa de 2M/4M es solo investigacion opcional y no forma parte de la promesa del producto.
- Los benchmarks reportados son diagnosticos hibridos locales, no validacion de produccion ni aprobacion con familias de datos disjuntas.
- La generacion nativa con Ollama estandar fallo en el host de validacion; GGUF y vLLM no estan verificados.
- Discrepancia entre el recuento de parametros de safetensors (2,23B) y el declarado en la model card (3,88B), lo que exige verificacion adicional.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponible.
- El release final aun requiere el conjunto de trazas aprobado por humanos con familias disjuntas, verificacion independiente en RTX 5060 Ti y evidencia operativa en sombra.

## Enlaces

- Hugging Face: https://huggingface.co/stancsz/Wrench-4B-Qwen3.6-8E-NVFP4-native4M
- Modelo base de referencia: Qwen3.6-35B-A3B (sin enlace directo en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
