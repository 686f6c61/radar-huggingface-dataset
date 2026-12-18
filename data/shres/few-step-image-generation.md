# shres/few-step-image-generation

## Resumen

`shres/few-step-image-generation` es un repositorio de checkpoints de un proyecto academico (AI7102) dedicado a la generacion de imagenes condicional por clase en resolucion 64x64 sobre el dataset Pokemon. No se trata de un modelo de lenguaje, sino de un conjunto de pesos entrenados con tecnicas de flow matching y distillation few-step (1, 2 y 4 evaluaciones de funcion, NFE) orientadas a reducir el coste de inferencia frente a los modelos de difusion tradicionales de decenas o cientos de pasos.

El repositorio incluye varios estudiantes destilados (Reflow-Shortcut, Reflow-Pretrained y Reflow-Scratch) junto con sus profesores (un small flow teacher entrenado desde cero sobre 12 millones de imagenes). Todo el codigo de carga, muestreo y evaluacion vive en el repositorio de GitHub asociado, y los pesos se distribuyen en formato `.pt` (PyTorch state dict) bajo licencia MIT.

Su relevancia actual es limitada fuera del ambito academico: se trata de un experimento reproducible de few-step generation con 0 descargas y 0 likes, sin pipeline declarado en Hugging Face, pensado para estudiar el compromiso entre numero de pasos y calidad de muestreo en dominios pequenos y controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (modelo generativo continuo, tipo difusion), condicional por clase |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch `.pt`) |
| Idiomas soportados | no disponible (no aplica; generacion de imagen) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, state dict con pesos EMA en formato student compartido) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de flow matching condicional por clase para imagenes de 64x64 del dataset Pokemon. El repositorio contiene tres variantes de estudiante destilado: Reflow-Shortcut (propuesta del proyecto, evaluada a 1, 2 y 4 NFE), Reflow-Pretrained (entrenada con 16,8 mil pares generados por el profesor) y Reflow-Scratch (entrenada desde cero, con checkpoints en 9.500, 7.500 y 6.000 pasos seleccionados como mejores a 1, 2 y 4 NFE). Ademas se incluye una ablacion, Reflow-Scratch inicializada desde su profesor, y dos checkpoints del profesor (small flow teacher) tras 8 y 12 millones de imagenes.

El profesor fue entrenado desde cero sobre 12 millones de imagenes, y la version tras 8 millones se uso para generar los pares de destilacion de Reflow-Scratch. No se especifican en la informacion disponible el numero de parametros, la composicion exacta del dataset, ni si hubo tecnicas adicionales como EMA (aunque se menciona que los pesos en el repo son EMA). La innovacion principal es la reduccion del numero de pasos de muestreo a 1, 2 o 4 NFE mediante reflow y shortcut distillation.

## Capacidades

- Generacion de imagenes 64x64 condicional por clase en el dominio Pokemon.
- Muestreo few-step: 1, 2 o 4 evaluaciones de funcion (NFE) segun el checkpoint.
- Carga y muestreo programatico mediante `src.student.load_student(path)` y `src.student.flow_sample`.
- Scripts de descarga (`scripts/download_checkpoints.py`) y demo (`demo.py`) incluidos en el repositorio de GitHub.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplica).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion academica sobre destilacion few-step: permite reproducir experimentos de reflow y shortcut distillation con un profesor y varios estudiantes, comparando calidad a 1, 2 y 4 NFE.
- Estudio del compromiso calidad-coste en flow matching: util para medir como degrada la calidad al reducir pasos de muestreo en un dominio controlado de 64x64.
- Generacion rapida de sprites Pokemon sinteticos para prototipos de videojuegos o datasets de aumento de datos, aprovechando el muestreo a 1 o 2 NFE.
- Benchmark docente de modelos generativos: el repositorio esta disenado como proyecto de asignatura (AI7102) con comandos de evaluacion reproducibles.
- Ablaciones de inicializacion: los checkpoints Reflow-Scratch y Reflow-Scratch-init permiten estudiar el efecto de inicializar el estudiante desde el profesor frente a entrenar desde cero.
- Experimentos de reduccion de latencia en entornos con GPU modesta, dado que 1 NFE implica una sola pasada del modelo por muestra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio (3,3 GB) sugiere checkpoints pequenos, pero no se especifica el numero de parametros por checkpoint.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente si, dado el dominio 64x64 y los modelos small, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: carga directa con PyTorch mediante `src.student.load_student` y muestreo con `src.student.flow_sample`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Dominio muy restringido: solo imagenes 64x64 condicionales por clase del dataset Pokemon; no es un modelo de proposito general.
- Sin pipeline declarado en Hugging Face, lo que complica su uso directo con `transformers` o `diffusers`.
- Requiere clonar el repositorio de GitHub para cargar y muestrear los pesos; no hay API estandarizada.
- Riesgo de sobreajuste al dataset Pokemon y sesgos heredados de ese dataset (estilo, paleta y clases limitadas).
- No hay informacion sobre calidad de muestreo ni metricas (FID u otras) en la model card.
- Proyecto academico con 0 descargas y 0 likes; sin mantenimiento ni soporte garantizado.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion.
- Los checkpoints estan en formato `.pt` (state dict), no en safetensors ni GGUF; la conversion no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/shres/few-step-image-generation
- Repositorio de codigo y evaluacion: https://github.com/thanos000000/FewStepImageGeneration
