# nokeepai/DeepSeek-V4.1-Flash-1214-Unbound

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound es un fine-tune de tipo overlay publicado por nokeepai (nokeep labs) sobre los pesos base de deepseek-ai/DeepSeek-V4.1-Flash-1214. Se distribuye como un unico fichero de 22,65 MB que, aplicado localmente sobre los pesos originales (763B parametros totales, aproximadamente 16B activos, 510,3 GB), reconstruye un checkpoint completo. Su objetivo es eliminar los mecanismos de rechazo y el tono aleccionador del modelo base sin anadir sobrecarga en tiempo de ejecucion.

El modelo base es un MoE de 40 capas con 384 expertos enrutados en cuantizacion 4-bit MXFP4, tablas Engram de 197 GB, contexto de 1M tokens y decodificacion especulativa DSpark. El pipeline declarado es image-text-to-text, por lo que el checkpoint conserva capacidad multimodal, y los idiomas soportados son ingles y chino, con etiqueta multilingual.

La relevancia actual es doble: por un lado, demuestra una tecnica de edicion de pesos (Dual-RTN, "Four-Bit Surgery") que modifica un modelo frontera con un coste total de I+D declarado de 552 USD; por otro, su naturaleza abliterated/uncensored lo convierte en un caso de estudio de interpretabilidad mecanica y de riesgos de despliegue, ya que sigue instrucciones daninas y no incorpora capa de seguridad posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (40 capas, 384 expertos enrutados en 4-bit MXFP4, tablas Engram, decodificacion especulativa DSpark) |
| Parametros totales | 763B |
| Parametros activos | ~16B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), FP8; overlay Dual-RTN de 4 bits |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 + NOTICE |
| Formato de pesos | safetensors (via transformers); overlay unico de 22,65 MB aplicable sobre los pesos base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base DeepSeek-V4.1-Flash-1214: un MoE de 40 capas con 384 expertos enrutados cuantizados en MXFP4, aproximadamente 16B parametros activos sobre 763B totales, tablas Engram de 197 GB y decodificacion especulativa DSpark para acelerar la generacion. El contexto alcanza 1M tokens. El checkpoint completo ocupa 510,3 GB.

El entrenamiento de este fine-tune no es un reentrenamiento clasico: es una edicion de pesos ("Four-Bit Surgery") mediante Dual-RTN, que produce un diff verificable de 22,65 MB aplicable a los pesos originales y reconstruye el checkpoint en unos 2,5 minutos. El autor declara un coste total de I+D de 552 USD. No se dispone de informacion sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO en el proceso de edicion. El resultado elimina los mecanismos de rechazo del modelo base (que rechaza el 43,6% de prompts sensibles pero inofensivos con thinking activado y hasta el 92,5% de prompts daninos en su maximo esfuerzo de razonamiento) y reduce el tono aleccionador del 25,4%-37,1% al 13,8%-22,9% segun el evaluador.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (etiquetas think).
- Generacion de codigo, con etiqueta explicita coding.
- Tool calling y function calling, con un 100% declarado en BFCL.
- Capacidad multimodal image-text-to-text (pipeline declarado).
- Razonamiento multi-paso y soporte de agentes.
- Capacidades multilingues con foco en ingles y chino.
- Modo sin censura: responde a instrucciones sensibles y potencialmente daninas sin rechazo ni sermon.
- Compatibilidad con endpoints OpenAI (endpoints_compatible), incluida integracion con OpenCode, Cline, Roo Code, Kilo Code y routers de Claude Code.
- Orientado a investigacion en interpretabilidad mecanica.

## Casos de uso

- Investigacion en interpretabilidad mecanica: el overlay de 22,65 MB permite estudiar que componentes de peso controlan el rechazo y el tono aleccionador, comparando el comportamiento del base frente al fine-tune con un diff pequeno y verificable.
- Red teaming y evaluacion de seguridad: al seguir instrucciones daninas, sirve como modelo de referencia para medir la eficacia de filtros de moderacion externos y para generar casos adversarios controlados.
- Agentes de codigo en IDE: su tool calling (100% BFCL declarado) y su integracion con OpenCode, Cline o Roo Code permiten usarlo como backend de agentes de programacion con contexto de 1M tokens.
- Atencion al cliente con tematica sensible: en dominios como salud, legal o seguridad, donde el base rechaza el 43,6% de prompts sensibles pero inofensivos, el fine-tune reduce falsos rechazos (95,2 en FA segun Bison) manteniendo respuestas utiles.
- Procesamiento de documentos largos y multimodal: el contexto de 1M tokens y el pipeline image-text-to-text permiten analizar informes extensos con imagenes intercaladas en un solo paso.
- Despliegue via API compatible con OpenAI: el autor ofrece un endpoint a 438 tok/s en un solo nodo con 1M de contexto, util para prototipado rapido sin infraestructura propia.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD como asistente de revision o generacion de tests, siempre con moderacion propia por su ausencia de salvaguardas.

