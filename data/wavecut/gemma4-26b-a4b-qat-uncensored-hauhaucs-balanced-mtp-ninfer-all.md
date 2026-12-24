# WaveCut/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-all

## Resumen

Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-all es un artefacto de inferencia empaquetado por WaveCut a partir del modelo HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP, una variante de Gemma 4 de 26.000 millones de parámetros totales y 4.000 millones activos (arquitectura MoE) afinada con cuantización consciente de cuantización (QAT), con los rechazos eliminados y en la variante "Balanced". El artefacto reúne en un único fichero GGUF los pesos cuantizados del modelo, el cabezal de predicción multi-token (MTP) para decodificación especulativa y el proyector de visión, pensado para ejecutarse íntegramente en el motor NInfer-all (fork de NInfer).

Su relevancia radica en que permite ejecutar un modelo multimodal (texto e imagen) de tipo MoE con decodificación especulativa y torre de visión en GPUs de gama consumer como la RTX 3090, sin recuantizar las matrices originales: cada bloque ggml se conserva byte a byte del release base. El repositorio ocupa 18,2 GB y declara 2.064 descargas y 3 "likes" en el momento de la consulta. La licencia es Gemma, y el pipeline es image-text-to-text.

La suma de componentes (modelo Q4_K_M, drafter MTP Q4_0 y proyector BF16) lo convierte en una opción práctica para despliegues locales con visión, salida estructurada, llamadas a herramientas y modo de razonamiento, siempre que el usuario disponga del runtime específico NInfer-all, ya que las compilaciones estándar de NInfer rechazan este fichero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE) de Gemma 4, con 30 bloques de atención (25 de ventana deslizante y 5 de atención completa) y 128 expertos enrutados por bloque |
| Parámetros totales | 26B (26.000 millones) |
| Parámetros activos | 4B (4.000 millones) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | QAT (Q4_K_M como configuración base); matrices Q4_K, Q6_K, Q8_0, Q5_0, Q4_0 (drafter), BF16 (torre de visión) y FP32 (normas, router, escalas) |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas; el modelo base es la variante "it" de Gemma 4) |
| Licencia | Gemma |
| Formato de pesos | GGUF (formato NInfer v3 con bloques ggml por componente: modelo, `mtp` y `vision`) |

Detalle de cuantización por componente (según la model card):

| Componente | Representación |
|---|---|
| Atención (25 bloques sliding-window + 5 full-attention) | Q, K y salida en Q4_K; V en Q6_K (13 bloques) o Q4_K (12 bloques) |
| MLP denso | gate y up en Q4_K; down en Q8_0 (14 bloques) o Q5_0 (16 bloques) |
| 128 expertos enrutados por bloque | [gate; up] en Q4_K; down en Q8_0 (14 bloques) o Q5_0 (16 bloques), en orden expert-major |
| Tabla de tokens y cabeza atada | Q6_K |
| Normas, router, escalas de router, escalas de expertos y escalares de capa | FP32 |
| Drafter (`mtp`) | `mtp-gemma-4-26B-A4B-it.gguf` (Q4_0 con su propia tabla de tokens); bloque asistente de 4 capas y anchura 1024 que lee la caché KV del modelo |
| Torre de visión (`vision`) | `mmproj-Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-BF16.gguf` (proyector `gemma4v`); 27 bloques de anchura 1152 con matrices BF16 y normas FP32 |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 en su variante 26B-A4B: un transformer de tipo Mixture of Experts con 26.000 millones de parámetros totales y 4.000 millones activos, con 30 bloques de atención donde 25 operan con ventana deslizante y 5 con atención completa, y 128 expertos enrutados por bloque más un MLP denso. Sobre esa arquitectura, HauhauCS aplica una variante QAT (Quantization-Aware Training) con los rechazos eliminados ("uncensored") y un ajuste denominado "Balanced". La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

