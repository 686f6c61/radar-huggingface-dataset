# Zenseact/j3pa-1b

## Resumen

J3PA-1B es un codificador auto-supervisado de nubes de puntos LiDAR desarrollado por Zenseact, el fabricante sueco de software para conduccion autonoma. Forma parte de una familia de cuatro modelos (Tiny, Small, Large y 1B) de la que este es el miembro de mayor tamano y del que se destilaron los tres restantes. Su funcion es generar caracteristicas de proposito general por cada punto de un escaneo LiDAR, que despues pueden alimentar tareas posteriores como segmentacion semantica, segmentacion panoptica o deteccion 3D de objetos, ya sea en modo congelado o tras fine-tuning.

El modelo resuelve el problema de obtener representaciones 3D utiles sin anotaciones, algo critico en conduccion autonoma donde etiquetar nubes de puntos es caro y lento. Con 1.015.068.931 parametros y un tamano de repositorio de 4,1 GB, se distribuye en formato safetensors bajo licencia Apache 2.0. Se entreno con un tamano de voxel de 5 cm y, a diferencia de los modelos destilados, no recibe el tamano de voxel como entrada.

La relevancia actual radica en que ofrece un backbone preentrenado de escala mil millones de parametros especificamente para LiDAR, un dominio donde la mayoria de los encoders disponibles son mucho mas pequenos o estan atados a una unica tarea. El codigo incluye kernels GPU personalizados en Triton y requiere `trust_remote_code=True` para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador auto-supervisado de nubes de puntos LiDAR con cinco etapas de voxelizacion jerarquica y atencion sobre curvas de llenado del espacio |
| Parametros totales | 1.015.068.931 (1,01B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa nubes de puntos de tamano variable, no secuencias de texto) |
| Tipos de cuantizacion | No disponible (la model card solo menciona bfloat16 en GPU y float32 en CPU) |
| Idiomas soportados | No aplica (modelo de vision 3D, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

J3PA-1B es un codificador que voxeliza la nube de puntos y la procesa en cinco etapas, donde los voxeles de la etapa s tienen 2^s veces el tamano de voxel base (5 cm). La salida por punto concatena las caracteristicas de las cinco etapas, de la mas profunda a la mas fina: 1664 + 1536 + 1024 + 512 + 256 = 4992 canales. El modelo emplea atencion agrupada mediante curvas de llenado del espacio (space-filling curves), cuyo orden se aleatoriza durante el entrenamiento para formar los grupos de atencion. Incluye kernels GPU personalizados implementados en Triton.

El entrenamiento es auto-supervisado, en la linea del titulo del paper ("A Predictive Approach to Self-Supervised 3D Representation Learning on Point Clouds"), lo que permite aprovechar grandes volumenes de escaneos LiDAR sin etiquetas. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este dominio). El modelo se entreno exclusivamente con voxel de 5 cm; otros tamanos de voxel funcionan pero constituyen extrapolacion. En modo entrenamiento randomiza el orden de las curvas de llenado del espacio igual que en el preentrenamiento.

## Capacidades

- Extraccion de caracteristicas por punto: genera un vector de 4992 canales por cada punto de entrada, en el orden de entrada.
- Extraccion de caracteristicas por voxel: `voxel_features()` devuelve las caracteristicas por voxel de la primera etapa, mas economico para tareas densas.
- Seleccion de etapas: permite elegir que etapas concatenar (por ejemplo, solo la mas fina con 256 canales mediante `point_features(0)`).
- Procesamiento por lotes: acepta una lista de nubes de puntos y devuelve las caracteristicas separadas por nube.
- Soporte multi-escaneo: la columna "age" permite apilar varios barridos LiDAR en una sola nube indicando la antiguedad de cada punto.
- Entrada configurable: columnas age, x, y, z e intensidad (0-255); tamano de voxel ajustable por nube.
- Uso congelado o fine-tuning: funciona como extractor fijo o como modulo PyTorch entrenable.
- Inferencia en GPU (bfloat16 con Triton) y en CPU (float32 sin Triton).
- No dispone de tool calling, capacidades de agente, vision 2D, audio ni generacion de texto: es un encoder puro de representacion 3D.

## Casos de uso

