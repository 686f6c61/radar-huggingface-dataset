# overlkd/HOTROD-CODER-v2-BCQ

## Resumen

HOTROD-CODER-v2-BCQ es una cuantización de aproximadamente 3 bits del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token. La desarrolla OVERLKD Studio, un estudio independiente de videojuegos, con el objetivo de ejecutar un asistente local de programación sobre una placa AMD BC-250 de segunda mano (antigua placa de minería de criptomonedas) con 16 GB de memoria GDDR6 compartida y un presupuesto de 233 euros, sin dependencia de la nube ni coste por token.

El modelo se distribuye en el formato propietario BCQ (compatible con el motor HOT ROD del propio autor) y ocupa 12,009 GiB de pesos residentes, el mismo tamaño que su versión anterior v1. La novedad de v2 es la corrección de un fallo metodológico en la medición de sensibilidad usada para asignar bits por capa y experto: v1 promediaba la divergencia KL sobre todas las posiciones de secuencia, incluyendo system prompt, esquemas de herramientas y resultados de herramientas, lo que sesgaba la asignación de bits hacia las primeras capas. Al medir solo sobre las posiciones de respuesta generada, v2 mejora de 56/72 a 64/72 tareas de código resueltas en el test interno del autor.

Es relevante ahora porque demuestra que un MoE de 35B puede ejecutarse a velocidades interactivas (164 t/s de decodificación) en hardware de consumo muy limitado mediante cuantización agresiva combinada con el motor Vulkan/RADV, y porque documenta de forma transparente un error de medición propio y su corrección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4-35B-A3B |
| Parámetros totales | 35B (aproximado, según el modelo base) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 131.072 posiciones (perfil probado de 128K); experimentos separados a 256K, 512K y 1M solo en laboratorio |
| Tipos de cuantización | BCQ (~3 bits), formato propietario del autor; etiquetas gptq/bcq |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 |
| Formato de pesos | BCQ (motor HOT ROD); el modelo base está disponible en GGUF y safetensors |
| Tamaño del repo | 25,1 GB |
| Pesos residentes | 12,009 GiB |
| Descargas / likes | 173 / 2 |
| Fecha de creación | 2026-12-15 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. No se ha realizado entrenamiento adicional desde cero; se trata de una cuantización post-entrenamiento (~3 bits) realizada por OVERLKD Studio sobre los pesos BF16 del modelo base. No se dispone de información sobre el dataset de entrenamiento original del modelo base, el número de tokens ni si hubo RLHF o DPO.

La innovación técnica destacable de v2 está en el método de asignación de bits. Para decidir qué capas y expertos reciben más precisión, el autor mide la divergencia KL entre la salida cuantizada y la original en BF16. En v1 esa medición promediaba sobre todas las posiciones de la secuencia; en secuencias de chat y de uso de herramientas, entre el 88 % y el 95 % de la KL medida se concentraba en posiciones que el modelo solo lee (system prompt, esquemas de herramientas, texto del usuario, resultados de herramientas), lo que introducía ruido y sesgaba la asignación hacia las primeras capas (3,05 bits por peso en la capa 0 frente a ~2,4 en las capas 30-39). v2 corrige el criterio midiendo sobre las posiciones de respuesta generada. Además, el motor HOT ROD v1.2.0 introduce carga por bloques del proyector de visión (`HR_VISION_STREAM=1`) y control de presión de memoria (`HR_BCQ_BLOCK_MIB=512`), y el modelo usa una tabla n-gram de 10,9 GB leída desde disco NVMe.

## Capacidades