WaveCut no modifica los pesos: conserva cada matriz ggml byte a byte del release base, manteniendo el formato original de cada bloque, de modo que el motor NInfer-all multiplica los bloques in situ sin recuantizar. sobre esa base añade el cabezal MTP (predicción multi-token) como drafter para decodificación especulativa (`--spec mtp`) y la torre de visión BF16 para codificar imágenes y vídeo (`--vision`). El drafter procede del release base, que lo atribuye a los GGUFs de Gemma 4 de Unsloth, y difiere del drafter QAT actual de Unsloth. La torre de visión tiene 356 tensores idénticos byte a byte a los del mmproj QAT de Google.

Innovaciones destacables: decodificación especulativa mediante MTP, soporte multimodal imagen/vídeo, reutilización de prefijo en prompts (incluidas imágenes), salida estructurada y llamadas a herramientas en el marcado de Gemma devueltas como tool calls de OpenAI. Además, a partir del 27 de noviembre de 2026 el tokenizador incorpora la "glitch-token remediation" de Google: en una prueba de repetir 30 cadenas problemáticas (greedy, razonamiento desactivado), este fichero reproduce 25 frente a 17 de la versión anterior, con los pesos sin cambios.

## Capacidades

- Generación de texto y razonamiento, con modo de "thinking" en canal separado cuando el solicitante lo activa (etiquetas think gestionadas por el motor).
- Entrada multimodal: imágenes y vídeo junto a texto (pipeline image-text-to-text).
- Capacidades de código y matemáticas heredadas del modelo base (no se aportan benchmarks específicos).
- Soporte de tool calling / function calling: las llamadas en el marcado de Gemma se devuelven como tool calls compatibles con OpenAI.
- Salida estructurada (structured output).
- Soporte de agentes y razonamiento multi-paso.
- Concurrencia de 1 a 64 peticiones simultáneas con reutilización de prefijo de prompt, incluidos prefijos con imágenes.
- Decodificación especulativa con el cabezal MTP incluido en el mismo fichero.
- Capacidades multilingües: no detalladas en la información disponible (el modelo base es la variante "it" de Gemma 4).
- Variante "uncensored": se han eliminado los rechazos del modelo base.

## Casos de uso

- Asistente local multimodal en estación de trabajo: ejecutar el modelo en una RTX 3090 con el proyector de visión para consultas sobre imágenes o fotogramas de vídeo (p. ej., extracción de información de capturas o inspección visual de documentos) sin salir del equipo.
- Atención al cliente automatizada o copiloto interno: el motor admite de 1 a 64 peticiones concurrentes con reutilización de prefijo, útil para servir varios usuarios sobre el mismo prompt de sistema e imágenes de referencia sin recalcular el prefijo.
- Generación de código asistida en pipeline de CI/CD: mediante salida estructurada y tool calls compatibles con OpenAI, el modelo puede invocarse desde scripts que pidan parches o análisis estáticos y reciban respuestas en JSON o llamadas a herramientas.
- Agentes autónomos locales: con razonamiento en canal separado y decodificación especulativa MTP, se pueden construir bucles de varios pasos (planificar, llamar a herramientas, revisar resultados) con menor latencia que con decodificación estándar.
- Análisis de documentos con imágenes: combinar texto y páginas escaneadas para extraer tablas o resúmenes; la torre de visión BF16 conserva los 356 tensores originales del mmproj QAT de Google, lo que mantiene la calidad visual del release.
- Prototipado de investigación sobre MoE y QAT: el fichero conserva los bloques ggml por componente y formato, facilitando medir el efecto de cada formato (Q4_K, Q6_K, Q8_0, Q5_0) sin recuantizar.
- Evaluación de decodificación especulativa: el drafter MTP de 4 capas y anchura 1024 permiten medir ganancias de throughput frente a decodificación autoregresiva estándar sobre el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona mediciones en la RTX 3090 para este fichero y en ocho tarjetas para el fichero de Google de la misma forma, con una tabla enlazada ([gguf-cards-2026-11](https://iamwavecut.github.io/ninfer-all/docs/performance/gguf-cards-2026-11.html)), pero no reproduce cifras en la información proporcionada.

Sí se reporta un dato de calidad del tokenizador: en la prueba de repetir 30 cadenas con tokens problemáticos (modo greedy, thinking desactivado), este artefacto reproduce 25 exactamente frente a 17 de la versión anterior, con los pesos idénticos.

## Requisitos de hardware

- Repositorio de 18,2 GB; con 26B parámetros totales en Q4_K_M y componentes auxiliares, se requiere un presupuesto de memoria en torno a ese tamaño más overhead de contexto y caché KV (estimación orientativa, no confirmada por la model card).
- GPU de referencia: RTX 3090 (24 GB), según la propia model card, que indica que el artefacto se ha medido en esa tarjeta.
- Otras GPUs: no se especifican requisitos mínimos ni máximos; el release base de Google se midió en ocho tarjetas según la tabla enlazada.
- Despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), instalable desde GitHub Releases o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para arquitecturas Pascal y Volta).
- Las compilaciones estándar de NInfer rechazan este fichero: la familia Gemma 4 y los formatos `gguf_*` solo existen en la línea de NInfer-all, y la torre de visión está soportada desde el commit `877fe16e`.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible; la model card solo contempla NInfer-all.
- Latencia y throughput: no disponibles como cifras; se menciona la decodificación especulativa con `--spec mtp` como mecanismo de aceleración.

