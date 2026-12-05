# Raghav-Singhal/1pp-0.58b-v2-spp-sft

## Resumen

1pp-0.58b-v2-spp-sft es un modelo de lenguaje de 580.447.872 parametros (0,58B) desarrollado por Raghav-Singhal en el marco del proyecto One Persona Pretraining (1PP) del laboratorio EPFL DLAB. Se trata de la variante SFT del baseline SPP{T0} dentro de la escalera de escalado 1PP, un artefacto de investigacion disenado para reproducir y comparar dos baselines del paper SPP sobre el corpus crudo de 1PP (documentos DCLM-edu originales). No es un asistente de proposito general.

La innovacion central es la insercion de reflexiones en primera persona generadas por un modelo de reflexion SPP{T0} dentro de los documentos de entrenamiento, en una posicion elegida por dicho modelo y delimitada por el token marcador `<assistant>` (id 49153). El modelo se entrena sobre los tokens de la reflexion pero no sobre el marcador, y una mascara de atencion especial impide que el texto posterior a una reflexion atienda a esta, de modo que el documento se modela como si la reflexion no estuviera presente.

Arquitectonicamente es un decoder estilo Llama de 24 capas con 1.152 dimensiones ocultas, FFN de 4.608 con SwiGLU, 9 cabezas de atencion y 3 cabezas KV, RMSNorm, RoPE base 10.000, embeddings no atados y longitud de secuencia de 4.096 tokens. El tokenizador parte del vocabulario de SmolLM2 (49.152 tokens) ampliado con `<|pad|>` y el marcador SPP. La relevancia actual es metodologica: permite estudiar como la pretraining con reflexiones sinteticas afecta al comportamiento del modelo en tareas conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 1.152, FFN 4.608 SwiGLU, 9 cabezas de atencion / 3 KV, head dim 128, RMSNorm, RoPE base 10.000, embeddings no atados, sin biases, sin QK-norm) |
| Parametros totales | 580.447.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un decoder causal estilo Llama con 24 capas, dimension oculta de 1.152, FFN de 4.608 con activacion SwiGLU, 9 cabezas de atencion y 3 cabezas KV (dimension de cabeza 128), normalizacion RMSNorm, RoPE con base 10.000, embeddings de entrada y salida no atados, sin biases y sin QK-norm. La longitud de secuencia es de 4.096 tokens. El tokenizador usa el vocabulario de SmolLM2 (49.152 tokens) mas `<|pad|>` (id 49152) y el marcador SPP `<assistant>` (id 49153); `<|endoftext|>` es el token de fin de documento.

La pretraining consistio en 11.106 pasos sobre el flujo alineado por pasos del modelo raw (23,29B posiciones de token), con batch global de 512 × 4.096 tokens y mascara de atencion entre documentos. Se uso el optimizador Muon (escalado por forma, LR matricial 0,005) con Adam para el resto de parametros (LR 3e-3 para embeddings y capa de salida, 3e-3 para normas), warmup de 699 pasos, fase constante y decaimiento lineal en los ultimos 1.110 pasos hasta 1/100, weight decay 0,1, std de inicializacion 0,0119 y bf16. La diferencia clave respecto al modelo raw es que 7.738.994 documentos (todos los marcados por un clasificador de seguridad basado en gte, que flagelo 3.869.498 documentos, el 4,6%, mas un numero igual de documentos no marcados aleatorios) llevan una reflexion en primera persona del modelo de reflexion SPP{T0}, insertada en la posicion elegida por ese modelo: marcador `<assistant>`, reflexion (maximo 256 tokens) y resto del documento. El texto posterior a una reflexion no puede atenderla gracias a la mascara de atencion de SPP. El ajuste supervisado (SFT) se hizo con una epoca sobre una mezcla de 400k conversaciones (98,5k multi-turno de `jkminder/model-raising-pb-100k-3c-mt-sft`, 271,6k de `dlab-spp/sp-sft-normal-300k` sin duplicados y una muestra de 30k de `dlab-spp/sp-sft-safety-180k`), con Megatron, Muon, sin turno de sistema, perdida solo en turnos del asistente, LR matricial 0,002, batch global 128 × 4.096 y decaimiento lineal a 1/10 tras un 3% de warmup. La unica diferencia de formato respecto a los modelos de la escalera es que cada turno del asistente se abre con `<|im_start|><assistant>` en lugar de `<|im_start|>assistant\n`.

## Capacidades

