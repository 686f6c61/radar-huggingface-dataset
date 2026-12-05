# SargeDev/Qwen4-35B-A3B-Looped-2X

## Resumen

Qwen4-35B-A3B-Looped-2X es una variante modificada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario SargeDev en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) de tipo transformer al que se le ha incorporado un bucle de recurrencia sobre las capas centrales 20 a 29, de modo que dichas capas se ejecutan dos veces por token. El resultado son 50 evaluaciones efectivas de capa frente a las 40 del modelo base, lo que incrementa la profundidad computacional sin aumentar el numero de parametros.

El modelo se distribuye ya fusionado: los deltas de un adaptador LoRA (rango 16, escala 2.0) entrenado sobre las capas 20 a 37 se han integrado en los pesos definitivos. Ademas, incluye un sidecar de recurrencia (`looped_adapter.pt`) que contiene la compuerta de entrada al workspace y los mezcladores entre pasadas, tensores que no pueden plegarse en un forward pass estandar y que requieren un plugin especifico de vLLM para su servicio.

Es relevante ahora porque explora una via poco habitual en modelos abiertos: aumentar la profundidad efectiva mediante recurrencia sobre un subconjunto de capas en lugar de escalar parametros, manteniendo la licencia Apache-2.0 y el formato FP8 del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se publico el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de recurrencia sobre capas 20-29 (2 pasadas por token) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el modelo base se denomina A3B, lo que sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos distribuidos en FP8) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards) + `looped_adapter.pt` (sidecar de recurrencia) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos, en su version FP8. Sobre el se entrena un adaptador LoRA de rango 16 y escala 2.0 que afecta a las capas centrales 20 a 29 y a la coda 30 a 37. La innovacion principal es el bucle: las capas 20 a 29 se ejecutan dos veces por token, alcanzando 50 evaluaciones efectivas de capa frente a las 40 del modelo base. Los deltas del adaptador se han fusionado en los pesos finales y el autor declara verificacion bit-exacta (72 de 72 pesos plegados coinciden con `base + scale·B·A`, y los pesos no objetivo permanecen intactos).

El adaptador se entreno sobre el corpus `SargeDev/jev-distill-corpus-v3` combinado con FineWeb-Edu. La matematica del bucle procede del metodo `alesha-pro/Looped-Qwen3.8-Flash-Next`, con un port a CUDA. Los tensores de recurrencia (compuerta de entrada al workspace y mezcladores entre pasadas por capa) constituyen un estado que no puede plegarse en un forward pass plano, por lo que se distribuyen aparte y requieren el plugin `vllm_looped_qwen4_moe` para el servicio en vLLM. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation, con arquitectura MoE y modo base.
- Razonamiento multi-paso: el bucle sobre las capas centrales esta disenado para aumentar la profundidad efectiva de computo por token, lo que puede beneficiar tareas de razonamiento encadenado.
- Capacidades del modelo base: al derivar de Qwen4-35B-A3B, hereda las capacidades del base, aunque la model card no las detalla.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta cumplimentado.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion en investigacion sobre recurrencia: el modelo sirve para estudiar como afecta la repeticion de capas centrales al rendimiento en tareas de razonamiento, comparando directamente contra el base Qwen4-35B-A3B con el mismo numero de parametros.
- Servicio de generacion de texto en vLLM: desplegable mediante el plugin `vllm_looped_qwen4_moe`, que gestiona el sidecar de recurrencia; adecuado para entornos que ya operan vLLM y quieren probar la variante bucleada.
- Evaluacion comparativa de profundidad efectiva: util para medir si 50 evaluaciones de capa frente a 40 mejoran tareas como matematicas o razonamiento logico, manteniendo el mismo conjunto de pesos.
- Fine-tuning posterior sobre el modelo fusionado: al estar en safetensors y licencia Apache-2.0, se puede partir de estos pesos para adaptaciones adicionales, teniendo en cuenta que el bucle requiere el sidecar.
- Despliegue en infraestructura con GPUs de alta memoria: con 56.800 millones de parametros en FP8 (unos 60 GB de repo), encaja en nodos con varias A100/H100 para experimentos de inferencia a gran escala.
- Base para destilacion o generacion de datos sinteticos: el autor entreno el adaptador sobre un corpus de destilacion, por lo que el modelo puede reutilizarse en pipelines de generacion de datos con contexto largo, siempre que se valide su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 suman aproximadamente 56,8 GB, por lo que se necesitan al menos 60-64 GB de VRAM solo para los pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: H100 80 GB, A100 80 GB o multiples GPUs de 40-48 GB en tensor parallel. No cabe en una RTX 4090 (24 GB) ni en GPUs consumer de 32 GB sin cuantizacion adicional, que no se documenta.
- Opciones de despliegue: vLLM con el plugin `vllm_looped_qwen4_moe` (requerido por el sidecar de recurrencia). No se documenta soporte para llama.cpp, Ollama ni TGI, y el bucle stateful complica su port a esos motores.
- Latencia y throughput: no disponibles. El bucle incrementa el computo por token (50 evaluaciones de capa frente a 40), lo que previsiblemente reduce el throughput respecto al base, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Looped-2X | 56,8B | no disponible | Apache-2.0 | Variante bucleada, requiere plugin vLLM |
| Qwen/Qwen4-35B-A3B (base) | ~35B nominales (56,8B reales segun safetensors del derivado) | no disponible | Apache-2.0 | Modelo original sin bucle, 40 evaluaciones de capa |
| SargeDev/Qwen4-35B-A3B-Looped-2X-adapter | adaptador LoRA | no disponible | no disponible | Adaptador sin fusionar del que deriva este modelo |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes: sin validacion externa ni reportes de la comunidad sobre su calidad o estabilidad.
- El bucle es stateful: no funciona con un forward pass estandar; requiere el sidecar `looped_adapter.pt` y el plugin `vllm_looped_qwen4_moe`, lo que limita la portabilidad a otros motores de inferencia.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Idiomas soportados: no declarados, lo que impide garantizar un rendimiento multilingue concreto.
- Sesgos: no documentados; al entrenarse sobre FineWeb-Edu y un corpus de destilacion, puede heredar sesgos de esas fuentes.
- Licencia Apache-2.0: permite uso comercial, pero el autor indica que se arrastra la licencia del base Qwen, por lo que conviene verificar los terminos del modelo original.
- Verificacion de la fusion: el autor afirma que es bit-exacta, pero no hay una evaluacion independiente que lo confirme.
- Fecha de publicacion futura (diciembre de 2026) y ecosistema muy reciente: la madurez del plugin de vLLM y su mantenimiento no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-2X
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador de origen: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-2X-adapter
- Corpus de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Metodo de bucle de referencia: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