- Generación de texto y código: especializado en programación, con modo de razonamiento configurable mediante `reasoning_effort` (el autor recomienda `high` para código) y `thinking_budget` (4096 tokens en su configuración de referencia).
- Razonamiento multi-paso con presupuesto de pensamiento acotado dentro de la salida.
- Soporte de tool calling / function calling, aunque el autor advierte que el modelo puede omitir llamadas a herramientas.
- Capacidad de visión experimental: acepta hasta cuatro imágenes PNG o JPEG y produce texto, siempre que se cargue un proyector F16 separado (el del GGUF de Qwen4-35B-A3B) y se verifique `modalities.vision` en `/props`.
- Conversación multi-turno con historial compartiendo la ventana de contexto.
- Multilingüe limitado: inglés y alemán declarados; no se declara soporte de español.
- Ejecución local en hardware AMD mediante Vulkan/RADV, sin GPU NVIDIA.

## Casos de uso

- Asistencia de programación local en estudio de desarrollo: el modelo escribe y corrige código de videojuego sobre una BC-250 con 16 GB compartidos, sin coste por token ni conexión a la nube; el autor lo usa a diario con `reasoning_effort=high` y presupuesto de pensamiento de 4096 tokens.
- Generación de código en pipelines de integración: con tool calling y ventana de 128K, puede recibir el contexto del repositorio y devolver parches; el autor recomienda revisar cambios y ejecutar tests porque el modelo puede omitir llamadas a herramientas.
- Refactorización de módulos con contexto largo: el perfil de 64K permite introducir prompts de ~8K tokens con un prefill de 976 t/s, adecuado para cargar varios ficheros y pedir cambios coherentes entre ellos.
- Análisis de capturas de pantalla con texto asociado: con el proyector F16 separado y el perfil de 65.536 posiciones, puede describir o razonar sobre hasta cuatro imágenes PNG/JPEG, útil para depurar interfaces o leer errores en pantalla.
- Automatización de tareas de agente en local: sesiones multi-turno con herramientas donde el modelo encadena lecturas de ficheros y ediciones; el autor documenta que las sesiones de agente son un caso de uso previsto, aunque con tasas de error no despreciables.
- Evaluación comparativa de cuantizaciones en hardware de gama baja: el repositorio sirve como referencia reproducible (72 tareas de código, decodificación greedy, thinking off) para medir el impacto de esquemas de cuantización de ~3 bits sobre MoE.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: al ejecutarse íntegramente en local con pesos de 12 GiB, el código y los prompts no salen de la máquina.

## Benchmarks y rendimiento

El autor publica un test interno de 72 tareas de código sobre la BC-250, decodificación greedy y thinking desactivado, además de mediciones de velocidad. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | HOTROD-CODER v2 | HOTROD-CODER v1 | GSQ-RCO Q2_K_XL |
|---|---|---|---|
| Tareas de código resueltas (72, thinking off) | 64/72 | 56/72 | 63/72 |
| Tareas de código resueltas (72, thinking on) | 65/72 | no disponible | 67/72 |
| Diferencia v2 vs v1 | +9 / -1 (sign test p = 0,021) | — | dentro del ruido |

Velocidad en la BC-250 con el motor HOT ROD (mediciones previas a v1.2.0):

| Métrica | Valor |
|---|---|
| Decodificación de código nuevo (mediana) | 164 t/s (rango 157-173) |
| Prefill de prompts de ~8K tokens (perfil 64K) | 976 t/s |
| Decodificación con perfil cotidiano 128K (motor v1.1.0) | 176,6 t/s en prompts cortos de código nuevo |

## Requisitos de hardware

