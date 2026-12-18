# wongchaerim/cellgemma-fast-inference

## Resumen

CellGemma Fast Inference Demo es una demo de inferencia acelerada construida sobre el modelo `google/cellgemma-e4b`, orientada a la predicción de perturbaciones CRISPRi y a la predicción de respuesta a dosis de moléculas pequenas en distintos contextos celulares. La publica el usuario `wongchaerim` en Hugging Face como un Space de Gradio (app_file `app.py`, hardware sugerido `t4-small`), con un repositorio de 0,1 GB. No es un modelo entrenado desde cero, sino una capa de inferencia que explota una tecnica de "shared-prefix zero-generation" para acelerar la generacion respecto a la decodificacion autorregresiva.

El interes practico esta en la velocidad: el autor reporta entre 20 y 25 veces mas rapido que la generacion autorregresiva en benchmarks sobre GPU T4, con una correlacion de Pearson de +0,2842 en perturbaciones K562 independientes y una mejora en calibracion cross-context (Pearson 0,3565 frente a 0,3377 con un simple mean shift). Tambien incluye prediccion de dosis-respuesta de moleculas pequenas usando nombre del farmaco, SMILES, contexto celular y concentracion, con un ensemble de estados ocultos y validacion por vecinos quimicos sobre compuestos no vistos de SciPlex2.

El proyecto se declara explicitamente de uso en investigacion ("Research use only; not for clinical use") y requiere GPU para una inferencia practica. La model card no documenta arquitectura, parametros, licencia ni idiomas del modelo base; esos datos quedan como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (demo sobre `google/cellgemma-e4b`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 0,1 GB, Space Gradio) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `google/cellgemma-e4b` ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si detalla la model card es la tecnica de inferencia: "shared-prefix zero-generation", un esquema que comparte el prefijo entre peticiones y evita la generacion autorregresiva completa, apoyandose en una cache KV persistente de prefijo compartido. Segun el autor, esta cache reduce la inferencia en caliente de pequenos lotes de farmacos a aproximadamente 0,4-0,5 segundos por perturbacion en una T4.

Sobre la prediccion de moleculas pequenas, la model card menciona un "ensemble de estados ocultos inspirado en Platon" combinado con validacion por vecinos quimicos sobre compuestos no vistos de SciPlex2, lo que sugiere que la prediccion no se hace solo con la salida final del modelo sino agregando representaciones intermedias. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del corpus biologico ni si hubo ajuste fino supervisado o preferencias.

## Capacidades

- Prediccion de perturbaciones CRISPRi de un solo gen en multiples lineas celulares: K562, HepG2, Jurkat y RPE1.
- Entradas de combinacion CRISPRi, por ejemplo `AQR+DONSON` (prototipo mecanistico; el autor indica que no hay ground truth emparejado localmente para combinaciones).
- Prediccion de dosis-respuesta de moleculas pequenas a partir de nombre del farmaco, SMILES, contexto celular y concentracion.
- Cobertura de 18.912 genes en el panel de moleculas pequenas de A549.
- Calibracion cross-context no-K562 consciente del contexto, con mejora reportada de Pearson en held-out (0,3565 frente a 0,3377 con mean shift estricto).
- Ensemble de estados ocultos y validacion por vecinos quimicos para compuestos no vistos de SciPlex2.
- Inferencia acelerada mediante cache KV de prefijo compartido y zero-generation.
- Interfaz de demo en Gradio con despliegue en un clic.
- No se documentan capacidades de generacion de texto general, codigo, tool calling, agentes ni multilingue.

## Casos de uso

