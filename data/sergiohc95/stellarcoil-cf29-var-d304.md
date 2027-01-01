# SergioHC95/stellarcoil-cf29-var-d304

## Resumen

StellarCoil-CF29-Var-D304 es un generador de bobinas (coilsets) para reactores de fusión de tipo stellarator, desarrollado por el usuario SergioHC95 y publicado bajo el identificador `SergioHC95/stellarcoil-cf29-var-d304`. Se trata de una red neuronal de 1,20 millones de parámetros (1.197.410 exactos) entrenada sobre el dataset `proxima-fusion/coilstellaration` para generar configuraciones de bobinas válidas en una sola pasada, sin bucle iterativo de optimización. El modelo cubre dos pistas de generación, `fixed_shape` y `variable_shape`, y se distribuye empaquetado como un grafo ONNX en FP32 puro.

La relevancia del modelo radica en su coste computacional: con ~1,20 M de parámetros y un tiempo de inferencia nativo en `x86_64` de aproximadamente 0,175 ms por muestra (proyección en Hugging Face), ofrece una alternativa de muy baja latencia frente a optimizadores numéricos clásicos de geometría de bobinas. El autor reporta que fue entrenado exclusivamente sobre el split `train` (0 % del split `eval`) y que supera a la línea base `UP:coillean` (1,66 M de parámetros) en el conjunto OOD `constellaration` con un incremento medio de +0,31 puntos porcentuales.

