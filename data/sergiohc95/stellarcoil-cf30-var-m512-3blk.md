# SergioHC95/stellarcoil-cf30-var-m512-3blk

## Resumen

StellarCoil-CF30-Var-M512-3blk es un generador neuronal en un solo paso (single-pass) para el diseno de bobinas de estelaradores (stellarators) en fusion por confinamiento magnetico. Lo desarrolla el usuario SergioHC95 y se distribuye como un unico fichero ONNX de 12,56 MiB con 3.292.594 parametros en FP32 puro, sin nodos `Cast`, `Const` ni operaciones de cuantizacion INT8 según la model card.

El modelo opera en dos pistas (`fixed_shape` y `variable_shape`) y esta entrenado con el 100% del split `train` del dataset `proxima-fusion/coilstellaration`, sin exposicion al split `eval`. Su relevancia radica en que resuelve el problema de generar configuraciones de bobinas factibles para geometrias variables en milisegundos, lo que permite explorar espacios de diseno en bucles de optimizacion dentro del benchmark CoilStellaration.

No es un modelo de lenguaje: no dispone de tokenizador, ventana de contexto ni capacidades de generacion de texto. La informacion sobre arquitectura interna, funciones de perdida y datos de evaluacion en otros benchmarks no esta disponible en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 3 bloques con dimension oculta d=512, dos pistas (`fixed_shape`, `variable_shape`), generador single-pass; tipo exacto (transformer/MDN/MLP) no disponible |
| Parametros totales | 3.292.594 (3,29 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se publica en FP32 puro sin operaciones INT8 |
| Idiomas soportados | no disponible (modelo de fisica, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 12,56 MiB, prefijo SHA-256 `ec5729cf`) |
| Pistas de salida | `fixed_shape`, `variable_shape` |
| Dataset de entrenamiento | `proxima-fusion/coilstellaration` (split `train`, 100%; 0% `eval`) |

## Arquitectura y entrenamiento

La model card describe un generador de tres bloques con anchura d=512 que procesa dos pistas diferenciadas, una para geometrias de forma fija (`fixed_shape`) y otra para forma variable (`variable_shape`). El grafo ONNX exportado contiene 0 nodos `Const` y 0 operaciones de cuantizacion INT8, y el recuento de parametros coincide entre el conteo oficial y el recursivo (3.292.594). No se detalla el mecanismo interno de atencion, las funciones de activacion ni la funcion de perdida empleada.

El entrenamiento se realizo exclusivamente sobre el split `train` de `proxima-fusion/coilstellaration` con la marca `no_eval_training = True`, sin exposicion al split `eval` oficial. La model card declara verificacion de velocidad nativa en x86_64 con metricas oficiales DESC `metrics_utils_v2` y comparacion frente a `UP:coillean-l` en 4 de 4 recuentos de hilos. No se reportan datos sobre RLHF, DPO ni tecnicas de refinamiento posteriores, que resultarian atipicas en este dominio.

## Capacidades

- Generacion en un solo paso de configuraciones de bobinas para estelaradores en la pista `variable_shape` a partir de una geometria de entrada.
- Soporte de la pista `fixed_shape` para geometrias con forma predefinida.
- Inferencia rapida: la model card reporta aproximadamente 0,255 ms en proyeccion hacia Hugging Face y un factor de 0,695–0,908x frente a `UP:coillean-l` en 4 configuraciones de hilos x86_64.
- Evaluacion frente a las metricas oficiales del benchmark CoilStellaration (`metrics_utils_v2`), con factibilidad estricta y puntuacion media como indicadores.
- Ejecucion portable mediante ONNX Runtime, sin dependencias de cuantizacion ni nodos constantes en el grafo.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision, audio, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Exploracion de diseno de bobinas en bucle: integrar el ONNX en un optimizador que proponga geometrias candidatas y use el modelo para obtener conjuntos de bobinas factibles en sub-milisegundo por evaluacion, acelerando la busqueda sobre el espacio de formas variables.
- Generacion de candidatos iniciales para simulacion magnetica: usar la salida del modelo como punto de partida de codigos de equilibrio (por ejemplo, VMEC) para reducir el numero de iteraciones de convergencia.
- Filtrado previo de configuraciones inviables: aplicar el modelo como generador rapido y descartar geometrias cuya factibilidad estricta estimada sea baja antes de lanzar simulaciones costosas.
- Benchmarking reproducible en CoilStellaration: emplear el modelo como linea base en la pista `variable_shape` con las metricas oficiales `metrics_utils_v2` y comparar frente a `UP:coillean-l`.
- Despliegue en entornos con recursos limitados: al ser un ONNX de 12,56 MiB en FP32 puro, puede ejecutarse en CPU x86_64 sin GPU y dentro de contenedores ligeros para servicios de generacion de bobinas bajo demanda.
- Estudio de generalizacion fuera de distribucion: la model card reporta 0,5560 de factibilidad estricta y 0,7167 de puntuacion media sobre 1.000 muestras OOD de `constellaration`, lo que permite analizar el comportamiento del modelo en regimen no visto durante el entrenamiento.
- Integracion en pipelines de investigacion reproducibles: al publicarse como fichero ONNX unico con SHA-256 verificable, encaja en flujos de CI que validan artefactos y ejecutan pruebas de regresion de metricas.

## Benchmarks y rendimiento

Resultados reportados en la model card con las metricas oficiales DESC `metrics_utils_v2`:

| Split / pista | Factibilidad estricta | Puntuacion media | Velocidad nativa x86_64 / proyeccion HF |
|---|---:|---:|---|
| `variable_shape` (OOD no visto `constellaration`, n=1.000) | 0,5560 | 0,7167 | ~0,255 ms proyeccion HF (4/4 mas rapido que `UP:coillean-l`) |
| `variable_shape` (100%-HF, n=1.000) | 0,8770 | 0,9743 | 0,695–0,908x frente a `UP:coillean-l` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no pertenece al dominio de lenguaje natural.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el grafo ONNX ocupa 12,56 MiB en disco y los 3,29 M de parametros en FP32 equivalen a unos 13,2 MB de pesos.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU x86_64, y cualquier GPU consumer (por ejemplo RTX 3060 o superior) seria sobrada si se desea acelerar lotes grandes.
- Cabe en cualquier GPU consumer y en CPU sin aceleracion dedicada.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), `onnxruntime` en Python, integracion en contenedores ligeros; no aplican vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: aproximadamente 0,255 ms por inferencia en proyeccion hacia Hugging Face y factor de 0,695–0,908x frente a `UP:coillean-l` en 4 de 4 recuentos de hilos x86_64; el throughput absoluto en muestras por segundo no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StellarCoil-CF30-Var-M512-3blk | 3,29 M | no aplica | Factibilidad estricta 0,8770 y puntuacion media 0,9743 en `variable_shape` (100%-HF); 0,5560 / 0,7167 en OOD | Apache-2.0 | ONNX en Hugging Face |
| `UP:coillean-l` | no disponible | no aplica | Referencia de velocidad: el modelo es 0,695–0,908x mas rapido en 4/4 recuentos de hilos | no disponible | no disponible |
| CoilStellaration (linea base del benchmark) | no disponible | no aplica | no disponible | no disponible | dataset `proxima-fusion/coilstellaration` |

