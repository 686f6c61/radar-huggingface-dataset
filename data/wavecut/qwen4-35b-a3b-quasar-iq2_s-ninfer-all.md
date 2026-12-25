# WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer.all

## Resumen

Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer.all es un artefacto cuantizado de tipo GGUF en precisión mixta (principalmente IQ2_S, con bloques IQ2_XS, IQ3_XXS, Q2_K y otras combinaciones por tensor) creado por WaveCut para su motor de inferencia NInfer-all, un fork de NInfer. Se genera a partir del modelo base QUASAR-QAT/Qwen4-35B-A3B-GGUF, una versión con entrenamiento consciente de cuantización (QAT) del modelo de mezcla de expertos Qwen4-35B-A3B de 35.000 millones de parámetros. El problema que resuelve es hacer viable la ejecución de un MoE de ese tamaño en GPU de consumo (el propio autor apunta a RTX 4090) sin recompilar ni remodelar los bloques de pesos: el motor multiplica los bloques ggml directamente en memoria.

El modelo es un MoE con 40 capas (30 de Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados y un experto compartido, con unos 3.000 millones de parámetros activos por token, además de un bloque MTP de predicción multi-token y una torre de visión. El repositorio ocupa 15,0 GB, con el archivo principal de pesos en torno a 13,93-13,94 GiB según el autor, y añade procesadores de imagen y vídeo. Es relevante ahora porque demuestra una vía de despliegue de MoE grandes muy comprimidos (2-3 bits efectivos) con decodificación especulativa integrada, algo poco habitual en cuantizaciones de este nivel de compresión.

Advertencia de dependencia: el propio autor indica que el artefacto solo funciona con NInfer-all, la rama `master` de iamwavecut/ninfer-all, y que las compilaciones de NInfer upstream rechazan el archivo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados y 1 compartido, bloque MTP, torre de visión y embedding n-gram (PLE) |
| Parametros totales | 35B |
| Parametros activos | ~3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: expertos enrutados IQ2_XS / IQ2_S / IQ3_XXS / Q2_K; expertos compartidos Q8_0; capas QSA con query IQ4_XS/Q5_K, salida Q5_K/Q6_K/Q8_0, key/value BF16; capas GDN con QKV-gate IQ4_XS/Q5_K/Q6_K/Q8_0 y salida Q5_K/Q6_K/Q8_0; cabeza de salida Q5_K; tabla de tokens IQ4_NL; routers BF16; torre de visión BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en bloques ggml propietarios de la familia NInfer-all, más `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos híbrido: 40 capas que alternan 30 capas de Gated DeltaNet (una familia de atención lineal/SSM con compuerta) y 10 capas de atención dispersa QSA, cada una con 256 expertos enrutados y un experto compartido, de los que se activan ocho más el compartido por token (~3B parámetros activos sobre 35B totales). Incorpora además un embedding de n-gram con hash (PLE), una torre de visión para entrada imagen-texto y un bloque MTP de predicción multi-token. La cuantización proviene de QUASAR, que aplica entrenamiento consciente de la cuantización (QAT) y asigna a cada tensor su propio tipo ggml, en lugar de una cuantización post-entrenamiento uniforme.

El artefacto de WaveCut conserva byte a byte los bloques de las matrices de las 40 capas y el motor los multiplica in situ. Sobrescribe componentes concretos: la cabeza de propuesta se recorta a las 131.072 filas más frecuentes de la cabeza de salida (en bloques Q5_K) para decodificación especulativa; el bloque MTP proviene de fussraider/Qwen4-35B-A3B-MTP-Tuned (revisión `4c996a07`), con sus 26 tensores entrenados y los expertos e indexer tomados de la publicación de Qwen del 2026-12-03, cuantizados a los tipos del bloque MTP original (expertos Q4_K); y la torre de visión es el `mmproj` BF16 de QUASAR-QAT con las configuraciones de preprocesado de imagen y vídeo de esa release. No hay información disponible sobre volumen de tokens de entrenamiento, composición del dataset ni sobre RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multilingüe: no disponible la lista de idiomas; la model card no detalla capacidades por idioma.
- Procesamiento de imagen-texto: es un pipeline `image-text-to-text` con torre de visión BF16 y soporte declarado de preprocesado de imagen y vídeo.
- Decodificación especulativa: bloque MTP ajustado y borradores DFlash2, con una cabeza de propuesta de 131.072 filas verificada por la cabeza completa.
- ejecución de modelos MoE altamente comprimidos sin descomprimir a FP16: multiplicación directa de bloques ggml de 2-3 bits.
- Soporte de tool calling / function calling: no disponible.
- Agenticidad y razonamiento multi-paso: no disponible de forma explícita.
- Modo de pensamiento (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local de un MoE de 35B en una RTX 4090: el artefacto ocupa ~13,9 GiB, de modo que cabe en la VRAM de 24 GB de la tarjeta junto con caché KV y activaciones, con la decodificación especulativa (MTP + DFlash2) compensando la caída de velocidad de los 2-3 bits.
- Asistente de visión en escritorio: con la torre `mmproj` BF16 se puede construir un chatbot en local que reciba capturas de pantalla, documentos escaneados o fotogramas de vídeo y genere descripciones o respuestas textuales sin salir del equipo.
- Generación de código asistida con restricción de memoria: para portátiles o estaciones con una única GPU de 16-24 GB, esta cuantización permite mantener cargado un modelo de 35B MoE y usar sus ~3B activos por token para autocompletado interactivo.
- Servicio de chat de baja concurrencia en una máquina dedicada: con vLLM no aplica (el formato es ggml propietario), pero sobre NInfer-all se puede levantar un endpoint para peticiones individuales de texto e imagen con latencia más que suficiente para uso humano.
- Evaluación de técnicas de cuantización QAT y 2 bits: investigación reproducible sobre cómo se degrada un MoE de 35B por debajo de 3 bits por parámetro, con dos variantes del mismo tamaño (QUASAR IQ2_S y GSQ-RCO IQ2_S) para comparar.
- Prototipado de decodificación especulativa con borradores personalizados: el bloque MTP ajustado y la cabeza de propuesta reducida permiten medir el impacto real de distintos drafters en un MoE híbrido.

No inventar: no se dispone de información suficiente para justificar casos adicionales de atención al cliente multilingüe con contexto largo o de agentes con tool calling sin confirmar capacidades que la model card no documenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Lo único cuantitativo que aporta el autor es velocidad relativa: sin borradores, este artefacto decodifica entre un 8 % y un 9 % más despacio que la variante GSQ-RCO IQ2_S, pese a tener prácticamente el mismo tamaño (13,93 frente a 13,94 GiB).

## Requisitos de hardware

- VRAM estimada: ~13,94 GiB de pesos (13,93 GiB en el repositorio y 15,0 GB de tamaño total del repo con el `mmproj` de 0,9 GB). Hay que añadir la caché KV y el overhead del motor; el autor orienta el artefacto a RTX 4090 (24 GB), donde el margen es holgado.
- GPU recomendadas: RTX 4090 (objetivo declarado), Ada Lovelace en general; el contenedor dispone de imagen `cuda13.4` y otra `cuda12.9` para Pascal y Volta (GTX 10xx y V100), lo que indica soporte de tarjetas más antiguas sin Tensor Cores modernos.
- GPUs de consumo: cabe presumiblemente en tarjetas de 24 GB (4090, 3090), pero no entra en 12 GB ni en 16 GB. No hay datos de si cabe en 20 GB.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all, release 2026-12-14.12 comprobada), ya sea compilando desde el repositorio o mediante `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9`). NInfer upstream rechaza el archivo. No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en términos absolutos; solo se confirma la penalización del 8-9 % frente a GSQ-RCO IQ2_S en decodificación sin borradores.
- El autor advierte que paga los alquileres de GPU del proyecto de su bolsillo y busca patrocinadores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer.all (este) | 35B totales / ~3B activos | no disponible | 8-9 % más lento sin borradores que GSQ-RCO IQ2_S | Apache 2.0 | Solo NInfer-all |
| Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all | 35B / ~3B | no disponible | Referencia de velocidad, ~8-9 % más rápido | Apache 2.0 | Solo NInfer-all |
| QUASAR-QAT/Qwen4-35B-A3B-GGUF (base) | 35B / ~3B | no disponible | no disponible | Apache 2.0 | GGUF estándar, requiere motor de la familia |
| Qwen/Qwen4-35B-A3B (original) | 35B / ~3B | no disponible | no disponible | no disponible en la información | Pesos sin cuantizar |

No hay datos de benchmarks para establecer una comparación de calidad entre estas variantes en términos de MMLU, HumanEval o similares.

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo funciona con el motor NInfer-all; las builds de NInfer upstream lo rechazan. Esto es una dependencia crítica para producción.
- Cuantización agresiva (2-3 bits): la precisión IQ2_S/IQ2_XS en expertos enrutados y Q2_K en algunas proyecciones puede degradar el razonamiento y el código respecto a una cuantización de 4-6 bits; no hay evaluaciones publicadas para cuantificar la pérdida.
- Rendimiento relativo: decodifica un 8-9 % más despacio que GSQ-RCO IQ2_S cuando no se usan borradores, y la ganancia de estos no está publicada.
- Cabeza de salida recortada para el borrador: la cabeza de propuesta usa las 131.072 filas más frecuentes del corpus de ranking de NInfer-all; la verificación con la cabeza completa garantiza corrección, pero no hay datos de aciertos ni de velocidad efectiva.
- Sesgos, riesgo de alucinación y palabras clave: no disponibles en la información proporcionada.
- Idiomas: no disponibles en la model card.
- Longitud de contexto: no especificada; no se debe asumir la del modelo original.
- Procesado de imagen y vídeo: aunque el pipeline es `image-text-to-text`, no se especifican límites de resolución, número de fotogramas ni capacidades concretas más allá del `mmproj` BF16.
- Mantenimiento: el proyecto principal es un fork mantenido por un único autor; la rama `master` es la que soporta el formato y el aviso de patrocinio sugiere recursos limitados.
- Licencia Apache 2.0 del artefacto hereda las obligatorias advertencias de su modelo base; hay que revisar los términos de Qwen4-35B-A3B antes de redistribuirlo.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer.all
- Modelo base (GGUF QAT): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante hermana GSQ-RCO: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all
- Bloque MTP ajustado: https://huggingface.co/fussraider/Qwen4-35B-A3B-MTP-Tuned
- Motor NInfer-all (repositorio): https://github.com/iamwavecut/ninfer-all
- Release comprobada del motor: https://github.com/iamwavecut/ninfer-all/tree/2026-12-14.12
- Releases del motor: https://github.com/iamwavecut/ninfer-all/releases/latest
- Motor NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
