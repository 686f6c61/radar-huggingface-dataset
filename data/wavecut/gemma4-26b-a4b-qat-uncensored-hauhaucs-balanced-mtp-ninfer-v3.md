# WaveCut/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3

## Resumen

Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3 es un artefacto de inferencia publicado por WaveCut sobre el modelo base HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP. Empaqueta en un único repositorio el modelo principal (Gemma 4 26B-A4B, arquitectura Mixture-of-Experts con cuantización QAT en Q4_K_M y con los mecanismos de rechazo eliminados), la cabeza MTP de decodificación especulativa y el proyector de visión, todo en formato GGUF para el motor NInfer-all (fork de NInfer mantenido por iamwavecut).

El modelo resuelve el despliegue local multimodal (imagen y vídeo junto a texto) de un MoE de gran tamaño en GPU de consumo, como la RTX 3090, combinando cuantización QAT con decodificación especulativa MTP y una torre de visión separada. Es relevante como ejemplo de artefacto altamente optimizado para un motor concreto: no es un checkpoint genérico, sino un empaquetado que exige NInfer-all y rechaza builds estándar de NInfer.

El repositorio ocupa 18,2 GB, acumula 2064 descargas y 3 likes, y su pipeline declarado es image-text-to-text. No se dispone de datos sobre longitud de contexto, número exacto de parámetros activos ni idiomas soportados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (30 bloques: 25 de atención con ventana deslizante y 5 de atención completa; 128 expertos enrutados por bloque; cabeza MTP para decodificación especulativa; torre de visión independiente de 27 bloques) |
| Parametros totales | 26B (según nombre del modelo; cifra exacta no disponible) |
| Parametros activos | 4B (según nombre del modelo "A4B"; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT; matrices en Q4_K, Q6_K, Q5_0, Q8_0 y Q4_0 (drafter); normas, router y escalas en FP32; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF (matrices con bloques ggml byte a byte del release original, sin recuantizar), librería ninfer |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de 30 bloques con 128 expertos enrutados por bloque, donde 25 bloques usan atención con ventana deslizante y 5 usan atención completa. La cuantización es QAT (Quantization-Aware Training) de la familia Gemma 4, con un reparto por componente: Q, K y salida de atención en Q4_K, V en Q6_K (13 bloques) o Q4_K (12), MLP denso con gate/up en Q4_K y down en Q8_0 o Q5_0, expertos enrutados con gate/up en Q4_K y down en Q8_0 o Q5_0, y tabla de tokens y cabeza atada en Q6_K. Normas, router, escalas y escalares de capa se mantienen en FP32.

El artefacto añade dos componentes externos al modelo principal: la cabeza MTP (mtp-gemma-4-26B-A4B-it.gguf, Q4_0, asistente de cuatro bloques y anchura 1024 que lee la caché KV del modelo) para decodificación especulativa, y la torre de visión (mmproj en BF16, clip con proyector gemma4v, 27 bloques de anchura 1152, 356 tensores idénticos a los del mmproj QAT de Google). Todas las matrices mantienen los bloques ggml del release original byte a byte, sin recuantizar. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO. Una nota del 27 de noviembre de 2026 indica que el tokenizador incorpora la remediación de "glitch tokens" de Google, con lo que las cadenas afectadas se codifican como subpalabras aprendidas (25 de 30 cadenas repetidas exactamente frente a 17 en la versión anterior).

## Capacidades

- Generación de texto multimodal: entrada image-text-to-text, con imágenes y vídeo procesados por la torre de visión incluida.
- Decodificación especulativa mediante la cabeza MTP (`--spec mtp`).
- Razonamiento en canal separado cuando la petición activa el modo thinking (etiquetas think).
- Uso de herramientas: llamadas a herramientas en el formato de Gemma devueltas como tool calls de OpenAI.
- Salida estructurada (structured output).
- Soporte de hasta 64 peticiones concurrentes con reutilización de prefijo de prompt, incluidas imágenes.
- Variante "uncensored": mecanismos de rechazo eliminados respecto al modelo base Gemma 4.
- Capacidades multilingües no disponibles; lista de idiomas no especificada.

## Casos de uso

- Asistente multimodal local en estación de trabajo: ejecutar un MoE de 26B con visión sobre una RTX 3090 usando cuantización QAT y decodificación especulativa MTP para mantener velocidad interactiva en consultas sobre imágenes.
- Análisis de vídeo y extracción de información visual: la tubería `--vision` codifica imágenes y vídeo junto a texto, permitiendo resúmenes de escenas y extracción de datos de fotogramas con prompts de texto.
- Automatización de agentes con tool calling: las llamadas a herramientas en formato Gemma se devuelven como tool calls de OpenAI, lo que permite integrar el modelo en bucles de agentes que invocan APIs externas, manteniendo razonamiento en el canal dedicado.
- Servicio de inferencia de baja latencia para múltiples usuarios: con hasta 64 peticiones concurrentes y reutilización de prefijo de prompt (incluso con imágenes), adecuado para desplegar un servidor interno o API que atienda a varios desarrolladores.
- Generación de salida estructurada para pipelines de datos: el modo structured output permite forzar esquemas JSON en extracción de datos visuales o de texto, facilitando la integración con sistemas de ingestión.
- Investigación sobre alineación y filtros de seguridad: al ser una variante sin rechazos, sirve para estudiar el comportamiento de un MoE multimodal bajo prompts habituales de prueba en entornos controlados.
- Experimentación con decodificación especulativa: el empaquetado de la cabeza MTP permite medir el impacto de la especulación con draft propio sobre el mismo checkpoint, manteniendo los bloques ggml intactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una medición en RTX 3090 y una tabla comparativa en ocho tarjetas en la documentación de NInfer-all, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- El autor indica que el artefacto fue medido en una RTX 3090; no se detallan valores de VRAM ni tiempos.
- Tamaño del repositorio: 18,2 GB, lo que da un orden de magnitud del espacio de pesos en disco; la VRAM necesaria para inferencia no está cuantificada en la información disponible.
- Se menciona explícitamente la RTX 3090 como tarjeta de referencia y la disponibilidad de imágenes Docker con CUDA 13.4 (y CUDA 12.9 para Pascal y Volta), lo que sugiere compatibilidad con arquitecturas antiguas.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer), disponible en releases de GitHub o mediante imagen Docker `ghcr.io/iamwavecut/ninfer-all`; NInfer estándar rechaza el fichero.
- El autor referencia una tabla de rendimiento en ocho tarjetas para el archivo equivalente de Google, pero los datos no están en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (WaveCut/Gemma4-26B-A4B-...-NInfer-v3) | 26B totales / 4B activos (según nombre) | no disponible | no disponible | gemma | GGUF para NInfer-all |
| HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP (base) | 26B-A4B | no disponible | no disponible | gemma | Modelo base del que deriva; sin datos adicionales en la información disponible |
| Archivo equivalente de Google en GGUF (mismo formato) | 26B-A4B | no disponible | Tabla en la documentación de NInfer-all, no incluida en la información disponible | gemma | Mencionado en el texto del autor |
| Drafter de Unsloth para Gemma 4 (mtp) | no disponible | no disponible | no disponible | no disponible | Mencionado como diferente del incluido |