- VRAM estimada: 12,009 GiB de pesos residentes, más una tabla n-gram de 10,9 GB leída desde disco NVMe. En la BC-250 se probó con reparto de 8 GB de VRAM y 8 GB de RAM del sistema (BIOS P2.00), 6 GiB de GTT y `ttm.pages_limit=1572864`.
- GPU recomendadas: el hardware de referencia es una AMD BC-250 (RDNA2, `gfx1013`, 40 unidades de cómputo desbloqueadas, reloj fijado a 1850-2000 MHz en benchmarks) mediante Vulkan y Mesa RADV. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: el modelo está diseñado para caber en 16 GB de memoria compartida; no se confirma su ejecución en GPUs de consumo con menos de 16 GB.
- Opciones de despliegue: motor propietario HOT ROD (versión v1.2.0), con guía de instalación versionada en GitHub. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato BCQ es propio del autor.
- Latencia y throughput: 164 t/s de decodificación y 976 t/s de prefill en la BC-250 según las condiciones descritas; el autor advierte que las mediciones de velocidad son anteriores a v1.2.0.
- Advertencia de memoria: el autor indica que un arranque monitorizado en su placa superó el límite de VRAM; recomienda comprobar la memoria disponible antes de cargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el test del autor (72 tareas, thinking off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HOTROD-CODER-v2-BCQ | 35B MoE (~3B activos), cuantizado a ~3 bits | 131.072 posiciones (perfil probado) | 64/72 | apache-2.0 | Hugging Face, formato BCQ, motor HOT ROD |
| HOTROD-CODER-v1-BCQ | 35B MoE (~3B activos), ~3 bits | no disponible | 56/72 | apache-2.0 | Hugging Face, mismo motor |
| GSQ-RCO Q2_K_XL (cuantización del mismo base) | 35B MoE (~3B activos), Q2_K_XL | no disponible | 63/72 (67/72 con thinking) | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (base, BF16) | 35B MoE (~3B activos) | no disponible | referencia de calidad | no disponible en la información | Hugging Face, safetensors/GGUF |

La diferencia de v2 frente a GSQ-RCO Q2_K_XL queda dentro del ruido estadístico según el propio autor, tanto con thinking desactivado como activado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser una cuantización del modelo base, hereda los de Qwen4-35B-A3B.
- Riesgo de alucinación y errores de herramienta: el autor advierte explícitamente que el modelo puede omitir llamadas a herramientas o cometer errores, y recomienda revisar los cambios y ejecutar tests.
- Idiomas: solo inglés y alemán declarados; el soporte de español no está garantizado.
- Contexto: los experimentos a 256K, 512K y 1M son solo de laboratorio, con un build de investigación y ejecuciones con conversación cacheada; no establecen uso fiable a esas longitudes ni un prompt en frío de 1M. El perfil soportado es de 128K (131.072 posiciones) y el de visión de 64K.
- Visión: requiere un proyector F16 separado y la carga por bloques; en el arranque monitorizado del autor se superó el límite de VRAM.
- Licencia: apache-2.0, sin restricciones comerciales conocidas, pero el formato BCQ y el motor HOT ROD son propietarios del autor; la portabilidad a otros motores de inferencia no está documentada.
- Formato propietario: no hay confirmación de compatibilidad con llama.cpp, vLLM, Ollama o TGI, lo que limita su uso fuera del ecosistema HOT ROD.
- Corrección histórica: dos métricas de la ficha de v1 ("agent sessions 0.371" y "function calling 0.561") no reflejan una pérdida real de inteligencia según el autor, sino el fallo de medición corregido en v2.
- Reproducibilidad: los benchmarks son internos del autor (72 tareas propias), no estándar, y las mediciones de velocidad preceden a la versión v1.2.0 del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/overlkd/HOTROD-CODER-v2-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión anterior: https://huggingface.co/overlkd/HOTROD-CODER-v1-BCQ
- Repositorio del motor HOT ROD: https://github.com/ronnyplayplace-bot/overlkd-hot-rod
- Guía de instalación v1.2.0: https://github.com/ronnyplayplace-bot/overlkd-hot-rod/blob/v1.2.0/INSTALL.md
- Notas de versión v1.2.0: https://github.com/ronnyplayplace-bot/overlkd-hot-rod/releases/tag/v1.2.0
- Proyector F16 (GGUF de Qwen4-35B-A3B): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Carcasa imprimible HOT ROD V5: https://www.printables.com/model/1958450-overlkd-250-hot-rod-v5-amd-bc-250-case-for-tower-c
- Página del estudio en Steam: https://store.steampowered.com/publisher/overlkd
