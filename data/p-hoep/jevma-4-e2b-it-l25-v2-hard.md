# p-hoep/jevma-4-E2B-it-L25-v2-hard

## Resumen

jevma-4-E2B-it-L25-v2-hard es un modelo de la familia jevma, desarrollado por el usuario p-hoep, publicado como un fine-tuning de segunda etapa ("stage-2 hard") del checkpoint p-hoep/jevma-4-E2B-it-L25-v2. Se distribuye como un build en bf16 orientado a clasificacion de texto y a contextos largos de 2048 tokens, con un total de 3.303.875.865 parametros segun los pesos en safetensors. El modelo se apoya en la arquitectura gemma4_text y anade la etiqueta "equivariant", aunque la model card no detalla en que consiste esa propiedad ni como se implementa.

El modelo esta pensado para tareas de clasificacion y evaluacion dentro del ecosistema propio del autor, JevBench, con suites denominadas easy, original y hard. Su relevancia es limitada fuera de ese ecosistema: cuenta con una unica descarga, no tiene likes y la informacion publica es muy escasa. La model card se centra casi exclusivamente en los resultados de JevBench y en las variantes cuantizadas (8bit, 4bit y ONNX Q4), sin documentar el proceso de entrenamiento, los datos utilizados mas alla de una referencia al dataset SargeDev/jev-distill-corpus-v3, ni las capacidades generales del modelo.

La licencia es Apache 2.0 y el unico idioma declarado es el ingles. El pipeline declarado es text-classification, aunque las etiquetas incluyen "it" (instruction-tuned) y "long-context", lo que sugiere un uso mas amplio que la mera clasificacion. No obstante, al no haber documentacion adicional, cualquier uso fuera de la clasificacion debe considerarse no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_text (transformer decoder, segun la etiqueta del repo); propiedad "equivariant" no documentada |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (segun la model card: "long-context (2048-token)") |
| Tipos de cuantizacion | bf16 (este repo); variantes 8bit, 4bit y ONNX Q4 publicadas aparte |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como un build de "stage-2 hard" del checkpoint p-hoep/jevma-4-E2B-it-L25-v2, con pesos en bf16 y ventana de contexto de 2048 tokens. La etiqueta gemma4_text sugiere una arquitectura transformer decoder de la familia Gemma 4, y la etiqueta "equivariant" apunta a alguna forma de equivarianza estructural, pero no se proporciona ninguna descripcion tecnica de como se implementa ni de que capas la incorporan.

Respecto al entrenamiento, solo se indica el dataset SargeDev/jev-distill-corpus-v3, lo que sugiere un proceso de destilacion, y la denominacion "it" indica ajuste por instrucciones. No se documentan el numero de tokens de entrenamiento, la composicion del corpus, ni si hubo RLHF, DPO u otra fase de alineacion. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Clasificacion de texto: es el pipeline declarado y el uso principal documentado, con metricas de exactitud y calibracion (ECE, Brier) en las suites de JevBench.
- Contexto largo: ventana de 2048 tokens, adecuada para documentos y conversaciones de longitud media.
- Ajuste por instrucciones: la etiqueta "it" indica que el modelo fue ajustado para seguir instrucciones, aunque no se detallan las tareas cubiertas.
- Evaluacion calibrada: la model card reporta ECE y Brier score, lo que sugiere que el modelo produce probabilidades utilizables para evaluacion de confianza.
- Capacidades multilingues: no disponibles; solo se declara ingles.
- Tool calling, function calling, agentes y razonamiento multi-paso: no documentados.
- Vision, audio y modo de razonamiento explicito: no documentados.

## Casos de uso

