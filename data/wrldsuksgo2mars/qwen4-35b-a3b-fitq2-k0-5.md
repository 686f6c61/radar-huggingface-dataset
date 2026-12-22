# wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K0.5

## Resumen

Qwen4-35B-A3B-FITQ2-K0.5 es una cuantizacion extrema del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario wrldsuksgo2mars. Se trata de un modelo de mezcla de expertos (MoE) con capacidad de procesamiento de imagen y texto (pipeline `image-text-to-text`) cuyos expertos enrutados se han comprimido a 0,5 bits por peso (bpw) mediante el esquema FITQ 2.0, mientras que el nucleo denso y la cabeza de salida se mantienen en `fq6` y el resto de componentes (torre de vision, embeddings, routers, normas) se conservan tal cual en el modelo original.

La relevancia de esta ficha es fundamentalmente tecnica: demuestra hasta donde se puede comprimir un MoE de 35 mil millones de parametros (22.790.433.249 pesos reales en el repositorio, 27 GB en disco) sin cambiar la arquitectura, pero con una contrapartida critica: el modelo solo es cargable con el motor CuteAFD y su loader FITQ 2.0. Transformers, vLLM y otros runtimes convencionales no pueden cargar este repositorio, y el propio autor declara que el motor aun no puede servir los codigos por debajo de 2 bits, por lo que no hay ninguna afirmacion de calidad de inferencia.

Se publica bajo licencia Apache 2.0 heredada del modelo base, con 14 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto experimental de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) basada en transformer, con torre de vision y capa MTP; 40 capas de expertos enrutados, 256 expertos por capa, mas capa MTP |
| Parametros totales | 22.790.433.249 (segun metadatos del Hub); el nombre comercial indica 35B-A3B (35B totales, 3B activos) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0: `fq0p5` (0,500000 bpw) para los 31.488 matrices de expertos enrutados; `fq6` para el nucleo denso (260 matrices) y `lm_head`; resto de tensores sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (8 archivos, 26,94 GB) + `fitq_manifest.json` y `cuteafd.json`; requiere el loader FITQ 2.0 de CuteAFD |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas de expertos enrutados, 256 expertos por capa y matrices gate/up/down, ademas de una capa MTP (multi-token prediction) y una torre de vision para entrada image-text-to-text. La cuantizacion actua sobre 31.488 matrices de expertos enrutados con un unico codigo `fq0p5` a 0,500000 bits por peso, sobre 260 matrices del nucleo denso y `lm_head` con `fq6`, y deja intactos 996 tensores pequenos (torre de vision, embeddings, routers, normas) y 128 tablas de embedding n-gram por capa (PLE). Cada matriz cuantizada incorpora signos de entrada (±1), escalas de fila en FP32 y una rotacion de 128 elementos.

El proceso de cuantizacion se realizo con la herramienta MCQ de cuteafd (commit `d04f8c68`) y el encoder FITQ 2.0 de tpurtell/GPTQModel (commit `bc982122`), partiendo del modelo fuente en BF16 (`Qwen/Qwen4-35B-A3B@c93e56b88723044caa5fb44d752795e41f7a0cc8`). La calibracion uso el dataset `wrldsuksgo2mars/agentic-quant-panel-v3` (commit `e3ac6ee6`): 1.426 registros agenticos (1.135.459 tokens), 250 registros de paquete estandar (512.000 tokens) y 12 documentos largos completos (251.341 tokens), en total 1.898.800 tokens, con calibracion capa por capa sobre las activaciones del modelo original. El contrato de covarianza empleado es `fp32-products-k128-fp64-sum-fp32-storage-v1`. No se menciona en la informacion disponible si el modelo base recibio RLHF o DPO, ni detalles de su dataset de preentrenamiento.

## Capacidades

- Generacion de texto y procesamiento de imagen y texto (pipeline `image-text-to-text`), heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento y generacion de codigo: capacidades del modelo base, aunque no verificadas tras la cuantizacion (el autor no reporta fidelidad del motor).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el dataset de calibracion es agentico, pero no se documenta si el modelo resultante conserva estas capacidades.
- Capacidades multilingues: no disponible.
- Capacidades especiales: capa MTP (multi-token prediction) presente en el modelo base; decodificacion especulativa no documentada.

## Casos de uso