- Generacion de texto en ingles con formato conversacional multi-turno.
- Razonamiento basico y respuesta a instrucciones derivadas del SFT sobre 400k conversaciones.
- Escritura de reflexiones en primera persona cuando se le añade el marcador `<assistant>` tras texto de documento (capacidad heredada del entrenamiento SPP).
- Soporte de plantilla de chat propia (`chat_template.jinja`) compatible con `apply_chat_template` de transformers.
- Integracion con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- Capacidades multilingues: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion sobre pretraining con reflexiones sinteticas: el modelo sirve como punto de comparacion controlado frente al modelo raw (`1pp-0.58b-v2-raw-base`) para medir el efecto de las reflexiones SPP en la perdida de validacion y en el comportamiento conversacional.
- Reproduccion de baselines academicos: permite replicar los resultados del paper SPP sobre el corpus DCLM-edu de 1PP con el mismo schedule y orden de documentos, util para validar metodologias de filtrado y anotacion.
- Experimentos de alineacion a pequena escala: su SFT sobre 400k conversaciones con perdida solo en turnos del asistente lo hace adecuado para estudiar recetas de SFT (LR, warmup, mezcla de datos) en un presupuesto de computo reducido.
- Generacion de reflexiones en primera persona: añadiendo `<assistant>` tras un documento, el modelo produce reflexiones de hasta 256 tokens, util para generar datos sinteticos de anotacion en pipelines de investigacion.
- Evaluacion de formatos de chat alternativos: su cabecera `<|im_start|><assistant>` sin salto de linea permite estudiar el impacto del formato de turno en el rendimiento conversacional frente a ChatML estandar.
- Docencia y prototipado en entornos con recursos limitados: con 0,58B parametros y pesos en bf16 (aproximadamente 1,16 GB), se puede ejecutar en GPU de consumo para demostraciones de tecnicas de pretraining y SFT.
- Analisis de sesgos y seguridad en modelos pequenos: al incluir un clasificador de seguridad en la seleccion de documentos y un subconjunto de SFT de seguridad, sirve para estudiar como estas tecnicas afectan al comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente perdidas de validacion:

| Conjunto | Metrica | Valor |
|---|---|---|
| Documento (base, checkpoint final) | Perdida por token | 2,615 |
| Texto de asistente (base) | Perdida por token | 2,770 |
| Texto de usuario (base) | Perdida por token | 2,790 |
| SFT held-out (1.998 conversaciones, tokens de asistente) | Perdida | 2,192 |
| sft_val segmentos [3, 4] (verificacion HF) | Perdida | 2,1893 |
| sft_val segmentos [3, 4] (referencia Megatron) | Perdida | 2,1923 |

La verificacion de los pesos de Hugging Face frente al checkpoint de Megatron arroja una diferencia absoluta de 0,0031 en la perdida; la referencia de Megatron cubre solo 352 de las 365 secuencias empaquetadas, por lo que la cifra de HF (2,192) es la perdida SFT held-out oficial del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB para contextos de 4.096 tokens.
- En cuantizacion de 8 bits: alrededor de 0,6 GB de pesos; en 4 bits, alrededor de 0,3 GB (aunque el autor no publica versiones cuantizadas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas con 4 GB o mas.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp y Ollama requeririan conversion a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1pp-0.58b-v2-spp-sft | 0,58B | 4.096 | apache-2.0 | Hugging Face | Variante SPP{T0} con SFT; objeto de esta ficha |
| 1pp-0.58b-v2-raw-base | 0,58B | 4.096 | no disponible | Hugging Face | Modelo raw de referencia de la misma escalera, sin reflexiones SPP |
| SmolLM2 (variante 0,58B aproximada) | ~0,58B | no disponible | no disponible | Hugging Face | Referencia de tokenizador y arquitectura de la familia; no es comparable en receta de entrenamiento |
| SPP paper baselines | no disponible | no disponible | no disponible | no disponible | Baselines originales que este modelo reproduce sobre el corpus 1PP |

La comparacion mas directa es con `1pp-0.58b-v2-raw-base`, que comparte arquitectura, datos y schedule pero entrena sin reflexiones SPP; la diferencia de perdida entre ambos es el resultado experimental que el modelo permite medir. No se dispone de datos de benchmarks que permitan comparar rendimiento con modelos de proposito general del mismo tamano.

## Limitaciones y advertencias

- No es un asistente de proposito general: el autor lo describe explicitamente como artefacto de investigacion del proyecto 1PP (EPFL DLAB).
- Solo soporta ingles; no se ha entrenado ni evaluado en otros idiomas.
- Longitud de contexto limitada a 4.096 tokens, insuficiente para documentos o conversaciones largas.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de factualidad ni de robustez.
- Sesgos conocidos: no documentados; el corpus DCLM-edu y las conversaciones SFT pueden introducir sesgos no medidos.
- La atencion causal estandar de Hugging Face permite que el texto posterior a una reflexion la vea, algo que el entrenamiento nunca hizo; esto puede degradar el comportamiento en ese regimen respecto al entrenamiento.
- No hay token que marque el final de una reflexion, lo que complica el control de la generacion de reflexiones.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero al ser un artefacto de investigacion sin evaluaciones de seguridad, no se recomienda su despliegue en produccion orientada a usuarios.
- El marcador `<assistant>` se usa tanto para abrir turnos del asistente como para iniciar reflexiones, lo que puede generar confusiones en prompts mal construidos.
- El modelo no incluye turno de sistema en su plantilla de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-0.58b-v2-spp-sft
- Modelo raw de referencia: https://huggingface.co/Raghav-Singhal/1pp-0.58b-v2-raw-base
- Coleccion 1pp: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (pretraining): https://wandb.ai/raghav_singhal/1pp-training
- Logs de entrenamiento (SFT): https://wandb.ai/raghav_singhal/1pp-sft
