# Zenseact/j3pa-large

## Resumen

J3PA-Large es un codificador auto-supervisado de nubes de puntos LiDAR desarrollado por Zenseact, la empresa sueca de software para conducción autónoma. Forma parte de la familia J3PA, que incluye modelos de 9,8 M, 42,4 M, 134,6 M y 1,01 B de parámetros. J3PA-Large, con 134.623.453 parámetros, se obtiene por destilación del modelo J3PA-1B y genera características genéricas por punto para tareas posteriores como segmentación semántica, segmentación panóptica y detección de objetos 3D.

El modelo resuelve el problema de obtener representaciones 3D de propósito general a partir de escaneos LiDAR sin necesidad de anotaciones, de modo que un mismo codificador puede congelarse o ajustarse finamente para múltiples tareas downstream. Su aportación diferencial es que acepta el tamaño de vóxel como entrada, por lo que un único modelo cubre vóxeles de 4 a 20 cm; los vóxeles mayores aumentan el rendimiento con una pérdida menor en las tareas posteriores.

Es relevante ahora porque propone un enfoque predictivo para el aprendizaje auto-supervisado en nubes de puntos, con código y kernels GPU personalizados incluidos en el repositorio, y porque ofrece una alternativa de tamaño medio (134 M) que se ejecuta tanto en GPU como en CPU, lo que facilita su evaluación e integración en pipelines de percepción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de nubes de puntos LiDAR con voxelizacion en cinco etapas y atencion sobre grupos definidos por curvas de llenado de espacio |
| Parametros totales | 134.623.453 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una nube de puntos completa por muestra, sin ventana de tokens) |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16 en GPU y float32 en CPU) |
| Idiomas soportados | no aplica (modelo de vision 3D, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

J3PA-Large es un codificador que voxeliza la nube de puntos y la procesa en cinco etapas, donde los vóxeles de la etapa s tienen 2^s veces el tamaño de vóxel base. La salida por punto concatena las características de las cinco etapas, de la más profunda a la más fina: 1024 + 512 + 256 + 192 + 128 = 2112 canales, que es la configuración empleada en la evaluación de linear probing. El modelo usa atención sobre grupos construidos mediante curvas de llenado de espacio (space-filling curves); en modo entrenamiento se aleatoriza el orden de dichas curvas, tal como se hizo en el preentrenamiento.

El entrenamiento es auto-supervisado con un enfoque predictivo, según el título del artículo asociado. J3PA-Large se destila a partir de J3PA-1B (1,01 B de parámetros), y los modelos destilados incorporan el tamaño de vóxel como entrada, lo que permite cubrir vóxeles de 4 a 20 cm con un solo modelo. El repositorio incluye código personalizado, con kernels Triton para GPU, por lo que la carga requiere `trust_remote_code=True`. La entrada es un tensor float32 de forma (N, 5) con columnas age, x, y, z e intensity, y el modelo puede procesar lotes de nubes de puntos con tamaños de vóxel distintos por nube.

## Capacidades

- Extraccion de caracteristicas por punto para nubes de puntos LiDAR, con 2112 canales por defecto y seleccion configurable de etapas.
- Extraccion de caracteristicas por voxel de la primera etapa, mas economica para tareas densas.
- Soporte de multiples etapas con salidas auxiliares: `features[s]`, `positions[s]`, `batch_indices[s]` y `up_indices[s]`.
- Procesamiento por lotes de varias nubes de puntos, con separacion posterior de caracteristicas por nube.
- Parametro de tamano de vóxel configurable, como flotante unico o como tensor con un valor por nube, en el rango de 4 a 20 cm.
- Uso en modo congelado (linear probing) o con ajuste fino como cualquier modulo de PyTorch.
- Ejecucion en GPU en bfloat16 con kernels Triton y en CPU en float32 sin Triton.
- No dispone de generacion de texto, tool calling, agentes ni capacidades linguisticas: es un modelo de representacion 3D.

## Casos de uso

- Segmentacion semantica de escenas LiDAR: se congelan las caracteristicas por punto del modelo y se entrena una cabeza ligera de clasificacion por punto, aprovechando los 2112 canales concatenados de las cinco etapas.
- Deteccion de objetos 3D en vehiculos autonomos: las caracteristicas por vóxel de la primera etapa sirven como entrada a detectores 3D existentes, reduciendo el coste de entrenar un backbone desde cero.
- Segmentacion panóptica de nubes de puntos: el uso de caracteristicas por vóxel resulta mas barato para tareas densas y permite separar instancias y clases en un mismo pipeline.
- Preprocesado en produccion con requisitos de latencia: al aceptar vóxeles de hasta 20 cm, se puede aumentar el throughput con una perdida menor de rendimiento en la tarea posterior, ajustando el vóxel según la carga del sistema.
- Fusión multi-sweep: la columna age permite concatenar varios barridos en una sola nube, de modo que el modelo aprovecha informacion temporal sin cambiar de arquitectura.
- Prototipado y validacion en CPU: con unos 3,7 s por escaneo de nuScenes en 8 núcleos de un Intel Xeon Platinum 8268, permite evaluar caracteristicas en entornos sin GPU antes de desplegar en hardware acelerado.
- Ajuste fino para dominios especificos de sensor: al entrenarse como modulo PyTorch estandar, se puede adaptar a LiDARs con distinta calibracion o intensidad (multiplicando las intensidades 0-1 por 255).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta datos de latencia: aproximadamente 60 ms por escaneo de nuScenes en una A100 y unos 3,7 s en CPU con 8 núcleos de un Intel Xeon Platinum 8268, con caracteristicas que coinciden con las de la GPU hasta precision bfloat16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 134,6 M de parametros, los pesos en bfloat16 ocupan aproximadamente 0,27 GB, a lo que hay que sumar activaciones y buffers de voxelizacion.
- GPU recomendadas: A100 (60 ms por escaneo de nuScenes segun la model card); se espera funcionamiento en GPUs NVIDIA compatibles con Triton, aunque no se detallan otros modelos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los pesos, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; el codigo y los kernels Triton se incluyen en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 60 ms por escaneo en A100 y 3,7 s en CPU (8 núcleos de Intel Xeon Platinum 8268). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J3PA-Large | 134,6 M | no aplica | no disponible | Apache 2.0 | Hugging Face |
| J3PA-Tiny | 9,8 M | no aplica | no disponible | no disponible | Hugging Face |
| J3PA-Small | 42,4 M | no aplica | no disponible | no disponible | Hugging Face |
| J3PA-1B | 1,01 B | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de J3PA-Large con alternativas de otros autores; la comparativa se limita a los modelos de la propia familia.

## Limitaciones y advertencias

- Modelo especializado en nubes de puntos LiDAR: no procesa texto, imagenes ni audio, y no ofrece generacion ni razonamiento linguistico.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene revisarlo antes de usarlo en produccion.
- La entrada debe respetar el formato exacto: tensor float32 de forma (N, 5) con age, x, y, z e intensity, con intensidades en rango 0-255.
- El rendimiento depende del tamano de vóxel elegido: vóxeles mayores aumentan el throughput con una perdida menor, pero no cuantificada en la informacion disponible, en las tareas posteriores.
- No se detallan sesgos conocidos ni tasas de alucinacion, conceptos que no aplican directamente a un codificador de representaciones.
- No se especifican limitaciones por idioma ni por region geografica; el modelo se entrena sobre datos de conduccion y su generalizacion a otros dominios no esta documentada.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- Los datos de benchmarks downstream no estan publicados en la informacion disponible, por lo que no se puede verificar su rendimiento frente a alternativas.

## Enlaces

- [Hugging Face: Zenseact/j3pa-large](https://huggingface.co/Zenseact/j3pa-large)
- [Paper (arXiv:2611.35165)](https://arxiv.org/abs/2611.35165)
- [Codigo en GitHub](https://github.com/PaulineNasslander/J3PA)
- [J3PA-Tiny](https://huggingface.co/Zenseact/j3pa-tiny)
- [J3PA-Small](https://huggingface.co/Zenseact/j3pa-small)
- [J3PA-1B](https://huggingface.co/Zenseact/j3pa-1b)
