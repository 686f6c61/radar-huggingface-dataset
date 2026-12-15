# WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3

## Resumen

`WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3` es un artefacto empaquetado para **NInfer-all** (el fork `iamwavecut/ninfer-all` del motor NInfer) que reúne en un único fichero GGUF el modelo denso **Gemma 4 31B it** de Google en su variante QAT Q4_0, su asistente de **multi-token prediction (MTP)** para decodificación especulativa y su **torre de visión** multimodal. El pipeline declarado es `image-text-to-text`: acepta texto, imágenes y vídeo como entrada.

La relevancia práctica del artefacto no está en los pesos (que son, byte a byte, los bloques Q4_0 publicados por Google, sin recuantizar), sino en el empaquetado y en el motor: permite ejecutar el modelo completo, con visión y borrador especulativo, en **una sola GPU**, con hasta ocho peticiones concurrentes con reutilización de prefijo de prompt (incluidas imágenes), salida estructurada, *tool calls* devueltos en formato OpenAI y razonamiento en un canal separado cuando se activa el modo *thinking*. Fue medido sobre una RTX 3090.

Es un artefacto **exclusivo de NInfer-all**: el NInfer upstream rechaza el fichero, porque la familia Gemma 4 y los formatos `gguf_*` solo existen en esa línea a partir de un commit concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (sin expertos enrutados) con 60 bloques: 50 de ventana deslizante y 10 de atención completa, ancho 5376, MLP GeGLU denso de ancho 21 504 |
| Parámetros totales | 31B (según denominación del modelo base `google/gemma-4-31B-it`; no se detalla el desglose exacto) |
| Parámetros activos | No aplica (modelo denso; el motor rechaza `--expert-residency` y `--tensor-parallel`) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_0 (matrices de los 60 bloques y asistente MTP), Q6_K (tabla de tokens y cabeza atada), FP32 (normas y escalares de capa), BF16 (matrices de la torre de visión), FP32 (normas de la torre de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google: `ai.google.dev/gemma/docs/gemma_4_license`) |
| Formato de pesos | GGUF, empaquetado para la librería `ninfer` (NInfer-all v3) |
| Componentes incluidos | Modelo texto + asistente MTP (4 bloques de ancho 1024) + torre de visión (27 bloques de ancho 1152, proyector `gemma4v`) + tokenizador, plantilla de chat, configuración de generación y procesador de imagen/vídeo |
| Tamaño del repositorio | 38,2 GB |
| Motor requerido | NInfer-all (`master` de `iamwavecut/ninfer-all`), desde el commit `acdad409`; imagen Docker `ghcr.io/iamwavecut/ninfer-all` |
| Modelo base | `google/gemma-4-31B-it-qat-q4_0-gguf` y `google/gemma-4-31B-it-qat-q4_0-unquantized-assistant` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de Google entrenado con **quantization-aware training (QAT)** para el formato Q4_0, de modo que la cuantización forma parte del entrenamiento y no es un post-procesado. Consta de 60 bloques de ancho 5376, de los cuales 50 usan atención de ventana deslizante y 10 atención completa, con un MLP GeGLU denso de ancho 21 504. Los bloques Q4_0 se conservan tal cual los publica Google: el motor multiplica los bloques *in place*, sin recuantizar. La tabla de tokens y la cabeza atada están en Q6_K y las normas y escalares de capa en FP32.

Sobre el modelo base, este artefacto añade dos componentes entrenados: el **asistente MTP** de Google (QAT, en Q4_0, con cuatro bloques de ancho 1024 que leen la caché KV del propio modelo y estados de 5376, y tabla de tokens Q4_0 como cabeza), usado para decodificación especulativa con `--spec mtp`; y la **torre de visión** del release (`gemma-4-31B-it-mmproj.gguf`, formato `clip` de llama.cpp, proyector `gemma4v`), con 27 bloques de ancho 1152 en BF16 que codifican imágenes y vídeo con `--vision`.

