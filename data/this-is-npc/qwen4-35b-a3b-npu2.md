# This-Is-NPC/Qwen4-35B-A3B-NPU2

## Resumen

Qwen4-35B-A3B-NPU2 es un paquete de despliegue publicado por el usuario This-Is-NPC bajo el paraguas de FastFlowLM, orientado a ejecutar el modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador) sobre la NPU AMD XDNA2 (arquitectura AIE2P) presente en los procesadores Ryzen AI de ultima generacion. No se trata de un modelo entrenado desde cero por el autor, sino de una distribucion empaquetada y cuantizada para un backend de inferencia especifico (FLM), con pesos en formato Q4_K sin perdida y mecanismos de decodificacion especulativa nativos.

El paquete incorpora decodificacion especulativa mediante Multi-Token Prediction (MTP) usando una cabeza borrador (`blk.40`) con vocabulario top-64K multilingue, solapamiento asincrono entre la NPU y la CPU para la fase de verificacion, y muestreo de rechazo exacto cuando la temperatura es mayor que cero. Ademas, incluye una logica de fallback automatico de precision en funcion de la RAM disponible: Q4_K por defecto, Q3_A64 en sistemas con 24 GB y Q2_HQ en sistemas con 16 GB.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: distribuciones de modelos pensadas para aceleradores de borde (NPU integradas en portatiles) en lugar de GPU dedicadas. El autor reporta mediciones sobre un Ryzen AI 5 340 (Krackan Point, XDNA2) con una tasa de aceptacion MTP del 62,9% (2,31 tokens por ciclo) y un pico de hasta 20,2 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tag `qwen4_moe`; detalles de capas y atencion no disponibles |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo, sufijo A3B) |
| Longitud de contexto | 4096 tokens en el ejemplo de ejecucion (`--ctx-len 4096`); maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K sin perdida (por defecto), Q3_A64 (fallback 24 GB), Q2_HQ (fallback 16 GB) |
| Idiomas soportados | No disponible; la cabeza borrador MTP es multilingue con top-64K |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete FLM propietario del backend FastFlowLM (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La informacion disponible describe el paquete de despliegue, no el entrenamiento del modelo base. El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura `35B-A3B`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica destacable del paquete es la integracion de decodificacion especulativa MTP con una cabeza borrador dedicada (`blk.40`) de vocabulario top-64K multilingue, combinada con solapamiento asincrono NPU-CPU: mientras la NPU XDNA2 genera propuestas de tokens, la CPU verifica en paralelo, y se aplica muestreo de rechazo exacto cuando la temperatura es mayor que cero para preservar la distribucion de salida. El backend es FastFlowLM (FLM), etiquetado como `qwen4-moe:35b-a3b`.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B (no verificadas de forma independiente en esta ficha).
- Decodificacion especulativa nativa con MTP: aceptacion medida del 62,9% y 2,31 tokens por ciclo en hardware Ryzen AI 5 340.
- Muestreo de rechazo exacto con temperatura mayor que cero, lo que permite mantener la fidelidad estadistica de la generacion.
- Cabeza borrador MTP multilingue con vocabulario top-64K.
- Fallback automatico de precision segun RAM disponible (Q3_A64 y Q2_HQ).
- Ejecucion sobre NPU AMD XDNA2 (AIE2P) mediante el runtime FLM.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles con Ryzen AI: el paquete esta disenado para ejecutarse en la NPU XDNA2 integrada, liberando la GPU y la CPU para otras tareas y permitiendo usar un MoE de 35B en un equipo de consumo con 32 GB de RAM.
- Asistentes de codigo en el editor: con contexto de 4096 tokens y hasta 20,2 tok/s en hardware de referencia, es viable para autocompletado y explicacion de fragmentos de codigo en local sin conexion a la nube.
- Procesamiento por lotes de documentos en el borde: el fallback a Q3_A64 o Q2_HQ permite desplegar el modelo en equipos con 16 o 24 GB de RAM para resumir y clasificar texto ofimatico.
- Prototipado de agentes con decodificacion especulativa: el muestreo de rechazo exacto con temperatura positiva hace que el paquete sea adecuado para experimentar con generacion estocastica controlada en pipelines de agentes.
- Evaluacion de rendimiento en NPU: util para investigadores que comparan throughput de MoE en XDNA2 frente a GPU, usando las metricas de aceptacion MTP y tokens por ciclo como referencia.
- Despliegue de bajo consumo energetico: al ejecutarse en NPU en lugar de GPU dedicada, encaja en escenarios donde el consumo y la temperatura son criticos, como estaciones de trabajo silenciosas o equipos empotrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta metricas de inferencia sobre Ryzen AI 5 340 (Krackan Point, XDNA2):

| Metrica | Valor |
|---|---|
| Tasa de aceptacion MTP | 62,9% |
| Tokens por ciclo | 2,31 |
| Pico de throughput | Hasta 20,2 tok/s |
| RAM activa recomendada | 32 GB o mas (~19,8 GiB en uso) |

## Requisitos de hardware

- VRAM/RAM: se recomienda 32 GB o mas de RAM del sistema, con aproximadamente 19,8 GiB activos en la configuracion Q4_K. En sistemas con 24 GB el paquete cambia automaticamente a Q3_A64, y con 16 GB a Q2_HQ.
- Acelerador: NPU AMD XDNA2 (AIE2P), presente en procesadores Ryzen AI; el ejemplo medido es un Ryzen AI 5 340 (Krackan Point).
- GPU dedicada: no requerida; el diseno es especifico para NPU AMD, no para CUDA ni ROCm.
- Cabe en GPU de consumo: no aplica, ya que el backend es FLM sobre NPU; no se documenta soporte para RTX 4090, A100 o H100.
- Opciones de despliegue: runtime FastFlowLM (FLM) con el comando `flm run qwen4-moe:35b-a3b --ctx-len 4096`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 20,2 tok/s de pico y 2,31 tokens por ciclo con 62,9% de aceptacion MTP en el hardware de referencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables en la misma categoria (MoE de ~35B con ~3B activos empaquetados para NPU AMD) ni resultados de benchmarks que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El paquete no incluye resultados de benchmarks de calidad; no hay evidencia publicada en la informacion disponible sobre el rendimiento real del modelo base en tareas estandar.
- El contexto documentado en el ejemplo es de 4096 tokens; no se especifica el maximo nativo ni si el paquete lo limita.
- Dependencia total del runtime FastFlowLM y de la NPU AMD XDNA2: no es portable a GPU NVIDIA, AMD ROCm ni CPU convencional segun la informacion disponible.
- El fallback de precision a Q3_A64 y Q2_HQ en sistemas con poca RAM degrada la calidad de forma no cuantificada por el autor.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; solo se indica que la cabeza borrador MTP es multilingue con top-64K, lo que no equivale a la cobertura linguistica del modelo completo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime FLM por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/This-Is-NPC/Qwen4-35B-A3B-NPU2
- FastFlowLM (runtime FLM): no disponible en la informacion proporcionada
- Documentacion de AMD XDNA2 / AIE2P: no disponible en la informacion proporcionada
- Paper o blog del modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
