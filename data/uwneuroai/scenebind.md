# uwneuroai/SceneBind

## Resumen

SceneBind es un modelo de representación multimodal desarrollado por el laboratorio uwneuroai (Universidad de Washington, área de neurociencia e IA) que codifica audio binaural, imágenes y texto en un espacio semántico compartido mediante embeddings globales y "slots" de objeto. No es un modelo generativo: es un encoder de extracción de características orientado a comprensión de escena, recuperación (retrieval) y localización espacial audio-visual (grounding). Resuelve el problema de vincular sonido, imagen y lenguaje con información espacial, algo que los modelos audio-visuales convencionales no abordan de forma nativa.

La arquitectura combina los encoders base SigLIP2 (imagen y texto, vía OpenCLIP) y M2D-CLAP (audio), sobre los que se añaden capas entrenadas de SceneBind y una proyección de alineamiento. El modelo procesa ventanas de audio estéreo de dos segundos, un frame de imagen y texto de objetos, y predice direcciones y distancias como bins discretos. Se publica en cuatro variantes (10 y 50 slots, para grounding y retrieval).

Es relevante ahora porque ofrece checkpoints abiertos (licencia BSD-3-Clause para el código de SceneBind) para tareas de localización audio-visual y evaluación de contenido generado, con un conjunto de datos asociado (SceneBind-data) y guías de reproducción de resultados. Su utilidad práctica está en pipelines de análisis de vídeo/audio, robótica perceptiva y evaluación multimodal, no en generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder multimodal (SigLIP2 para imagen/texto + M2D-CLAP para audio) con capas SceneBind y proyección de alineamiento |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 2 s; rama semántica de audio de 10 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause (repo del modelo); runtime M2D sujeto a licencia de evaluación de NTT |
| Formato de pesos | PyTorch (`latest.pt` + `config.json` por variante); requiere pesos base M2D-CLAP y snapshot SigLIP2 |

## Arquitectura y entrenamiento

SceneBind es un sistema de encoders acoplados. La rama visual y textual usa el encoder SigLIP2 de OpenCLIP (fijado en una revisión concreta), y la rama de audio usa M2D-CLAP (checkpoint `m2d_clap_vit_base-80x1001p16x16p16kpBpTI-2025`, `checkpoint-30.pth`). Sobre estas representaciones se apilan capas entrenadas de SceneBind más una proyección de alineamiento que produce un embedding global de escena y un conjunto de slots de objeto (10 o 50 según variante). La inferencia combina los pesos base y los entrenados con verificación estricta del hash del fichero base.

El modelo consume audio estéreo binaural de dos segundos, un frame RGB y texto de objetos (con cláusulas), y predice direcciones y distancias discretizadas en bins. El entrenamiento completo se documenta en el paper (arXiv 2607.15265) y el flujo de reproducción está en `docs/REPRODUCE.md`, que fija revisión de checkpoint y entorno para las tablas de Binaural, Sphere360 y Ego-AV-Loc. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá del conjunto publicado SceneBind-data.

## Capacidades

- Extracción de embeddings globales de escena a partir de audio binaural, imagen y texto.
- Representación por slots de objeto (10 o 50) para grounding de objetos y espacial.
- Localización audio-visual: `localize_av` devuelve máscara de región sonora y mapa de calor.
- Predicción de dirección y distancia como bins espaciales.
- Retrieval multimodal (audio-imagen-texto) y scoring de contenido generado.
- Codificación de texto con cláusulas para consultas de objetos.
- Rama semántica de audio de diez segundos (`encode_audiocaps`).
- Preparación de vídeo mediante FFmpeg/ffprobe para puntuación de clips.
- No soporta generación de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Localización de fuentes sonoras en vídeo: dado un clip estéreo y un frame, `localize_av` genera la máscara de la región que emite el sonido, útil para análisis de escenas y postproducción.
- Búsqueda audio-visual: indexar escenas con embeddings globales y recuperar fragmentos por consulta de texto ("campanas de iglesia") o por audio, usando la variante `retrieval_ft`.
- Evaluación de contenido generado: la variante de retrieval puntúa la coherencia audio-imagen de vídeos sintéticos comparando embeddings de escena.
- Análisis de datasets de egocentría: el checkpoint `ground_50slot` está preparado para Ego-AV-Loc, permitiendo anotar regiones sonoras en grabaciones en primera persona.
- Robótica perceptiva: estimar dirección y distancia de eventos sonoros respecto a la cámara para guiar la atención de un agente.
- Anotación semiautomática de datasets: generar slots de objeto y etiquetas espaciales para acelerar el etiquetado de corpus audio-visuales.
- Investigación en cognición audio-visual: usar los slots como representación interpretable para estudiar atención conjunta sonido-visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona tablas de referencia (Binaural Table 1, Sphere360 hard pool, Ego-AV-Loc) reproducibles mediante `docs/REPRODUCE.md`, pero no incluye sus cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 1,8 GB y combina SigLIP2 más M2D-CLAP, por lo que se recomienda al menos 8-16 GB para comodidad en GPU.
- GPU recomendadas: cualquier GPU CUDA moderna; A100/H100 para lotes grandes, RTX 4090 para uso individual.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3090/4090 y modelos con 12 GB o más; no confirmado para 8 GB.
- Opciones de despliegue: API Python propia de SceneBind sobre PyTorch y torchaudio; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto de audio | Slots/objetos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SceneBind | Encoder audio-visual-texto | 2 s (10 s rama semántica) | 10 / 50 | BSD-3-Clause (runtime M2D con licencia NTT) | Hugging Face + GitHub |
| ImageBind | Encoder multimodal | no aplica (audio no binaural) | no | CC BY-NC-SA (no comercial) | Abierto |
| CLAP (LAION) | Encoder audio-texto | variable | no | MIT/Apache según variante | Abierto |
| M2D-CLAP | Encoder audio-visual | variable | no | Licencia de evaluación NTT | Restringido |

La comparación cuantitativa de rendimiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo embeddings y predicciones espaciales.
- Requiere pesos base externos (M2D-CLAP y SigLIP2) con verificación de hash; el runtime M2D está sujeto a la licencia de evaluación de NTT, lo que condiciona el uso comercial.
- La evaluación asume un orden de canales de audio, convenciones de vista y preprocesado concretos; desviarse de ellos degrada los resultados.
- Ventana de audio corta (2 s) y un único frame de imagen: no modela secuencias largas de forma nativa.
- Riesgo de error en la predicción de bins de dirección y distancia fuera de la distribución de entrenamiento.
- Sesgos no documentados en la información disponible; al depender de SigLIP2 y M2D-CLAP hereda los sesgos de esos corpus.
- Idiomas soportados no especificados; el texto se procesa mediante el encoder SigLIP2.
- Sin datos publicados de benchmarks en esta ficha; validar antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/uwneuroai/SceneBind
- Paper: https://arxiv.org/abs/2607.15265
- Paper secundario: https://arxiv.org/abs/2503.22104
- Proyecto: https://scenebind.github.io/
- Código: https://github.com/shlizee/SceneBind
- Dataset: https://huggingface.co/datasets/uwneuroai/SceneBind-data
- Demo: https://huggingface.co/spaces/lasiafei/SceneBind-Demo
- Runtime M2D: https://github.com/nttcslab/m2d/tree/3d0c4de9447c404a8d3f9f37e04f53bc902e09b3
- Guía de reproducción: https://github.com/shlizee/SceneBind/blob/main/docs/REPRODUCE.md
- Guía técnica: https://github.com/shlizee/SceneBind/blob/main/docs/TECHNICAL.md