- Investigacion en cuantizacion extrema de MoE: el modelo sirve como banco de pruebas para estudiar el limite practico de compresion (0,5 bpw) en expertos enrutados y medir el impacto en calidad mediante los errores de reconstruccion publicados (`per-module-errors.csv`).
- Evaluacion de motores de inferencia: permite probar el loader FITQ 2.0 de CuteAFD y comparar el comportamiento de los codigos `fq0p5` frente a los hermanos `0.75bpw`, `1.5bpw` y `K1.25` generados en la misma codificacion.
- Despliegue en entornos con memoria muy limitada: con 26,94 GB en disco y 0,5 bpw en expertos, el modelo cabe en GPUs de consumo de gama alta (24 GB) si el motor CuteAFD logra servir los codigos, algo que el autor indica que aun no ocurre por debajo de 2 bits.
- Reproduccion de experimentos de calibracion: el dataset `agentic-quant-panel-v3` y el contrato de covarianza documentado permiten reproducir la codificacion y validar los errores NMSE reportados.
- Analisis de errores por modulo: `per-module-errors.csv` y la referencia de respuestas (`reply-ref-00001-of-00001.safetensors`) permiten auditar que capas y expertos sufren mas degradacion.
- Docencia y divulgacion tecnica: ilustra el funcionamiento de cuantizacion con rotacion, signos de entrada y escalas de fila en modelos MoE, con un caso real y trazable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la fidelidad del motor no se ha medido y que CuteAFD no puede servir los codigos FITQ 2.0 por debajo de 2 bits (`fq0p5`). Los unicos numeros de calidad son los errores NMSE de la codificacion sobre filas de calibracion reservadas:

| Componente | NMSE medio | Peor caso | Umbral |
|---|---|---|---|
| Expertos `fq0p5` (12 matrices muestreadas: gate, up y down de un experto en capas 0, 1 y 3 y capa MTP) | 0,244 | 0,476 | 0,62 |
| Nucleo `fq6` (`lm_head`) | no disponible | 0,000129 | 0,001 |

Menor es mejor; los umbrales detectan una codificacion rota y no son objetivos de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repositorio ocupa 26,94 GB en disco (8 safetensors), por lo que la carga completa ronda esa cifra mas el overhead del runtime.
- GPU recomendadas: no disponible; por tamano, encajaria en A100 40/80 GB, H100 y, con margen justo, en RTX 4090 (24 GB) solo si el motor permite descarga parcial o compresion adicional.
- Cabe en GPU de consumo: previsiblemente en RTX 4090/3090 (24 GB) con margen limite; no confirmado.
- Opciones de despliegue: exclusivamente CuteAFD con su loader FITQ 2.0 (repositorio `tpurtell/cuteafd`). Transformers, vLLM, llama.cpp, Ollama y TGI no pueden cargar este repositorio.
- Latencia y throughput: no disponibles; el autor advierte que el motor no sirve `fq0p5` por debajo de 2 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-K0.5 (este) | 22,79B en pesos; 35B-A3B nominal | no disponible | FITQ 2.0 `fq0p5`/`fq6` | Apache 2.0 | Solo CuteAFD |
| Qwen4-35B-A3B-FITQ2-0.75bpw | 35B-A3B nominal | no disponible | FITQ 2.0 a 0,75 bpw | Apache 2.0 | Solo CuteAFD |
| Qwen4-35B-A3B-FITQ2-1.5bpw | 35B-A3B nominal | no disponible | FITQ 2.0 a 1,5 bpw | Apache 2.0 | Solo CuteAFD |
| Qwen4-35B-A3B-FITQ2-K1.25 | 35B-A3B nominal | no disponible | FITQ 2.0 K1.25 | Apache 2.0 | Solo CuteAFD |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | BF16 | Apache 2.0 | Ecosistema estandar |

Los tres hermanos de codificacion (`0.75bpw`, `1.5bpw`, `K1.25`) se generaron en la misma pasada de encode y comparten calibracion, lo que los convierte en la comparativa natural para medir el coste de bajar a 0,5 bpw.

## Limitaciones y advertencias

- Solo es cargable con el loader FITQ 2.0 de CuteAFD; Transformers, vLLM y el resto de runtimes estandar no pueden cargarlo.
- El motor no sirve los codigos `fq0p5` (por debajo de 2 bits), por lo que no existe ninguna medicion de calidad de inferencia; los NMSE reportados son de reconstruccion de pesos, no de rendimiento de tarea.
- Riesgo alto de degradacion funcional a 0,5 bpw en los expertos enrutados: el peor NMSE muestreado llega a 0,476 frente a un umbral de 0,62.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; todo ello debe heredarse del modelo base sin verificar.
- No hay soporte confirmado de tool calling, agentes ni razonamiento multi-paso tras la cuantizacion.
- Licencia Apache 2.0 heredada; el autor solo cambia la codificacion de pesos, pero la redistribucion debe conservar el aviso de licencia del modelo base.
- Artefacto experimental con 14 descargas y 0 likes; no apto para produccion sin validacion propia.
- La calibracion es limitada (1.898.800 tokens), lo que puede sesgar la reconstruccion hacia dominios agenticos y documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K0.5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Motor CuteAFD: https://github.com/tpurtell/cuteafd
- Encoder FITQ 2.0 (GPTQModel): https://github.com/tpurtell/GPTQModel
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Hermano 0.75 bpw: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-0.75bpw
- Hermano 1.5 bpw: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-1.5bpw
- Hermano K1.25: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K1.25