No se dispone de datos suficientes para comparar el modelo con alternativas adicionales de generacion de bobinas.

## Limitaciones y advertencias

- El modelo solo se ha entrenado con el split `train` de `proxima-fusion/coilstellaration`; aunque se declara `no_eval_training = True`, no existe validacion independiente externa en la informacion proporcionada.
- La factibilidad estricta en regimen OOD cae a 0,5560, frente a 0,8770 en el reparto tipo Hugging Face, lo que indica una degradacion significativa al salir de la distribucion de entrenamiento.
- No se dispone de analisis de sesgos fisicos ni de garantias de que las bobinas generadas cumplan restricciones de ingenieria fuera de las metricas DESC evaluadas.
- Riesgo de alucinacion no aplicable en sentido linguistico, pero existe riesgo de proponer configuraciones no factibles en el 44,4% de los casos OOD segun la metrica de factibilidad estricta.
- Licencia Apache-2.0: permite uso comercial y modificaciones con atribucion, sin restricciones copyleft; conviene conservar el aviso de licencia y la cita del articulo.
- Para produccion, es necesario validar las bobinas generadas con codigos de equilibrio y verificacion magnetica independientes antes de cualquier uso en simulacion critica.
- El modelo no ofrece documentacion sobre su arquitectura interna ni sobre el proceso de exportacion ONNX, lo que dificulta auditar su comportamiento mas alla del grafo publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-cf30-var-m512-3blk
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Articulo: Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation*, arXiv:2611.12689 (https://arxiv.org/abs/2611.12689)
