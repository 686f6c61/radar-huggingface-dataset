# RockTheBoat/DataDecide-300M-OPRD-D49-channels-200

## Resumen

DataDecide-300M-OPRD-D49-channels-200 es un checkpoint experimental de destilacion de conocimiento (knowledge distillation) publicado por RockTheBoat, derivado del modelo base allenai/DataDecide-dolma1_7-300M. Se trata de un ajuste fino del modelo de 300M parametros de la familia DataDecide de AI2, orientado a evaluar tecnicas de destilacion sobre datos de Dolma 1.7.

El checkpoint corresponde a la ejecucion d49_channels en el paso 200, partiendo del modelo seed-default en step 42500 y usando como profesor (teacher) el checkpoint step45787-seed-default. Los pesos se han convertido a la arquitectura Llama y se distribuyen en formato safetensors (aproximadamente 0,7 GB de repositorio, con 371.491.840 parametros en los pesos).

Su relevancia es metodologica: sirve como evidencia reproducible de una mejora ligera en la perdida NLL sobre Dolma (2,3557658 frente a 2,3606719 del modelo de partida), en el marco de experimentos controlados de destilacion OPRD. No es un modelo destinado a produccion, sino a investigacion sobre metodos de entrenamiento y seleccion de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura transformer autoregresiva de tipo Llama, con los pesos convertidos al formato de dicha familia. El modelo parte de allenai/DataDecide-dolma1_7-300M y se somete a un ajuste fino de destilacion con profesor step45787-seed-default, en un regimen de paso de optimizacion con batch de 64 y peak LR de 5e-06. El identificador d49_channels indica una configuracion experimental concreta dentro de la matriz de experimentos DataDecide.

No se documentan en la model card detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset (mas alla de la referencia al corpus Dolma 1.7 del modelo base), ni la aplicacion de tecnicas de alineacion como RLHF o DPO. El objetivo declarado del checkpoint es registrar el efecto de la destilacion mide la perdida NLL en el conjunto de validacion (held-out) de Dolma.

## Capacidades

- Generacion de texto autoregresiva como modelo base de 300M de parametros.
- Capacidad de continuacion y completion de texto, propia de un modelo preentrenado (base).
- No se documentan capacidades de razonamiento especializado, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles en la informacion proporcionada.
- Sin modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Investigacion en destilacion de conocimiento: utilizar el checkpoint como punto de control para reproducir y comparar la curva de NLL frente a experimentos equivalentes dentro de la matriz DataDecide.
- Estudio de seleccion de datos y configuraciones OPRD: analizar el impacto de la configuracion d49_channels en la perdida sobre Dolma frente a otras ejecuciones del mismo marco.
- Generacion de texto en entornos de laboratorio: pruebas de completion de texto en CUDA con modelos base de 300M para construir pipelines de generacion controlados.
- Evaluacion comparativa de checkpoints intermedios: medir el efecto del numero de pasos (step 42500 -> step 200 de destilacion) sobre la perplejidad y la calidad de los datos sinteticos generados.
- Benchmarking de infraestructura de inferencia: al ser un modelo de 371M parametros y 0,7 GB, resulta ligero para validar throughput de kernels y frameworks.
- Generacion de datos sinteticos como profesor auxiliar: usar el modelo para crear continuaciones de texto de referencia en experimentos de investigacion de datos Dolma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica documentada es la perdida en conjunto de validacion (held-out NLL) sobre Dolma:

| Metrica | Modelo de partida | Checkpoint |
|---|---|---|
| Held-out Dolma NLL | 2,3606719 | 2,3557658 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,75 GB solo para pesos, mas overhead de activaciones.
- VRAM estimada en cuantizacion 8-bit (si se convierte a llama.cpp/GGUF fuera del repo): en torno a 0,4 GB.
- Investigacion en 4-bit/3-bit: en torno a 0,2-0,3 GB de pesos.
- Cabe holgadamente en GPUs consumer (RTX 3060, RTX 4090, entre otras); incluso CPU es viable para pruebas puntuales.
- Despliegue no documentado; la model card menciona ejecucion "en CUDA". Sus pesos safetensors pueden cargarse con Transformers y, previa conversion, con llama.cpp u Ollama.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D49-channels-200 | 371.491.840 | No disponible | No disponible | HF (0 descargas) | Experimental, destilacion OPRD |
| allenai/DataDecide-dolma1_7-300M | ~300M (clase) | No disponible | No disponible | HF (modelo base) | Modelo de partida, seed-default |
| Otros checkpoints DataDecide | Clase 300M | No disponible | No disponible | Repositorio DataDecide | Programa de evaluacion de datos |

## Limitaciones y advertencias

- Es un checkpoint experimental sin validacion adicional documentada; no apto para uso en produccion.
- No se especifica licencia, lo que impide garantizar condiciones de uso comercial o redistribucion.
- El modelo base es de tipo base (preentrenado), sin ajuste de instrucciones ni alineacion documentada; es propenso a continuaciones genericas y alucinaciones.
- Carece de informacion sobre sesgos, idiomas soportados o datos de entrenamiento detallados.
- El modelo no dispone de una tarjeta de alineacion ni de filtros de contenido documentados.
- No hay benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) que respalden afirmaciones de capacidad.
- La conversion de pesos a arquitectura Llama puede implicar perdidas de fidelidad respecto al formato original del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D49-channels-200
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/5ed524e/olmicro
- Modelo base: allenai/DataDecide-dolma1_7-300M (en Hugging Face)
