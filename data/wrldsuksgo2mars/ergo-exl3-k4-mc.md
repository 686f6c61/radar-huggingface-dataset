# wrldsuksgo2mars/Ergo-EXL3-K4-MC

## Resumen

Ergo-EXL3-K4-MC es una cuantizacion de 4 bits del checkpoint Amazon-FMR/Ergo-bf16, un modelo de mezcla de expertos (MoE) publicado por Amazon FMR. El autor de esta version, wrldsuksgo2mars, aplica el esquema EXL3 (ExLlamaV3) con codebook MUL1 para comprimir el modelo base manteniendo los expertos enrutados a K4 bits y una "core" (atencion, proyecciones densas, experto compartido y cabeza de salida) a K8 o K6 bits segun la vista.

La innovacion principal es la estructura "multi-core": un unico repositorio de 629,6 GB contiene varias vistas que comparten los mismos expertos enrutados K4 y los embeddings, routers, normalizacion y escalas residuales de origen, pero difieren en la precision de la core. Esto permite elegir entre la vista original (552,24 GiB indexados), k8-compact (532,87 GiB) y k6-compact (528,03 GiB) sin duplicar el peso de los expertos.

El modelo es relevante para quienes necesitan desplegar el modelo Ergo original en infraestructura con memoria limitada, ya que reduce el espacio de almacenamiento y la VRAM necesaria a costa de una perdida de precision controlada y medida (NMSE en validacion con limites de 0,01 para K4, 0,001 para K6 y 0,0001 para K8). La libreria de carga es cuteafd, no disponible en el ecosistema estandar de transformers o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, cuantizada con EXL3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (calibracion con ventanas de hasta 2.048 tokens) |
| Tipos de cuantizacion | 4 bits en expertos enrutados (K4); core a 8 bits (K8) o 6 bits (K6) segun vista; codebook MUL1 0x83DCD12D |
| Idiomas soportados | no disponible (calibracion incluye texto multilingue) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (indexado con cuteafd-mc.json para las vistas compactas) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Amazon FMR, del que esta ficha no recibe detalles de arquitectura interna (numero de expertos, dimension oculta, atencion). La cuantizacion EXL3 se construyo a partir del checkpoint BF16 en la revision f47e685ec4b5095a088e05cc514a4026859f9ed. Los expertos enrutados se comprimen a K4 bits; la core (atencion, proyecciones densas, experto compartido y cabeza) se genera a K8 y K6 desde la misma matriz Hessiana, dando lugar a las vistas k8-compact y k6-compact.

El proceso de calibracion uso, en orden, 1.019.833 tokens agenticos, 512.000 tokens de texto estandar ExLlamaV3 y 308.342 tokens de contexto largo, con ventanas de hasta 2.048 tokens. Se empleo codebook MUL1 con semilla 787 y regularizacion sigma 0,025, acumulacion de Hessiano en FP32 sobre grupos de filas acotados sumados en FP64, y orden causal por capas con replay de expertos K4. Para las proyecciones down enrutadas, el peso de fila de calibracion es el coeficiente de ruta nativo dividido por la RMS de la salida down de origen (incluyendo epsilon); las proyecciones down compartidas usan la RMS reciproca con coeficiente unitario. La recuperacion de filas bajas emplea las rutas top-8 naturales, candidatos 9-16 y observaciones identidad hasta alcanzar 1.024. Los limites de NMSE en validacion son 0,01 (K4), 0,001 (K6) y 0,0001 (K8). El CSV por modulo registra el error medido y los bits por peso (incluyendo escalas) de los 32.770 encodes.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Ergo, sin datos especificos en esta ficha.
- Codigo y matematicas: la calibracion cubre codigo fuente real y matematicas resueltas, lo que preserva mejor estas capacidades tras la cuantizacion.
- Function calling / tool calling: la calibracion incluye esquemas de llamada a funciones y trazas agenticas, lo que sugiere soporte de tool calling en el modelo base.
- Razonamiento multi-paso y agentes: la calibracion incluye trazas agenticas multi-turno de 16K y 32K, indicando capacidad agentica en el modelo base.
- Multilingue: la calibracion incluye texto multilingue, aunque no se detallan los idiomas.
- Contexto largo: calibracion con ventanas de hasta 2.048 tokens y trazas de 16K/32K; la longitud de contexto real del modelo base no se especifica.

