# vok-sh/Qwen4-35B-A3B-Vok-NV4

## Resumen

Qwen4-35B-A3B-Vok-NV4 es un paquete multimodal preconvertido y cuantizado del modelo Qwen/Qwen4-35B-A3B (35B parametros totales, 3B activos, arquitectura MoE con torre de vision nativa), publicado por el usuario vok-sh. No es un modelo nuevo entrenado desde cero, sino una redistribucion en el formato de pesos propietario de Vok (`quant_method: vok`) que incluye tres ramas de cuantizacion (fp4, cb3 y fp8) y dos drafters de decodificacion especulativa sin perdida: DFlash-2 (por defecto) y el MTP nativo de Qwen4.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B en GPU de consumo (desde 8 GB de VRAM con tiering a RAM) gracias a la cuantizacion de los expertos enrutados a 4 bits (E2M1 con escalas de bloque E4M3) mientras el backbone de atencion, DeltaNet, hiper-conexiones, capas compartidas y cabeza de salida se mantienen en FP8. La actualizacion del 23 de diciembre de 2026 corrige una version previa que cuantizaba todo el modelo a FP4 y degradaba notablemente la calidad de respuesta.

La licencia es Apache-2.0 (pesos, toolchain y `@vok/llm`), con soporte de API compatible con OpenAI y Anthropic, MCP, tool calling y vision-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision nativa, capas DeltaNet e hiper-conexiones |
| Parametros totales | 35B (35B total / 3B activos segun la model card; recuento sin verificar por el autor) |
| Parametros activos | 3B |
| Longitud de contexto | No disponible (los presets de ejemplo usan `--context 8192` en equipos de 8 GB, pero no se indica el maximo nativo) |
| Tipos de cuantizacion | FP4 (`E2M1` + escalas `E4M3`) en expertos enrutados con backbone FP8; rama `cb3` con expertos en codebook de 3 bits y backbone FP4; rama `fp8` con lineales y cabeza en FP8 E4M3 |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con layout Vok (`quant_method: vok`); ramas `fp4` (35,28 GB), `cb3` (20,3 GB) y `fp8` (49,79 GB) |

Datos adicionales: tamano del repo 129,7 GB; drafters incluidos `drafter/` (DFlash-2, 409 MB) y `mtp/` (MTP nativo, 872 MB); `visual.safetensors` de 893 MB cargado bajo demanda; n-grams Q4_0 (11,52 GB) en fp4/fp8 y Q2_0 (6,4 GB) en cb3.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un MoE multimodal con 35B parametros totales y 3B activos por token, que combina atencion clasica, capas DeltaNet (atencion lineal) e hiper-conexiones, junto con una torre de vision nativa para entrada image-text-to-text. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La innovacion principal del paquete Vok es la cuantizacion selectiva: en la rama `fp4` solo los expertos enrutados se cuantizan a FP4 (formato E2M1 con escalas de bloque E4M3), mientras atencion, DeltaNet, hiper-conexiones, capas compartidas y cabeza permanecen en FP8. Segun el autor, esta configuracion pasa 57 de 59 pruebas de codigo CAN (292 de 295 en cinco ejecuciones), frente a 31-35 de 59 de la version anterior totalmente FP4. Ademas se incluyen dos mecanismos de decodificacion especulativa sin perdida (DFlash-2 por defecto y MTP nativo) y un `--script-guard` activado por defecto para evitar fugas de caracteres chinos entre sistemas de escritura.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte multilingue (en, zh, ko, ja).
- Razonamiento y generacion de codigo; el autor reporta resultados en pruebas de programacion CAN.
- Capacidades de vision-lenguaje (pipeline image-text-to-text) mediante torre de vision nativa y `visual.safetensors`.
- Tool calling y function calling con API compatible con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`, `/v1/models`).
- Compatibilidad con la API nativa de Anthropic (`/v1/messages`) y configuracion automatica de Claude Code mediante `vok connect claude`.
- Soporte de MCP (`/mcp`) para integracion con servidores de herramientas.
- Decodificacion especulativa con dos drafters (DFlash-2 y MTP nativo), seleccionables con `--draft block`, `--draft mtp` o desactivable con `--drafts 0`.
- Endpoint local `/monitor` para supervision del servicio.

## Casos de uso

- Asistente de codigo en local: el modelo puede servir peticiones de autocompletado y generacion de codigo a traves de la API compatible con OpenAI, integrándose en editores y pipelines de CI/CD sin depender de servicios en la nube; la rama `fp4` con DFlash-2 ofrece decodificacion especulativa para reducir latencia.
- Atencion al cliente multilingue: con soporte de en, zh, ko, ja y tool calling, puede gestionar conversaciones multi-turno con llamadas a funciones para consultar pedidos, cuentas o bases de conocimiento mediante el endpoint `/v1/chat/completions`.
- Agentes con MCP: el endpoint `/mcp` permite conectar el modelo a servidores de herramientas estandar, habilitando flujos de varios pasos con acceso a ficheros, APIs o busquedas locales.
- Analisis de documentos e imagenes: la torre de vision nativa permite describir capturas, extraer informacion de diagramas o responder preguntas sobre imagenes enviadas en el mensaje, con `--no-vision` para desactivarla cuando no se necesita.
- Despliegue en portatil de gama media: con la rama `fp4` y el preset de 8 GB (`--slots 2 --context 8192 --kv 4 --rows 512`) el autor reporta 19-23 tok/s en un RTX 4060 Laptop con 28 GB de RAM libre, adecuado para prototipado y asistentes personales.
- Servicio de alta concurrencia en GPU de consumo: en un RTX 5090 de 32 GB el preset `--slots 64 --kv 8` mantiene el modelo residente en VRAM para servir multiples peticiones simultaneas en un entorno de desarrollo de equipo.
- Sustitucion de backend Anthropic: mediante `/v1/messages` y `vok connect claude`, puede usarse como backend local para herramientas que hablan el protocolo de Anthropic, evitando exponer datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion proporcionado por el autor es el de pruebas internas de codigo CAN: 57 de 59 superadas con el paquete `fp4` actualizado (292 de 295 en cinco ejecuciones), frente a 31-35 de 59 con la version anterior totalmente FP4.

| Metrica | Version anterior (todo FP4) | Version actual (expertos FP4, backbone FP8) |
|---|---|---|
| Pruebas CAN superadas | 31-35 de 59 | 57 de 59 (292/295 en 5 ejecuciones) |

## Requisitos de hardware

- VRAM estimada: rama `fp4` (35,28 GB de pesos) requiere 8-32 GB+ de VRAM con 32 GB+ de RAM; rama `cb3` (20,3 GB) requiere 12-16 GB de VRAM y 16-24 GB de RAM; rama `fp8` (49,79 GB) requiere 48-96 GB de VRAM.
- GPU recomendadas: RTX 5090 (32 GB) con `--slots 64 --kv 8`; RTX 4090 (24 GB) con `--slots 4 --kv 8` para residencia total en VRAM; RTX 4070 Ti SUPER o 5080 (16 GB) con tiering automatico VRAM/RAM y KV de 4 bits; para `fp8`, PRO 6000, H100/H200, L40S o multi-GPU.
- GPU de consumo: si, cabe en RTX 5090, RTX 4090, RTX 4070 Ti SUPER, RTX 5080 y, con tiering, en un RTX 4060 Laptop de 8 GB. Tambien verificado en AMD Strix Halo (Radeon 8060S, `gfx1151`, ROCm UMA) y Apple Silicon M4 Pro de 48 GB via Metal.
- Multi-GPU: sharding por pipeline con `--device gpu:0,1` en 2x16 GB.
- Opciones de despliegue: exclusivamente mediante el runtime Vok (`vok >= 0.4.16`), con `vok serve`, `vok chat` y servidor HTTP en el puerto 8000. No es cargable directamente por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`.
- Latencia y throughput: 19-23 tok/s en un solo chat con DFlash-2 en RTX 4060 Laptop de 8 GB con 28 GB de RAM libre. No se proporcionan cifras para el resto de configuraciones.
- Nota: los presets de 24, 16 y 8 GB, AMD, Apple y multi-GPU se midieron con el paquete `fp4` anterior; el actual necesita unos 0,7 GB mas de pesos, por lo que habra que reducir KV o mantener mas expertos en RAM en esas tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Vok-NV4 (este) | 35B total / 3B activos | No disponible | Apache-2.0 | Solo Vok | Hugging Face, ramas fp4/cb3/fp8 |
| Qwen/Qwen4-35B-A3B (base) | 35B total / 3B activos | No disponible | No disponible en la informacion | Ecosistema estandar (transformers, vLLM, etc., presumiblemente) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B total / 3B activos | No disponible | No disponible en la informacion | No disponible | Hugging Face |
| vok-sh/Qwen3.5-9B-Vok-Q4 | 9B (segun nombre) | No disponible | No disponible en la informacion | Vok | Hugging Face, 7,43 GB |

