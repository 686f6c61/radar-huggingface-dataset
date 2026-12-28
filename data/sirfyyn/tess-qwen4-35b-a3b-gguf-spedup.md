# sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp

## Resumen

Tess v2 (Qwen4-35B-A3B-GGUF-SpedUp) es una cuantización en GGUF de un modelo de lenguaje multimodal de tipo MoE (mezcla de expertos) de 35.896 millones de parámetros totales, derivada del modelo base `ukisai/Swift-Qwen4-35B-A3B` (Apache-2.0), a su vez un ajuste post-entrenamiento de Qwen4-35B-A3B. La publica el usuario `sirfyyn` y está orientada a inferencia local en GPU de consumo mediante el motor FLE (FastLocalExperts) 2.1.0, con soporte para decodificación especulativa (MTP v3), visión y tareas de agente.

El punto diferencial es el rendimiento: el autor reporta 360 tok/s en una tarjeta de 32 GB, 357 tok/s en 24 GB y 131 tok/s en 16 GB en tareas de agente, aproximadamente el doble que llama.cpp con una cuantización de Unsloth del mismo tamaño. Para ello ofrece tres ficheros GGUF con cuantizaciones propias diseñadas por tamaño (KL-divergence y redondeo aprendido) y recetas de despliegue que reparten expertos entre VRAM y RAM del sistema.

