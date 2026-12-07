# Pulak15/flickr8k-cnn-lstm-attention

## Resumen

flickr8k-cnn-lstm-attention es un modelo de generacion de descripciones de imagenes (image captioning) desarrollado por el usuario Pulak15. Implementa la arquitectura clasica "Show, Attend and Tell", combinando un codificador visual ResNet-50 preentrenado con un decodificador LSTM que incorpora atencion aditiva de Bahdanau sobre una rejilla espacial de 196 regiones. El modelo se entrena de extremo a extremo sobre el conjunto de datos Flickr8k y genera leyendas en ingles.

El modelo resuelve la tarea image-to-text: dada una fotografia, produce una frase descriptiva en ingles. No es un modelo de lenguaje generativo general ni un modelo multimodal conversacional, sino un sistema especializado y acotado a la descripcion de escenas fotograficas cotidianas. Su relevancia es fundamentalmente educativa y de investigacion: sirve como referencia reproducible de una arquitectura de atencion visual clasica y permite experimentos de interpretabilidad sobre los mapas de atencion.

Con aproximadamente 3.513 tokens de vocabulario, un decodificador LSTM de 512 dimensiones y un codificador ResNet-50, el modelo es ligero y desplegable en hardware modesto. Su licencia MIT facilita su reutilizacion, aunque su alcance practico queda limitado por el dominio de entrenamiento y el idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN-LSTM con atencion aditiva de Bahdanau (codificador ResNet-50 + decodificador LSTMCell) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (decodificador secuencial con beam search, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision original) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth) y vocabulario en JSON (vocab.json) |

## Arquitectura y entrenamiento

El codificador visual es una ResNet-50 preentrenada cuyo output de `conv5_x` se agrupa mediante `AdaptiveAvgPool2d((14, 14))`, produciendo una rejilla espacial de `(B, 196, 2048)`. La capa `layer4` se afina a partir de la epoca 10. Sobre esa rejilla, un mecanismo de atencion aditiva de Bahdanau con `attention_dim = 512` calcula pesos espaciales de 196 dimensiones en cada paso de decodificacion. El decodificador es un `LSTMCell` con `embed_dim = 512`, `decoder_dim = 512` y `dropout = 0.5`, inicializado a partir de la media de las caracteristicas espaciales del codificador.

El vocabulario consta de 3.513 tokens construidos estrictamente sobre el split de entrenamiento de Flickr8k (`min_word_freq = 3`, con tokens especiales `<pad>`, `<start>`, `<end>` y `<unk>`). La regularizacion incluye atencion estocastica doble (`alpha_c = 1.0`), recorte de gradiente (`5.0`) y weight decay (`1e-4`). La decodificacion emplea beam search normalizado por longitud (`k = 3`, penalizacion `alpha = 0.7`) y decodificacion greedy. El entrenamiento usa optimizadores Adam separados para decodificador (`lr = 4e-4`) y codificador (`lr = 1e-4`), con `ReduceLROnPlateau` (`factor = 0.5`, `patience = 2`) monitorizando BLEU-4 de validacion. El mejor checkpoint se guardo en la epoca 13, con un BLEU-4 de validacion pico de 0.2590.

## Capacidades

- Generacion de descripciones de imagenes en ingles a partir de fotografias de escenas cotidianas.
- Atencion visual interpretable: produce mapas de atencion palabra por palabra sobre las 196 regiones espaciales, utiles para experimentos de grounding visual.
- Decodificacion configurable: beam search (`k = 3`) y greedy.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision adicional, audio ni otras modalidades.
- Capacidad multilingue limitada al ingles; no hay soporte de otros idiomas.

## Casos de uso

- Demostracion educativa de arquitecturas de atencion visual: el modelo sirve para ilustrar en clase o talleres como funciona la atencion aditiva de Bahdanau sobre una rejilla espacial, con mapas de atencion exportables.
- Experimentos de interpretabilidad: investigadores pueden analizar los pesos de atencion por palabra para estudiar el alineamiento entre regiones de la imagen y terminos generados.
- Benchmark academico de referencia: util como linea base reproducible (BLEU y METEOR sobre Flickr8k) para comparar nuevas propuestas de captioning en el mismo split.
- Prototipado rapido de descripcion de imagenes: en proyectos de demostracion donde se necesita generar leyendas en ingles para fotografias de escenas al aire libre sin depender de modelos grandes.
- Generacion de metadatos para catalogos fotograficos de dominio general: etiquetado automatico de imagenes de actividades y escenas cotidianas para busqueda o indexacion basica.
- Demo interactiva con Streamlit: el repositorio incluye una aplicacion que permite subir imagenes y visualizar la leyenda generada, adecuada para portafolios y presentaciones.

## Benchmarks y rendimiento

Evaluado sobre las 1.000 imagenes de test no vistas de Flickr8k (5 referencias por imagen) con beam search (`beam_size = 3`). Datos declarados por el autor, no verificados:

| Metrica | Valor |
|---|---|
| BLEU-1 | 0.6514 |
| BLEU-2 | 0.4838 |
| BLEU-3 | 0.3457 |
| BLEU-4 | 0.2403 |
| METEOR | 0.4552 |

## Requisitos de hardware

- VRAM estimada para inferencia: moderada; el codificador ResNet-50 y el decodificador LSTM de 512 dimensiones caben holgadamente en GPUs de consumo, aunque no se publica una cifra exacta.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente en la practica; A100, H100 o RTX 4090 no son necesarias.
- Cabe en GPU de consumo: si, incluidas GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: inferencia directa con PyTorch mediante el repositorio del autor y demo Streamlit; no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI (el formato .pth no es compatible con esos runners).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flickr8k-cnn-lstm-attention | no disponible | no disponible | CNN-LSTM + atencion Bahdanau | MIT | Hugging Face + GitHub |
| Show, Attend and Tell (referencia original) | no disponible | no disponible | CNN + atencion (paper) | no disponible | Implementaciones de terceros |
| Modelos de captioning basados en transformers (p. ej. BLIP) | no disponible | no disponible | Transformer multimodal | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con Flickr8k: 8.000 fotografias de escenas al aire libre y acciones, con leyendas en ingles; el rendimiento cae en dominios especializados como imagen medica, documentos, diagramas o capturas de pantalla.
- Dificultad con conteo fino de objetos y descripciones detalladas.
- Las salidas pueden reflejar sesgos presentes en las leyendas de Flickr8k.
- Solo genera texto en ingles; no soporta otros idiomas.
- Riesgo de alucinacion: puede describir objetos o acciones no presentes en la imagen, especialmente fuera del dominio de entrenamiento.
- Vocabulario cerrado de 3.513 tokens: palabras fuera de el se mapean a `<unk>`, lo que limita la expresividad.
- Uso previsto educativo, academico y de interpretabilidad; no recomendado como sistema de produccion en dominios criticos sin validacion adicional.
- Licencia MIT: permite uso comercial, pero sin garantias del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Pulak15/flickr8k-cnn-lstm-attention
- Repositorio GitHub (codigo fuente y demo Streamlit): https://github.com/Pulak5/Image_captioning_using_CNN-LSTM
- Paper de referencia de la arquitectura (Show, Attend and Tell): no disponible en la informacion proporcionada
- Dataset Flickr8k: no disponible enlace directo en la informacion proporcionada
