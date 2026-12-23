# trackmeifyoucan/Qwen4-35B-A3B-Unbound-LiteRT

## Resumen

Qwen4-35B-A3B-Unbound-LiteRT es un paquete de pesos en formato `.litertlm` (LiteRT-LM) que empaqueta la variante sin censura `nokeepai/Qwen4-35B-A3B-Unbound` v2.0 del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. Lo publica el usuario `trackmeifyoucan` el 22 de diciembre de 2026, partiendo de los pesos BF16 de Unbound y de los contenedores oficiales `litert-community/Qwen4-35B-A3B`, y esta pensado para ejecutarse con la libreria LiteRT-LM de Google en GPU NVIDIA (backend TensorRT-RTX) y Apple Silicon (backend Metal).

El interes practico de esta ficha reside en que ofrece una via de despliegue local de un MoE grande con cuantizaciones agresivas (Q4, Q3 y Q2) que reducen el peso a 29,40 GB, 26,76 GB y 21,99 GB respectivamente, permitiendo ejecutar el modelo en tarjetas de 24 GB de VRAM o equipos Apple con 32 GB de memoria unificada. La conversion preserva la torre de vision original, los embeddings PLE (per-layer n-gram embeddings), los embeddings de entrada, el tokenizador y los grafos de inferencia del contenedor oficial, por lo que la arquitectura subyacente es identica a la del Qwen4-35B-A3B de referencia.

Sin embargo, conviene senalar que la informacion disponible es muy escasa: la model card no documenta datos de entrenamiento, benchmarks, idiomas soportados ni contexto maximo, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. Todo lo que no aparece explicitamente en la model card se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con torre de vision multimodal y embeddings PLE (per-layer n-gram embeddings) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (INT4 blockwise + INT8), Q3 (SBR Kronecker INT4/INT2 + INT8), Q2 (SBR Kronecker INT2/INT4 + INT8) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun indica el propio nombre del checkpoint. La variante Unbound v2.0 de `nokeepai` parte de los pesos BF16 del modelo base y aplica un proceso de abliteracion o eliminacion de censura; la model card no detalla la metodologia exacta ni el volumen de datos utilizados en ese proceso. El paquete LiteRT-LM se construye transplantando esos pesos BF16 dentro de los contenedores oficiales `litert-community/Qwen4-35B-A3B`, conservando de forma bit-exacta la torre de vision, los embeddings PLE, los embeddings de entrada, el tokenizador y los grafos de inferencia.