Es relevante porque combina un MoE grande con cuantizaciones agresivas pero específicas por hardware y un motor optimizado (kernels Basalt para Blackwell en Linux), lo que permite ejecutar un modelo de 35B con pensamiento extendido y capacidades de visión en GPUs de 16 a 32 GB. La ficha se basa exclusivamente en la información del Hub y la model card; no hay datos publicados de benchmarks estándar (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención y atención lineal; base Qwen4-35B-A3B ajustada post-entrenamiento |
| Parametros totales | 35.896.231.808 (metadatos del Hub) |
| Parametros activos | no disponible (A3B según el nombre del modelo base, sin cifra confirmada en la información) |
| Longitud de contexto | 64k (mencionado para la receta de 16 GB) |
| Tipos de cuantizacion | GGUF: `g23-hc16` (fichero 32 GB, 22,95 GiB), `iq4xs-r6-hc16` (fichero 24 GB, 19,06 GiB), cuantización donante `D` (fichero 16 GB, 14,47 GiB); tabla PLE en BF16; proyector de visión en BF16 |
| Idiomas soportados | no disponible (la model card menciona conversaciones en alemán en el entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / FLE); safetensors no disponible en este repo |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo MoE con capas de atención y de atención lineal, más un experto compartido, heredada de Qwen4-35B-A3B. El modelo base `Swift-Qwen4-35B-A3B` (ukisai, Apache-2.0) difiere de Qwen4 únicamente en los pesos de atención y piensa aproximadamente la mitad de tiempo. Sobre ese base, `sirfyyn` entrenó un LoRA sobre atención, atención lineal y experto compartido, con trayectorias de agente y de herramientas puntuadas con 4 o 5 sobre 5 por un juez, conversaciones en alemán y respuestas de DeepSeek-V4.1-Flash (MIT), y lo fusionó en los pesos. Además, incorpora una cabeza de borrador (MTP v3) para decodificación especulativa, que desde FLE 2.1.0 aumenta la tasa de aceptación de borradores.

En el plano de inferencia, el repo ofrece cuantizaciones propias por tamaño de tarjeta, con redondeo aprendido para los ficheros de 32 y 24 GB, y una tabla n-gram (PLE) en BF16 cargada por mmap desde disco. FLE 2.1 ejecuta la decodificación y los pasos de borrador sobre kernels Basalt en 24 y 32 GB (y también el prompt en Linux con Blackwell), mientras que en otras GPUs y en Windows FLE calcula por su cuenta con los mismos ficheros. El autor advierte que la cuantización es con pérdida: la divergencia KL frente a BF16 es 0,0226 en la receta de calidad (fichero de 24 GB con expertos en RAM) y 0,0676 en la de 16 GB por defecto.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activo (bloque de razonamiento con etiquetas think); el autor recomienda no desactivarlo.
- Capacidades de agente: entrenado específicamente con trayectorias de agente y de uso de herramientas puntuadas por un juez.
- Soporte de tool calling y function calling, implícito en el entrenamiento de agente (la model card no especifica el formato exacto).
- Razonamiento multi-paso mediante modo de pensamiento y decodificación especulativa (MTP v3).
- Visión: pipeline image-text-to-text con proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (no es obra del autor); en la receta de 24 GB la visión se ejecuta en CPU.
- Capacidades multilingües: no disponible como lista; se menciona entrenamiento con conversaciones en alemán.
- Capacidades especiales: recetas de despliegue por VRAM (32/24/16 GB), tabla n-gram PLE en BF16 por mmap y fichero alternativo sin censura (Tess v2 SpedUp Abliterated) publicado aparte.

## Casos de uso

- Asistentes de agente local en estación de trabajo: con 64k de contexto, modo de pensamiento y tool calling, el modelo puede encadenar pasos de planificación, llamadas a herramientas y síntesis en un bucle de agente sin salir de la máquina.
- Atención al cliente automatizada multilingüe: conversaciones multi-turno con 64k de contexto y la ventaja de ejecutarse en una GPU de 16 a 32 GB, lo que permite desplegar en servidores pequeños; el alemán está presente en los datos de entrenamiento, aunque la cobertura de idiomas no está documentada.
- Generación y asistencia de código en producción: el modelo soporta razonamiento con modo de pensamiento y tool calling; el autor reporta LiveCodeBench de 53 con pensamiento activo frente a 48 de Tess v1 (sin diferencia estadísticamente significativa, p = 0,33). Encaja en pipelines de revisión o generación de parches donde la latencia importe (360 tok/s en 32 GB).
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text más el proyector de visión permite extraer información de capturas, diagramas o páginas escaneadas y combinarla con razonamiento textual.
- Automatización de tareas de escritorio o navegador: el entrenamiento sobre trayectorias de agente y las recetas de 16 GB (que caben junto a un monitor en la GPU) lo hacen adecuado para agentes que operan en un equipo personal.
- Evaluación e investigación local de MoE cuantizados: el repo publica divergencias KL por receta (0,0226 frente a 0,0676), lo que permite medir el compromiso calidad-velocidad al comparar cuantizaciones propias frente a cuantizaciones de referencia.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP v3 y el motor FLE permiten medir el efecto de la aceptación de borradores en tareas reales de agente sin cambiar los ficheros de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos reportados por el autor son:

| Metrica | Valor |
|---|---|
| LiveCodeBench con pensamiento activo | 53 (Tess v2) frente a 48 (Tess v1); p = 0,33 |
| LiveCodeBench sin pensamiento | 26 (Tess v2) frente a 36 (Tess v1) |
| Tokens de pensamiento en tareas de agente | −50 % frente a Tess v1 |
| Tiempo por respuesta en tareas de agente | −29 % frente a Tess v1 |
| Decodificación, GPU 32 GB | 360 tok/s |
| Decodificación, GPU 24 GB | 357 tok/s |
| Decodificación, GPU 16 GB | 131 tok/s |
| Prompt, RTX PRO 2000 (receta 16 GB) | 1.256 tok/s |
| Prompt, RTX PRO 2000 (receta 16 GB quality) | 749 tok/s |
| Divergencia KL receta 16 GB por defecto | 0,0676 |
| Divergencia KL receta 16 GB quality | 0,0226 |

## Requisitos de hardware

- VRAM estimada: 22,95 GiB para el fichero de 32 GB (todo en la tarjeta); 19,06 GiB para el de 24 GB; 14,47 GiB para el de 16 GB (más una parte de expertos en RAM y la tabla PLE por mmap desde NVMe).
- GPU recomendadas por el autor: RTX 5090 o RTX PRO 4500 Blackwell (32 GB); RTX 4090 o RTX 3090 (24 GB); GPUs de 16 GB con 32 GB de RAM (receta por defecto) o 48 GB de RAM (receta quality).
- Cabe en GPU de consumo: sí, en 32, 24 y 16 GB, con los requisitos de RAM y NVMe indicados; con un monitor conectado a la tarjeta, la receta de 24 GB mueve automáticamente parte de expertos de ocho capas a RAM.
- Opciones de despliegue: motor FLE 2.1.0 (Linux y Windows, con `flelink run` o `llama-server --recipe ...`); kernels Basalt solo en Linux con NVIDIA Blackwell (sm_120); en otras GPUs y en Windows FLE calcula por su cuenta.
- Latencia y rendimiento: 360/357/131 tok/s de decodificación en 32/24/16 GB; el prompt de la receta quality tarda más en leerse (749 frente a 1.256 tok/s en RTX PRO 2000).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess v2 SpedUp (este) | 35.896 M | 64k | 360 tok/s decodificación en 32 GB; LiveCodeBench 53 con pensamiento | Apache-2.0 | GGUF en HF, motor FLE |
| Tess v1 (`sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF`) | no disponible | no disponible | −50 % tokens de pensamiento y −29 % tiempo frente a v2 en agente; LiveCodeBench 48 con pensamiento | Apache-2.0 | GGUF en HF, motor FLE |
| `ukisai/Swift-Qwen4-35B-A3B` (base) | no disponible | no disponible | Piensa aproximadamente la mitad que Qwen4 | Apache-2.0 | BF16 en HF |
| Cuantización de Unsloth de Qwen4-35B-A3B | no disponible | no disponible | Aproximadamente la mitad de velocidad que Tess v2 en llama.cpp según el autor | no disponible | GGUF en HF |

## Limitaciones y advertencias

- Cuantización con pérdida: no equivale a Qwen4 ni a Swift en BF16; las divergencias KL publicadas son 0,0226 (receta quality) y 0,0676 (receta 16 GB).
- Pensamiento obligatorio en la práctica: con el modo de pensamiento desactivado rinde notablemente peor (LiveCodeBench 26 frente a 36 de Tess v1); los autores no recomiendan desactivarlo y las recetas de FLE Link lo dejan activado.
- Los kernels Basalt solo funcionan en Linux con NVIDIA Blackwell (sm_120); en otras GPUs y en Windows FLE usa su propio camino de cálculo.
- La tabla PLE (n-gram) se lee por mmap desde disco: se recomienda NVMe rápido; el proyector de visión no es obra del autor.
- La receta de 16 GB por defecto es menos fiel al modelo original que la receta quality, que exige 48 GB de RAM o más y tarda más en procesar prompts largos.
- Cobertura de idiomas no documentada; solo se menciona alemán en los datos de entrenamiento.
- No hay resultados publicados en benchmarks estándar (MMLU, HumanEval, GSM8K), ni comparación con modelos de referencia, por lo que la evaluación de calidad debe hacerse en el caso de uso.
- El repo tiene 0 likes y 6.338 descargas; la documentación procede exclusivamente del autor del modelo.
- Modelo derivado de Qwen4-35B-A3B; las restricciones de uso se rigen por la licencia Apache-2.0, pero conviene verificar la licencia y los términos del base `ukisai/Swift-Qwen4-35B-A3B` antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Tess v1: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Variante sin censura (Abliterated): https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated
- Repositorio FLE: https://github.com/sirfyyn/FastLocalExperts
- FLE 2.1.0: https://github.com/sirfyyn/FastLocalExperts/releases/tag/v2.1.0
- Instalador FLE: https://flelink.run/install.sh