El repositorio está prácticamente vacío en cuanto a metadatos (0 descargas, 0 likes, tamaño de repo 0,0 GB, sin pipeline declarado), lo que indica una publicación muy reciente y sin validación externa todavía.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de tres bloques (3-block), dos pistas (`fixed_shape`, `variable_shape`), pasada única; no se especifica el tipo de capa interna |
| Parametros totales | 1.197.410 (~1,20 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 únicamente (0 operaciones Cast, 0 nodos Constant, 0 operaciones INT8) |
| Idiomas soportados | No aplica / no disponible (modelo de física, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 4,57 MiB, prefijo SHA-256 `8c011735`) |

Otros datos técnicos: dimensión interna `d=304`, cobertura de pistas `fixed_shape, variable_shape`.

## Arquitectura y entrenamiento

El modelo es un generador de tres bloques con dimensión interna `d=304` y dos pistas de salida (`fixed_shape` y `variable_shape`), diseñado para producir configuraciones de bobina de stellarator en una sola pasada de inferencia. El autor enfatiza que el grafo es **FP32 puro**: cero nodos `Cast`, cero nodos `Constant` y cero operaciones cuantizadas a INT8, lo que implica una exportación ONNX simplificada y determinista en cuanto a precisión numérica. No se detalla en la información disponible si los bloques son de atención, convolucionales o basados en MLP/MLP-Mixer.

El entrenamiento se realizó al 100 % sobre el split `train` del dataset `proxima-fusion/coilstellaration`, con `0 %` de exposición al split `eval` (bandera declarada `no_eval_training = True`). El autor verifica los resultados con la utilidad oficial `metrics_utils_v2` de DESC y en entorno nativo `x86_64`. La línea base de comparación declarada es `UP:coillean`, de 1,66 M de parámetros, sobre la que el modelo reporta mejoras de +0,31 pp en media OOD `constellaration` y un ratio de tiempo de 0,712–0,951× (es decir, entre un 5 % y un 29 % más rápido según el caso). El dataset de referencia y el benchmark están documentados en Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation* (arXiv:2611.12689).

## Capacidades

- Generación de configuraciones de bobina (coilset) para stellarators en una sola pasada, sin optimización iterativa.
- Operación en dos pistas: `fixed_shape` (geometría de bobina fija) y `variable_shape` (geometría variable).
- Verificación de factibilidad estricta (*strict feasibility*), es decir, generación de bobinas que cumplen restricciones de ingeniería del benchmark.
- Inferencia nativa en `x86_64` con tiempos de ~0,175 ms por muestra en `variable_shape`.
- Ejecución íntegra en FP32 sin operadores de cuantización, lo que facilita la portabilidad en runtimes ONNX estándar.
- No se dispone de información sobre capacidades de tool calling, razonamiento multi-paso, multilingüismo ni modalidades adicionales (visión, audio), por lo que deben considerarse no aplicables a este tipo de modelo.

## Casos de uso

- Exploración rápida de espacio de diseño de bobinas: generar miles de candidatos por segundo a ~0,175 ms por muestra permite cribar grandes volúmenes de configuraciones antes de pasar los mejores candidatos a optimizadores numéricos costosos. Es adecuado precisamente por su relación coste/calidad frente a `UP:coillean`.
- Preentrenamiento como inicializador en pipelines de optimización: usar la salida del modelo como punto de partida de un optimizador de magnetostática (por ejemplo, gradiente o empatía tipo SIMSOPT) reduce el número de iteraciones necesarias.
- Filtrado de factibilidad en pipelines de ingeniería: la métrica de *strict feasibility* (0,7600 en el conjunto `100%-HF` y 0,5130 en OOD `constellaration`) permite descartar candidatos inviables antes de pasar a simulación de campo magnético.
- Integración en bucle de diseño asistido en tiempo real: al ser un grafo ONNX de 4,57 MiB con FP32 puro, puede desplegarse embebido en aplicaciones de escritorio o notebooks de ingeniería interactiva sin GPU.
- Investigación sobre generalización out-of-distribution: el modelo está entrenado solo con `train` y reporta resultados OOD sobre `constellaration`, lo que lo convierte en un caso de estudio reproducible para análisis de generalización en física de plasmas.
- Prototipado de generadores para benchmark CoilStellaration: reproduce el flujo `metrics_utils_v2` del benchmark oficial y sirve como línea base para nuevos generadores comparados con `UP:coillean`.

## Benchmarks y rendimiento

Los únicos resultados reportados por el autor son la factibilidad estricta y la puntuación media del benchmark CoilStellaration usando `metrics_utils_v2` oficial, además del tiempo de inferencia comparado con `UP:coillean`:

| Split / pista | Strict feasibility | Mean score | Latencia / comparativa |
|---|---:|---:|---|
| `variable_shape` (OOD `constellaration`, n=1.000) | 0,5130 | 0,6774 | ~0,175 ms (proyección HF) |
| `variable_shape` (`100%-HF`, n=1.000) | 0,7600 | 0,9310 | 0,712–0,951× vs `UP:coillean` |

No se han publicado resultados de benchmarks en la información disponible para métricas estándar de lenguaje (MMLU, HumanEval, GSM8K) ni para benchmarks de física adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB de pesos en FP32 (`model.onnx` de 4,57 MiB); el footprint completo en memoria es de decenas de MB incluyendo el runtime ONNX.
- GPU recomendadas: no requiere GPU; cualquier CPU `x86_64` moderna basta. En GPU, cualquier tarjeta consumer (GTX 1660, RTX 3060, RTX 4090) ejecutaría el modelo sin cuello de botella.
- Cabe en cualquier GPU consumer y en CPU de portátil, dado que los parámetros son 1.197.410 en FP32.
- Opciones de despliegue: runtime ONNX (`onnxruntime`), que es el formato publicado; no se informa de conversiones a GGUF, vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para este grafo.
- Latencia y throughput estimados: ~0,175 ms por muestra en `x86_64` nativo según el autor; no se reporta throughput agregado ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Pistas / tarea | Licencia | Rendimiento reportado |
|---|---:|---|---|---|
| StellarCoil-CF29-Var-D304 | 1.197.410 | `fixed_shape`, `variable_shape` | Apache-2.0 | Feasibility 0,7600 (`100%-HF`) / 0,5130 (OOD); mean 0,9310 / 0,6774 |
| UP:coillean | 1.660.000 | No disponible | No disponible | Línea base; el modelo actual reporta +0,31 pp en media OOD y 0,712–0,951× de tiempo |

No se dispone de información sobre otros modelos comparables de generación de bobinas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no existe documentación sobre sesgos del dataset ni sobre sesgos en la distribución de geometrías generadas.
- Riesgo de degradación fuera de distribución: la *strict feasibility* cae de 0,7600 (conjunto `100%-HF`) a 0,5130 en el conjunto OOD `constellaration`, lo que indica una pérdida sustancial de fiabilidad cuando la geometría se aleja de la distribución de entrenamiento.
- Ausencia total de exposición al split `eval`: aunque el autor lo presenta como una garantía de higiene de entrenamiento, implica que no existe una validación oficial contra el reparto `eval` y que la generalización debe evaluarse externamente.
- Sin información sobre idiomas ni modalidades: el modelo es de física y no soporta tarea textual; no aplican las limitaciones habituales de LLM, pero tampoco debe usarse para tareas fuera de generación de bobinas.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar si el dataset `proxima-fusion/coilstellaration` tiene condiciones adicionales no reflejadas en la ficha.
- Estado de publicación: repositorio sin descargas ni likes, creado y actualizado el 2027-01-01, lo que sugiere ausencia de revisión independiente. Los números reportados son autoinformados y deben replicarse antes de integrarlos en producción.
- No se especifica la arquitectura interna de los bloques (transformer, MLP, convolución), por lo que no es posible evaluar su comportamiento teórico fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-cf29-var-d304
- Paper de referencia: Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation*, arXiv:2611.12689
- Dataset: `proxima-fusion/coilstellaration`
