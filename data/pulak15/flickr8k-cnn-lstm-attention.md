# Pulak15/flickr8k-cnn-lstm-attention

## Resumen

`flickr8k-cnn-lstm-attention` es un modelo de generación automática de descripciones de imágenes (image captioning) desarrollado por el usuario Pulak15. Implementa la arquitectura clásica "Show, Attend and Tell": un codificador visual ResNet-50 preentrenado que extrae una rejilla espacial de 196 vectores de 2048 dimensiones, y un decodificador LSTM con atención aditiva de Bahdanau que genera la leyenda palabra a palabra en inglés.

El modelo está entrenado exclusivamente sobre Flickr8k (8.000 imágenes y 40.000 leyendas en inglés) y se publica con licencia MIT como material educativo y de investigación. Su relevancia es limitada en el panorama actual de modelos multimodales de gran escala: no es un modelo de propósito general, sino una referencia compacta y reproducible para estudiar mecanismos de atención visual y benchmarking académico sobre Flickr8k.

El repositorio ocupa 0,2 GB e incluye el checkpoint `best_model.pth` y el vocabulario `vocab.json` (3.513 tokens). No es un modelo de lenguaje ni un modelo multimodal moderno: es un sistema específico de image-to-text con vocabulario cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN-LSTM con atención aditiva de Bahdanau (ResNet-50 + LSTMCell) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencia de leyenda generada por decodificador LSTM; sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión de entrenamiento) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model.pth`) + vocabulario JSON (`vocab.json`) |

## Arquitectura y entrenamiento

El codificador visual es una ResNet-50 preentrenada en ImageNet cuyo bloque `conv5_x` se agrupa con `AdaptiveAvgPool2d((14, 14))` para producir una rejilla espacial de 196 posiciones con 2048 características cada una. La capa `layer4` se ajusta finamente a partir de la época 10. El mecanismo de atención es de tipo Bahdanau (aditiva) con `attention_dim = 512`, que calcula pesos espaciales α_t ∈ ℝ^196 en cada paso de decodificación. El decodificador es un `LSTMCell` con `embed_dim = 512`, `decoder_dim = 512` y `dropout = 0.5`, inicializado con la media de las características espaciales del codificador.

El vocabulario tiene 3.513 tokens construidos solo sobre el split de entrenamiento de Flickr8k (`min_word_freq = 3`; tokens especiales `<pad>: 0`, `<start>: 1`, `<end>: 2`, `<unk>: 3`). La regularización incluye atención doblemente estocástica (`alpha_c = 1.0`), recorte de gradiente a 5.0 y weight decay de 1e-4. La decodificación usa búsqueda por haz con normalización de longitud (`beam_size = 3`, `length_penalty = 0.7`) y también decodificación voraz. El entrenamiento emplea dos optimizadores Adam separados (decodificador con `lr = 4e-4`, codificador con `lr = 1e-4`), `ReduceLROnPlateau` (factor 0.5, paciencia 2) monitorizando BLEU-4 de validación, y el mejor checkpoint se guardó en la época 13 (BLEU-4 de validación pico: 0.2590). No se documenta el uso de RLHF, DPO ni datos adicionales fuera de Flickr8k.

## Capacidades

- Generación de leyendas en inglés para imágenes fotográficas de escenas cotidianas (image-to-text).
- Visualización de la atención espacial por palabra generada (mapas de calor sobre la rejilla 14x14), útil para interpretabilidad.
- Decodificación mediante búsqueda por haz (`beam_size = 3`) o voraz.
- Funcionamiento en CPU o GPU con PyTorch.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: solo inglés.
- No dispone de modo de razonamiento (etiquetas think), visión de documentos, audio ni otras modalidades más allá de imagen de entrada y texto de salida.

## Casos de uso

- Demostración educativa de atención visual: el modelo permite visualizar qué región de la imagen influye en cada palabra generada, lo que lo hace adecuado para docencia y experimentos de interpretabilidad.
- Benchmark académico sobre Flickr8k: sirve como línea base reproducible para comparar arquitecturas CNN-LSTM frente a transformers multimodales en la tarea de image captioning.
- Generación de leyendas para prototipos de accesibilidad: en una aplicación experimental, podría describir fotografías cotidianas en inglés para usuarios con discapacidad visual, siempre que el dominio de las imágenes se parezca al de Flickr8k.
- Etiquetado automático de imágenes en proyectos de investigación: puede generar descripciones iniciales para conjuntos de fotografías de escenas al aire libre con fines de catalogación o búsqueda textual.
- Análisis de sesgos de dataset: al estar entrenado solo con Flickr8k, es útil para estudiar cómo los sesgos de las leyendas del conjunto (escenas exteriores, acciones) se reflejan en las salidas.
- Integración en demos interactivas con Streamlit: el repositorio del autor incluye una aplicación de demostración que carga el checkpoint y genera leyendas en tiempo real, adecuada para talleres y presentaciones.
- Estudio de mecanismos de atención aditiva: la implementación de Bahdanau con regularización doblemente estocástica permite reproducir experimentos del paper original "Show, Attend and Tell".

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de Flickr8k (1.000 imágenes no vistas, 5 referencias por imagen) con búsqueda por haz (`beam_size = 3`). Los valores no están verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| BLEU-1 | 0.6514 |
| BLEU-2 | 0.4838 |
| BLEU-3 | 0.3457 |
| BLEU-4 | 0.2403 |
| METEOR | 0.4552 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por el tamaño del repositorio (0,2 GB) y la arquitectura ResNet-50 + LSTM de 512 dimensiones, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer; una estimación razonable es inferior a 2 GB en FP32, aunque el dato no está confirmado en la model card.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060, RTX 4090, A100, H100); también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: inferencia directa con PyTorch cargando `best_model.pth` y `vocab.json`; el autor proporciona una demo con Streamlit (`streamlit run app/app.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, este modelo se sitúa en la categoría de sistemas CNN-LSTM con atención para Flickr8k, frente a los cuales no se ofrecen métricas comparativas en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pulak15/flickr8k-cnn-lstm-attention | no disponible | no disponible | MIT | Hugging Face |
| Alternativas CNN-LSTM con atención sobre Flickr8k | no disponible | no disponible | no disponible | no disponible |
| Modelos multimodales modernos de image captioning | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con Flickr8k: 8.000 fotografías de escenas exteriores y acciones, con leyendas en inglés. El rendimiento se degrada en dominios especializados (imagen médica, documentos, diagramas, capturas de pantalla) y en conteo fino de objetos.
- Las salidas pueden reflejar sesgos presentes en las leyendas del dataset (descripciones estereotipadas, vocabulario limitado a 3.513 tokens).
- Riesgo de alucinación: al ser un modelo generativo de leyendas, puede describir objetos o acciones no presentes en la imagen, especialmente fuera del dominio de entrenamiento.
- Limitación de idioma: solo genera texto en inglés; no hay soporte multilingüe.
- Vocabulario cerrado de 3.513 tokens: palabras fuera del vocabulario se mapean a `<unk>`, lo que limita la expresividad.
- Licencia MIT: permite uso comercial, pero el modelo no está pensado para producción y no se ofrecen garantías de robustez.
- No es un modelo de lenguaje ni un asistente conversacional: no admite instrucciones en texto libre ni tool calling.
- Los resultados de benchmark declarados no están verificados de forma independiente (`verified: false`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pulak15/flickr8k-cnn-lstm-attention
- Repositorio de código y demo Streamlit: https://github.com/Pulak5/Image_captioning_using_CNN-LSTM
- Dataset Flickr8k: https://www.kaggle.com/datasets/adityajn105/flickr8k (referencia habitual del dataset; no enlazado en la model card)
