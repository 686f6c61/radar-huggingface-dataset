# Roland-Sankara/yogera-voice-commands

## Resumen
Yogera voice commands es un conjunto de modelos pequenos de clasificacion de audio desarrollados por Roland Sankara, ingeniero de software y IA/ML, para el reconocimiento de palabras clave (keyword spotting) en lenguas africanas. El modelo incluido en este repositorio identifica palabras sueltas de un vocabulario fijo de 16 conceptos en luganda (mas las clases `_unknown_` y `_silence_`), y el repositorio aloja tambien una variante en ingles entrenada sobre Google Speech Commands v0.02.

Tecnicamente se trata de una red convolucional (CNN) pequena construida con Keras 3 que opera sobre espectrogramas STFT de 124 x 129 generados a partir de clips de 1 segundo a 16 kHz mono. El modelo de luganda parte del modelo en ingles mediante transfer learning en dos fases y cuenta con 1.626.898 parametros entrenables, de los cuales el 98,7% residen en la capa `Dense(128)`. Su relevancia actual radica en que cubre un hueco poco atendido: el reconocimiento de voz para lenguas africanas de bajos recursos con un modelo ligero, desplegable en navegador o en dispositivos modestos, y con un dataset propio creado con mas de 60 voluntarios.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CNN sobre espectrograma STFT (Resizing 32x32, Normalization, Conv2D 32, Conv2D 64, MaxPooling, Flatten, Dense 128, Dense 18, dropout) |
| Parametros totales | 1.626.898 parametros entrenables (modelo luganda) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; clip de audio de 1 segundo (16.000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y luganda (lg) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.keras` (Keras 3) |

## Arquitectura y entrenamiento
El pipeline de inferencia toma 1 segundo de audio a 16 kHz mono (16.000 muestras), calcula una transformada de Fourier de corta duracion (STFT con `frame_length=255` y `frame_step=128`) para obtener un espectrograma de 124 x 129, y lo clasifica como si fuera una imagen mediante una CNN pequena: redimensionado a 32x32, normalizacion, dos capas convolucionales (32 y 64 filtros), max pooling, aplanado, una capa densa de 128 unidades y una capa de salida densa de 18 clases (16 palabras de luganda mas `_unknown_` y `_silence_`), con dropout como regularizacion.

El modelo de luganda se entrena mediante transfer learning desde el modelo en ingles (entrenado sobre Google Speech Commands v0.02). La fase 1 congela las capas convolucionales y entrena una nueva capa de salida con tasa de aprendizaje 1e-3; la fase 2 descongela toda la red y ajusta finamente con tasa 1e-4 y early stopping sobre la precision de validacion. El dataset de luganda procede de unas 1.800 grabaciones de mas de 60 voluntarios, recogidas mediante una pagina web publica con consentimiento integrado y sin recoger nombres ni datos de contacto.

## Capacidades
- Clasificacion de palabras clave (keyword spotting) en un vocabulario fijo de 16 palabras de luganda: myufu, njeru, nzirugavu, bbulu, kiragala, kyenvu, kkapa, embwa, ennyonyi, omuti, ennyumba, empologoma, emmeeza, ekikopo, emmere y amazzi.
- Clasificacion adicional de las clases `_unknown_` y `_silence_`.
- Variante en ingles con vocabulario de cinco palabras (cat, dog, bird, tree, house) mas `_unknown_` y `_silence_`.
- Salida de probabilidades por clase; la documentacion indica que las predicciones por debajo del 60% de confianza se tratan como "no reconocido".
- Inferencia en navegador (via Space de Gradio) o en Python con Keras/TensorFlow.
- No soporta transcripcion de frases ni reconocimiento continuo de voz.
- No dispone de tool calling, agentes ni capacidades multimodales mas alla del audio.

## Casos de uso
- Juegos de aprendizaje de idiomas: el modelo clasifica palabras sueltas del vocabulario fijo, lo que permite construir juegos de vocabulario luganda (colores, animales, objetos) con verificacion instantanea de la pronunciacion a nivel de palabra.
- Registro manos libres en comercio: un vendedor de mercado puede dictar palabras clave (productos, cantidades) mediante comandos de una palabra para anotar ventas sin usar teclado.
- Accesibilidad: personas con dificultades para leer o escribir pueden controlar acciones basicas mediante palabras de comando predefinidas.
- Pruebas de pruebas de concepto en reconocimiento de voz para lenguas africanas: el modelo sirve como linea base y punto de partida reproducible (notebooks de Colab incluidos) para investigar keyword spotting en luganda.
- Clasificacion en dispositivos con recursos limitados: el modelo de 1,6 M de parametros y formato `.keras` puede cargarse en entornos de baja capacidad (portatil o edge) para aplicaciones de demo.
- Recogida de datos y evaluacion comunitaria: permite validar nuevas grabaciones de voluntarios en el sitio yogera-voices.rolandsankara.com clasificandolas frente a las clases existentes.
- Integracion en aplicaciones web: mediante `gradio_client` contra el Space project-yogera se puede añadir clasificacion de audio sin descargar el modelo.

## Benchmarks y rendimiento
Unica metrica publicada en la model card:

| Modelo | Precision en voces no vistas | Parametros |
|---|---|---|
| Luganda | 92,7% | 1.626.898 entrenables |

La metrica es precision de clasificacion top-1 (no tasa de error de palabra) medida sobre aproximadamente el 20% de hablantes apartados durante el entrenamiento. No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni datos comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 1,6 M de parametros, la huella de memoria del modelo es pequena (del orden de decenas de MB en precision completa), aunque la model card no proporciona cifras.
- GPU recomendadas: no se especifican; por tamano, el modelo es ejecutable en CPU y en GPUs de consumo general (no se indica modelo concreto como 4090, A100 o H100).
- Cabe en consumer GPU: si, dado el tamano del modelo (1,6 M de parametros); no se detalla VRAM exacta.
- Opciones de despliegue: Keras 3 / TensorFlow en Python, carga directa de `luganda/model.keras` con `keras.saving.load_model`, o inferencia remota via Gradio Space (`gradio_client`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato `.keras` no es compatible con esas herramientas).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de comparaciones publicadas con otros modelos en la informacion proporcionada. Los modelos de la misma categoria (keyword spotting ligero para lenguas con pocos recursos) no aparecen recogidos en la model card, por lo que la comparativa se considera no disponible.

## Limitaciones y advertencias
- Solo reconoce palabras sueltas sobre un vocabulario fijo de 16 clases; no transcribe frases. Para transcripcion habria que ajustar un modelo tipo Whisper.
- Dataset pequeno y joven: mas de 60 voces de luganda, mayoritariamente adultos jovenes grabados con moviles en Uganda; puede haber menor precision con ninos, hablantes mayores o acentos regionales fuertes.
- Espera un clip de aproximadamente 1 segundo con una sola palabra; silencios largos o varias palabras reducen la precision.
- Riesgo de confusion entre palabras poco representadas o con menos grabaciones limpias; la model card indica que las predicciones con confianza inferior al 60% deben ignorarse.
- No apto para uso de alto riesgo (decisiones medicas, legales o financieras) sin mas datos y evaluacion.
- Licencia Apache 2.0: uso comercial permitido con atribucion, aunque la model card no detalla condiciones adicionales sobre datos.
- El modelo de luganda depende de los pesos del modelo en ingles (derivado de Google Speech Commands v0.02, CC BY 4.0), por lo que conviene revisar las condiciones de atribucion de ese dataset.
- Las grabaciones originales no se publican en el repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/Roland-Sankara/yogera-voice-commands
- Space de demostracion: https://huggingface.co/spaces/Roland-Sankara/project-yogera
- Juego: https://yogera.vercel.app
- Recogida de voces (colaboracion): https://yogera-voices.rolandsankara.com
- Notebook de entrenamiento 1: https://colab.research.google.com/drive/1qUG4PAdrk20DPbw9EQ0D28ObXigpbv0a?usp=sharing
- Notebook de entrenamiento 2: https://colab.research.google.com/drive/1Bd8-XlE4tCUAVDkDYhvKLBdmZNQgg1rH?usp=sharing
- Notebook de entrenamiento 3: https://colab.research.google.com/drive/1efuGTLVPDs0CH9TZnJWNvTTlzc8GOUlt?usp=sharing
- Perfil del autor: https://www.linkedin.com/in/roland-sankara-808162192/
- Dataset base en ingles: dataset `google/speech_commands` (Google Speech Commands v0.02, CC BY 4.0)
