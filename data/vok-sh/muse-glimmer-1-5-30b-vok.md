# vok-sh/Muse-Glimmer-1.5-30B-Vok

## Resumen

Muse-Glimmer-1.5-30B-Vok es un paquete preconvertido en formato Vok del modelo de decodificador de 30B de Meta (`meta-models/Muse-Glimmer-1.5-30B`), empaquetado junto con su borrador especulativo por bloques DFlash-2 (`meta-models/Muse-Glimmer-1.5-30B-assistant`). Lo publica el usuario `vok-sh` y esta orientado a despliegue de texto unicamente, con cuantizacion FP4 y soporte nativo de decodificacion especulativa.

El paquete reduce el peso de descarga a 19,99 GB (18,62 GiB), un 69,3 % menos que el par BF16 de 65,10 GB y un 12,9 % menos que el NVFP4 de Meta con el asistente original. La relevancia practica esta en que permite servir un modelo de 30B en una unica GPU de 24 GB o superior con un pico de VRAM de 18,3 a 19,1 GiB, algo verificado por el autor en una RTX 5090 de 32 GB con 32 slots concurrentes.

El formato de pesos es propietario de Vok (`quant_method: gizstack`, rama `fp4`), por lo que no es cargable directamente con `transformers`, vLLM, SGLang ni llama.cpp: requiere el runtime `vok >= 0.4.6`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer (arquitectura base no detallada en la model card); incluye borrador especulativo DFlash-2 por bloques |
| Parametros totales | 16.859.378.432 (metadatos del Hub); el nombre comercial indica 30B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (configuracion `--context 262144` documentada) |
| Tipos de cuantizacion | FP4 Vok (`E2M1` con escalas por bloque `E4M3`) en pesos lineales; cabeza de salida en FP8; asistente DFlash-2 convertido; KV en 8 o 16 bits |
| Idiomas soportados | Ingles y coreano (etiquetas `en`, `ko`, `multilingual`) |
| Licencia | Apache-2.0 para los pesos, con Muse Glimmer Usage Policy adicional; runtime `vok` tambien Apache-2.0 |
| Formato de pesos | safetensors con layout propietario Vok (`quant_method: gizstack`); rama `fp4` identica a `main` |

## Arquitectura y entrenamiento

La model card describe el modelo como un decodificador de 30B de Meta, empaquetado en version solo texto: se omiten la torre de vision y el proyector, y se conservan plantilla de chat, tokenizador y formato de llamada a herramientas. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, regimen de atencion ni datos de entrenamiento (tokens, composicion del corpus, RLHF o DPO).

La innovacion tecnica destacable del paquete es la integracion del borrador especulativo DFlash-2, que propone bloques neuronales de 16 posiciones; el flag `--drafts 127` habilita ademas tramos largos de recuperacion de contexto a partir de texto previo. Cada token propuesto se verifica contra el modelo objetivo, de modo que la decodificacion especulativa no altera la distribucion de salida. El runtime permite tambien un modo de acumulacion estricta en FP32 (`--exact`) como referencia de matmul exacta.

## Capacidades

- Generacion de texto conversacional y de codigo, con calidad de modelo de 30B segun el autor.
- Modo de razonamiento configurable mediante `reasoning_effort` (`none`, `low`, `medium`, `high`, `xhigh`), con la traza separada en `message.reasoning_content` y `delta.reasoning_content` por SSE.
- Soporte de tool calling y function calling, con formato de llamada a herramientas incluido en el paquete.
- Compatibilidad de API con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y con Anthropic nativo (`/v1/messages`), ademas de MCP en `/mcp`.
- Capacidad multilingue limitada a ingles y coreano segun las etiquetas del repositorio.
- Sin capacidades de vision ni audio: el paquete es explicitamente solo texto.
- Decodificacion especulativa integrada con el borrador DFlash-2 para acelerar la generacion.
- Gestion de VRAM con suspension y reanudacion en CUDA Linux (`POST /v1/sleep`, `/v1/wake`).

## Casos de uso

- Asistencia de programacion interactiva en local: con `--slots 1 --context 32768 --kv 8` el modelo cabe en 18,3 GiB de VRAM y responde en un unico slot con decodificacion especulativa, adecuado para un puesto de desarrollo con GPU de 24 GB.
- Servicio multiusuario en una sola GPU: el autor verifica 32 slots concurrentes sobre una RTX 5090 de 32 GB con 455.200 posiciones de KV compartidas, lo que permite atender un equipo pequeno con un unico nodo.
- Procesamiento de documentos largos: la configuracion de contexto de 262.144 tokens con 4 slots sirve para resumen, extraccion y preguntas sobre contratos, informes o bases de codigo extensas.
- Integracion con agentes y MCP: el endpoint `/mcp` y la compatibilidad con las APIs de OpenAI y Anthropic permiten conectar el modelo a clientes como Claude Code (`vok connect claude`) y a orquestadores de herramientas.
- Generacion estructurada: el autor reporta pruebas de esquema JSON estricto superadas en VokBench 0.2.0, lo que lo hace apto para extraccion de campos y respuestas con formato fijo.
- Razonamiento con esfuerzo graduado: el parametro `reasoning_effort` permite usar `none` para respuestas directas de baja latencia o `high`/`xhigh` para tareas de analisis, separando la traza de razonamiento del contenido final.
- Despliegue en entornos con requisitos de licencia permisiva: pesos y runtime bajo Apache-2.0, con la salvedad de la politica de uso de Muse Glimmer.

