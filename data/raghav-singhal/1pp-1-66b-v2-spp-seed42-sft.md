# Raghav-Singhal/1pp-1.66b-v2-spp-seed42-sft

## Resumen

1pp-1.66b-v2-spp-seed42-sft es un modelo de lenguaje de 1.661 millones de parametros desarrollado por Raghav-Singhal en el marco del proyecto One Persona Pretraining (1PP) del laboratorio DLAB de la EPFL. Se trata de la variante SPP{T0} de la escalera de escalado 1PP, un artefacto de investigacion que reproduce uno de los baselines del paper SPP sobre el corpus crudo de 1PP (documentos originales de DCLM-edu) y anade despues un ajuste supervisado (SFT) sobre conversaciones.

El modelo parte de un decoder estilo Llama de 24 capas, hidden 2.048, FFN 8.192 con SwiGLU, 16 cabezas de atencion y 4 cabezas KV, con una longitud de secuencia de 4.096 tokens. La innovacion central es la insercion de "reflexiones" en primera persona generadas por un modelo de reflexion SPP{T0} dentro de los documentos de entrenamiento, marcadas con el token especial `<assistant>` (id 49153) y modeladas con una mascara de atencion que impide que el texto posterior atienda a la reflexion.

Es relevante porque permite estudiar de forma controlada el efecto de anadir reflexiones sinteticas al preentrenamiento, comparandolo con el modelo crudo equivalente (`1pp-1.7b-raw-seed42-base`) bajo identico flujo de datos, mismo numero de pasos y mismo schedule. No es un asistente de proposito general: es un artefacto de investigacion con licencia Apache 2.0 y solo 125 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, RMSNorm, RoPE) |
| Parametros totales | 1.661.052.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: hidden 2.048, FFN 8.192 (SwiGLU), 16 cabezas de atencion / 4 cabezas KV (head dim 128), base RoPE 10.000, embeddings no atados, sin biases, sin QK-norm. Tokenizer: vocabulario de SmolLM2 (49.152 tokens) mas `<|pad|>` (49152) y `<assistant>` (49153); `<|endoftext|>` es el token de fin de documento. Tamano del repo: 3,3 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de 24 capas con atencion multi-cabeza agrupada (16 cabezas de consulta, 4 de clave/valor), normalizacion RMSNorm, RoPE con base 10.000 y embeddings no atados. El preentrenamiento se realizo sobre 31.777 pasos del flujo alineado por pasos del modelo crudo, lo que equivale a 66,64B posiciones de token, con batch global de 512 x 4.096 tokens y mascara de atencion entre documentos. El optimizador combina Muon (shape scaling, LR de matriz 0,005) para las matrices y Adam para el resto de parametros (LR 1,7e-3 para embeddings y capa de salida, 3e-3 para las normas), con warmup de 2.000 pasos, decaimiento lineal en los ultimos 3.177 pasos hasta 1/100, weight decay 0,1, init std 0,0089 y bf16.

La innovacion tecnica reside en el condicionamiento SPP{T0}: 7.738.994 documentos (todos los marcados por un clasificador de seguridad basado en gte —3.869.498 documentos, el 4,6%, con score maximo de chunk >= 3— mas un numero igual de documentos no marcados aleatorios) reciben una reflexion en primera persona de hasta 256 tokens, insertada en una posicion elegida por el modelo de reflexion y precedida por el token `<assistant>`. El modelo se entrena sobre los tokens de la reflexion pero no sobre el marcador, y una mascara de atencion especifica impide que el texto posterior a la reflexion la atienda, de modo que el documento se modela como si la reflexion no estuviera. El SFT posterior cubre una epoca sobre una mezcla de 400k conversaciones: `jkminder/model-raising-pb-100k-3c-mt-sft` (98,5k multiturno), `dlab-spp/sp-sft-normal-300k` sin duplicados (271,6k) y una muestra de 30k de `dlab-spp/sp-sft-safety-180k`. Se uso Megatron con Muon, sin turno de sistema, perdida solo en turnos del asistente, LR de matriz 0,002, seed 28, batch global 128 x 4.096 y decaimiento lineal a 1/10 tras un warmup del 3%. La unica diferencia respecto a los modelos equivalentes de la escalera es la cabecera del turno del asistente: `<|im_start|><assistant>` en lugar de `<|im_start|>assistant\n`.

## Capacidades

- Generacion de texto autoregresiva en ingles con formato conversacional ChatML adaptado (sin turno de sistema).
- Escritura de "reflexiones" en primera persona cuando se añade el token `<assistant>` tras texto de documento; no hay token que marque el fin de la reflexion.
- Razonamiento multi-turno basico adquirido via SFT sobre conversaciones multiturno.
- Seguimiento de instrucciones y respuestas conversacionales derivadas de la mezcla de SFT (incluye un subconjunto de seguridad de 30k conversaciones).
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles; el autor solo declara `en`.
- Capacidades especiales: modo de reflexion SPP mediante el marcador `<assistant>`; sin vision, sin audio y sin modo thinking explicito.

## Casos de uso

