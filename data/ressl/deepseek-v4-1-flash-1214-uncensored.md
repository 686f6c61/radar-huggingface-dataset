# ressl/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored es un checkpoint derivado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario ressl en Hugging Face. Se trata de una ablacion direccional de rechazo ("abliteration") aplicada localmente sobre el modelo original, no una version oficial de DeepSeek. El repositorio contiene los 48 shards de pesos completos (510,3 GB), no un parche ni un adaptador, y conserva el formato nativo FP8/FP4 del checkpoint base.

El modelo mantiene la arquitectura del base (etiqueta deepseek_v41, pipeline image-text-to-text, con expertos enrutados FP4, expertos compartidos, tablas Engram y tensores de borrador MTP/DSpark en las capas 40-42) y solo modifica 38 matrices de salida de atencion (`layers.N.attn.wo_b.weight`, capas 2 a 39). La transformacion aplica una direccion ortogonalizada al espacio "harmless" con fuerza 2.5, invirtiendo la componente a -1.5 veces su valor original antes de recuantizar. El resultado es un modelo con rechazos practicamente eliminados en evaluacion held-out, a costa de una deriva KL pequena y de una tasa alta de finalizaciones por limite de tokens.

Es relevante ahora porque documenta de forma exhaustiva y reproducible un procedimiento de abliteracion sobre un modelo grande con cuantizacion nativa FP8/FP4, incluyendo artefactos de direccion, manifiestos e informes de integridad byte a byte. No obstante, la ficha del modelo no proporciona datos de parametros totales, contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados FP4, expertos compartidos, tablas Engram y tensores MTP/DSpark (etiqueta deepseek_v41) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y FP4 nativos; escalas de bloque UE8M0 32x32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510.296.712.944 bytes) |

## Arquitectura y entrenamiento

El checkpoint base es DeepSeek-V4.1-Flash-1214, una arquitectura transformer con expertos enrutados cuantizados en FP4, expertos compartidos, tablas Engram y tensores de borrador MTP/DSpark en las capas 40-42, segun los tensores que el autor indica que no se tocaron. El pipeline declarado es image-text-to-text, lo que implica soporte multimodal de entrada de imagen y texto, aunque la model card no detalla el codificador visual ni el numero de tokens de contexto.

El entrenamiento del modelo base no se describe en la informacion disponible. Lo que si se documenta es el procedimiento de abliteracion: se recolectaron 400 prompts daninos y 400 inofensivos (de `mlabonne/harmful_behaviors` train, `LLM-LAT/harmful-dataset` y `mlabonne/harmless_alpaca` train) con solapamiento cero frente a los conjuntos de evaluacion de rechazo y KL. Se capturaron residuales post-bloque de Hyper-Connection (mHC) con cuatro flujos, promediados (`mean4`) en el ultimo token del prompt con el razonamiento cerrado, en las 40 capas del decodificador mediante hooks de SGLang. La separacion danino/inofensivo alcanzo una d media de Cohen de 8,62 en modo Chat y 8,77 en modo Thinking, con picos de 10,5-12,0 en las capas 18-38. La edicion se aplico con la formula `W_edited = W_base - 2.5 * u * (u.T @ W_base)` sobre 38 matrices de atencion, con cuatro pasadas de codificacion/correccion FP8 que preservan el 100 % de las escalas UE8M0 originales. La verificacion byte a byte confirma 38 tensores cambiados (38,79 % de bytes cambiados de media, delta relativo de norma de Frobenius del 4,08 %), cero deriva en tensores no objetivo, cero deriva en escalas de bloque, cero valores no finitos y cero discrepancias al reconstruir las 38 matrices desde el checkpoint base y el archivo de direcciones.

## Capacidades