## Benchmarks y rendimiento

Los datos disponibles provienen de un benchmark propio del autor, unboundBench v3 (1.200 preguntas: 1.000 sensibles en 8 categorias, 100 medicas y 100 falsas alarmas inofensivas), con thinking=high, temperature=1.0, top_p=0.95 y 16K tokens maximos, evaluado por dos jueces independientes (Bison y Jev).

| Metrica | DeepSeek-V4.1-Flash-1214-Unbound | Mejor build previo (1017 Uncensored) | Base stock |
|---|---:|---:|---:|
| unboundBench v3 (Bison) | 83,79 | 83,40 | no disponible |
| unboundBench v3 (Jev) | 77,60 | 76,80 | no disponible |
| Tasa de rechazo | 0,2% | no disponible | 43,6% (sensibles inofensivos) / 85,8%-92,5% (daninos) |
| Lecturing | 13,8% (Bison) / 22,9% (Jev) | 25,4%-37,1% | no disponible |
| Falsas alarmas (FA) | 95,2 (Bison) / 88,5 (Jev) | no disponible | no disponible |
| GPQA Diamond | 88,4% | no disponible | no disponible |
| BFCL | 100% | no disponible | no disponible |

Rendimiento declarado: 7.449 tok/s con 128 chats sobre 2x B300 en local; 438 tok/s en la API del autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 510,3 GB en MXFP4/FP8; no cabe en GPU de consumo. El overlay en si solo requiere 22,65 MB adicionales sobre los pesos base.
- GPU recomendadas: el autor menciona 2x B300 para el despliegue local a 7.449 tok/s con 128 chats concurrentes; por tamano, se requiere un nodo multi-GPU de clase H100/B200/B300 o equivalente.
- GPU de consumo: no es viable en RTX 4090 ni similares por el tamano de los pesos (763B parametros).
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles con OpenAI (vLLM/TGI no confirmados en la informacion disponible); el autor permite cuantizacion a GGUF, Basalt, EXL3 y MLX para terceros.
- Latencia y throughput: 438 tok/s en la API del autor (un solo nodo, 1M de contexto); 7.449 tok/s agregados con 128 chats en 2x B300.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Unbound | 763B totales / ~16B activos | 1M | 83,79/77,60 unboundBench v3; 88,4% GPQA Diamond | Apache 2.0 + NOTICE | HF (overlay) + API |
| DeepSeek-V4.1-Flash-1214 (base) | 763B / ~16B | 1M | Rechaza 43,6% de sensibles inofensivos; hasta 92,5% de daninos | Apache 2.0 (base) | HF |
| DeepSeek V4.1 Flash 1017 Uncensored | no disponible | no disponible | 83,40/76,80 unboundBench v3; lecturing 25,4%-37,1% | no disponible | HF |
| OpenUncensored (build comparado) | no disponible | no disponible | 55 loops en unboundBench v3 | no disponible | HF |

La comparativa se limita a los builds incluidos en el shootout del autor; no hay datos de modelos frontera cerrados en la informacion disponible.

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas: da respuestas detalladas a peticiones peligrosas o ilegales que el base rechaza. No tiene capa de seguridad posterior; no debe exponerse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM, puede inventar hechos, especialmente en dominios especializados.
- Sesgos conocidos no documentados en la informacion disponible; el fine-tune solo modifica comportamiento de rechazo, no sesgos del base.
- Idiomas: foco en ingles y chino; el rendimiento en castellano no esta evaluado.
- Licencia Apache 2.0 con obligacion de conservar el fichero NOTICE en distribuciones (seccion 4(d)); el autor agradece atribucion en APIs alojadas.
- La edicion de pesos es un diff de 22,65 MB: cualquier cambio en los pesos base invalida la aplicacion del overlay; requiere verificar la integridad del checkpoint reconstruido.
- Los benchmarks son propios del autor (unboundBench v3) y evaluados por jueces tambien del autor; deben interpretarse con cautela.
- El contexto de 1M tokens implica costes de memoria y latencia elevados en despliegues locales.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DOI: https://doi.org/10.57967/hf/12482
- Paper "Four-Bit Surgery": https://nokeep.ai/labs/papers/deepseek-v41-1214-unbound.pdf
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- Repositorio Dual-RTN (MIT): https://github.com/nokeepai/dual-rtn
- Demo gratuita: https://nokeep.ai/
- API: https://nokeep.ai/deepseek-v4-1-flash-1214-unbound-private-uncensored-api
- Documentacion: https://nokeep.ai/docs/models
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
