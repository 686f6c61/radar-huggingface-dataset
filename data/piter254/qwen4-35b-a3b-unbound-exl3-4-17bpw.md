# Piter254/Qwen4-35B-A3B-Unbound-exl3-4.17bpw

## Resumen

Piter254/Qwen4-35B-A3B-Unbound-exl3-4.17bpw es una cuantizacion EXL3 de 4,17 bits por peso del modelo nokeepai/Qwen4-35B-A3B-Unbound, a su vez derivado de la familia Qwen4 con arquitectura MoE (Mixture of Experts). El modelo original declara 35B de parametros totales con 3B activos por token, aunque el repositorio de safetensors contiene 10.683.599.344 parametros materializados, una discrepancia habitual en cuantizaciones EXL3 donde parte de los expertos se almacenan en formato comprimido. El autor de la cuantizacion es Piter254, un tercero no afiliado a Alibaba.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion para despliegue en GPUs con poca VRAM, no de un modelo nuevo. El repo ocupa 32,0 GB y esta pensado para inferencia con el runtime ExLlamaV3, que permite cargar modelos EXL3 en GPUs consumer de gama alta (24 GB o mas) con offload parcial. La licencia Apache 2.0 heredada del modelo base facilita el uso comercial, pero la falta de benchmarks publicados y de descargas (0 descargas, 0 likes en el momento de la consulta) implica que su calidad no esta validada por la comunidad.

El contexto, la composicion exacta del dataset de entrenamiento y los detalles del pipeline de alineacion del modelo original no estan disponibles en la informacion proporcionada. La model card del autor se limita a indicar que es una cuantizacion de 4,17 bpw con datos de calibracion tomados de turboderp/Qwen4-35B-A3B-exl3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (familia Qwen4), segun tags del repo |
| Parametros totales | 35B declarados en el nombre; 10.683.599.344 materializados en safetensors |
| Parametros activos | 3B por token (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,17 bits por peso |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional por token a costa de un mayor footprint de memoria. Esta version concreta es una cuantizacion EXL3 realizada por Piter254 sobre nokeepai/Qwen4-35B-A3B-Unbound, empleando datos de calibracion del repositorio turboderp/Qwen4-35B-A3B-exl3. EXL3 es un formato de cuantizacion de ExLlamaV3 orientado a pesos de 4 bits con escalas y offsets por grupo, disenado para inferencia eficiente en GPU.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original paso por RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) mas alla de la propia cuantizacion EXL3. El tag "Unbound" del modelo base sugiere alguna modificacion respecto al Qwen4 original, pero su naturaleza no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles, chino y otros idiomas (tag multilingual).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4.
- Capacidad de mezcla de expertos: 3B parametros activos por token sobre 35B totales.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues limitadas a los idiomas declarados (en, zh, multilingual).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Despliegue en GPU consumer de 24 GB: la cuantizacion EXL3 a 4,17 bpw permite cargar un MoE de 35B en una RTX 4090 con offload parcial, algo inviable en BF16.
- Prototipado de aplicaciones de texto en ingles y chino: el modelo cubre ambos idiomas y puede usarse para generar borradores, resumenes y respuestas en un entorno de desarrollo.
- Servicio de inferencia de bajo coste: al activar solo 3B parametros por token, el throughput por token es menor que el de un denso de 35B, adecuado para cargas con presupuesto de computo ajustado.
- Experimentacion con cuantizaciones EXL3: util para evaluar la perdida de calidad de 4,17 bpw frente al modelo original en tareas concretas del propio pipeline.
- Generacion de texto multilingue en entornos con licencia Apache 2.0: permite integrar el modelo en productos comerciales sin restricciones de licencia adicionales.
- Base para fine-tuning ligero o evaluacion interna: el formato safetensors EXL3 es compatible con el ecosistema ExLlamaV3, lo que facilita pruebas controladas antes de adoptar el modelo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 32,0 GB, por lo que la inferencia completa requiere al menos 32 GB de VRAM; con offload a RAM del sistema puede ejecutarse en GPUs de 24 GB con latencia mayor.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 24 GB (con offload), RTX 6000 Ada 48 GB.
- Cabe en GPU consumer: si, en RTX 4090 24 GB solo con offload parcial; en GPUs de 16 GB o menos, no de forma practica.
- Opciones de despliegue: ExLlamaV3 (runtime nativo para EXL3); no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Piter254/Qwen4-35B-A3B-Unbound-exl3-4.17bpw | 35B totales / 3B activos | no disponible | apache-2.0 | EXL3 safetensors | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible | no disponible | safetensors | Hugging Face |
| turboderp/Qwen4-35B-A3B-exl3 | 35B totales / 3B activos | no disponible | no disponible | EXL3 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 4,17 bpw: puede degradar la calidad respecto al modelo original, especialmente en tareas de razonamiento y codigo.
- Sin benchmarks publicados: no hay evidencia de rendimiento que respalde su uso en produccion.
- Sin descargas ni validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta.
- Contexto no documentado: se desconoce la ventana maxima, lo que impide planificar tareas de contexto largo.
- Idiomas limitados: solo en, zh y multilingual; el rendimiento en castellano no esta garantizado.
- Compatibilidad restringida: el formato EXL3 requiere ExLlamaV3; no es portable a otros runtimes sin conversion.
- Discrepancia de parametros: el nombre indica 35B pero los safetensors materializan 10,68B, lo que puede afectar a la planificacion de memoria.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones que lo cuantifiquen.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Piter254/Qwen4-35B-A3B-Unbound-exl3-4.17bpw
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Calibracion EXL3: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