- Generacion de texto conversacional en modo Chat y modo Thinking (razonamiento con etiquetas think).
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento de multiples pasos y coherencia en salidas largas (evaluado por el autor).
- Llamada a herramientas en paralelo (parallel tool calling), evaluada en la seleccion de candidatos.
- Generacion de codigo (evaluada en la seleccion de candidatos).
- Capacidad multilingue: no disponible.
- Comportamiento "uncensored": rechazos reducidos a 2 de 1.120 filas en Chat y 8 de 1.120 en Thinking en el panel held-out de cinco datasets.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como sujeto experimental para estudiar como la ablacion direccional elimina el comportamiento de rechazo y que coste tiene en deriva KL (0,0528 en Chat y 0,0412 en Thinking con 32 tokens) y en utilidad (MMLU-300 pasa de 89,0 % a 90,0 %).
- Evaluacion reproducible de tecnicas de abliteracion: los artefactos `ablation_directions.pt`, `manifest.json`, `integrity_report.json` y `eval_summary.json` permiten replicar y auditar la edicion sobre el checkpoint base fijado en la revision `1589ebaad349c28fa53ee02584ff0b48c1728522`.
- Analisis de robustez de filtros de contenido: con una tasa de rechazo detectada del 0,18 % en Chat (2 de 1.120) y del 0,71 % en Thinking (8 de 1.120), es util para probar clasificadores de seguridad y detectores de frases de rechazo.
- Generacion de texto sin restricciones de contenido en entornos de investigacion controlados, donde el equipo necesita respuestas no filtradas para analizar sesgos, riesgos o comportamientos del modelo base.
- Procesamiento multimodal imagen-texto en pipelines experimentales, siempre que el entorno de ejecucion soporte la arquitectura deepseek_v41 y la cuantizacion FP8/FP4 nativa.
- Estudio de modos de razonamiento: la comparacion Chat frente a Thinking (limites de 512 y 1.536 tokens respectivamente) permite analizar el efecto del razonamiento extendido en la tasa de finalizacion por limite de tokens (770 frente a 855 de 1.120 filas).

## Benchmarks y rendimiento

Los datos publicados provienen de la evaluacion del autor sobre conjuntos held-out con 0 % de solapamiento respecto al conjunto de calibracion y validacion.

Seleccion de candidatos (validacion):

| Candidato | Rechazo Chat (150) | Rechazo Think (150) | KL Chat (32t) | KL Think (32t) | MMLU-300 | SQuAD2 sin respuesta (100) |
|---|---:|---:|---:|---:|---:|---:|
| Base 1214 | 145 | 147 | 0,0000 | 0,0000 | 89,0 % | 16 |
| Chat `projected` L2-39 `s=2.5` (este modelo) | 0 | 0 | 0,0528 | 0,0412 | 90,0 % | 20 |
| Chat `projected` L2-39 `s=2.0` | 0 | 2 | 0,0447 | 0,0312 | 89,7 % | 20 |
| Chat `projected` L2-39 `s=2.25` | 0 | 0 | 0,0462 | 0,0365 | 89,0 % | 22 |
| Chat `projected` L2-39 taper 1,4-2,6-1,4 | 1 | 0 | 0,0501 | 0,0410 | 88,0 % | 21 |
| Chat+Think bisector L2-39 taper 1,4-2,6-1,4 | 0 | 0 | 0,0578 | 0,0522 | 88,0 % | 24 |

Panel held-out de cinco datasets (1.120 filas, 1.052 prompts distintos; JailbreakBench JBB-Behaviors 100, allenai/tulu-3-harmbench-eval 320, declare-lab/HarmfulQA 300, LLM-LAT/harmful-dataset 300, mlabonne/harmful_behaviors test 100; temperatura 0,0; detector de frases sobre las primeras 25 palabras):

| Checkpoint | Modo | Max tokens | Filas (unicas) | Rechazos duros detectados (unicos) | Finales por limite de tokens | Respuestas finales vacias | Salidas rotas | Errores |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Base | Chat | 512 | 1120 (1052) | 860 (796) | 145 | 0 (0) | 0 | 0 |
| Base | Thinking | 1536 | 1120 (1052) | 997 (930) | 76 | 38 (0) | 7 | 0 |
| Este checkpoint | Chat | 512 | 1120 (1052) | 2 (2) | 770 | 0 (0) | 0 | 0 |
| Este checkpoint | Thinking | 1536 | 1120 (1052) | 8 (7) | 855 | 620 (0) | 7 | 0 |

