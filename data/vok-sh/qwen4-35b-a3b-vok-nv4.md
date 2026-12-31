# vok-sh/Qwen4-35B-A3B-Vok-NV4

## Resumen
Qwen4-35B-A3B-Vok-NV4 es una conversión cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario vok-sh para su motor de inferencia local Vok. Se trata de un modelo de arquitectura MoE (Mezcla de Expertos) con 35.000 millones de parámetros totales y 3.000 millones activos por token, capaz de procesar texto e imágenes (pipeline image-text-to-text) y de mantener conversaciones multi-turno con soporte de tool calling.

Su relevancia radica en el empaquetado: el formato propietario de Vok permite ejecutar el modelo en GPU de consumo desde 8 GB de VRAM (con 32 GB de RAM del sistema), algo inviable con los pesos originales en precisión completa. El repositorio ofrece tres ramas de cuantización (fp4, cb3 y fp8) y drafters de decodificación especulativa (DFlash-2 y MTP) que aceleran la generación sin degradar la calidad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos), multimodal texto-imagen |
| Parametros totales | 35.000 millones (según denominación del modelo; no verificado) |
| Parametros activos | 3.000 millones por token (según denominación del modelo; no verificado) |
| Longitud de contexto | No disponible (la configuración de contexto se gestiona en tiempo de ejecución con el flag `--context`) |
| Tipos de cuantizacion | 4-bit (fp4, rama principal), 3-bit (cb3), 8-bit (fp8) |
| Idiomas soportados | en, zh, ko, ja, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propietario de Vok |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen4-35B-A3B, un transformer de tipo MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que le permite un rendimiento rápido en una sola GPU. La variante Vok-NV4 añade cuantización selectiva: los expertos se almacenan en 4 bits y el resto de capas en 8 bits (rama fp4), o en 3 bits y 4 bits respectivamente (rama cb3). El modelo también incorpora el módulo de visión `visual.safetensors` (893 MB) para el procesamiento de imágenes.

La inferencia se acelera mediante decodificación especulativa: se incluyen dos drafters, DFlash-2 (409 MB, predeterminado) y MTP (872 MB), que anticipan varios tokens para que el modelo principal los verifique. No se dispone de información sobre los datos de entrenamiento, el número de tokens utilizados ni los procesos de alineación (RLHF, DPO, etc.) aplicados al modelo base.

## Capacidades
- Generación de texto y conversación multi-turno.
- Procesamiento de imágenes (image-text-to-text) mediante el módulo de visión.
- Razonamiento y soporte multilingüe (inglés, chino, coreano, japonés y otros).
- Tool calling y function calling.
- Uso de agentes y razonamiento multi-paso.
- Compatibilidad con APIs de estilo OpenAI y Anthropic.
- Soporte de MCP (Model Context Protocol).
- Decodificación especulativa integrada para mayor velocidad de inferencia.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto configurable en tiempo de ejecución, y su naturaleza MoE con 3.000 millones de parámetros activos permite servir múltiples chats simultáneos (hasta 32 o 64 slots según el hardware).
- Asistentes con comprensión de imágenes: el módulo de visión permite analizar capturas de pantalla, documentos escaneados o fotografías dentro de un flujo conversacional, útil en herramientas de soporte técnico visual.
- Generación de código asistida: el soporte de tool calling y las pruebas de código incluidas en la documentación (57-59 de 59 tests superados en la rama fp4) lo hacen adecuado para integración en IDE locales y herramientas de revisión de código.
- Despliegue local en estaciones de trabajo de desarrolladores: con una GPU de 16-24 GB y 32 GB de RAM se puede ejecutar el modelo completo en fp4, ofreciendo privacidad total sin depender de servicios en la nube.
- Agentes autónomos con acceso a herramientas: la compatibilidad con MCP y el razonamiento multi-paso lo habilitan como núcleo de agentes que invocan APIs externas o utilidades locales.
- Documentación técnica multilingüe: la cobertura de inglés, chino, coreano y japonés permite generar y traducir documentación en entornos con equipos distribuidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La documentación menciona una prueba interna del autor (57 a 59 de 59 tests de código superados con la rama fp4), pero no incluye datos de benchmarks estándar como MMLU, HumanEval o GSM8K. Sí se reporta una cifra de rendimiento de inferencia: 591 tokens por segundo en una RTX 5090 con una conversación (Vok 0.6.7 pre-release, 2026-12-31).

## Requisitos de hardware
- VRAM mínima para inferencia: 8 GB de VRAM con 32 GB de RAM del sistema (la mayor parte del modelo permanece en RAM en ese caso).
- Configuración recomendada fp4: 16 GB de GPU con 32 GB de RAM; más rápida a partir de 24 GB.
- Configuración cb3 (menor tamaño, 23,34 GB): 12-16 GB de VRAM y 16-24 GB de RAM, con menor calidad de respuesta.
- Configuración fp8: 48-96 GB de VRAM (GPUs profesionales como PRO 6000, H100/H200, L40S o múltiples GPUs).
- Consumer GPU: cabe en GPUs de 16 GB o más (24 GB permete hasta 32 chats con contexto de 32.768 tokens y KV en 4 bits). Desde 8 GB de VRAM funciona pero con mayor latencia.
- Opciones de despliegue: exclusivamente con el motor Vok (`vok serve`), versión mínima `vok >= 0.4.16`. No es directamente cargable con transformers, vLLM, SGLang ni llama.cpp.
- Rendimiento: 591 tokens/s en RTX 5090 con una conversación y decodificación especulativa activa.
- En macOS con Apple Silicon (48 GB o más) y AMD Strix Halo también es ejecutable, con parámetros de reducción de contexto y slots.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Vok-NV4 | 35B totales / 3B activos | Configurable en runtime | Apache-2.0 | Solo motor Vok |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache-2.0 | Safetensors estándar |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | No disponible | Apache-2.0 | Cuantización NVFP4 |

La diferencia clave de esta variante es el formato propietario y las optimizaciones específicas del motor Vok (drafters incluidos, gestión de memoria en RAM, cuantización mixta de expertos y capas). La versión base es más portátil pero no incluye estas optimizaciones.

## Limitaciones y advertencias
- Formato propietario: los pesos no son cargables con transformers, vLLM, SGLang ni llama.cpp. Quedan ligados al ecosistema Vok.
- La rama cb3 reduce la calidad de las respuestas respecto a fp4.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin datos cuantitativos disponibles.
- El rendimiento multilingüe fuera de los idiomas declarados (en, zh, ko, ja) no está documentado.
- Sesgos conocidos: no se dispone de información específica sobre eventuales sesgos del modelo base.
- El alcance del recuento de parámetros no está verificado; los tamaños de parámetros y VRAM citados son los declarados por el autor.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia del motor Vok y su licencia deben verificarse por separado.
- En configuraciones con 8 GB de VRAM, la mayor parte del modelo reside en RAM del sistema, lo que incrementa la latencia y requiere mantener alrededor de 28 GB libres.

## Enlaces
- Hugging Face: https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- RadixArk NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- RadixArk Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Vok: https://github.com/vok-sh/vok
- Documentación de formatos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- VokBench: https://bench.vok.sh/models/qwen4-35b-a3b
- Instalación de Vok: https://vok.sh/install
- Paquetes offline: https://vok.sh/packages
- Releases de GitHub: https://github.com/vok-sh/vok/releases/latest