La revisión del 27 de noviembre de 2026 incorpora la corrección de *glitch tokens* de Google en el tokenizador: los pesos son idénticos byte a byte, pero el texto que usaba esos tokens ahora se codifica como subpalabras entrenadas. En una prueba de repetir 30 cadenas afectadas (greedy, sin *thinking*), esta versión reproduce 24 frente a 16 de la revisión anterior. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un canal dedicado cuando la petición activa el modo *thinking*.
- Entrada multimodal de imagen y vídeo mediante la torre de visión incluida (`--vision`), además de texto.
- Decodificación especulativa con el asistente MTP (`--spec mtp`), que acelera la generación usando borradores propios.
- *Tool calling*: las llamadas a herramientas en el marcado de Gemma se devuelven como *tool calls* en formato OpenAI.
- Salida estructurada (JSON y esquemas).
- Servicio concurrente: de una a ocho peticiones simultáneas con reutilización de prefijo de prompt, incluidas las imágenes.
- Procesamiento de imagen y vídeo con el procesador incluido en el artefacto.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Atención al cliente multimodal**: el modelo gestiona conversaciones multi-turno con imágenes adjuntas (capturas de pedidos, fotos de producto) gracias a la torre de visión y a la reutilización de prefijo de prompt, que evita reprocesar el historial y las imágenes en cada turno.
- **Análisis de vídeo en local**: con `--vision` y una sola GPU, se pueden resumir o etiquetar clips cortos y extraer información estructurada sin enviar el material a un servicio externo.
- **Agentes con herramientas en producción**: el *tool calling* en formato OpenAI permite conectar el modelo a APIs y funciones existentes sin adaptadores propios, y la salida estructurada garantiza contratos JSON en pipelines automatizados.
- **Asistente de código con razonamiento**: el canal de *thinking* separado permite activar razonamiento extendido solo en peticiones complejas, manteniendo respuestas rápidas en el resto.
- **Procesamiento documental con imágenes**: digitalización y extracción de campos de facturas o formularios escaneados combinando visión y salida estructurada en un único modelo.
- **Servicio de inferencia multiusuario en una RTX 3090**: hasta ocho peticiones concurrentes con prefijo reutilizado hacen viable atender a varios usuarios desde una estación de trabajo con una sola GPU de 24 GB.
- **Pipelines de CI/CD y revisión de código**: el modelo puede integrarse como paso de revisión o generación de parches con llamadas a herramientas del repositorio, siempre que el entorno tenga NInfer-all instalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 38,2 GB, pero el modelo está cuantizado en Q4_0 con tabla Q6_K y torre de visión en BF16; el autor indica que se ejecuta completo en una sola GPU y lo midió en una RTX 3090 (24 GB). No se detalla la VRAM exacta consumida.
- **GPU recomendadas**: RTX 3090 (medida por el autor). Otras compilaciones de NInfer-all compilan el artefacto pero no han sido medidas.
- **Consumer GPU**: sí, cabe en una RTX 3090 de 24 GB según la medición del autor; no hay datos para GPUs de menor VRAM.
- **Opciones de despliegue**: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, rama `master`, desde el commit `acdad409`), desde sus releases de GitHub o con la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream rechaza el fichero. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- **Restricciones del motor**: al ser un modelo denso, `--expert-residency host|disk` y `--tensor-parallel` son rechazados.
- **Latencia y throughput**: no disponibles (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Motor / formato | Notas |
|---|---|---|---|---|---|---|
| WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3 | 31B denso | No disponible | Texto + imagen + vídeo | Apache 2.0 | NInfer-all (GGUF empaquetado) | Incluye asistente MTP y torre de visión; solo NInfer-all |
| google/gemma-4-31B-it-qat-q4_0-gguf | 31B denso | No disponible | Texto (base del empaquetado) | Apache 2.0 | GGUF (Q4_0) | Pesos originales de Google, sin asistente ni torre empaquetados |
| google/gemma-4-31B-it-qat-q4_0-unquantized-assistant | Asistente MTP | No aplica | Borrador especulativo | Apache 2.0 | Pesos sin cuantizar | Componente MTP usado como base del asistente incluido |
| unsloth/gemma-4-31B-it-qat-GGUF | 31B denso | No disponible | Texto | Apache 2.0 | GGUF (llama.cpp) | Incluye `mtp-gemma-4-31B-it.gguf`; orientado a llama.cpp, no a NInfer-all |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Exclusividad de motor**: el artefacto solo funciona con NInfer-all; el NInfer upstream lo rechaza y no hay soporte para llama.cpp, vLLM, Ollama ni TGI. Esto limita el despliegue a un fork mantenido por un único desarrollador.
- **Dependencia de mantenimiento**: el autor solicita patrocinio para costear las GPU de desarrollo; el proyecto es un fork personal y las versiones mínimas dependen de un commit concreto (`acdad409`).
- **Medición limitada**: solo se ha medido en una RTX 3090; el resto de compilaciones compilan pero no están verificadas.
- **Sin datos de contexto ni idiomas**: la longitud de contexto y los idiomas soportados no están documentados en la información disponible, lo que impide planificar cargas que dependan de ventanas largas o cobertura lingüística concreta.
- **Riesgo de alucinación**: no hay evaluación publicada de fidelidad ni de tasas de alucinación; como en cualquier modelo generativo, requiere verificación en producción.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible.
- **Licencia**: se declara Apache 2.0, pero el enlace de licencia apunta a los términos de Gemma 4 de Google; conviene revisar las condiciones de uso comercial de Gemma antes de desplegar.
- **Cuantización Q4_0**: aunque es QAT, la precisión de 4 bits puede degradar tareas sensibles; no hay benchmarks que cuantifiquen la pérdida.
- **Tokenizador**: la corrección de *glitch tokens* solo está en la revisión posterior al 27 de noviembre de 2026; la revisión `d032b2d8` reproduce 16 de 30 cadenas afectadas frente a 24 de la actual.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3
- Modelo base (GGUF QAT Q4_0): https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Asistente MTP sin cuantizar: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- Modelo Gemma 4 31B it (tokenizador y procesadores): https://huggingface.co/google/gemma-4-31B-it
- GGUF QAT de Unsloth: https://huggingface.co/unsloth/gemma-4-31B-it-qat-GGUF
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit mínimo requerido: https://github.com/iamwavecut/ninfer-all/commit/acdad409f6c32d5634d714767e05f7e1af96d536
- NInfer upstream: https://github.com/Neroued/ninfer
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