- Cribado virtual de perturbaciones CRISPRi: dado un gen y una linea celular, el servicio devuelve una prediccion de expresion diferencial en menos de un segundo en T4, lo que permite priorizar experimentos antes de ejecutar un cribado wet-lab.
- Prediccion de respuesta a dosis en farmacos: introduciendo nombre, SMILES, contexto celular y concentracion, se obtiene una estimacion de respuesta para compuestos del panel A549, util en fases tempranas de descubrimiento.
- Evaluacion de combinaciones de perturbaciones: la entrada `AQR+DONSON` permite explorar efectos de doble perturbacion como prototipo mecanistico, aunque sin ground truth emparejado para validar.
- Validacion cross-context: la calibracion no-K562 permite trasladar predicciones entre lineas celulares (K562, HepG2, Jurkat, RPE1) con una mejora medible de correlacion, util para extrapolar a contextos con menos datos.
- Priorizacion de compuestos no vistos en SciPlex2: el ensemble de estados ocultos y la validacion por vecinos quimicos sirven para puntuar compuestos nuevos con Pearson +0,329 y DEG200 +0,494, y descartar los que no superan un umbral de signo.
- Demo interactiva para investigacion: el Space de Gradio con hardware `t4-small` permite a un grupo de investigacion probar el pipeline sin montar infraestructura propia.
- Integracion en pipelines de analisis biologico: la cache KV persistente y la inferencia en caliente de 0,4-0,5 s por perturbacion facilitan el procesamiento por lotes de paneles de genes o farmacos en un servidor con GPU.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Aceleracion frente a generacion autorregresiva (T4) | 20-25x |
| Pearson en perturbaciones K562 independientes | +0,2842 |
| Pearson cross-context held-out (calibracion consciente) | 0,3565 |
| Pearson cross-context held-out (mean shift estricto) | 0,3377 |
| Pearson en compuestos no vistos de SciPlex2 | +0,329 |
| DEG200 Pearson en SciPlex2 | +0,494 |
| Precision de signo en SciPlex2 | 74,9% |
| Latencia en caliente por perturbacion (T4, lotes pequenos) | 0,4-0,5 s |

El autor senala que el rendimiento es mas fuerte para dexametasona y SAHA, y mas debil para BMS-345541. No se han publicado en la informacion disponible resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) ni comparativas con modelos de la misma categoria.

## Requisitos de hardware

- GPU obligatoria para una inferencia practica; la model card indica explicitamente "Requires GPU hardware for practical inference".
- Hardware sugerido en el Space: `t4-small` (NVIDIA T4), suficiente para la demo y para los benchmarks reportados.
- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, pero no se especifica el peso del modelo base ni su cuantizacion.
- GPU recomendadas: T4 como minimo documentado; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: Space de Gradio con `app.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,4-0,5 s por perturbacion en caliente sobre T4 con lotes pequenos; 20-25x mas rapido que generacion autorregresiva.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (prediccion de perturbaciones CRISPRi o dosis-respuesta) ni datos de parametros, contexto o licencia de alternativas.

## Limitaciones y advertencias

- Uso exclusivamente en investigacion: la model card indica "Research use only; not for clinical use".
- Licencia no disponible: no se puede confirmar si se permite uso comercial ni bajo que condiciones.
- El soporte de combinaciones CRISPRi es un prototipo mecanistico sin ground truth emparejado localmente, por lo que sus predicciones no estan validadas experimentalmente.
- El rendimiento en compuestos de SciPlex2 es desigual: fuerte para dexametasona y SAHA, debil para BMS-345541, lo que sugiere sesgo hacia ciertas clases quimicas.
- Las metricas de correlacion reportadas son moderadas (Pearson entre 0,28 y 0,36 en perturbaciones), por lo que las predicciones deben tratarse como priorizacion, no como resultado experimental.
- No hay informacion sobre sesgos del modelo base, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- Requiere GPU; no se documenta un modo de inferencia en CPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por terceros.
- No se especifica la cuantizacion ni el formato de pesos, lo que dificulta planificar el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/wongchaerim/cellgemma-fast-inference
- Modelo base referenciado en la model card: `google/cellgemma-e4b` (no se proporciona URL directa en la informacion disponible)
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos distintos del propio Space.
