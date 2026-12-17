# RightWayAI/Polaris-Mist

## Resumen

Polaris-Mist-1B es un modelo de etiquetado de tokens (token classification) publicado por RightWayAI bajo licencia Apache 2.0, disenado como pasarela de privacidad reversible para flujos de trabajo empresariales con LLM en la nube y agentes autonomos. Se construye sobre el encoder bidireccional jhu-clsp/ettin-encoder-1b (arquitectura ModernBertModel) de 1.000 millones de parametros y 8.192 tokens de contexto nativo, y anade una capa CRF lineal de cadena con 49 etiquetas BIOES para detectar y redactar informacion personal identificable (PII), credenciales activas y clausulas comerciales sensibles.

El problema que aborda es la fuga de datos sensibles cuando se envian prompts a servicios LLM externos: en lugar de bloquear la peticion, el modelo sustituye las entidades sensibles por marcadores reversibles que se restauran localmente en la respuesta, manteniendo la utilidad de la tarea. Segun la model card, redacta en 14 ms con lote de 8 y 2,2 GiB de VRAM en BF16, y reduce la exposicion de secretos en la salida de red del 100,0% al 0,9% en repositorios empresariales de prueba.

Su relevancia actual radica en que combina deteccion multilingue (ingles, chino, aleman, frances, espanol, japones), normalizacion Unicode UTS #39 de doble vista contra homoglifos y separadores de ancho cero, y calibracion de riesgo Viterbi que distingue codigo de prosa. Todo ello con pesos abiertos, sin necesidad de trust_remote_code y compatible con transformers 4.48 y 5.x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional ModernBertModel (base jhu-clsp/ettin-encoder-1b) con capa CRF lineal de cadena y 49 etiquetas BIOES |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantizacion | No disponible (la model card solo menciona BF16 en inferencia) |
| Idiomas soportados | Ingles, chino, aleman, frances, espanol, japones y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 2,1 GB) |

## Arquitectura y entrenamiento

El modelo emplea un encoder bidireccional ModernBertModel de 1.000 millones de parametros con ventana de 8.192 tokens, sobre el que se anade una capa CRF lineal de cadena restringida a 49 etiquetas BIOES para el etiquetado de secuencias. La decodificacion no es independiente por token, sino que resuelve la secuencia completa mediante Viterbi con una calibracion de riesgo bidimensional que pondera codigo frente a prosa. Ademas, incorpora un normalizador Unicode UTS #39 de doble vista que preserva el texto original sin modificar y permite recuperar caracteres sensibles ofuscados con homoglifos cirilicos, separadores de ancho cero y caracteres de ancho completo o matematicos.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset; unicamente referencia el conjunto de evaluacion RightWayAI/Polaris-Mist-Suite-F y el articulo arXiv:2612.00074v3. No se menciona el uso de RLHF ni DPO, lo cual es coherente con un modelo discriminativo de etiquetado de tokens. Entre las innovaciones tecnicas destacables figuran la restauracion local en una sola pasada de las respuestas autorizadas, la correferencia sin estado para entornos multi-servidor y la deteccion de secretos y clausulas comerciales de varias frases.

## Capacidades

- Deteccion y redaccion de PII en texto multilingue (nombres, direcciones, identificadores, datos financieros).
- Deteccion de credenciales activas y secretos en codigo y configuraciones.
- Identificacion de clausulas comerciales sensibles de varias frases (trade secrets).
- Pseudonimizacion reversible: sustitucion por marcadores que se restauran localmente en la respuesta.
- Normalizacion Unicode de doble vista frente a ofuscacion con homoglifos, separadores de ancho cero y caracteres de ancho completo.
- Calibracion de riesgo Viterbi que distingue codigo de prosa para reducir falsos positivos en codigo limpio.
- Correferencia sin estado entre multiples servidores.
- Integracion como pasarela de privacidad en agentes de programacion (Claude Code, OpenAI Codex CLI, Cursor, Google Antigravity) mediante hooks silenciosos.
- Exportacion de certificados de cumplimiento firmados (`mist report --ciso`).
- Soporte de seis idiomas: ingles, chino, aleman, frances, espanol y japones, ademas de capacidad multilingue general.

## Casos de uso

- **Pasarela de privacidad para agentes de programacion**: el modelo intercepta los prompts que Claude Code o Codex envian a la nube, redacta secretos y PII, y restaura la respuesta localmente, de modo que el agente opera sin modificaciones y sin exponer credenciales en la salida de red.
- **Cumplimiento DLP en entorno empresarial**: se integra en pipelines de data loss prevention para clasificar y redactar documentos antes de su envio a servicios LLM externos, con deteccion de clausulas comerciales y secretos en repositorios multi-archivo.
- **Anonimizacion reversible para atencion al cliente**: los datos personales de los clientes se pseudonimizan antes de pasar por el LLM en la nube y se restauran en la respuesta final, manteniendo la calidad de la conversacion multi-turno con hasta 8.192 tokens de contexto.
- **Proteccion frente a inyeccion de prompts y exfiltracion**: la calibracion de riesgo y la deteccion de secretos bloquean intentos de exfiltracion en repositorios adversariales, segun los resultados de la model card (100% de exfiltracion por inyeccion bloqueada).
- **Evaluacion de codigo en CI/CD**: el modelo puede ejecutarse como paso previo al envio de diffs o issues a servicios externos, con 0 falsos positivos en 100 muestras de codigo limpio (Code-Neg-100) y sin residuos de marcadores en los diffs.
- **Normalizacion de texto ofuscado en auditorias de seguridad**: su normalizador UTS #39 de doble vista recupera entre el 89% y el 94% de la recall de caracteres sensibles bajo homoglifos cirilicos y separadores de ancho cero, util para analizar intentos de evasion.
- **Despliegue en portatiles Apple Silicon o CPU**: con 2,2 GiB de VRAM en BF16 y 14 ms por lote de 8, es viable ejecutarlo localmente en MPS, CUDA o CPU sin GPU dedicada de gran tamano.

