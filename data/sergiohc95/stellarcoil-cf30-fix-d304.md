# SergioHC95/stellarcoil-cf30-fix-d304

## Resumen

StellarCoil-CF30-Fix-D304 es un generador neuronal de configuraciones de bobinas para estellarators (reactores de fusion por confinamiento magnetico) publicado por el usuario SergioHC95 en Hugging Face. El modelo resuelve el problema de generar coilsets de forma rapida y en una sola pasada, entrenado sobre el conjunto de datos `proxima-fusion/coilstellaration` y evaluado con las utilidades oficiales de DESC (`metrics_utils_v2`).

Se trata de una red pequena (1.197.410 parametros) de 3 bloques con dimension `d=304`, exportada en ONNX puro en FP32 (sin nodos Cast, Const ni operaciones INT8). Su interes radica en que combina un coste computacional muy bajo (~0,160 ms por inferencia proyectada en HF, 0,747-0,964x el tiempo de `UP:coillean`) con una puntuacion de factibilidad estricta del 0,9190 y una puntuacion media de 0,9871 en el split `100%-HF`, y del 0,5240 / 0,6697 en datos OOD no vistos de `constellaration`.

La relevancia actual es que ofrece una alternativa ligera y desplegable en CPU/x86_64 para tareas de diseno de bobinas en fusion, con licencia Apache 2.0 y verificacion reportada por el autor frente a una linea base de mayor tamano (`UP:coillean`, 1,66 M de parametros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 3 bloques, dimension `d=304`, generador `fixed_shape` de una sola pasada; topologia exacta no disponible |
| Parametros totales | 1.197.410 (1,20 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP32 puro en ONNX (0 Cast, 0 Const, 0 INT8); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 4,57 MiB, SHA-256 prefijo `fc7b9dcc`) |

## Arquitectura y entrenamiento

El modelo es un generador de una sola pasada con 3 bloques y dimension oculta `d=304`, con 1.197.410 parametros verificados (`official == recursive`). Se exporta como grafo ONNX puro en FP32 sin nodos Constant ni operaciones de cuantizacion INT8, lo que facilita su ejecucion en runtimes ONNX estandar sobre x86_64 y en Hugging Face. Las capas concretas (tipo de atencion, normalizacion o activaciones) no se detallan en la informacion disponible.

El entrenamiento se realizo sobre el 100 % del split `train` del dataset `proxima-fusion/coilstellaration` y un 0 % del split `eval` (marcado como `no_eval_training = True`), mediante destilacion exacta de un profesor Newton ejecutado en GPU. No se reportan numero de tokens, composicion detallada del dataset ni uso de RLHF/DPO, dado que no es un modelo de lenguaje. El autor reporta mejoras frente a `UP:coillean` (1,66 M) de +1,70 pp en factibilidad estricta y +3,18 pp en puntuacion media sobre el conjunto OOD no visto de `constellaration`, con ejecucion mas rapida en 4 de 4 recuentos de hilos x86_64 (0,747-0,964x) y ~0,160 ms por inferencia.

## Capacidades

- Generacion de configuraciones de bobinas (coilsets) para estellarators en el track `fixed_shape`.
- Inferencia de una sola pasada sobre un grafo ONNX FP32 sin operaciones de cuantizacion.
- Ejecucion determinista en x86_64 con distintos recuentos de hilos (verificada en 4 configuraciones).
- Evaluacion con las utilidades oficiales DESC `metrics_utils_v2` para medir factibilidad estricta y puntuacion media.
- Ejecucion rapida (~0,160 ms por inferencia proyectada en HF).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni vision.

## Casos de uso

- **Optimizacion preliminar de coilsets en pipelines de diseno**: usar el modelo como generador rapido de configuraciones iniciales de bobinas dentro de un bucle de optimizacion, aprovechando su coste de ~0,160 ms por inferencia para explorar miles de candidatos antes de refinar con un solver Newton.
- **Generacion de candidatos en lotes sobre CPU**: al ser un ONNX FP32 de 1,20 M de parametros, puede desplegarse en servidores x86_64 sin GPU para generar conjuntos amplios de configuraciones factibles.
- **Screening temprano de factibilidad**: emplear la puntuacion de factibilidad estricta reportada (0,9190 en `100%-HF` y 0,5240 en OOD) como filtro previo para descartar disenos antes de simulaciones fisicas costosas.
- **Benchmarking interno frente a `UP:coillean`**: servir como referencia ligera y mas rapida (0,747-0,964x tiempo en 4/4 configuraciones de hilos) en comparaciones de generadores de coilsets.
- **Prototipado de interfaces de diseno de estellarators**: integrar el modelo ONNX en herramientas de exploracion interactiva donde el usuario propone parametros y obtiene un coilset candidato al instante.
- **Validacion de generalizacion OOD**: usar el split OOD de `constellaration` con `metrics_utils_v2` para medir degradacion del modelo bajo distribuciones no vistas antes de desplegarlo en produccion.
- **Investigacion reproducibile de destilacion Newton**: reutilizar el modelo como referencia para estudiar la destilacion exacta de un profesor Newton a un generador de 1,20 M de parametros.

## Benchmarks y rendimiento

| Split / track | Factibilidad estricta | Puntuacion media | Inferencia x86_64 / proyeccion HF |
|---|---:|---:|---|
| `fixed_shape` (OOD `constellaration`, n=1.000) | 0,5240 | 0,6697 | ~0,160 ms proyectada en HF; 4/4 mas rapido que `UP:coillean` |
| `fixed_shape` (`100%-HF`, n=1.000) | 0,9190 | 0,9871 | 0,747-0,964x frente a `UP:coillean` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; estos no aplican a un modelo de generacion de bobinas.

## Requisitos de hardware

- VRAM estimada: ~5 MiB para los pesos en FP32 (`model.onnx` ocupa 4,57 MiB). Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero el modelo esta optimizado para x86_64 en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual, con margen amplio.
- Opciones de despliegue: ONNX Runtime (CPU x86_64 verificado por el autor); otros runtimes ONNX compatibles no estan documentados.
- Latencia y throughput: ~0,160 ms por inferencia proyectada en HF y 0,747-0,964x el tiempo de `UP:coillean` en 4/4 recuentos de hilos x86_64. No se reporta throughput agregado en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| StellarCoil-CF30-Fix-D304 | 1,20 M | no disponible | 0,9190 fact. estricta / 0,9871 media (100%-HF); 0,5240 / 0,6697 (OOD) | Apache 2.0 | ONNX, Hugging Face |
| `UP:coillean` | 1,66 M | no disponible | linea base superada; entre 1,04x y 1,34x mas lento que este modelo segun el autor | no disponible | no disponible |

No se dispone de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion OOD muestra una caida notable de rendimiento: la factibilidad estricta baja de 0,9190 (100%-HF) a 0,5240 y la puntuacion media de 0,9871 a 0,6697 en `constellaration` no visto.
- Entrenado solo sobre el split `train` (0 % `eval`), lo que reduce el riesgo de fuga pero no garantiza generalizacion mas alla de las distribuciones analizadas.
- El modelo esta especializado en la tarea `fixed_shape` del dataset `proxima-fusion/coilstellaration`; no se documentan otros tracks ni otros problemas de diseno.
- No se reporta informacion sobre sesgos, alucinacion ni comportamiento fuera de dominio; en un modelo fisico de generacion de bobinas, la "alucinacion" se traduce en configuraciones fisicamente inviables, ya recogidas por la metrica de factibilidad estricta.
- La topologia exacta de las capas, las capas de normalizacion y la composicion del dataset no estan documentadas, lo que dificulta la auditoria tecnica completa.
- La licencia Apache 2.0 permite uso comercial con atribucion y sin garantias; verificar el cumplimiento en entornos de produccion.
- No se documentan otros formatos de pesos (GGUF, safetensors) ni cuantizaciones, por lo que la portabilidad se limita a ONNX Runtime.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-cf30-fix-d304
- Paper citado (arXiv:2611.12689): https://arxiv.org/abs/2611.12689 — Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation*
- Dataset: `proxima-fusion/coilstellaration` (no se proporciona URL directa en la informacion disponible)
