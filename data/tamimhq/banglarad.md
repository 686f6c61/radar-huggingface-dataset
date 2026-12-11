# TamimHq/banglarad

## Resumen

BanglaRAD es un modelo de generación de informes radiológicos a partir de radiografías de tórax (vista frontal y lateral) que produce la sección de hallazgos en bengalí o en inglés. Lo desarrolla Md Tamim Haque (usuario TamimHq) y se distribuye como dos cabeceras independientes entrenadas con la misma semilla (42): `bn_head_s42` para bengalí y `en_head_s42` para inglés. El modelo resuelve el problema de la escasez de herramientas de imagen médica en lenguas de bajos recursos, aplicando traducción automática supervisada y verificación médica parcial para generar un corpus bengalí a partir de IU X-ray.

Arquitectónicamente es un modelo compacto de image-to-text: un encoder DenseNet-121 preentrenado en ImageNet que procesa dos vistas (98 características regionales de 7×7 por vista), una cabeza de 14 hallazgos clínicos cuyas probabilidades se inyectan como tokens adicionales, y un decoder Transformer de 3 capas con d=512 y embeddings atados. El conjunto suma solo 20,5 M de parámetros, lo que lo sitúa muy lejos de los modelos multimodales de gran escala y lo hace desplegable en hardware modesto.