Las cuantizaciones emplean esquemas distintos: Q4 usa cuantizacion blockwise INT4 combinada con INT8; Q3 y Q2 usan un esquema SBR Kronecker con mezclas de INT4 e INT2 mas INT8. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal. El pipeline de conversion, la skill de IA asociada y los benchmarks se publican en el repositorio `github.com/trackme518/abliterated_qwen4_moe_to_litertlm`, pero los resultados concretos no aparecen en la model card.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE con 3B de parametros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Capacidad multimodal: la model card indica que se preserva la torre de vision original del contenedor oficial, por lo que se espera soporte de entrada de imagenes (no se detalla la resolucion ni el formato admitido).
- Variante "uncensored": los pesos provienen de `Qwen4-35B-A3B-Unbound`, disenado para reducir los rechazos de contenido.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Modo de pensamiento (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en estacion de trabajo con RTX 4090: el paquete Q4 (29,40 GB) o Q3 (26,76 GB) se ejecuta con `litert-lm run --backend=npu` sobre una GPU de 24 GB de VRAM, permitiendo pruebas de un MoE de 35B sin depender de la nube.
- Despliegue en Apple Silicon: los paquetes Q4, Q3 y Q2 encajan en equipos con 32 GB o 24 GB de memoria unificada mediante el backend Metal (`--backend=gpu`), lo que facilita prototipos en portatiles Mac.
- Experimentacion con modelos sin censura: investigadores que estudian el efecto de la abliteracion sobre el comportamiento del modelo pueden comparar esta variante con el Qwen4-35B-A3B original usando los mismos contenedores LiteRT-LM.
- Analisis de imagenes en local: al conservarse la torre de vision bit-exacta, el modelo puede usarse para tareas de descripcion o extraccion de informacion de imagenes en entornos sin conexion, siempre que el contexto y la resolucion lo permitan (no documentados).
- Evaluacion de cuantizacion extrema: los tres niveles Q4, Q3 y Q2 permiten medir la degradacion de calidad al bajar de INT4 a INT2/INT4 en un MoE grande, un caso de estudio util para quien disena pipelines de cuantizacion.
- Generacion de texto en entornos con restricciones de memoria: el paquete Q2 (21,99 GB) habilita ejecutar el modelo en GPUs de 16 GB de VRAM, aunque con mayor riesgo de perdida de calidad.
- Integracion en aplicaciones LiteRT-LM: al usar el formato nativo de la libreria de Google, el modelo puede cargarse directamente en aplicaciones que ya consuman contenedores `.litertlm`, sin conversion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de conversion para consultar benchmarks, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 29,40 GB (Q4), 26,76 GB (Q3) y 21,99 GB (Q2) segun el tamano de los ficheros; el consumo real en ejecucion depende del backend y del contexto, que no se documenta.
- GPU recomendadas: RTX 4090 (24 GB) para Q4 y Q3; GPUs de 16 GB para Q2; Apple Silicon con 32 GB o mas de memoria unificada para Q4 y Q3, y 24 GB para Q2.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4/Q3 y en GPUs de 16 GB con Q2, segun la propia model card.
- Opciones de despliegue: LiteRT-LM (`litert-lm run`), con backend TensorRT-RTX (`--backend=npu`) en NVIDIA y Metal (`--backend=gpu`) en macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-LiteRT | 35B totales / 3B activos | no disponible | Apache-2.0 | `.litertlm` | Hugging Face (0 descargas, 0 likes) |
| nokeepai/Qwen4-35B-A3B-Unbound v2.0 | 35B totales / 3B activos | no disponible | Apache-2.0 | BF16 | Hugging Face |
| litert-community/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 | `.litertlm` | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors (no confirmado en la informacion) | Hugging Face |

Los tres modelos comparables comparten arquitectura y licencia; la diferencia principal de esta ficha es el origen de los pesos (variante Unbound sin censura) y el empaquetado en tres niveles de cuantizacion dentro de contenedores LiteRT-LM. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al tratarse de una variante sin censura, es previsible una menor tendencia a rechazar peticiones, lo que traslada al usuario la responsabilidad de filtrado.
- Limitaciones de contexto o idioma: no documentadas; se desconoce la ventana de contexto maxima y los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card exige respetar los ficheros `LICENSE` y `NOTICE` de los modelos base y de los contenedores de referencia.
- Caveats para produccion: el repositorio registra 0 descargas y 0 likes, no hay benchmarks publicados en la model card y la fecha de creacion es muy reciente (22 de diciembre de 2026), por lo que la madurez y el soporte de la conversion no estan contrastados.
- La cuantizacion Q2 (INT2/INT4) puede degradar significativamente la calidad frente a Q4; no hay datos que cuantifiquen esa perdida.
- El formato `.litertlm` esta atado al ecosistema LiteRT-LM; no se documenta compatibilidad con otros runners como vLLM o llama.cpp.
- La model card no especifica el pipeline de la tarea en Hugging Face (aparece como "no disponible"), lo que puede afectar a la integracion automatica con herramientas de la plataforma.

## Enlaces

- Repositorio del modelo: https://huggingface.co/trackmeifyoucan/Qwen4-35B-A3B-Unbound-LiteRT
- Modelo base sin censura: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Contenedores LiteRT-LM de referencia: https://huggingface.co/litert-community/Qwen4-35B-A3B
- Repositorio de conversion y benchmarks: https://github.com/trackme518/abliterated_qwen4_moe_to_litertlm
- Sitio del autor de los pesos Unbound: https://nokeep.ai
