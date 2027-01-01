# SergioHC95/stellarcoil-cf29-nano-fix

## Resumen

StellarCoil-CF29-Nano-Fix es un modelo ultrac compacto de generacion de conjuntos de bobinas (coilsets) para reactores de fusion tipo stellarator, publicado por SergioHC95 bajo licencia Apache 2.0 en Hugging Face. El modelo se distribuye como un unico fichero ONNX de 37 KiB con 9.185 parametros en FP32 puro (sin operaciones de cuantizacion INT8 ni nodos Constant), y esta entrenado sobre el split de entrenamiento del dataset `proxima-fusion/coilstellaration` de Ewers et al. (arXiv:2611.12689).

Su relevancia radica en que aborda el problema de diseno ingenieril de bobinas de stellarator, un dominio tradicionalmente costoso en computo, mediante un modelo de inferencia en un solo paso ("single-pass") que opera en aproximadamente 0,049 ms por instancia en proyeccion de hardware de referencia. El modelo sigue una politica estricta de higiene de evaluacion (`no_eval_training`): solo se entreno con el split `train`, sin exposicion al split `eval` oficial.

La ficha del modelo reporta unicamente el track `fixed_shape` y no documenta idiomas, pipeline ni arquitectura interna mas alla de su formato ONNX y el numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX de 10 nodos, sin nodos Constant) |
| Parametros totales | 9.185 |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 puro; 0 operaciones de cuantizacion INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 37 KiB, SHA-256 prefijo `9b452b8a`) |

## Arquitectura y entrenamiento

El modelo es un generador de coilsets en un solo paso implementado como grafo ONNX extremadamente compacto: 10 nodos, 9.185 parametros, 0 nodos Constant y 0 operaciones Cast. El autor hace enfasis en que los parametros oficiales coinciden con los recursivos (`official == recursive`). No se describe en la informacion disponible que tipo de capa, bloque o representacion interna utiliza el grafo mas alla de estas metricas.

En cuanto al entrenamiento, se indica que se empleo el 100 % del split `train` de `proxima-fusion/coilstellaration` y un 0 % del split `eval` (`no_eval_training = True`). No se detallan el numero de tokens, el numero de pasos, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o post-entrenamiento. El autor declara una verificacion sobre `constellaration` fuera de distribucion (OOD) estrictamente no visto, con una mejora de `+3.80 pp` frente a `UP:coillean-nano`, y una ventaja de velocidad de `0.647x` en `x86_64` a `4T` (la direccion de esa razon de tiempos no se explicita con claridad).

## Capacidades

- Generacion de conjuntos de bobinas para stellarator en un unico paso de inferencia, sobre el track `fixed_shape`.
- Inferencia en formato ONNX nativo, con 0 operaciones de cuantizacion y 0 nodos Constant.
- Ejecucion verificada en `x86_64` nativo, con latencia de proyeccion de ~0,049 ms segun el autor.
- Capacidad declarada de generalizacion a `constellaration` fuera de distribucion (OOD), con mejora de +3.80 pp frente a `UP:coillean-nano`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision, audio ni multilingue.

## Casos de uso

- Exploracion rapida de espacio de diseno de bobinas: generar coilsets candidatos en milisegundos permite barrer configuraciones en bucles de optimizacion antes de evaluar la factibilidad completa.
- Filtrado previo en pipelines de ingenieria: el modelo puede actuar como generador inicial de propuestas que luego se verifican con `metrics_utils_v2` oficiales, reduciendo el coste de evaluacion.
- Integracion en herramientas de diseno de stellarators: al ser un ONNX de 37 KiB, puede embeberse en aplicaciones de escritorio o scripts de investigacion sin dependencias pesadas.
- Prototipado educativo y de investigacion en fusion: un modelo de 9.185 parametros ejecutable en CPU facilita experimentos reproducibles con datasets de fusion.
- Pruebas de generalizacion OOD: util como linea base para evaluar transferencia sobre nuevos conjuntos `constellaration` y comparar frente a `UP:coillean-nano`.
- Benchmarks de despliegue en `x86_64`: dado su reducido grafo ONNX y la ausencia de operaciones cuantizadas, sirve como referencia de latencia (~0,049 ms) en pruebas de tiempo de inferencia a `4T`.

## Benchmarks y rendimiento

Resultados declarados por el autor, verificados segun la model card con `metrics_utils_v2` oficial de DESC y en `x86_64` nativo:

| Split / Track | Strict Feasibility | Mean Score | Hardware / comparacion |
|---|---:|---:|---|
| `fixed_shape` (unseen OOD `constellaration`, n=1.000) | 0.3140 | 0.4226 | ~0,049 ms proj. HF |
| `fixed_shape` (`100%-HF` `val_test`, n=1.000) | 0.3070 | 0.4498 | 0.647x vs `UP:nano` |

No se han publicado en la informacion disponible otras cifras de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas adicionales frente a modelos de proposito general.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MiB para los pesos (37 KiB en ONNX FP32); los requisitos reales dependen del runtime (ONNX Runtime) y del tamano de lote.
- Cabe en cualquier CPU x86_64 consumer y en GPU basicas; no requiere acelerador de datacenter.
- GPU recomendadas: no disponible como recomendacion especifica del autor; el modelo se valida en `x86_64` nativo.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~0,049 ms de proyeccion en HF segun el autor; en nativo `x86_64` a `4T` se reporta una razon de `0.647x` frente a `UP:nano` (la direccion exacta de esa razon no queda explicita en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (OOD strict feasibility) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| StellarCoil-CF29-Nano-Fix | 9.185 | no disponible | 0.3140 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha de creacion) |
| `UP:coillean-nano` | no disponible | no disponible | -3.80 pp frente a StellarCoil-CF29-Nano-Fix en OOD `constellaration` | no disponible | no disponible |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio especifico (generacion de coilsets de stellarator); no debe esperarse capacidad de proposito general.
- No se documentan idiomas soportados ni comportamiento linguistico; las entradas/salidas son fisicas, no de texto.
- La higiene de evaluacion (`no_eval_training = True`) depende de la verificacion del autor; no se proporciona auditoria independiente en la informacion disponible.
- Los resultados de rendimiento (0.3140 strict feasibility) provienen de la model card; sin benchmark externo reproducible por terceros.
- No se detallan sesgos, tasas de alucinacion ni limites de contexto, por lo que no pueden evaluarse.
- Las cifras de speedup (`0.647x vs UP:nano`) no incluyen la direccion explicita de la comparacion en la model card.
- El fichero tiene SHA-256 con prefijo `9b452b8a`; se recomienda verificar el hash antes de su uso en produccion.
- Licencia Apache 2.0 permite uso comercial con atribucion; revisar terminos del dataset `proxima-fusion/coilstellaration` para su uso derivado.
- En la fecha de publicacion el modelo tiene 0 descargas y 0 likes y no se ha actualizado desde su creacion; sin garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-cf29-nano-fix
- Paper (citado en la model card): Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation*, arXiv:2611.12689 — https://arxiv.org/abs/2611.12689
- Dataset: `proxima-fusion/coilstellaration` — https://huggingface.co/datasets/proxima-fusion/coilstellaration