## Benchmarks y rendimiento

Resultados medidos por el autor con Vok `fe3b08b94` (19 de diciembre de 2026) en una RTX 5090 de 32 GB a 600 W, con VokBench 0.2.0 sobre HTTP en loopback, cero errores de peticion y todas las puertas funcionales superadas (aritmetica, esquema JSON estricto, recuperacion de aguja en contexto largo). Comparativa con KV de 8 bits equivalente (Vok KV8 frente a vLLM FP8 KV):

| Carga | Vok KV8 (tok/s) | vLLM FP8 KV (tok/s) | Diferencia |
|---|---|---|---|
| `solo-code` | 503,9 | 483,6 | +4,2 % |
| `prefill-16k` | 13.080,3 | 9.690,5 | +35,0 % |
| `parallel-32x` | 1.992,7 | 1.064,7 | +87,2 % (8.192 tokens en 4,11 s frente a 7,69 s) |
| `solo-json` | 503,9 | 537,9 | vLLM superior |
| `solo-json` con Vok KV16 | 644,8 | no disponible | no disponible |

Vok KV8 devolvio el primer token antes en las 11 cargas y lidero en 7 de 11 medidas de throughput; vLLM fue superior en `solo-prose`, `solo-json`, `parallel-4x` y `agents-32x` escalonado. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM pico en modo solo: 18,3 a 19,1 GiB; minimo recomendado de GPU de 24 GB.
- Verificado por el autor en RTX 5090 de 32 GB con 32 slots y 455.200 posiciones de KV compartidas.
- Tamano de descarga: 19,99 GB (18,62 GiB), compuesto por 18,23 GB de modelo objetivo, 1,75 GB de asistente DFlash-2 y 12,4 MB de tokenizador y configuraciones.
- Opciones de despliegue: exclusivamente el runtime `vok >= 0.4.6` (Apache-2.0) mediante `vok serve`, `vok pull` o `vok chat`. No es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Throughput de referencia: 503,9 tok/s en `solo-code`, 13.080,3 tok/s en prefill de 16k y 1.992,7 tok/s agregados en 32 peticiones paralelas sobre RTX 5090.
- Instalacion disponible para Linux x86-64 y ARM64, macOS Apple Silicon e Intel, y Windows x64, con archivos verificados por SHA-256 en GitHub Releases.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Vok (este) | 16,86B en pesos (30B nominales) | Hasta 262.144 tokens | 503,9 tok/s en `solo-code`; 1.992,7 tok/s en `parallel-32x` (RTX 5090) | Apache-2.0 + politica de uso | Solo runtime `vok` |
| Muse-Glimmer-1.5-30B BF16 (Meta) | 30B nominales | No disponible | No disponible | Apache-2.0 + politica de uso | Peso de 65,10 GB en el par con asistente |
| Muse-Glimmer-1.5-30B NVFP4 (Meta) | 30B nominales | No disponible | No disponible | Apache-2.0 + politica de uso | 22,95 GB con asistente original |
| Muse-Glimmer-1.5-30B-assistant | Borrador DFlash-2 | No disponible | No disponible | Apache-2.0 + politica de uso | Incluido en este paquete (1,75 GB) |

## Limitaciones y advertencias

- Formato propietario: los pesos no se cargan con `transformers`, vLLM, SGLang ni llama.cpp; cualquier despliegue queda atado al runtime `vok`, version minima 0.4.6.
- Paquete solo texto: la torre de vision y el proyector se han omitido, por lo que no hay capacidades multimodales.
- Cobertura idiomatica declarada de ingles y coreano; el rendimiento en castellano no esta documentado.
- El numero de parametros de los metadatos del Hub (16,86B) no coincide con el nominal de 30B del nombre; conviene verificar el conteo real antes de planificar capacidad.
- Riesgo de alucinacion no evaluado en la informacion disponible; los benchmarks publicados son de rendimiento y de puertas funcionales, no de exactitud factual.
- La licencia Apache-2.0 va acompanada de la Muse Glimmer Usage Policy, que puede imponer restricciones adicionales al uso comercial; debe revisarse antes de produccion.
- Los resultados de throughput proceden de una unica configuracion (RTX 5090, 600 W, loopback HTTP) y de un benchmark autoinformado por el autor, no de terceros independientes.
- El modo `--exact` con acumulacion FP32 reduce el rendimiento y desactiva el borrador especulativo (`--drafts 0`), por lo que no es apto para servicio de baja latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vok-sh/Muse-Glimmer-1.5-30B-Vok
- Rama `fp4`: https://huggingface.co/vok-sh/Muse-Glimmer-1.5-30B-Vok/tree/fp4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Documentacion del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalador del runtime: https://vok.sh/install
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- Paquetes de Vok: https://vok.sh/packages
- VokBench 0.2.0: https://github.com/vok-sh/vokbench/commit/a68fde95145e7fdd8ef939df53d52966563c7d29
- Politica de uso de Muse Glimmer: USAGE_POLICY.md (referenciada en la model card del repositorio)