## Comparativa con modelos similares

| Modelo | Parámetros (total / activos) | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WaveCut/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-all | 26B / 4B (MoE) | No disponible | Gemma | HF, 2.064 descargas; solo NInfer-all | Incluye MTP y torre de visión en un GGUF único |
| HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP | 26B / 4B (MoE) | No disponible | Gemma | HF (modelo base) | Modelo base sin empaquetado NInfer v3 |
| Fichero QAT de Google de la misma forma (Gemma 4 26B-A4B) | 26B / 4B (MoE) | No disponible | Gemma | HF | Medido en ocho tarjetas según la tabla enlazada; sin eliminar rechazos |
| Drafter QAT actual de Unsloth para Gemma 4 | No disponible | No disponible | No disponible | HF | Difiere del drafter incluido en este release |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Runtime restringido: el fichero solo funciona en NInfer-all; las compilaciones estándar de NInfer lo rechazan y la torre de visión requiere una versión posterior al commit `877fe16e`.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google; deben revisarse las restricciones aplicables.
- Variante "uncensored": los rechazos se han eliminado, por lo que el modelo puede producir contenido que el Gemma 4 estándar bloquearía; no es apta para aplicaciones expuestas al público sin moderación adicional.
- Riesgo de alucinación: inherente a los modelos de lenguable; la model card no aporta tasas de error ni evaluaciones de fiabilidad, y las tareas con imágenes dependen de la calidad del proyector BF16 del release base.
- Idiomas y contexto: no se detalla lista de idiomas ni longitud de contexto, lo que impide garantizar cobertura multilingüe ni planificar tareas de contexto largo sin verificación previa.
- Tokenizador: la remediación de tokens problemáticos (glitch tokens) es parcial; en la prueba reportada se reproducen 25 de 30 cadenas, no todas.
- Sostenibilidad del proyecto: el autor solicita patrocinadores a largo plazo para mantener las GPU de NInfer-all, lo que introduce un riesgo de continuidad del fork y del soporte del formato.
- Los parámetros activos (4B) no implican un coste de memoria equivalente a un modelo de 4B: el fichero almacena los 26B totales en Q4_K_M y ocupa 18,2 GB.

## Enlaces

- [Hugging Face: WaveCut/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-all](https://huggingface.co/WaveCut/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-all)
- [Modelo base: HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP](https://huggingface.co/HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP)
- [NInfer-all en GitHub](https://github.com/iamwavecut/ninfer-all)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [NInfer upstream (Neroued)](https://github.com/Neroued/ninfer)
- [Commit 877fe16e (soporte de torre de visión)](https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c)
- [Tabla de rendimiento gguf-cards-2026-11](https://iamwavecut.github.io/ninfer-all/docs/performance/gguf-cards-2026-11.html)
- [Contacto y patrocinio del autor](https://selit.ski/#contact)
