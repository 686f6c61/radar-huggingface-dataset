# tarfandoon/paintpath-net-v2

## Resumen

PaintPathNet v2 es un modelo de imagen a imagen desarrollado por Ali Jahani (tarfandoon) orientado a la ensenanza de pintura. No es un modelo generativo de texto ni un difusor de proposito general: es un sistema especializado que, dada una imagen de referencia, descompone el proceso pictorico en seis etapas progresivas (desde el boceto estructural minimo hasta el detalle final con pincelada) y ademas emite una puntuacion estetica de 0 a 10. Con 60,6 millones de parametros, se situa en la gama ligera y puede ejecutarse en hardware de consumo.

Tecnicamente combina un backbone ConvNeXt-Small a resolucion 512x512 con un decodificador U-Net condicionado mediante FiLM (Feature-wise Linear Modulation) y una cabeza adicional de regresion estetica. El modelo fue entrenado sobre 5.609 pinturas de bellas artes curadas (5.049 de entrenamiento y 560 de validacion), con la particularidad de que la cabeza estetica se ajusto contra senales reales de engagement de espectadores (ratio de marcadores/vistas y likes), no contra etiquetas humanas de calidad artistica.

Su relevancia actual reside en el nicho: es una herramienta educativa que convierte una referencia visual en una hoja de ruta practica de pintura por etapas, con licencia Apache 2.0 y un tamano que permite desplegarlo localmente. No obstante, la informacion publica es limitada (132 descargas, 1 like) y la model card no documenta composicion del dataset, regimen de entrenamiento ni evaluacion fuera del conjunto de validacion propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small (backbone) + U-Net con condicionamiento FiLM + cabeza de puntuacion estetica |
| Parametros totales | 60.618.426 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto); resolucion de entrada 512x512 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, ONNX ni int8) |
| Idiomas soportados | no disponible (modelo visual, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo sigue un diseno encoder-decoder para traduccion imagen-a-imagen. El encoder es un ConvNeXt-Small que extrae representaciones a partir de la imagen de entrada a 512x512; el decoder es una U-Net cuyas caracteristicas se modulan mediante capas FiLM, lo que permite condicionar la sintesis de cada etapa pictorica. Sobre esta base se anade una cabeza de regresion que produce una puntuacion estetica continua en el rango 0-10. El modelo genera las seis etapas del proceso de pintura (boceto minimo, lapiz detallado, subpintura sepia, bloqueo de color plano, estructura de sombras y valores, y detalle medio con pincelada) y la puntuacion estetica en una unica pasada.

El entrenamiento se realizo sobre 5.609 pinturas de bellas artes curadas (5.049 de entrenamiento, 560 de validacion). La cabeza estetica se entreno con senales de engagement real de espectadores (ratio bookmarks/views y likes), lo que constituye una innovacion metodologica pero tambien una fuente de sesgo: la "calidad" aprendida refleja popularidad en plataformas, no consenso critico. La model card solo reporta metricas de validacion hasta la epoca 29 (mejor checkpoint): perdida de entrenamiento 0,03622, L1 de validacion 0,01213, PSNR 32,527 dB, LPIPS 0,05504 y MAE estetico de 1,466 sobre 10. No se documentan el numero de tokens (no aplica), la composicion detallada del dataset, el uso de RLHF/DPO ni tecnicas como decodificacion especulativa.

## Capacidades

- Generacion de seis etapas pictoricas progresivas a partir de una imagen de referencia, en resolucion 512x512.
- Produccion de bocetos estructurales minimos y sketches detallados a lapiz.
- Generacion de subpinturas monocromas en sepia y bloqueos de color plano.
- Sintesis de estructura de sombras y valores tridimensionales.
- Renderizado de detalle medio con pincelada pictorica.
- Puntuacion estetica automatica en escala 0-10 (cabeza de regresion).
- Procesamiento de imagen a imagen en una unica pasada (no autoregresivo, no texto).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: carece de componente linguistico.
- Sin capacidades multilingues, de vision general, audio ni modo thinking.

## Casos de uso

- Ensenanza de pintura por etapas: dado un cuadro de referencia, el modelo genera la secuencia de seis pasos que un alumno puede seguir para reproducirlo, lo que lo hace adecuado para cursos y talleres de iniciacion.
- Generacion de material didactico: un profesor puede producir hojas de ejercicios con bocetos progresivos a partir de obras de dominio publico, reduciendo el trabajo manual de preparacion.
- Evaluacion estetica automatizada: la cabeza de puntuacion 0-10 permite filtrar o priorizar imagenes en galerias y portfolios con un criterio aprendido de engagement real.
- Previsualizacion de procesos artisticos: estudios y editoriales pueden mostrar como se construye una obra paso a paso en articulos o redes sociales.
- Herramienta de practica personal: un aficionado sube una foto o cuadro y obtiene una guia visual de seis etapas para pintarlo, con hardware de consumo.
- Prototipado en aplicaciones educativas: con 60,6 M de parametros y licencia Apache 2.0, puede integrarse en apps moviles o web de dibujo sin coste de licencia y con latencia baja en GPU de gama media.
- Investigacion en estetica computacional: la senal de entrenamiento basada en engagement permite estudiar la relacion entre metricas de popularidad y percepcion artistica.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de validacion del propio autor sobre 560 pinturas no vistas (mejor epoca 29):

| Metrica | Valor (epoca 29) |
|---|---|
| Perdida de entrenamiento | 0,03622 |
| L1 de validacion | 0,01213 |
| PSNR de validacion | 32,527 dB |
| LPIPS de validacion | 0,05504 |
| MAE estetico (0-10) | 1,466 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 60,6 M de parametros; en fp32 ocupa aproximadamente 242 MB de pesos y en fp16 unos 121 MB. Con activaciones a 512x512, la inferencia cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son mas que suficientes. Tambien puede ejecutarse en CPU con latencia mayor.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas de escritorio y en muchas integradas con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo (libreria declarada), exportacion a ONNX o TorchScript para produccion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano y la resolucion, se espera del orden de decenas de milisegundos por imagen en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaintPathNet v2 | 60,6 M | 512x512 | Imagen a imagen por etapas + score estetico | Apache 2.0 | Hugging Face |
| Pix2Pix (referencia clasica) | ~50 M (varia) | 256x256 tipico | Imagen a imagen generica | BSD (implementacion) | Multiples repos |
| ControlNet (SD) | ~360 M (adaptador) | 512x512+ | Control de difusion | Apache 2.0 / otras | Hugging Face |
| NIMA (evaluacion estetica) | ~10-50 M | variable | Puntuacion estetica | Investigacion | Multiples repos |

La comparativa es aproximada: no hay benchmarks comunes publicados que permitan una comparacion cuantitativa directa. PaintPathNet v2 se distingue por su especializacion en el proceso pictorico por etapas y por combinar generacion y evaluacion estetica en un solo modelo ligero.

## Limitaciones y advertencias

- Sesgo estetico: la cabeza de puntuacion se entreno con senales de engagement (bookmarks/vistas, likes), por lo que favorece lo popular en plataformas y puede penalizar estilos minoritarios o academicos.
- Dataset limitado: 5.609 pinturas es un corpus pequeno; la generalizacion a estilos, culturas o tecnicas no representadas (p. ej. arte no occidental o contemporaneo experimental) es incierta.
- Riesgo de alucinacion visual: al ser un modelo de imagen a imagen, puede inventar detalles, texturas o estructuras no presentes en la referencia, especialmente en las etapas finales.
- Resolucion fija: la entrada y salida se limitan a 512x512; no se documenta soporte para otras resoluciones o relaciones de aspecto.
- Sin capacidades de texto ni agentes: no debe usarse para tareas linguisticas, tool calling o razonamiento multi-paso.
- Idiomas: no aplica, pero la documentacion y los metadatos estan solo en ingles.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no obstante, el autor no ofrece garantias ni soporte, y la madurez del modelo (132 descargas, 1 like, sin evaluacion externa) desaconseja usarlo en produccion critica sin validacion propia.
- Caveat de produccion: no hay informacion sobre robustez ante entradas fuera de distribucion, ni sobre el coste computacional real en despliegues a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/tarfandoon/paintpath-net-v2
- Sitio del autor: https://jahaniwww.com
- Canal de Telegram del autor: https://t.me/tarfandoonchannel