- Clasificacion de documentos en ingles: el modelo puede asignar etiquetas a textos de hasta 2048 tokens, con probabilidades calibradas (ECE de 0,0326 en la suite easy), lo que permite umbrales de decision fiables.
- Moderacion de contenido en ingles: su pipeline de text-classification y su calibracion lo hacen apto para puntuar textos y derivar decisiones automaticas con umbrales ajustables.
- Enrutamiento de tickets o consultas: clasificar entradas de usuario en categorias antes de derivarlas a un sistema mayor, aprovechando la ventana de 2048 tokens para incluir contexto de la conversacion.
- Evaluacion de calidad de respuestas generadas: usar el modelo como clasificador auxiliar en pipelines de evaluacion, apoyandose en las metricas de calibracion reportadas.
- Experimentacion academica con modelos equivariantes: la etiqueta "equivariant" lo hace interesante como objeto de estudio, aunque sin documentacion tecnica el analisis requerira inspeccionar los pesos.
- Despliegue en entornos con recursos limitados: la variante ONNX Q4 ocupa 1,97 GB y reporta 64,3 ms de latencia p50 en la suite original, lo que permite ejecucion en CPU o GPU de gama baja.
- Filtrado previo en pipelines de datos: clasificar grandes volumenes de texto en ingles antes de un procesamiento mas costoso, usando la variante 4bit (4,51 GB) para reducir requisitos de memoria.

## Benchmarks y rendimiento

Resultados publicados en la model card para la suite JevBench L25-v2-hard:

| Variante | Disco (GB) | easy Acc | easy ECE | original Acc | original ECE | original Para | hard Acc | hard Brier | original p50 (ms) |
|---|---|---|---|---|---|---|---|---|---|
| bf16 | 6,19 | 97,92% | 0,0326 | 91,67% | 0,1114 | 83,3% | 47,75% | 0,6982 | 56,2 |
| 8bit | 5,06 | 97,92% | 0,0171 | 91,67% | 0,1286 | 83,3% | 45,95% | 0,7039 | 236,4 |
| 4bit | 4,51 | 95,83% | 0,0116 | 83,33% | 0,0914 | 77,8% | 44,14% | 0,7152 | 88,1 |
| onnx_q4 | 1,97 | 97,92% | 0,0269 | 87,50% | 0,0840 | 80,6% | 46,85% | 0,6710 | 64,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La exactitud en la suite hard (47,75% en bf16) es notablemente inferior a la de las suites easy y original, y el Brier score de 0,6982 indica una calibracion pobre en esa suite.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,6 GB solo para pesos (3,3 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB.
- VRAM estimada en 8bit: alrededor de 5 GB de pesos; en 4bit: alrededor de 4,5 GB de pesos; ONNX Q4: aproximadamente 2 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070); para 4bit basta con 6 GB; la variante ONNX Q4 puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6-8 GB de VRAM.
- Opciones de despliegue: al ser safetensors y estar etiquetado como gemma4_text, es compatible con frameworks que soporten esa arquitectura (transformers, vLLM, TGI); la variante ONNX Q4 requiere ONNX Runtime. No se confirma soporte en llama.cpp u Ollama.
- Latencia: la model card reporta p50 de 56,2 ms en bf16, 88,1 ms en 4bit, 64,3 ms en ONNX Q4 y 236,4 ms en 8bit para la suite original. No se reporta throughput.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a un ecosistema propio (jevma/JevBench) sin referencias cruzadas a alternativas publicas, y no se han publicado comparaciones con otros modelos de tamano o tarea similares.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-hard | 3,3 B | 2048 | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentacion muy escasa: no se describen datos de entrenamiento, proceso de alineacion ni evaluacion fuera de JevBench, lo que dificulta validar el comportamiento en produccion.
- Rendimiento bajo en la suite hard: 47,75% de exactitud en bf16 y Brier score de 0,6982 indican poca fiabilidad en casos dificiles y calibracion deficiente en esa franja.
- Solo ingles: no se declara soporte multilingue, por lo que su uso en castellano no esta respaldado.
- Riesgo de alucinacion: no evaluado; al ser un modelo pequeno (3,3 B) y orientado a clasificacion, la generacion libre de texto no esta documentada.
- Sesgos: no se reporta ninguna evaluacion de sesgos ni de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el usuario.
- Ecosistema cerrado: las metricas JevBench no son comparables con benchmarks estandar, y la propiedad "equivariant" no esta explicada, lo que limita la reproducibilidad.
- Adopcion practicamente nula (1 descarga, 0 likes): no hay comunidad ni casos de uso verificados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Variante 8bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-8bit
- Variante 4bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-4bit
- Variante ONNX Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-ONNX-Q4
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