## Casos de uso

- Despliegue del modelo Ergo en GPUs con VRAM limitada: la vista k6-compact (528,03 GiB indexados) reduce el espacio frente a la vista original (552,24 GiB) manteniendo los expertos K4, adecuada para servidores con memoria ajustada.
- Inferencia de codigo asistida: la calibracion con codigo fuente real y esquemas de function calling permite usar el modelo en asistentes de programacion que necesitan llamar a herramientas.
- Agentes autonomos multi-paso: las trazas agenticas de 16K/32K en calibracion respaldan su uso en pipelines de agentes que encadenan llamadas a funciones y razonamiento.
- Razonamiento matematico: la calibracion con matematicas resueltas preserva la capacidad de resolver problemas paso a paso en entornos educativos o de analisis.
- Procesamiento de documentos largos: la calibracion con QA sobre documentos largos y ventanas de contexto extendidas lo hace apto para extraccion y resumen de documentacion tecnica.
- Investigacion sobre cuantizacion: el repositorio incluye un CSV con el error por modulo de los 32.770 encodes, util para estudiar el impacto de EXL3 en modelos MoE.
- Servicio multilingue: la calibracion con texto multilingue permite atender consultas en varios idiomas, aunque sin garantia de cobertura completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta limites de NMSE en validacion (K4 0,01; K6 0,001; K8 0,0001) y un CSV con el error medido por modulo, no metricas de tareas como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 629,6 GB; las vistas indexadas van de 528,03 GiB (k6-compact) a 552,24 GiB (original). La inferencia requiere al menos esa memoria en GPU o un esquema de offload a CPU/RAM.
- GPU recomendadas: no disponible; por tamano, requiere nodos multi-GPU de clase A100/H100 con 80 GB por tarjeta (minimo 7-8 GPUs para la vista mas pequena, mas overhead).
- Consumer GPU: no cabe en ninguna GPU de consumo individual (RTX 4090 con 24 GB, etc.) sin offload masivo a RAM.
- Opciones de despliegue: requiere un loader compatible con Ergo y EXL3 MUL1; la libreria declarada es cuteafd, con indices de core compacta en cuteafd-mc.json. No se confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-EXL3-K4-MC | no disponible | no disponible | EXL3 K4/K6/K8 | amazon-ergo-open-weight-license | Hugging Face (cuteafd) |
| Amazon-FMR/Ergo-bf16 (base) | no disponible | no disponible | BF16 | amazon-ergo-open-weight-license | Hugging Face |
| Alternativas MoE cuantizadas de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: los expertos enrutados estan a 4 bits y la core a 6 u 8 bits; el error esta acotado por NMSE en validacion, pero puede degradar tareas sensibles.
- Fuga entre splits: la model card reconoce que algunas ventanas de la misma traza de origen aparecen tanto en calibracion como en validacion, lo que puede infraestimar el error real.
- Tooling limitado: requiere un loader especifico (cuteafd) con soporte EXL3 MUL1; no hay confirmacion de soporte en frameworks estandar.
- Tamano prohibitivo: 629,6 GB de repositorio y mas de 528 GiB indexados impiden su uso en hardware de consumo.
- Idiomas y contexto reales no documentados: no se especifican los idiomas cubiertos ni la longitud de contexto nativa del modelo base.
- Licencia restrictiva: amazon-ergo-open-weight-license; revisar terminos de uso comercial en LICENSE.md antes de produccion.
- Riesgo de alucinacion: inherente al modelo base, no cuantificado en esta ficha.
- Sesgos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/Ergo-EXL3-K4-MC
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Licencia: LICENSE.md (en el repositorio)
- ExLlamaV3: no disponible en la informacion proporcionada
