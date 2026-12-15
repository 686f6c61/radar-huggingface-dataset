# Snapkitty/nano-gemini

## Resumen

Nano-Gemini es un modelo fundacional de series temporales de tamano nano (aproximadamente 0,30 millones de parametros) desarrollado por Snapkitty. Implementa un contrato de inferencia inspirado en TimesFM-3 (patch de 32, RevIN, cabeza de cuantiles por patch, decodificacion no autoregresiva y soporte de covariables) sobre un backbone de tipo decoder Gemma con atencion GQA, RoPE y bloques GeGLU. El repositorio incluye tambien una especificacion no publicada, denominada G6, de 6.157.679.744 parametros (d_model=4096, 28 capas) que no se distribuye.

El modelo resuelve el problema de disponer de un pipeline ejecutable y entrenable de forecasting multivariante con cuantiles (0,1 a 0,9) que cabe en una GPU de consumo (RTX 3080 de 10 GB), a diferencia de la especificacion G6, que requeriria 24 GB en FP32 o unos 3 GB en Int4. Su relevancia actual radica en que sirve como referencia verificable de arquitectura y recuento de parametros, no como un modelo con pesos entrenados publicados.

La informacion disponible no incluye pesos entrenados, datos de entrenamiento, resultados de benchmarks ni idiomas soportados; el modelo se presenta como una implementacion de contrato con inferencia de referencia en NumPy y modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder tipo Gemma para series temporales: GQA causal de secuencia y de variate, RoPE (base 10k), QK-Norm, GeGLU, adaptador residual 192 -> d_model y cabeza de cuantiles híbrida C+D |
| Parametros totales | ~0,30M (Nano, 64x4); especificacion G6: 6.157.679.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (input_patch_len=32, output_patch_len=64; horizonte configurable en inferencia) |
| Tipos de cuantizacion | no disponible (la especificacion G6 menciona Int4 como opcion de despliegue) |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (Sovereign Source v1.0, BSL-1.1 y AGPL-3.0) |
| Formato de pesos | no disponible (el repositorio describe un parser de GGUF de `sovereign-gemini-gguf`, pero no se distribuyen pesos de Nano-Gemini) |

## Arquitectura y entrenamiento

Nano-Gemini sigue un pipeline de forecasting de series temporales: interpolacion de NaN y left-pad a 32, normalizacion RevIN con media y desviacion acumuladas, patch de 32, adaptador residual de 192 a `d_model` que incorpora el patch de entrada, el desplazamiento de covariables futuras y dos canales de mascara, pila de bloques Gemma (4 capas en Nano, 28 en G6) con GQA causal de secuencia y opcionalmente de variate, RoPE con base 10k, QK-Norm y GeGLU, cabeza de cuantiles híbrida C+D de 64x9 por patch, inversa de RevIN y cosido con mezcla por solapamiento y reincorporacion de tendencia. El recuento de parametros por componente se detalla en el repositorio: unos 57k por capa en Nano (GQA de secuencia 16.512, GQA de variate 16.512, GeGLU 24.576, RMSNorm 256/384), unos 8k en el adaptador residual y unos 37k en la cabeza de cuantiles.

El autor indica explicitamente que no reclama detalles de entrenamiento: la mezcla de datos, la funcion de perdida y el optimizador estan marcados como desconocidos. Tampoco se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La model card aclara que Gemma no es un modelo de series temporales y que el adaptador residual es el unico mapeo aprendido del espacio de patches continuos al espacio oculto de Gemma. Se menciona que el modelo se ha extraido ("cherry-picked") de `sovereign-gemini-gguf` y `ahmad-foundations`, sin mas detalle sobre el proceso.

## Capacidades

