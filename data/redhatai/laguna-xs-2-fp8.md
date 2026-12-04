# RedHatAI/Laguna-XS.2-FP8

## Resumen

Laguna XS.2-FP8 es la variante cuantizada en FP8 (incluido el KV cache) de Laguna XS.2, un modelo de lenguaje de tipo Mixture-of-Experts desarrollado por Poolside y empaquetado por Red Hat AI para su uso en vLLM. Cuenta con 33.442.617.168 parametros totales y activa aproximadamente 3.000 millones por token, lo que lo situa en la categoria de modelos compactos de alta eficiencia orientados a tareas de codigo agentico y trabajo de largo horizonte ejecutado en maquina local.

La arquitectura combina 40 capas transformer con un esquema mixto de atencion: 30 capas usan Sliding Window Attention (ventana de 512 tokens) con gating por cabeza, mientras que 10 capas emplean atencion global. Esta disposicion 3:1 reduce drasticamente los requisitos de KV cache y acelera la inferencia sin sacrificar el acceso a contexto largo, que alcanza los 131.072 tokens. El modelo incorpora 256 expertos mas uno compartido y fue entrenado con el optimizador Muon en fases de preentrenamiento, postentrenamiento y aprendizaje por refuerzo.

Su relevancia actual radica en que ofrece un rendimiento cercano al estado del arte en benchmarks de ingenieria de software (68,2 % en SWE-bench Verified) con un coste de inferencia propio de un modelo de 3B activos, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones. La variante FP8 reduce el peso del repositorio a 35,3 GB y esta validada sobre vLLM 0.21.0, RHOAI 3.5.1 y RHAIIS 3.5.0-ea.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atencion mixta (sliding window + global) y gating sigmoide por cabeza |
| Parametros totales | 33.442.617.168 (33B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 (pesos y KV cache); el modelo base dispone de variantes BF16, NVFP4 e INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

Laguna XS.2 es un transformer MoE de 40 capas con 256 expertos y un experto compartido, del que se activan aproximadamente 3B parametros por token. La innovacion principal reside en su esquema de atencion mixto: 30 de las 40 capas utilizan Sliding Window Attention con una ventana de 512 tokens y gating sigmoide por cabeza con escalas rotatorias por capa, mientras que las 10 restantes aplican atencion global. Esta proporcion 3:1 permite mantener un contexto efectivo de 131.072 tokens con un KV cache mucho menor que el de un transformer denso equivalente, y en esta variante el propio KV cache se cuantiza a FP8 para reducir aun mas la memoria por token.

El entrenamiento se estructuro en tres fases: preentrenamiento, postentrenamiento y aprendizaje por refuerzo, empleando el optimizador Muon. La model card no detalla el volumen de tokens ni la composicion del dataset. El modelo incorpora soporte nativo de razonamiento con pensamiento intercalado entre llamadas a herramientas (etiquetas think) y permite activar o desactivar el modo de razonamiento por peticion, preservando el contexto de pensamiento cuando sea necesario.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento intercalado entre invocaciones de herramientas.
- Codificacion agentica: resolucion de issues, edicion multiarchivo y ejecucion de tareas de ingenieria de software verificables.
- Tool calling y function calling nativos, con soporte para cadenas de varios pasos.
- Trabajo de largo horizonte sobre repositorios y terminales, con hasta 500 pasos documentados en la metodologia de evaluacion.
- Control por peticion del razonamiento (activar o desactivar thinking) y preservacion del contexto de pensamiento.
- Capacidades multilingues en codigo: evaluado en SWE-bench Multilingual con un 62,4 %.
- Modalidad exclusivamente texto; no se documentan capacidades de vision ni audio.
- Inferencia eficiente en local gracias a los 3B parametros activos y a la ventana deslizante.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo puede recibir un problema descrito en lenguaje natural, explorar el codigo, aplicar parches multiarchivo y verificar la solucion, gracias a su rendimiento del 68,2 % en SWE-bench Verified y a su ventana de 131.072 tokens para absorber repositorios completos.
- Agente de terminal y automatizacion de DevOps: con soporte de tool calling y razonamiento intercalado, puede encadenar comandos, interpretar salidas y corregir errores en pipelines de CI/CD o tareas de administracion de sistemas.
- Asistente de codigo en el IDE con despliegue local: al caber en un Mac con 36 GB de RAM y estar disponible en Ollama, permite autocompletado y refactorizacion sin enviar codigo propietario a servicios externos.
- Revision de codigo y generacion de tests: su contexto largo le permite analizar diffs extensos y generar suites de pruebas coherentes con el estilo del proyecto en una sola pasada.
- Migraciones y refactorizaciones a gran escala: la ventana deslizante con capas globales mantiene la coherencia en tareas de largo horizonte, como actualizar dependencias o reescribir modulos completos.
- Backend de agentes en produccion sobre vLLM: la cuantizacion FP8 de pesos y KV cache reduce la VRAM necesaria y aumenta el throughput, lo que abarata el coste por token en despliegues con concurrencia.
- Automatizacion de soporte tecnico sobre bases de codigo: combinando busqueda en repositorio y tool calling, puede responder consultas de desarrolladores citando fragmentos concretos del codigo.

## Benchmarks y rendimiento

Resultados publicados en la model card para Laguna XS.2 en BF16 (la variante FP8 no presenta resultados propios):

| Modelo | Parametros | SWE-bench Verified | SWE-bench Multilingual | SWE-bench Pro | Terminal-Bench 2.0 |
|---|---|---|---|---|---|
| Laguna XS.2 (BF16) | 33B (3B activos) | 68,2 % | 62,4 % | 44,5 % | 30,1 % |
| Devstral Small 2 | 24B denso | 68,0 % | 55,7 % | no disponible | 22,5 % |
| Gemma 4 31B IT | 31B denso | 52,0 % | 51,7 % | 35,7 % | 42,9 % |
| Qwen3.5-35B-A3B | 35B | 69,2 % | 60,3 % | 44,6 % | 40,5 % |
| Qwen3.6-35B-A3B | 35B | 73,4 % | 67,2 % | 49,5 % | 51,5 % |
| Claude Haiku 4.5 | no disponible | 73,3 % | no disponible | 39,5 % | 29,8 % |
| GPT-5.4 Nano | no disponible | no disponible | no disponible | 52,4 % | 46,3 % |

Metodologia: Harbor Framework del Laude Institute con el harness de Poolside, maximo de 500 pasos, ejecucion en sandbox con 8 GB de RAM y 2 CPU, temperatura 0,7 y top_k 20. SWE-bench Verified promedia pass@1 sobre 4 ejecuciones y SWE-bench Multilingual sobre 7.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 35,3 GB, por lo que se necesitan aproximadamente 36-40 GB de VRAM o memoria unificada solo para los pesos, mas el KV cache FP8 (reducido por la ventana deslizante de 512 tokens en 30 capas).
- GPU de datacenter recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para contexto largo y concurrencia alta.
- GPU de consumo: cabe en RTX 4090 24 GB solo con cuantizaciones mas agresivas (NVFP4 o INT4); la variante FP8 requiere tarjetas de 48 GB o mas. En Apple Silicon funciona en un Mac con 36 GB de RAM segun el autor.
- Opciones de despliegue: vLLM 0.21.0 (validado junto con RHOAI 3.5.1 y RHAIIS 3.5.0-ea.2), Ollama (biblioteca laguna-xs.2) y llama.cpp mediante los formatos GGUF derivados; el tag custom_code indica que requiere codigo especifico del modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la activacion de solo 3B parametros por token y la ventana deslizante estan disenadas para maximizar el throughput y reducir el KV cache.

## Comparativa con modelos similares

| Criterio | Laguna XS.2-FP8 | Qwen3.6-35B-A3B | Devstral Small 2 | Gemma 4 31B IT |
|---|---|---|---|---|
| Parametros | 33B (3B activos) | 35B (MoE) | 24B denso | 31B denso |
| Contexto | 131.072 | no disponible | no disponible | no disponible |
| SWE-bench Verified | 68,2 % | 73,4 % | 68,0 % | 52,0 % |
| Terminal-Bench 2.0 | 30,1 % | 51,5 % | 22,5 % | 42,9 % |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |
| Disponibilidad | Hugging Face, Ollama, vLLM | Hugging Face | Hugging Face | Hugging Face |

Laguna XS.2 destaca frente a Devstral Small 2 en tareas multilingues y de terminal, y frente a Gemma 4 31B IT en ingenieria de software, aunque queda por detras de Qwen3.6-35B-A3B en la mayoria de benchmarks. Su ventaja competitiva es la combinacion de licencia Apache 2.0, contexto de 131.072 tokens y un coste de inferencia de solo 3B activos.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden a la variante BF16; no hay datos especificos de la variante FP8, que puede sufrir una ligera degradacion de calidad.
- No se documentan los idiomas soportados ni la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos linguisticos y culturales.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo donde puede inventar APIs o dependencias inexistentes.
- El modo de razonamiento intercalado incrementa el consumo de tokens y la latencia si no se desactiva por peticion.
- La ventana deslizante de 512 tokens en 30 capas puede limitar la recuperacion de informacion muy distante dentro del contexto en comparacion con atencion global completa.
- Requiere codigo especifico del modelo (custom_code) y versiones concretas de vLLM; no es compatible con cualquier runtime generico sin adaptacion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar la politica de privacidad de Poolside asociada al acceso al modelo base.
- No dispone de capacidades multimodales; no admite vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Laguna-XS.2-FP8
- Modelo base BF16: https://huggingface.co/poolside/Laguna-XS.2
- Variante NVFP4: https://huggingface.co/poolside/Laguna-XS.2-NVFP4
- Variante INT4: https://huggingface.co/poolside/Laguna-XS.2-INT4
- Demo Shimmer: https://shimmer.poolside.ai
- API key de Poolside: https://platform.poolside.ai
- Blog de lanzamiento: https://poolside.ai/blog/laguna-a-deeper-dive
- Repositorio del harness de evaluacion: https://github.com/poolsideai/pool
- Ollama: https://ollama.com/library/laguna-xs.2
- Politica de privacidad: https://poolside.ai/legal/privacy
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