- Segmentacion semantica de nubes LiDAR: usar las caracteristicas por punto (4992 canales) como entrada a una cabeza de clasificacion ligera, con el encoder congelado, para etiquetar cada punto (vehiculo, peaton, via, vegetacion) sin reentrenar el backbone.
- Deteccion 3D de objetos: alimentar las caracteristicas por voxel a un detector como PointPillars o CenterPoint para localizar coches y peatones en entornos urbanos, aprovechando que las caracteristicas ya capturan contexto multi-escala.
- Segmentacion panoptica: combinar las caracteristicas por punto con un modulo de agrupamiento para separar instancias y clases semanticas simultaneamente en escenas de trafico.
- Preetiquetado y anotacion asistida: generar caracteristicas congeladas para un clasificador lineal y preetiquetar grandes volumenes de escaneos, reduciendo el coste de anotacion manual en pipelines de datos de conduccion autonoma.
- Apilado temporal de barridos: fusionar varios barridos LiDAR usando la columna "age" para mejorar la densidad de la nube y la deteccion de objetos en movimiento con contexto temporal.
- Investigacion en representacion 3D auto-supervisada: servir como baseline de 1B parametros para comparar metodos de preentrenamiento en LiDAR, con evaluacion mediante linear probing sobre las cinco etapas.
- Fine-tuning para dominios especificos: adaptar el encoder a sensores o entornos distintos (por ejemplo, robots de almacen o vehiculos industriales) entrenando el modulo completo como cualquier modulo de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de segmentacion o deteccion. El unico dato de rendimiento proporcionado es de latencia: un escaneo de nuScenes tarda aproximadamente 140 ms en una A100 y unos 25 s en CPU con 8 nucleos de un Intel Xeon Platinum 8268, con caracteristicas coincidentes hasta precision bfloat16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,01B parametros en bfloat16 los pesos ocupan aproximadamente 2 GB, a los que se suma memoria para activaciones y voxeles (el repositorio completo son 4,1 GB).
- GPU recomendadas: A100 (referencia de 140 ms por escaneo nuScenes); se espera funcionamiento en H100 y en GPU consumer con suficiente VRAM, aunque no se documentan cifras para estas.
- GPU consumer: probable en tarjetas con 8 GB o mas de VRAM, aunque no confirmado en la informacion disponible.
- CPU: viable en float32 sin Triton, con latencia de unos 25 s por escaneo en 8 nucleos Xeon Platinum 8268.
- Opciones de despliegue: transformers con `trust_remote_code=True` y revision `v1.1`; requiere kernels Triton para GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 140 ms por escaneo en A100; 25 s por escaneo en CPU de 8 nucleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J3PA-1B | 1,01B | No aplica (nubes variables) | No disponible | Apache 2.0 | Hugging Face |
| J3PA-Large | 134,6M | No aplica | No disponible | Apache 2.0 | Hugging Face |
| J3PA-Small | 42,4M | No aplica | No disponible | Apache 2.0 | Hugging Face |
| J3PA-Tiny | 9,8M | No aplica | No disponible | Apache 2.0 | Hugging Face |

Las alternativas mas directas son los propios modelos destilados de la familia, que ofrecen menor coste computacional a cambio de capacidad. No se dispone de datos de benchmarks para comparar el rendimiento relativo entre ellos ni frente a otros encoders LiDAR externos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos de conduccion, puede rendir peor en dominios alejados (interiores, robots industriales, sensores distintos).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las caracteristicas pueden ser poco fiables en regiones con pocos puntos o fuera de la distribucion de entrenamiento.
- Limitacion de voxel: el modelo solo se entreno con voxel de 5 cm; usar otros tamanos es extrapolacion y puede degradar la calidad.
- Limitacion de idioma: no aplica (modelo no linguistico).
- Dependencia de codigo personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Dependencia de hardware: los kernels Triton solo funcionan en GPU NVIDIA; en otras GPU o en CPU hay que usar la ruta float32 sin Triton, con latencia mucho mayor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion.
- Caveat de produccion: la latencia en CPU (25 s por escaneo) la hace inviable para tiempo real sin GPU; ademas, la model card no aporta metricas de calidad downstream que permitan estimar el rendimiento real en tareas finales.

## Enlaces

- Hugging Face: https://huggingface.co/Zenseact/j3pa-1b
- Paper: https://arxiv.org/abs/2611.35165
- Codigo: https://github.com/PaulineNasslander/J3PA
- J3PA-Tiny: https://huggingface.co/Zenseact/j3pa-tiny
- J3PA-Small: https://huggingface.co/Zenseact/j3pa-small
- J3PA-Large: https://huggingface.co/Zenseact/j3pa-large