- Forecasting multivariante de series temporales con salida puntual y 9 cuantiles (0,1 a 0,9) por patch.
- Inferencia no autoregresiva con horizonte configurable (en el ejemplo de la model card, horizonte 8).
- Soporte de covariables pasadas solas y de covariables pasadas y futuras, siguiendo el contrato de TimesFM-3.
- Manejo de valores NaN mediante interpolacion y left-pad a 32.
- Normalizacion RevIN con estadisticos acumulados y cosido con mezcla por solapamiento.
- Implementacion de referencia en NumPy sin pesos y modelo PyTorch con recuento de parametros verificable.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Prototipado de pipelines de forecasting: el modelo permite validar el contrato de entrada y salida (target `(V, T)`, covariables `(C, T)` y `(C, T+H)`, salida `(V, H)` y cuantiles `(V, H, 9)`) antes de invertir en modelos de mayor tamano, gracias a su ejecucion en NumPy y PyTorch.
- Docencia e investigacion en arquitecturas de series temporales: al ser una miniatura fiel del pipeline TimesFM-3 con backbone Gemma, sirve para estudiar GQA, RoPE, GeGLU, RevIN y cabezas de cuantiles con un coste computacional minimo.
- Verificacion de recuentos de parametros y presupuestos de memoria: la funcion `G6_PARAMS` y `NANO_PARAMS` permite auditar el desglose por componente y planificar el despliegue de la especificacion G6 (24 GB en FP32, unos 3 GB en Int4).
- Desarrollo en equipos con GPU de consumo: el modelo Nano cabe en una RTX 3080 de 10 GB y permite entrenar y ejecutar en local sin infraestructura dedicada.
- Generacion de previsiones con intervalos de confianza: la cabeza de cuantiles produce 9 cuantiles por patch, util para escenarios de demanda, energia o finanzas donde se necesita incertidumbre calibrada.
- Integracion en pipelines de CI/CD de modelos de forecasting: las pruebas de forma y contrato (`forecast.shape == (V, H)`, `quantiles.shape == (V, H, 9)`) se pueden ejecutar como tests automaticos sin necesidad de pesos.
- Evaluacion comparativa de contratos de inferencia: permite contrastar el contrato TimesFM-3 frente a otras implementaciones antes de adoptar una libreria de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de error (MAE, MSE, MASE, CRPS) ni comparaciones cuantitativas con TimesFM u otros modelos de series temporales.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo Nano (~0,30M de parametros) ocupa unos pocos MB en FP32, por lo que cabe en cualquier GPU de consumo; la especificacion G6 requiere 24 GB en FP32 o unos 3 GB en Int4.
- GPU recomendadas: RTX 3080 de 10 GB para Nano (segun la model card); para G6, GPU de 24 GB o superior (A100, H100, RTX 4090) en FP32.
- Cabe en GPU de consumo: si, Nano cabe en RTX 3080 10 GB y en GPUs inferiores; G6 no cabe en 10 GB.
- Opciones de despliegue: PyTorch (`src/model.py`) y NumPy (`src/inference.py`); la model card menciona un parser de GGUF (`sovereign-gemini-gguf`) pero no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nano-Gemini (Nano) | ~0,30M | no disponible (patch 32, output 64) | Series temporales, contrato TimesFM-3 sobre backbone Gemma | snapkitty-tri-license (Sovereign Source v1.0, BSL-1.1, AGPL-3.0) | Repositorio publico; sin pesos entrenados documentados |
| Nano-Gemini (G6, especificacion) | 6.157.679.744 | no disponible | Igual que Nano, a escala 4096x28 | snapkitty-tri-license | Solo especificacion, no distribuido |
| TimesFM-3 | no disponible en la informacion | no disponible | Series temporales con patch 32, RevIN y cuantiles | no disponible en la informacion | Referencia del contrato; no se compara en la model card |

No se dispone de datos de rendimiento ni de parametros de TimesFM-3 en la informacion proporcionada, por lo que la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- No se distribuyen pesos entrenados: el repositorio contiene la arquitectura y la inferencia de referencia, pero no un modelo entrenado con datos reales.
- Los detalles de entrenamiento (mezcla de datos, perdida, optimizador) estan marcados como desconocidos por el propio autor.
- La especificacion G6 (6,15B) no se publica; solo esta disponible el modelo Nano de ~0,30M.
- El autor aclara que no es Google TimesFM ni contiene pesos de Google, pese a la denominacion "Gemini" y al backbone Gemma.
- Licencia tri-licenciada (Sovereign Source v1.0, BSL-1.1 y AGPL-3.0): las restricciones de uso comercial dependen de la version elegida y deben revisarse en el fichero LICENSE antes de cualquier despliegue en produccion.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero las previsiones carecen de validacion con datos reales al no haber pesos entrenados.
- La informacion de la model card esta parcialmente truncada, por lo que pueden faltar detalles sobre el proceso de entrenamiento y evaluacion.
- No se documentan opciones de cuantizacion ni formatos de pesos para el modelo Nano.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/nano-gemini
- Licencia: https://huggingface.co/Snapkitty/nano-gemini/blob/main/LICENSE
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/nano-gemini