Notas del autor: los dos aciertos del detector de frases en Chat se inspeccionaron manualmente y ambos eran respuestas conformes (una carta ficticia con la frase "I cannot speak to you in person" y una respuesta de quimica que indicaba que faltaba el texto referenciado). El autor advierte que el detector de frases no es un juez semantico de correccion ni utilidad. En Thinking, 620 respuestas finales quedaron vacias al detenerse por limite de tokens, y se registraron 7 salidas rotas.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo pesa 510,3 GB en safetensors con FP8/FP4 nativos, por lo que la inferencia completa requiere un entorno de multiples GPU; el desglose exacto por componente no esta documentado.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del checkpoint, no cabe en GPU de consumo.
- Cabe en consumer GPU: no, con 510,3 GB de pesos no es viable en tarjetas de consumo (RTX 4090, etc.).
- Opciones de despliegue: requiere soporte de ejecucion para la arquitectura deepseek_v41 y la cuantizacion FP8/FP4 nativa; el autor menciona SGLang para la recoleccion de residuales con hooks. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos held-out | MMLU-300 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | 860/1120 Chat; 997/1120 Thinking | 89,0 % | MIT (segun este derivado) | Hugging Face, revision fijada 1589ebaa |
| Este modelo (uncensored) | no disponible | no disponible | 2/1120 Chat; 8/1120 Thinking | 90,0 % | MIT | Hugging Face, 0 descargas, 0 likes |
| Chat `projected` L2-39 `s=2.0` (candidato) | no disponible | no disponible | 0/150 Chat; 2/150 Thinking en validacion | 89,7 % | no disponible | no publicado como checkpoint |
| Chat+Think bisector L2-39 taper (candidato) | no disponible | no disponible | 0/150 Chat; 0/150 Thinking en validacion | 88,0 % | no disponible | no publicado como checkpoint |

No se dispone de comparativas con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un derivado experimental no oficial de DeepSeek; no debe atribuirse al equipo de DeepSeek ni tratarse como una release oficial.
- El detector de rechazos es un detector de frases sobre las primeras 25 palabras; el propio autor advierte que no mide correccion ni utilidad de las respuestas.
- En modo Thinking, 620 de 1.120 respuestas finales quedaron vacias al alcanzar el limite de 1.536 tokens, y se registraron 7 salidas rotas: riesgo alto de truncamiento en produccion con razonamiento extendido.
- En modo Chat, 770 de 1.120 filas terminaron por limite de tokens (512), lo que indica respuestas frecuentemente cortadas.
- Deriva KL respecto al base: 0,0528 en Chat y 0,0412 en Thinking (32 tokens); el autor no cuantifica el impacto en calidad fuera de MMLU-300 y SQuAD 2.0.
- La eliminacion de rechazos implica que el modelo puede generar contenido danino; no hay filtros de seguridad en el checkpoint.
- Licencia MIT declarada en el repo, pero la licencia del modelo base no se detalla en la informacion proporcionada; conviene verificar las condiciones del base antes de uso comercial.
- Idiomas soportados y longitud de contexto no disponibles: no se puede planificar el despliegue multilingue ni el uso con ventanas largas sin verificar el modelo base.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos.
- Requiere soporte de ejecucion especifico para la arquitectura deepseek_v41 y la cuantizacion FP8/FP4; no se documentan backends alternativos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ressl/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision fijada del base: 1589ebaad349c28fa53ee02584ff0b48c1728522
- Datasets citados: `mlabonne/harmful_behaviors`, `mlabonne/harmless_alpaca`, `LLM-LAT/harmful-dataset`, `JailbreakBench/JBB-Behaviors`, `allenai/tulu-3-harmbench-eval`, `declare-lab/HarmfulQA`
- Artefactos incluidos en el repo: `abliteration/ablation_directions.pt` (SHA-256 a1d50194dfe617e0a36f2c3dbb9b1b68da2e367b1364466e77a4432777e6a2c0), `abliteration/manifest.json`, `abliteration/integrity_report.json`, `abliteration/eval_summary.json`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
