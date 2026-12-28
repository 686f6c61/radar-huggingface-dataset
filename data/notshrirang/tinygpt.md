# NotShrirang/tinygpt

## Resumen

TinyGPT es un modelo de lenguaje generativo de tipo GPT decoder-only con 50 millones de parametros, desarrollado por el usuario NotShrirang y entrenado sobre el conjunto de datos TinyStories (roneneldan/TinyStories). Su proposito es generar historias cortas coherentes en ingles a partir de un prompt simple, sirviendo como implementacion ligera y didactica de un transformer autoregresivo.

El modelo emplea una arquitectura estandar de transformer con 8 bloques, 8 cabezas de atencion, dimension de embedding de 512 y una ventana de contexto de 512 tokens, junto con un vocabulario de 50.304 tokens. Su reducido tamano permite ejecutarlo en hardware muy modesto, lo que lo hace util para experimentacion, prototipado y despliegue educativo en entornos con recursos limitados.

Es relevante ahora como ejemplo reproducible de entrenamiento y despliegue de un modelo de lenguaje pequeno (SLM) con licencia MIT, pesos exportados a ONNX y una aplicacion de demostracion en Streamlit, lo que facilita su inspeccion y reutilizacion por parte de desarrolladores e investigadores interesados en modelos compactos para generacion de texto narrativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT) con atencion por autoatencion |
| Parametros totales | 50 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos exportados a ONNX; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (tag del repositorio); no se especifican otros formatos como safetensors o GGUF |

Otros detalles arquitectonicos declarados por el autor: 8 bloques de transformer, 8 cabezas de atencion, dimension de embedding de 512 y vocabulario de 50.304 tokens. El tamano del repositorio es de 6,7 GB.

## Arquitectura y entrenamiento

TinyGPT sigue una arquitectura de transformer decoder-only estandar basada en autoatencion, con 8 bloques de transformer, 8 cabezas de atencion, dimension de embedding de 512 y un vocabulario de 50.304 tokens. El modelo fue entrenado en PyTorch sobre el dataset TinyStories, una coleccion de narraciones cortas disenada para entrenar modelos de lenguaje pequenos en la generacion de historias coherentes.

El proceso de entrenamiento descrito por el autor comprende la tokenizacion del texto de entrada, la creacion de ventanas deslizantes de tamano de bloque fijo, el entrenamiento con funcion de perdida de entropia cruzada y la aplicacion de un esquema de learning rate con warmup y decaimiento coseno. No se detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. En inferencia, el modelo emplea escalado de temperatura, muestreo top-k y top-p, y generacion token a token.

## Capacidades

- Generacion de texto narrativo en ingles: historias cortas y coherentes a partir de un prompt.
- Continuacion de texto autoregresiva con ventana de contexto de 512 tokens.
- Generacion token a token con control de aleatoriedad mediante temperatura, top-k y top-p.
- Capacidades multilingues: no disponibles; el modelo esta entrenado y etiquetado unicamente para ingles.
- Razonamiento avanzado, matematicas, codigo, vision, audio, tool calling o function calling: no disponibles o no documentados en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Prototipado educativo de modelos de lenguaje: permite estudiar el ciclo completo de tokenizacion, entrenamiento y generacion en un transformer pequeno con solo 50 millones de parametros, adecuado para docencia y aprendizaje.
- Generacion automatica de cuentos infantiles breves: el modelo produce narraciones sencillas y coherentes en ingles a partir de prompts como "One day, a dragon", aprovechando su entrenamiento especifico en TinyStories.
- Demostraciones interactivas en la web: la aplicacion Streamlit incluida permite desplegar una interfaz de generacion de texto sin infraestructura GPU significativa, util para presentaciones y talleres.
- Integracion en pipelines de generacion de datos sinteticos de texto simple: al ser ligero y con licencia MIT, puede usarse para crear corpus de historias cortas para pruebas o experimentos de investigacion.
- Experimentacion con cuantizacion y despliegue en entornos de bajos recursos: con 50 millones de parametros, el modelo puede ejecutarse en CPU o en GPUs de consumo, lo que facilita pruebas de formatos ONNX y optimizaciones de inferencia.
- Evaluacion comparativa de tecnicas de decodificacion: su tamano reducido permite realizar barridos de temperatura, top-k y top-p con bajo coste computacional para analizar el efecto en la calidad del texto generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra oficial. Con 50 millones de parametros, el modelo en precision completa (FP32) ocupa aproximadamente 200 MB de pesos, y en FP16 alrededor de 100 MB; a ello se suma el coste de activaciones y estado de la KV cache para 512 tokens de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada; por su tamano, cualquier GPU moderna con al menos unos pocos GB de VRAM es suficiente.
- Cabida en GPU de consumo: si, cabe holgadamente en GPUs de consumo (por ejemplo, tarjetas de gama de entrada con 4-8 GB de VRAM) e incluso en CPU.
- Opciones de despliegue: el repositorio incluye una aplicacion Streamlit y pesos en formato ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyGPT (NotShrirang) | 50M | 512 tokens | TinyStories | MIT | Hugging Face y repositorio GitHub |
| Modelos TinyStories de referencia | No disponible en la informacion | No disponible en la informacion | TinyStories | No disponible en la informacion | No disponible en la informacion |
| Otros SLM comparables | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos comparativos de rendimiento con modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y textos repetitivos: los ejemplos de salida del autor muestran repeticiones internas ("behind the tree, and behind the tree"), tipicas de modelos muy pequenos entrenados con ventanas cortas.
- Limitacion de idioma: el modelo esta entrenado y etiquetado unicamente en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Ventana de contexto muy reducida (512 tokens), insuficiente para tareas que requieran contexto largo o conversaciones multi-turno extensas.
- Capacidades limitadas a generacion de texto narrativo simple; no soporta razonamiento complejo, codigo, matematicas, vision ni tool calling de forma documentada.
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre TinyStories puede heredar los sesgos y patrones del dataset y del autor original.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar el archivo LICENSE del repositorio.
- Repositorio con 0 descargas y escasa validacion externa: no hay evidencia publica de evaluaciones independientes ni de uso en produccion.
- Tamano del repositorio de 6,7 GB: desproporcionado respecto al tamano del modelo, lo que puede indicar artefactos adicionales en el repositorio que conviene revisar antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotShrirang/tinygpt
- Repositorio GitHub: https://github.com/NotShrirang/tinygpt
- Aplicacion Streamlit: https://tinygpt.streamlit.app/
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Imagen de curva de perdida (GitHub): https://github.com/user-attachments/assets/fd318849-d83b-4e44-aa3e-3119897cd4ae
