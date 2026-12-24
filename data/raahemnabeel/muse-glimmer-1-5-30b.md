# raahemnabeel/muse-glimmer-1.5-30b

## Resumen

Muse-Glimmer-1.5-30B es un modelo de lenguaje multimodal de 30.000 millones de parámetros con arquitectura de 52 capas que combina atención global con atención de ventana deslizante (SWA-2048), ventana de contexto nativa de 1.048.576 tokens y un codificador de imagen y vídeo ViT-G/14 de 50 capas. Lo han desarrollado los equipos de Tenstorrent para su plataforma Blackhole, con pesos derivados de `meta-models/Muse-Glimmer-1.5-30B`.

Lo relevante de este paquete es que no es una simple conversión de pesos: incluye un binario nativo de C++20 para Linux x86_64 (`bin/muse-tt`) con firmware RISC-V de Blackhole embebido y un runtime glibc incluido, por lo que no necesita Python, PyTorch, Docker ni tt-metal en tiempo de servicio. Además integra decodificación especulativa DFlash-2 en dispositivo mediante el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant`, activada por defecto.

El paquete es relevante porque demuestra inferencia multimodal con contexto de 1M tokens y decodificación especulativa sobre aceleradores Tenstorrent en modo bare-metal, con perfiles de servicio que cubren desde una tarjeta p300 (163,5 tok/s en dos chips) hasta una QuietBox 2 con dos p300c (286,1 tok/s). A favor tiene una licencia Apache-2.0 en el paquete y el runtime; los pesos dependen de la licencia de los repositorios originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de 52 capas con atención global y atención de ventana deslizante (SWA-2048), codificador ViT-G/14 de 50 capas para imagen y vídeo |
| Parametros totales | 30.000 millones (según la denominación del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens en p300, p300x2 y p150; 131.072 tokens en p100 con DFlash-2 (1M con `--no-dflash`) |
| Tipos de cuantizacion | All-BFP8 (pesos objetivo) en perfiles `acc`; BFP4-MLP y BFP4-GlobalKV en perfiles `tier1b`; BFP4-MLP en el borrador DFlash-2 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 para el paquete y el runtime; licencia de los pesos no disponible (consultar repositorios originales) |
| Formato de pesos | Conversión local desde checkpoints de Hugging Face a imágenes de pesos de dispositivo en caché (`~/.cache/tt-model/muse-glimmer-1.5-30b/`); no se publica un formato de pesos estándar como safetensors o GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 52 capas con mezcla de atención global y atención de ventana deslizante de 2.048 tokens, pensada para sostener contexto largo de 1.048.576 tokens sin degradaciones severas de memoria. La entrada multimodal se resuelve con un codificador ViT-G/14 de 50 capas que procesa imágenes y vídeo nativo; el modelo base y el asistente es una pareja de modelos en la que el asistente actúa como borrador para la decodificación especulativa DFlash-2.

El entrenamiento, la composición del dataset y la posible fase de RLHF o DPO no están documentados en la información disponible: la model card derivada remite expresamente a las fichas originales de `meta-models/Muse-Glimmer-1.5-30B` y `meta-models/Muse-Glimmer-1.5-30B-assistant`. Como innovaciones destacables, el paquete soporta decodificación especulativa DFlash-2 en el propio dispositivo (activada por defecto) y ofrece perfiles `acc` (All-BFP8, orientado a preservar precisión) y `tier1b` (BFP4-MLP y BFP4-GlobalKV, orientado a máxima velocidad).

## Capacidades

- Generación de texto y chat multimodal con entrada de texto, imágenes y vídeo.
- Comprensión de imagen y vídeo mediante el codificador ViT-G/14 integrado.
- Razonamiento y salida estructurada en JSON.
- Programación y generación de código (mencionado en el uso previsto).
- Llamada a funciones y herramientas (function/tool calling) mediante APIs compatibles con OpenAI Chat Completions y Anthropic Messages.
- Ventana de contexto nativa de 1.048.576 tokens para conversaciones y documentos extensos.
- Decodificación especulativa DFlash-2 en dispositivo, con borrador `Muse-Glimmer-1.5-30B-assistant`.
- Perfiles de cuantización seleccionables para priorizar precisión o velocidad.
- Capacidades multilingües: no disponibles (no se documentan los idiomas).

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno extensas y consultar historiales completos gracias a la ventana de 1.048.576 tokens, con tool calling para consultar sistemas internos vía OpenAI Chat Completions o Anthropic Messages.
- Análisis de documentos largos (contratos, informes, expedientes): la ventana de 1M tokens permite procesar documentos completos sin chunking agresivo, y la salida estructurada en JSON facilita extraer campos concretos.
- Comprensión de vídeo en procesos industriales o de seguridad: el codificador ViT-G/14 de 50 capas procesa vídeo nativo, y el perfil p300 a 163,5 tok/s permite generar descripciones y alertas a ritmo de servicio interactivo.
- Generación de código asistida: el uso previsto incluye programación; el soporte de tool calling permite integrarlo en entornos de desarrollo que ejecutan herramientas o validaciones de pruebas.
- Agentes multi-paso con herramientas: las APIs compatibles con OpenAI Chat Completions y Anthropic Messages facilitan orquestadores de agentes existentes sin adaptadores propietarios.
- Asistente de razonamiento sobre documentación técnica y bases de conocimiento extensas: la combinación de contexto de 1M tokens y decodificación especulativa DFlash-2 reduce la latencia en respuestas largas sobre material de referencia amplio.
- Ingesta de datos estructurados: salida JSON y tool calling permiten convertir texto, imágenes o vídeo en registros estructurados para pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento publicados son de decodificación en hardware Tenstorrent:

| Perfil | Hardware | Chips | Cuantizacion | Contexto maximo | Tokens/s | Tokens/s/chip |
|---|---|---|---|---|---|---|
| `default` / `p300` | 1x p300 | 2 | All-BFP8 + BFP4-MLP DFlash-2 (`acc`) | 1.048.576 | 163,5 | 81,7 |
| `p300-tier1b` | 1x p300 | 2 | BFP4-MLP + BFP4-GlobalKV (`tier1b`) | 1.048.576 | 180,1 | 90,0 |
| `p300x2` | QuietBox 2 (2x p300c) | 4 | All-BFP8 + BFP4-MLP DFlash-2 (`acc`) | 1.048.576 | 286,1 | 71,5 |
| `p300x2-tier1b` | QuietBox 2 (2x p300c) | 4 | BFP4-MLP + BFP4-GlobalKV (`tier1b`) | 1.048.576 | 309,5 | no disponible |
| `p150` | 1x p150 | 1 | no disponible | 1.048.576 | 66,7 | 66,7 |
| `p100` | 1x p100 | 1 | no disponible | 131.072 | 56,7 | 56,7 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole en modelos `p300`, `p300x2` (QuietBox 2), `p150` y `p100`. No se documenta soporte para GPU NVIDIA, AMD ni Apple.
- CPU anfitrión: Linux x86_64 con AVX2 (`x86-64-v3`).
- Controlador: `tt-kmd >= 2.11.0` y CLI `tt` instalada vía `tt-cli`.
- RAM del host: 32 GiB o más recomendado; 64 GiB o más durante la conversión inicial de pesos.
- Almacenamiento: ~110 GiB libres (checkpoint upstream de ~59,6 GB, checkpoint DFlash-2 de ~5,5 GB e imágenes de pesos en dispositivo de ~35-45 GB).
- Despliegue: binario nativo `bin/muse-tt` con runtime glibc incluido; no requiere Python, PyTorch, Docker ni tt-metal en tiempo de servicio. El servidor escucha en `http://127.0.0.1:20000` por defecto. Opciones de vLLM, llama.cpp, Ollama o TGI: no disponibles para este paquete.
- Throughput: 66,7 tok/s en p150, 81,7 tokens/s/chip en p300 (perfil `default`), 90,0 tokens/s/chip en p300 `tier1b` y hasta 309,5 tok/s en QuietBox 2 (`p300x2-tier1b`). Latencia de primera token: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (paquete Tenstorrent) | 30B | 1.048.576 tokens | Texto, imagen, vídeo | Apache-2.0 (paquete) | Paquete para Blackhole; pesos vía repositorios originales |
| meta-models/Muse-Glimmer-1.5-30B | 30B | 1.048.576 tokens (según la info disponible) | Texto, imagen, vídeo | No disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant | no disponible (borrador especulativo) | no disponible | no disponible | No disponible | Hugging Face |
| Otros modelos de 30B multimodales con contexto largo | — | — | — | — | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar la calidad con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como modelo generativo de 30B, debe asumirse el riesgo habitual en tareas factuales.
- Idiomas soportados: no declarados; conviene validar el rendimiento multilingüe antes de usarlo en producción en español.
- Restricciones de licencia: el paquete y runtime son Apache-2.0, pero la licencia de los pesos no está confirmada en esta ficha y hay que revisar los repositorios originales antes de uso comercial.
- Dependencia de hardware: solo funciona en aceleradores Tenstorrent Blackhole con `tt-kmd >= 2.11.0`; no hay soporte documentado para GPUs convencionales ni para macOS o Windows.
- Contexto en p100: reducido a 131.072 tokens con DFlash-2; para 1M tokens en p100 hay que desactivar DFlash-2 (`--no-dflash`).
- Perfiles `tier1b`: usan cuantización BFP4 en MLP y GlobalKV, lo que puede afectar a la precisión frente a All-BFP8; validar la calidad en la tarea concreta.
- Consumo de disco y tiempos de arranque: el primer arranque descarga ~65 GB y convierte los pesos localmente (más de 110 GiB libres y hasta 64 GiB de RAM durante la conversión).
- Repositorio de 0,0 GB en Hugging Face: los pesos no están alojados en este repositorio, se descargan de los repositorios upstream en el primer inicio.
- Madurez: creado y actualizado el 2026-12-24 con 0 descargas y 0 likes; conviene tratarlo como paquete recién publicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/raahemnabeel/muse-glimmer-1.5-30b
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente (DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