El paquete se distingue del modelo base y de las variantes NVFP4 por incluir drafters de decodificacion especulativa, torre de vision empaquetada y presets de despliegue para GPU de consumo, a cambio de quedar atado al runtime Vok.

## Limitaciones y advertencias

- Dependencia total del runtime Vok: los pesos no son cargables por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`; se requiere `vok >= 0.4.16` (las versiones anteriores tienen errores de respuestas incorrectas con la cache de prompt).
- La rama `cb3` usa expertos en codebook de 3 bits y backbone FP4, con calidad de respuesta inferior segun el propio autor.
- Riesgo de fuga de caracteres chinos entre sistemas de escritura; mitigado con `--script-guard`, activado por defecto.
- La version `fp4` anterior al 23 de diciembre de 2026 degradaba la calidad; si se descargo antes de esa fecha debe volverse a descargar.
- El recuento de parametros (35B total / 3B activos) no esta verificado por el autor y no debe usarse para inferir el tamano de pesos ni la VRAM.
- No se han publicado evaluaciones estandar de sesgos, alucinacion ni rendimiento multilingue; el unico dato de calidad es interno (pruebas CAN).
- El contexto maximo nativo no se documenta; los ejemplos usan 8192 tokens en equipos con poca memoria.
- Los presets de hardware para 24, 16 y 8 GB, AMD, Apple y multi-GPU se midieron con el paquete anterior y pueden necesitar ajustes con el actual.
- Licencia Apache-2.0 para pesos, toolchain y `@vok/llm`; no se detallan restricciones adicionales del modelo base Qwen4-35B-A3B en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4
- Rama fp4: https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4/tree/fp4
- Rama cb3: https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4/tree/cb3
- Rama fp8: https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4/tree/fp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo alternativo recomendado: https://huggingface.co/vok-sh/Qwen3.5-9B-Vok-Q4
- Documentacion del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalacion de Vok: https://vok.sh/install
- Paquetes de Vok: https://vok.sh/packages
- Releases de Vok en GitHub: https://github.com/vok-sh/vok/releases/latest
- Demo en video (RTX 5090, RTX 4070 Ti SUPER, Strix Halo, RTX 4060 Laptop): https://youtu.be/SxB13uQ-HUg
