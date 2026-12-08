# Quantinine/Kolibri-1-NVFP4A16-FP8

## Resumen

Kolibri-1-NVFP4A16-FP8 es una cuantizacion no oficial del modelo Kolibri-1 de Aleph Alpha, publicada por el usuario Quantinine. Se trata de una variante del release oficial en FP8 en la que los expertos enrutados (el 96,7 % de los parametros, 75,50B) se convierten a NVFP4 weight-only, mientras que la atencion, el experto compartido, el router, los embeddings y las normas se mantienen identicos al original. El resultado pasa de 78,8 GB a 45,8 GB en disco y de 73,6 GiB a 42,8 GiB en memoria de GPU, liberando 30,8 GiB que pueden dedicarse a cache KV.

La relevancia de esta ficha es practica: permite ejecutar un modelo MoE de 78.103.074.560 parametros con una ventana de contexto de 262.144 tokens en un unico acelerador de 80 GB, algo que el release oficial FP8 no permite con holgura. La cuantizacion es weight-only para los expertos (W4A16 con el kernel Marlin de vLLM) y W8A8 para atencion y experto compartido, reproduciendo exactamente las rutas numericas oficiales en esas partes.

El autor declara haber validado la equivalencia funcional con el modelo oficial mediante 10.692 episodios agenticos, 24 filas de benchmarks de la model card oficial, seis tareas del eval-framework, 409.200 posiciones de tokens y 3.400 respuestas de tool-call, con intervalos de confianza del 95 %. El modelo no esta afiliado ni respaldado por Aleph Alpha y hereda la licencia Apache-2.0 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Kolibri1) con atencion y experto compartido en FP8; 50 capas x 384 expertos enrutados |
| Parametros totales | 78.103.074.560 (40.354.338.560 segun safetensors del repo, discrepancia con la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 weight-only para expertos enrutados (4-bit E2M1, escala FP8 por 16 pesos, escala FP32 por matriz); FP8 W8A8 para atencion y experto compartido; BF16 para embeddings, output layer, router y normas |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors, compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Kolibri-1 es un transformer de mezcla de expertos con 50 capas y 384 expertos enrutados por capa, que concentran 75,50B parametros (96,7 % del total). La atencion aporta 1,70B, el experto compartido 0,20B y el resto (embeddings, output layer, router y normas) 0,71B. Esta cuantizacion no entrena ni calibra: unicamente transforma los pesos de los expertos enrutados de FP8 a NVFP4, manteniendo las proyecciones q, k, v y o y el experto compartido byte a byte identicos a los tensores FP8 oficiales.

La innovacion tecnica reside en la estrategia de cuantizacion mixta: los expertos enrutados, que dominan el computo y el peso en memoria, se comprimen a 4 bits con escalas por bloque (una escala FP8 por cada 16 pesos y una escala FP32 por matriz), mientras que las partes sensibles a la precision conservan el esquema W8A8 original con escalas de bloque 128x128. En tiempo de ejecucion, los expertos usan el kernel Marlin de vLLM en modo W4A16 con activaciones BF16, y la atencion y el experto compartido ejecutan la ruta FP8 oficial. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o las tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento multi-paso con modo de esfuerzo de razonamiento configurable (parser `kolibri1` en vLLM).
- Tool calling y function calling nativos, con parser dedicado (`kolibri1`) y soporte de auto tool choice.
- Ejecucion de agentes y episodios agenticos multi-turno.
- Tareas de eval-framework: AIME 2025 y 2026 (ingles y aleman), MMLU-Pro CoT y MMLU-ProX CoT.
- Benchmarks de la model card oficial cubiertos: BFCL v4 multi-turn, RGB abstention, SealQA con distractores.
- Capacidad de contexto largo: ventana de 262.144 tokens, con cache KV FP8.
- No se menciona soporte de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en aleman e ingles: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, suficiente para arrastrar historiales largos, documentacion de producto y politicas internas en una sola sesion sin truncar.
- Agentes autonomos con tool calling: gracias al parser `kolibri1` y a `--enable-auto-tool-choice`, puede orquestar llamadas a APIs externas en flujos multi-paso, con el modo de razonamiento activado para planificacion.
- Generacion y revision de codigo en pipelines: integrable via vLLM con la API compatible OpenAI, permite desplegar un endpoint de generacion dentro de CI/CD o de un asistente interno, con contexto suficiente para incluir repositorios o diffs extensos.
- Analisis de documentos largos: la ventana de 262.144 tokens y los 30,8 GiB liberados para cache KV permiten procesar contratos, informes o expedientes completos y mantener varias peticiones de longitud maxima simultaneas (aproximadamente 10 peticiones de 262.144 tokens a la vez).
- Razonamiento matematico y cientifico: el modelo ha sido evaluado en AIME 2025 y 2026 y MMLU-Pro CoT, por lo que es adecuado para asistentes de resolucion de problemas con traza de razonamiento explicita.
- Despliegue en una sola GPU de 80 GB: al ocupar 42,8 GiB de pesos, cabe en una A100 80GB o H100 80GB con margen para cache KV y otras cargas, lo que simplifica la infraestructura frente al release oficial FP8.
- Evaluacion de robustez y abstención: los benchmarks RGB abstention y SealQA con distractores indican uso en sistemas que deben decidir cuando no responder o filtrar informacion irrelevante.

## Benchmarks y rendimiento

Los datos disponibles comparan esta cuantizacion con el modelo oficial FP8, no con otros modelos de la categoria.

| Prueba | Resultado frente al oficial |
|---|---|
| Suites agenticas (5 suites, 10.692 episodios emparejados) | 2 de 140 intervalos emparejados excluyen cero, en direcciones opuestas (menos de lo esperable por azar) |
| Nivel de token (Wikipedia, 400 documentos, 409.200 posiciones) | KL media 0,0718 nats/token [0,0689; 0,0748]; NLL +0,0040 nats/token [+0,0010; +0,0069]; perplejidad 20,142 a 20,222; acuerdo top-1 89,43 % (el oficial contra si mismo: 92,54 %) |
| eval-framework (6 tareas) | Media +0,6 puntos [-0,8; +2,0]; ingles -0,3 [-1,6; +1,0]; aleman +1,5 [-0,8; +4,1]; ninguna tarea difiere de forma medible |
| Benchmarks de la model card oficial (24 filas) | 21 a nivel; 2 inferiores (RGB abstention -2,6 puntos [-4,8; -0,3]; SealQA con 12 distractores bajo 24k tokens -4,9 [-9,7; -0,5]); 1 superior (BFCL v4 multi-turn +3,4 [+0,4; +6,4]); media 100,5 % de la puntuacion oficial |
| Tool calls (peticion de clima en ingles, esfuerzo alto, 2.000 respuestas por modelo) | Fallos de parser 2,9 % frente a 1,6 %, +1,3 puntos [+0,4; +2,2], p = 0,007 |

## Requisitos de hardware

- VRAM estimada: 42,8 GiB de pesos en memoria de GPU (frente a 73,6 GiB del oficial FP8).
- GPU recomendadas: una sola A100 80GB o H100 80GB es suficiente; el autor probo con `--tensor-parallel-size 1`.
- Cabe en GPU de consumo con 48 GB o mas (por ejemplo RTX 6000 Ada o A6000 de 48GB), aunque con margen reducido para cache KV; no cabe en GPUs de 24 GB o 32 GB.
- Cache KV: los 30,8 GiB liberados equivalen a unos 2,6 millones de tokens adicionales de cache FP8 a ventana de 262.144 tokens (aproximadamente 83.000 tokens por GiB), o unas 10 peticiones adicionales de longitud maxima simultaneas.
- Despliegue: vLLM con el plugin `aleph-alpha-inference==1.0.0` (Apache-2.0), que registra la arquitectura Kolibri1 y los parsers de razonamiento y tool-call. Version fijada `vllm>=0.29,<0.30`; pila probada con la imagen `vllm/vllm-openai:v0.29.0`.
- Comando de referencia en una GPU: `vllm serve Quantinine/Kolibri-1-NVFP4A16-FP8 --tensor-parallel-size 1 --kv-cache-dtype fp8 --reasoning-parser kolibri1 --tool-call-parser kolibri1 --enable-auto-tool-choice --gpu-memory-utilization 0.95 --max-model-len 262144`.
- Multi-GPU: el autor recomienda ejecutar un servidor por GPU en puertos distintos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolibri-1-NVFP4A16-FP8 (esta ficha) | 78,1B (40,35B segun safetensors) | 262.144 | NVFP4 + FP8, safetensors | Apache-2.0 | Hugging Face, 43 descargas |
| Aleph-Alpha/Kolibri-1 (oficial FP8) | 78,1B | 262.144 | FP8, safetensors | Apache-2.0 | Hugging Face, release oficial |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el release oficial, del que esta cuantizacion es una variante de menor huella (78,8 GB frente a 45,8 GB en disco) con rendimiento declarado equivalente en las pruebas realizadas.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta afiliada, fabricada, respaldada ni revisada por Aleph Alpha; la model card oficial es la fuente autoritativa sobre uso previsto, riesgos y licencia.
- Perdida de precision medible: KL media de 0,0718 nats/token y acuerdo top-1 del 89,43 % frente al 92,54 % del oficial contra si mismo; la perplejidad sube de 20,142 a 20,222.
- Regresiones concretas: RGB abstention baja 2,6 puntos y SealQA con 12 distractores bajo 24k tokens baja 4,9 puntos.
- Fallos de parser en tool calls: en la peticion de clima en ingles con esfuerzo alto, los fallos suben del 1,6 % al 2,9 % (p = 0,007), atribuidos a un problema del parser upstream.
- Idiomas limitados a aleman e ingles; no se declara soporte de otros idiomas.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada, pero son los del modelo base; conviene consultar la model card oficial.
- Dependencia estricta de version: requiere `vllm>=0.29,<0.30` y el plugin `aleph-alpha-inference==1.0.0`; otras combinaciones no estan validadas.
- Discrepancia de parametros: la model card declara 78.103.074.560 parametros, mientras que los safetensors del repo suman 40.354.338.560; conviene verificarlo antes de dimensionar infraestructura.
- Uso comercial permitido por Apache-2.0, sujeto a los terminos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Quantinine/Kolibri-1-NVFP4A16-FP8
- Modelo base oficial: https://huggingface.co/Aleph-Alpha/Kolibri-1
- Plugin de inferencia de Aleph Alpha: https://github.com/Aleph-Alpha/aleph-alpha-inference
- Revision del modelo base citada: `e52eb4627d11516b0c01de49210ab5a4e4061444`
