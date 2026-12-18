# utkucoban/PicoFaces

## Resumen

PicoFaces es un generador de caras sinteticas de 64x64 pixeles en color desarrollado por el usuario utkucoban. Su rasgo diferencial es el tamano extremadamente reducido del modelo: 9.040 parametros almacenados en 9.551 bytes, lo que lo convierte en un ejercicio de minima expresion para generacion incondicional de imagenes. No es un transformer ni una GAN, sino una combinacion de eigenfaces para la fase de boceto y un automata celular neuronal (neural cellular automaton, NCA) para el crecimiento hasta la resolucion final.

El modelo se entrena sobre FFHQ y genera rostros de personas inexistentes sin condicionamiento de entrada. Su relevancia actual es mas conceptual que practica: demuestra que es posible sintetizar caras reconocibles con menos de 10 KB de pesos, empleando solo NumPy para la inferencia y sin necesidad de GPU. Es un objeto de estudio interesante para investigacion en modelos ultrapequenos, automatas celulares y compresion extrema de redes generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: mezcla lineal de eigenfaces + neural cellular automaton (NCA) |
| Parametros totales | 9.040 (3.200 en eigenfaces y escalas, 5.840 en la red de crecimiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica, modelo de imagen) |
| Tipos de cuantizacion | int8 con escala fp16 por fila |
| Idiomas soportados | no disponible (no aplica, generacion de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repo ocupa 0.0 GB; la model card menciona almacenamiento int8 con escala fp16 por fila) |

## Arquitectura y entrenamiento

La generacion se divide en dos fases. En la fase de boceto, un codigo aleatorio de 32 numeros combina 32 eigenfaces en una cara de 8x8 pixeles. Cada eigenface es simetrica o antisimetrica respecto al eje vertical, de modo que solo se almacena su mitad izquierda, lo que reduce el coste de almacenamiento. En la fase de crecimiento, un automata celular neuronal expande el boceto hasta 64x64. Cada pixel actua como una celula con 3 canales de color y 12 canales ocultos; en cada paso, la celula lee su vecindad 3x3 (valores y gradientes de Sobel de sus propios canales y del boceto), su posicion y el tamano actual de la rejilla. Una red de 57 -> 80 -> 15 neuronas produce la actualizacion.

El crecimiento dura 12 pasos y la rejilla duplica su tamano en cuatro ocasiones: 8 -> 16 -> 32 -> 64. Tras cada paso, el color medio de cada bloque se ajusta ligeramente hacia el boceto original para mantener la coherencia global. Una unica red de crecimiento opera en todos los tamanos. Los datos de entrenamiento proceden de FFHQ; no se especifica en la informacion disponible el numero de imagenes, el numero de pasos de entrenamiento ni si hubo tecnicas de refinamiento como RLHF o DPO (no aplicables en generacion incondicional de imagen). El codigo de entrenamiento esta publicado en la carpeta `training` del repositorio.

## Capacidades

- Generacion incondicional de caras sinteticas de 64x64 pixeles en color.
- Sintesis de rostros de personas inexistentes a partir de una semilla numerica.
- Inferencia en CPU con NumPy puro, sin dependencias de GPU ni frameworks de deep learning.
- Reproducibilidad determinista mediante semilla (`seed`).
- Generacion por lotes (`n` caras por llamada).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplica).
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Investigacion en modelos ultrapequenos: sirve como referencia para estudiar los limites de compresion de redes generativas, con 9.040 parametros en menos de 10 KB.
- Educacion y divulgacion: permite explicar en un cuaderno o en una demo de navegador como funcionan los automatas celulares neuronales y las eigenfaces sin requerir infraestructura de GPU.
- Generacion de avatares placeholder en entornos con recursos minimos: al ejecutarse en CPU con NumPy, puede integrarse en scripts ligeros que necesiten caras anonimas para pruebas o maquetas.
- Prototipado de pipelines de datos sinteticos: util para generar rapidamente un conjunto pequeno de caras de baja resolucion en tareas de aumento de datos o validacion de codigo de vision.
- Demostraciones web sin backend pesado: el codigo de inferencia cabe en un archivo `picofaces.py` y puede portarse a JavaScript o WebAssembly para ejecutarse en el navegador.
- Benchmarking de tecnicas de entrenamiento: al publicarse el codigo de entrenamiento, sirve para comparar variantes de NCA, funciones de perdida o esquemas de cuantizacion en un modelo de coste trivial.
- Pruebas de robustez y sesgo en generacion facial: su baja resolucion y simplicidad lo hacen adecuado para analizar sesgos heredados de FFHQ en un entorno controlado y de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo ocupa 9.551 bytes y la inferencia se ejecuta en CPU con NumPy.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna.
- Cabe en GPU consumer: si, en cualquiera, aunque no es necesario.
- Opciones de despliegue: script Python con NumPy y Pillow (`pip install numpy pillow`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de la red (57 -> 80 -> 15) y las 12 iteraciones sobre rejillas de hasta 64x64, se espera una ejecucion del orden de milisegundos a decimas de segundo en CPU, pero no se aporta una cifra oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PicoFaces | 9.040 | 64x64, generacion incondicional | sin benchmarks publicados | apache-2.0 | Hugging Face, codigo de inferencia y entrenamiento |
| StyleGAN2 (FFHQ) | decenas de millones | 1024x1024, condicionable | FID publicado en su paper | licencia propia (NVIDIA) | disponible |
| DDPM / diffusion para caras | cientos de millones | 64x64 a 256x256 | FID publicado en su paper | variable segun implementacion | disponible |
| Eigenfaces clasico (PCA) | ~3.200 | baja resolucion, reconstruccion | no aplica como generador | dominio publico / variable | disponible |

La comparativa con StyleGAN2 y modelos de difusion no es directa en calidad visual: PicoFaces opera en un regimen de parametros tres o cuatro ordenes de magnitud inferior. Frente a las eigenfaces clasicas, anade la fase de crecimiento NCA que permite pasar de 8x8 a 64x64 con coherencia local. No se dispone de datos cuantitativos de FID ni de comparativas oficiales en la informacion proporcionada.

## Limitaciones y advertencias

- Resolucion muy baja (64x64), insuficiente para la mayoria de aplicaciones de produccion que requieran rostros detallados.
- Generacion incondicional: no acepta prompts, atributos ni imagenes de referencia.
- Sesgos heredados de FFHQ (distribucion demografica del dataset), no cuantificados en la model card.
- Riesgo de alucinacion visual: al ser un generador, puede producir artefactos o caras poco realistas; no hay evaluacion publicada de fidelidad.
- La model card no documenta el numero de imagenes de entrenamiento, la duracion del entrenamiento ni metricas de calidad.
- El repositorio ocupa 0.0 GB segun Hugging Face, lo que sugiere que los pesos pueden no estar subidos en formato estandar; conviene verificar la disponibilidad real de los archivos antes de integrarlo.
- La licencia apache-2.0 permite uso comercial, pero el entrenamiento sobre FFHQ puede arrastrar restricciones derivadas de las condiciones de uso del dataset original; conviene revisarlas antes de un despliegue comercial.
- No apta para identificacion biomedica ni para generar imagenes que puedan confundirse con personas reales sin las salvaguardas correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/utkucoban/PicoFaces
- Codigo de inferencia: `picofaces.py` incluido en el repositorio de Hugging Face
- Codigo de entrenamiento: carpeta `training` del repositorio de Hugging Face
- Demo web: mencionada en la model card como demo que aplica filtros de visualizacion y selecciona la cara mas simetrica de 8; no se proporciona URL en la informacion disponible
- Paper, blog o repositorio adicional: no disponible