## Benchmarks y rendimiento

| Benchmark | Polaris-Mist-1B | OpenAI Privacy Filter | Perplexity PII-Tracer | Fastino GLiNER2-PII |
|---|---|---|---|---|
| Suite F (fuga en documentos empresariales, menor es mejor) | 30,7%–42,7% | 80,0% | 98,7% | 97,3% |
| Code-Neg-100 (falsos positivos en codigo limpio) | 0/100 | no disponible | no disponible | no disponible |
| SWE-bench Verified (50 issues, Codex CLI) | 44/50 (88,0%) | no disponible | no disponible | no disponible |
| Repos empresariales (120 comprobaciones ciegas) | 120/120 (100%) | no disponible | no disponible | no disponible |
| Exposicion de secretos en salida de red | 0,9% (0,0% en 11 de 12 repos) | no disponible | no disponible | no disponible |
| Recall de caracteres sensibles bajo evasion Unicode | 89%–94% | no disponible | no disponible | no disponible |
| QA sin fugas en doble nube (GW-80 / SF-50 / HM-40) | 91,9% / 85,0% / 77,5%–80,0% | no disponible | no disponible | no disponible |

La model card tambien menciona resultados de Polaris-Mist-8B (17,3%–22,7% en Suite F y 97%–98% de recall bajo evasion Unicode), pero no se dispone de datos completos de ese modelo en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 2,2 GiB en BF16 para inferencia con lote de 8.
- GPU recomendadas: cualquier GPU CUDA con al menos 3 GB de VRAM; tambien funciona en Apple Silicon via MPS y en CPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y en Mac con chip Apple Silicon.
- Opciones de despliegue: inferencia nativa con transformers (>= 4.48 y 5.x) y trust_remote_code=False; la libreria polaris-mist; CLI `polaris-mist` instalable via uv; instalador de una linea para macOS y Linux; SDK de Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 14 ms por lote de 8 y 44 ms por documento individual en el hardware de referencia del autor; no se especifica la GPU exacta utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Suite F (fuga) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polaris-Mist-1B | 1B | 8.192 | 30,7%–42,7% | Apache 2.0 | Pesos abiertos en Hugging Face |
| OpenAI Privacy Filter | no disponible | no disponible | 80,0% | no disponible | no disponible |
| Perplexity PII-Tracer | no disponible | no disponible | 98,7% | no disponible | no disponible |
| Fastino GLiNER2-PII | no disponible | no disponible | 97,3% | no disponible | no disponible |

Los tres modelos comparables se citan en la model card como lineas base de DLP; no se dispone de sus parametros, contexto ni licencia en la informacion proporcionada. Polaris-Mist-8B, del mismo autor, reduce la fuga a 17,3%–22,7% en Suite F, pero tampoco se detallan sus especificaciones completas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de etiquetado entrenado sobre un dataset propio (Suite F), su comportamiento fuera de esa distribucion no esta garantizado.
- Riesgo de alucinacion: al ser un modelo discriminativo de etiquetado de tokens, no genera texto libre; el riesgo principal es de falsos positivos o falsos negativos en la deteccion, no de alucinacion generativa.
- Limitaciones de contexto o idioma: la ventana es de 8.192 tokens; el soporte multilingue se limita a los seis idiomas declarados y a capacidad multilingue general, sin datos de rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los servicios asociados (API en la nube, certificados CISO, vocabulario personalizado) que pueden tener terminos propios.
- Caveats para produccion: las cifras de rendimiento (14 ms, 0,9% de exposicion) provienen de la model card del autor y no se han verificado de forma independiente; el modelo requiere la libreria polaris-mist o transformers >= 4.48; la cuantizacion no esta documentada; el repositorio tiene 0 descargas en el momento de la consulta, lo que sugiere adopcion temprana y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/RightWayAI/Polaris-Mist
- Articulo arXiv: https://arxiv.org/abs/2612.00074
- PDF del articulo: https://arxiv.org/pdf/2612.00074
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.00074
- Dataset Suite F: https://huggingface.co/datasets/RightWayAI/Polaris-Mist-Suite-F
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/RightWayAI/Polaris-Mist-Demo
- Repositorio GitHub: https://github.com/RightWayAI-Inc/Polaris-Mist
- Pagina del proyecto: https://getpolaris.us/mist/
- Instalador de una linea: https://getpolaris.us/mist/install
- API en la nube: https://getpolaris.us/mist/api/
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-1b