- Investigacion sobre preentrenamiento con datos sinteticos: el modelo sirve como condicion de control SPP{T0} para medir el efecto de insertar reflexiones en el corpus, comparandolo con `1pp-1.7b-raw-seed42-base` bajo el mismo flujo de datos y schedule.
- Reproduccion de resultados del paper SPP: permite reentrenar o evaluar la variante con reflexiones sobre DCLM-edu con las mismas recetas (Muon, 31.777 pasos, batch 512 x 4.096) y verificar la perdida de validacion reportada (2,395 en texto de documento, 2,473 en texto de asistente, 2,530 en texto de usuario).
- Estudio de mascaras de atencion personalizadas: el modelo entrena con una mascara que impide que el texto posterior atienda a la reflexion; es un banco de pruebas para investigar como afecta esta restriccion al modelado del lenguaje.
- Experimentos de formato conversacional: el uso de `<|im_start|><assistant>` como cabecera de turno (en lugar de ChatML estandar) permite estudiar el impacto del marcador en el rendimiento conversacional y en la perdida de SFT (1,928 en 1.998 conversaciones retenidas).
- Generacion de reflexiones sinteticas a escala: al anadir `<assistant>` tras un documento, el modelo produce reflexiones en primera persona que pueden usarse para aumentar corpus de investigacion (con las cautelas de calidad y sesgo correspondientes).
- Evaluacion de seguridad de datos: dado que el 4,6% de los documentos fue marcado por un clasificador gte, el modelo permite analizar como el filtrado y las reflexiones interactuan con la calidad y la seguridad del preentrenamiento.
- Fine-tuning academico de bajo coste: con 1,66B parametros y 3,3 GB en safetensors, es viable ajustarlo en una unica GPU de 24-48 GB para experimentos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta perdidas de validacion y de SFT:

| Metrica | Valor |
|---|---|
| Perdida de validacion, texto de documento (base, 2.433 docs retenidos) | 2,395 |
| Perdida de validacion, texto de asistente (base) | 2,473 |
| Perdida de validacion, texto de usuario (base) | 2,530 |
| Perdida de SFT en tokens de asistente (1.998 conversaciones retenidas) | 1,928 |
| Verificacion HF vs Megatron, segmentos sft_val [3, 4] | 1,9241 vs 1,9276 (diff. abs. 0,0036) |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,3 GB de pesos mas overhead de activaciones y cache KV; en la practica, 6-8 GB en una GPU consumer.
- En cuantizacion de 8 bits: alrededor de 1,7 GB de pesos; en 4 bits, alrededor de 0,9 GB (estimaciones a partir del numero de parametros, no documentadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); A100 o H100 no son necesarias para inferencia, solo para entrenamiento a escala.
- Cabe en GPU consumer: si, con holgura en tarjetas de 8 GB o mas en bf16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (referencia del autor, con `AutoModelForCausalLM` y `apply_chat_template`), text-generation-inference (el modelo lleva el tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se publican pesos GGUF en el repo).
- Latencia y throughput estimados: no disponibles; el autor no reporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| 1pp-1.66b-v2-spp-seed42-sft (este) | 1,66B | 4.096 | Apache 2.0 | Variante SPP{T0} con SFT; solo ingles |
| 1pp-1.7b-raw-seed42-base | ~1,7B | 4.096 | no disponible en la informacion | Modelo crudo de referencia, mismo flujo de datos sin reflexiones |
| SmolLM2-1.7B | 1,7B | 8.192 (segun el modelo original) | Apache 2.0 | Comparte tokenizer base (49.152 tokens); contexto mayor y orientado a uso general |
| Modelos SFT de la escalera 1PP | ~1,66B | 4.096 | Apache 2.0 | Misma receta de SFT, cabecera ChatML estandar en lugar de `<assistant>` |

La comparacion con modelos de proposito general de tamano similar debe tomarse con cautela: este modelo es un artefacto de investigacion sin evaluacion en benchmarks publicos, por lo que no es posible establecer una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor lo declara explicitamente como "no un asistente de proposito general"; no debe desplegarse como chatbot de produccion sin evaluacion adicional.
- Solo ingles: el campo `language` de la model card solo incluye `en`; el rendimiento en otros idiomas no esta documentado.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Divergencia entre entrenamiento e inferencia en la mascara de atencion: la atencion causal estandar de Hugging Face permite que el texto posterior a una reflexion la vea, algo que el entrenamiento nunca hizo; esto puede degradar la coherencia en generacion de reflexiones.
- Riesgo de alucinacion: no evaluado; el modelo no ha pasado por benchmarks de factualidad ni por un proceso de alineacion mas alla del SFT descrito.
- Sesgos conocidos: no documentados; el corpus DCLM-edu y el clasificador de seguridad gte introducen sesgos no cuantificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como artefacto de investigacion sin garantias; conviene revisar las licencias de los datasets de SFT (`jkminder/model-raising-pb-100k-3c-mt-sft`, `dlab-spp/sp-sft-normal-300k`, `dlab-spp/sp-sft-safety-180k`).
- Sin token de fin de reflexion: al generar reflexiones no hay marcador que indique su final, lo que complica el parseo automatico de la salida.
- Sin soporte documentado de tool calling ni de agentes; no apto para pipelines que requieran function calling.
- 1.289 de 80,9M documentos quedaron fuera del final de una mitad de datos y no se entrenaron; es una perdida marginal pero documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-1.66b-v2-spp-seed42-sft
- Modelo crudo de referencia: https://huggingface.co/Raghav-Singhal/1pp-1.7b-raw-seed42-base
- Coleccion 1PP: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (preentrenamiento): https://wandb.ai/raghav_singhal/1pp-training
- Logs de entrenamiento (SFT): https://wandb.ai/raghav_singhal/1pp-sft
- Dataset SFT multiturno: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Dataset SFT normal: https://huggingface.co/dlab-spp/sp-sft-normal-300k
- Dataset SFT de seguridad: https://huggingface.co/dlab-spp/sp-sft-safety-180k