No se han encontrado comparativas cerradas con benchmarks o licencias alternativas en la información disponible; únicamente se identifica la relación con el modelo base y con los componentes citados por el autor.

## Limitaciones y advertencias

- Dependencia estricta del fork NInfer-all: las builds estándar de NInfer rechazan el archivo porque la familia Gemma 4 y los formatos `gguf_*` solo existen en esa línea, y la torre de visión requiere el commit `877fe16e` o posterior.
- La variante "uncensored" elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino o inapropiado y exige controles adicionales en producción.
- Riesgo de alucinación propio de un modelo generativo sin benchmarks publicados en la información disponible; no hay evaluaciones internas que cuantifiquen su fiabilidad.
- La licencia `gemma` impone condiciones específicas de uso (términos de la familia Gemma de Google); no se detallan en la información disponible las restricciones concretas de uso comercial o redistribución.
- Los idiomas soportados no están identificados; no se puede garantizar calidad multilingüe.
- La longitud de contexto no está documentada, lo que dificulta dimensionar el uso con prompts largos o reutilización de prefijo en sesiones extensas.
- Las cifras exactas de parámetros y de VRAM no están confirmadas: los "26B" y "4B" provienen del nombre del modelo.
- Material adicional de la model card (banner de patrocinio y avisos) no aporta garantías técnicas sobre el rendimiento ni la estabilidad del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit con soporte de torre de visión: https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c
- Tabla de rendimiento en ocho tarjetas: https://iamwavecut.github.io/ninfer-all/docs/performance/gguf-cards-2026-11.html