Es relevante ahora por su enfoque metodológico: demuestra que con un dataset pequeño (3.199 estudios, unos 2.200 de entrenamiento) y una cabeza de hallazgos auxiliar se puede mejorar la precisión clínica en inglés de forma estadísticamente significativa (F1 clínico de 0,132 a 0,250 en 3 semillas, P = 0,002). No obstante, es un prototipo de investigación, no un dispositivo médico, y sus propios autores advierten de que los informes pueden ser fluidos pero clínicamente erróneos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder DenseNet-121 (dos vistas) + cabeza de 14 hallazgos + decoder Transformer de 3 capas |
| Parámetros totales | 20,5 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (decoder word-level con beam search de 3) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | bn (bengalí), en (inglés) |
| Licencia | research-only-iu-xray-derived (código MIT; pesos solo investigación y educación) |
| Formato de pesos | no disponible (repo de 0,2 GB; se descarga con `huggingface-cli`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos etapas. Primero, un DenseNet-121 inicializado con pesos de ImageNet procesa la vista frontal y la lateral, generando una rejilla de 7×7 características por vista (98 características regionales en total). Una cabeza auxiliar predice 14 hallazgos clínicos a partir de la imagen y sus probabilidades se convierten en 14 tokens extra que el decoder atiende junto con las características visuales. El decoder es un Transformer de 3 capas con dimensión 512, embeddings atados y vocabulario a nivel de palabra, que genera la sección de hallazgos mediante beam search de anchura 3 con bloqueo de trigramas. La selección de época se hizo por validación combinando CIDEr y F1 clínico con suavizado de 3 épocas.

Los datos de imagen y los informes en inglés provienen de IU X-ray (Indiana University / Open-i): 3.199 estudios divididos por paciente en 2.239/320/640; el 92% (2.943) tiene imagen lateral y en los 256 restantes se usa la frontal como ambas vistas. Los informes en bengalí se obtuvieron por traducción automática oración a oración con NLLB-200 600M, apoyada en un léxico radiológico de 255 términos, una memoria de traducción de 138 entradas (96 revisadas por un médico) y controles automáticos de calidad; el 90,1% de los informes pasaron los controles y se usaron para entrenamiento. El conjunto de test bengalí consta de 100 informes corregidos por un médico (98 utilizables); de 360 oraciones juzgadas, el 4,2% presentaba un error grave. La semilla 42 se fijó antes del entrenamiento como semilla a publicar, no por su puntuación en test.

## Capacidades

- Generación de la sección de hallazgos de un informe radiológico de tórax a partir de dos vistas (frontal y lateral).
- Predicción auxiliar de 14 hallazgos clínicos a partir de la imagen, usada como señal interna del decoder.
- Generación de texto en bengalí e inglés (una cabecera por idioma).
- Procesamiento de imagen médica (radiografía de tórax) como entrada; pipeline image-to-text.
- Decodificación controlada con beam search de 3 y bloqueo de trigramas para reducir repeticiones.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Investigación en generación de informes radiológicos: servir de línea base reproducible (semilla fijada, código y pipeline publicados) para comparar arquitecturas encoder-decoder en IU X-ray.
- Estudio de técnicas de aumento de datos por traducción automática: el pipeline NLLB-200 con léxico y memoria de traducción es reutilizable para crear corpus en otras lenguas de bajos recursos.
- Evaluación de cabezas auxiliares de hallazgos: el diseño de 14 tokens de hallazgos inyectados en el decoder permite medir el impacto de señales clínicas intermedias en el F1 clínico.
- Docencia en informática médica: prototipo pequeño (20,5 M de parámetros) que cabe en hardware modesto y permite ilustrar el ciclo completo imagen-texto en radiología.
- Generación de borradores en bengalí para revisión humana: útil como punto de partida de un flujo con supervisión médica obligatoria, nunca como salida autónoma.
- Experimentación con decodificación restringida: el bloqueo de trigramas y el beam search de 3 son configurables y sirven para estudiar control de repeticiones en textos cortos y estructurados.

## Benchmarks y rendimiento

Resultados en test para la semilla 42, según la model card:

| Modelo | BLEU-4 | CIDEr | Precisión clínica | Recall clínico | F1 clínico |
|---|---|---|---|---|---|
| `en_head_s42` | 0,129 | 0,463 | 0,448 | 0,203 | 0,280 |
| `bn_head_s42` | 0,154 | 0,577 | 0,190 | 0,063 | 0,095 |

Las puntuaciones clínicas comparan los 14 hallazgos declarados en el informe generado y en la referencia (etiquetador bilingüe por reglas) sobre los 98 estudios revisados por médico. En 3 semillas, la cabeza de hallazgos mejoró el F1 clínico en inglés de 0,132 a 0,250 (+0,118; IC 95% +0,038 a +0,195; P = 0,002); en bengalí la mejora (+0,015) no fue significativa (P = 0,28).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (20,5 M de parámetros); no se publica una cifra concreta. Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 o similar, y probablemente en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 4 GB o más es suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: el repositorio oficial proporciona `model/predict.py` con PyTorch y torchvision; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, los sistemas de generación de informes sobre IU X-ray suelen ser encoder-decoder con CNN (a menudo DenseNet-121) y Transformer o LSTM; BanglaRAD se distingue por su tamaño reducido, su cabeza de hallazgos y su extensión al bengalí, pero no hay datos comparativos publicados que permitan una tabla rigurosa.

## Limitaciones y advertencias

- Prototipo de investigación, no dispositivo médico: los informes pueden ser fluidos y clínicamente incorrectos; no deben usarse para diagnóstico ni atención al paciente.
- Dataset pequeño (unos 2.200 estudios de entrenamiento) y procedente de una sola red hospitalaria estadounidense; el comportamiento con imágenes de hospitales de Bangladés es desconocido.
- Recall clínico bajo: los modelos omiten la mayoría de hallazgos anómalos y tienden a informes "normales"; el modelo bengalí es claramente más débil que el inglés (F1 clínico 0,095 frente a 0,280).
- El texto de entrenamiento en bengalí es traducción automática, por lo que sus errores pueden aprenderse; el 4,2% de las oraciones juzgadas tenían errores graves.
- El modelo genera un informe para cualquier imagen, incluidas imágenes que no son radiografías de tórax.
- Licencia restrictiva: pesos solo para investigación y educación bajo los términos de IU X-ray; el uso comercial no está permitido. El código es MIT, pero eso no cubre los pesos.
- No hay información sobre sesgos demográficos, calibración ni robustez ante dominios de imagen distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TamimHq/banglarad
- Repositorio GitHub (código, pipeline, evaluación y informe técnico): https://github.com/TamimHq/BanglaRAD
- Demo (Space de BanglaRAD): enlazada desde la model card y el repositorio; URL directa no disponible en la información proporcionada.
