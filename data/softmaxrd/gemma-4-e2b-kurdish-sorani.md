# SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani

## Resumen

Gemma-4-E2B-Kurdish-Sorani es un ajuste fino del modelo multimodal `google/gemma-4-E2B-it` especializado en kurdo central (sorani, código ISO `ckb`), desarrollado por SoftMax Research & Development Division. El objetivo es resolver la escasa cobertura del sorani en los modelos abiertos de gran tamano: el modelo base tiende a mezclar ortografia arabe y persa, producir prestamos corruptos y generar traducciones artificiales. Este ajuste corrige esos problemas mediante un pipeline de dos etapas sobre un dataset propio de 11 tipos de tarea en sorani.

El modelo parte de una arquitectura Gemma 4 con 5.104.297.539 parametros totales (pesos en `bf16`) y capacidades de entrada imagen-texto, aunque el entrenamiento se ha centrado en texto conversacional. El pipeline combina un SFT completo con QLoRA de rango 64 sobre 75.448 ejemplos y un posterior alineamiento DPO sobre 8.207 pares de preferencia. El resultado se distribuye en pesos `safetensors` fusionados, adaptadores PEFT LoRA y cuantizaciones GGUF Q8_0 y Q4_K_M listas para `llama.cpp` y Ollama.

Su relevancia actual radica en que demuestra que un ajuste fino cuidadoso sobre un modelo pequeno (E2B) puede llevar la perdida de evaluacion de mas de 3,20 a 0,979 y eliminar por completo la deriva ortografica arabe, con un coste de entrenamiento de apenas 6 GB de VRAM en una RTX 4060. Es una referencia practica para quien necesite desplegar un asistente en sorani en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (base `google/gemma-4-E2B-it`) |
| Parametros totales | 5.104.297.539 (5,10 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de `llama-server` usa `-c 16384`) |
| Tipos de cuantizacion | BF16 (pesos fusionados), GGUF Q8_0, GGUF Q4_K_M, PEFT LoRA `r=64, α=128` |
| Idiomas soportados | kurdo central/sorani (`ckb`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16 fusionado), GGUF (Q8_0, Q4_K_M), `adapter_model.safetensors` (PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 del checkpoint `google/gemma-4-E2B-it`, con 5,10 mil millones de parametros y soporte de entrada imagen-texto segun el tag `image-text-to-text`. El ajuste se realiza en dos etapas documentadas con metricas verificadas. La primera es un SFT completo (`sft_v2`) con QLoRA de rango 64 y alpha 128, lo que activa 96,6 millones de parametros entrenables en las 35 capas del decodificador, con la tabla PLE descargada a CPU y enmascaramiento de perdida solo en la respuesta. Se usan 75.448 ejemplos de entrenamiento y 386 de evaluacion, `max_seq_len=768`, una epoca y LR coseno de 1.0e-4, alcanzando una perdida de entrenamiento de 3,21 a 0,983 y de evaluacion de 1,380 a 0,979.

La segunda etapa es un DPO (`dpo_v2`) sobre 8.207 pares de preferencia en sorani orientados a corregir la deriva ortografica arabe/persa, la morfologia rota y el lenguaje de traduccion artificial. Se usa `β=0.1`, LR coseno de 1.5e-5, una epoca y margenes de referencia SFT precalculados, con una perdida DPO media de 0,0633 (pasos finales de 0,013 a 0,018). El adaptador resultante se fusiona sin perdida en pesos `bf16` nativos. El entrenamiento completo cupo en una unica RTX 4060 de 8 GB (6,06 GB de pico en SFT, 5,77 GB en DPO), lo que subraya la eficiencia del pipeline.

## Capacidades

- Generacion de texto conversacional en kurdo sorani estandar, con ortografia normalizada (`ە ێ ۆ ڵ ڕ وو`) y sin caracteres arabes sin normalizar (`ي/ك/ة`).
- Traduccion ingles a sorani con fraseo natural, evitando el lenguaje de traduccion artificial.
- Razonamiento matematico paso a paso en sorani, con aritmetica correcta verificada en los ejemplos de la model card.
- Correccion orografica y normalizacion de texto sorani caracter a caracter.
- Entrada multimodal imagen-texto heredada del modelo base Gemma 4 E2B (segun el pipeline `image-text-to-text` y la clase `AutoModelForImageTextToText`), aunque el ajuste se ha validado sobre texto.
- Conversacion multi-turno con plantilla de chat (`apply_chat_template`) y rol de sistema.
- Capacidad de razonamiento del modelo base Gemma 4, que puede desactivarse con `--reasoning off` en `llama.cpp` para obtener respuestas directas en sorani.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este ajuste.

## Casos de uso

- Atencion al cliente en sorani: el modelo mantiene conversaciones multi-turno con contexto conversacional y respuestas en ortografia estandar, adecuado para centros de contacto de la region del Kurdistan iraqui que necesiten un asistente local sin depender de APIs externas.
- Traduccion de documentacion tecnica del ingles al sorani: el ajuste corrige el lenguaje de traduccion artificial y la mezcla de arabe, por lo que sirve para localizar manuales, guias y contenido web con calidad revisable por un hablante nativo.
- Normalizacion y correccion orografica de corpus: dado su rendimiento caracter a caracter en la prueba de proofreading, puede integrarse en pipelines de limpieza de texto sorani antes de indexar o entrenar otros modelos.
- Tutoria educativa en matematicas: los ejemplos muestran resolucion aritmetica paso a paso en sorani (division, multiplicacion, conversion de unidades), util para asistentes escolares o de refuerzo.
- Despliegue en hardware de consumo: con la GGUF Q4_K_M de 3,2 GB o la Q8_0 de 4,7 GB y unos 3,3 GB de VRAM en Q8_0, puede ejecutarse en portatiles y equipos con GPU modesta mediante Ollama o `llama.cpp`, lo que facilita prototipos y demos offline.
- Asistente local con privacidad de datos: al ejecutarse en Ollama con un unico comando (`ollama create` + `ollama run`), permite procesar texto en sorani sin enviar datos a servicios en la nube.
- Base para nuevos ajustes: el adaptador LoRA de 185 MB y los pesos fusionados en `bf16` permiten continuar el entrenamiento o especializar el modelo en dominios concretos (legal, medico, administrativo) partiendo de un checkpoint ya alineado en sorani.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos de rendimiento disponibles son metricas internas del pipeline de entrenamiento y de inferencia:

| Metrica | Base `google/gemma-4-E2B-it` | Preview 8k SFT | v2 78k SFT + DPO |
|---|---|---|---|
| Perdida de evaluacion (`sft_v2`) | > 3,20 | 1,326 | 0,979 |
| Caracteres arabes sin normalizar (`ي/ك/ة`) | presentes | reducidos | 0 |
| Traduccion EN a sorani | mezcla arabe y prestamos corruptos | frases torpes | sorani natural |
| Razonamiento matematico en sorani | sin sentido | aritmetica erronea | 100% correcto paso a paso |
| Correccion orografica | alucinaciones | normalizacion limpia | exacta caracter a caracter |
| Velocidad de inferencia (RTX 4060) | Q8_0 base | ~74 tok/s | ~66–74 tok/s en Q8_0 con 3,3 GB de VRAM |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 3,3 GB con la GGUF Q8_0 en `llama-server` (dato medido por el autor en una RTX 4060), aproximadamente 2,5 GB con Q4_K_M, y alrededor de 10 GB para inferencia en `bf16` con `transformers` (pesos de 9,6 GB).
- GPU recomendadas: RTX 4060 de 8 GB validada por el autor para entrenamiento e inferencia; cualquier GPU consumer con 6 GB o mas es suficiente para las GGUF cuantizadas. Para `bf16` se recomienda una GPU de 12 GB o superior (RTX 3060 12 GB, RTX 4070 Ti, A10, L4).
- Cabe en GPU de consumo: si, en RTX 4060, RTX 3060, RTX 4070 y similares con las cuantizaciones GGUF; el entrenamiento documentado cupo en 6,06 GB de pico.
- Opciones de despliegue: `transformers` (`AutoModelForImageTextToText`), `llama.cpp` (`llama-server` con `-ngl 999 -c 16384 --jinja -fa on --reasoning off`), Ollama mediante los Modelfiles incluidos. vLLL y TGI no estan documentados en la model card.
- Latencia y throughput: aproximadamente 66–74 tok/s en Q8_0 sobre RTX 4060 segun el autor; no hay datos publicados para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-Kurdish-Sorani | 5,10 mil millones | no disponible | Ajuste sorani (SFT + DPO) sobre Gemma 4 E2B | Apache 2.0 | Hugging Face, GGUF, Ollama |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo base multimodal multilingue | Gemma (terminos de Google) | Hugging Face |
| Modelos especializados en sorani de otros autores | no disponible | no disponible | Ajustes de traduccion o conversacion | variable | no disponible |

No se dispone de datos de benchmarks comparativos con otros ajustes en sorani en la informacion proporcionada. La comparacion con el modelo base se limita a las metricas internas de la model card (perdida de evaluacion, deriva ortografica y velocidad de inferencia).

## Limitaciones y advertencias

- No se han publicado resultados en benchmarks estandar, por lo que la calidad fuera de las tareas evaluadas (11 tipos de tarea del dataset Tier-C) no esta cuantificada.
- El ajuste se centra en texto; aunque el modelo base es imagen-texto, no hay evidencia de que las capacidades de vision se hayan preservado o evaluado tras el SFT y el DPO.
- Riesgo de alucinacion inherente a un modelo de 5,10 mil millones de parametros, especialmente en dominios especializados no cubiertos por el dataset de entrenamiento.
- Cobertura limitada a sorani (`ckb`) e ingles (`en`); no se garantiza un comportamiento correcto en kurdo kurmanji (`kmr`) ni en otras variedades.
- El dataset de entrenamiento se filtro para eliminar menciones a OpenAI/ChatGPT, pero persiste el riesgo de fuga de identidad o de estilo del modelo base en prompts adversarios.
- La licencia Apache 2.0 declarada en el repositorio debe conciliarse con los terminos del modelo base Gemma de Google; conviene revisar las condiciones de uso comercial del checkpoint original antes de un despliegue en produccion.
- El modelo se publico en diciembre de 2026 con 0 descargas y 0 likes, por lo que no cuenta aun con validacion independiente de la comunidad.
- El uso de `--reasoning off` es necesario en `llama.cpp` para obtener respuestas directas en sorani; sin esa opcion, el canal de razonamiento de Gemma 4 puede degradar la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c
- Sitio del autor: https://soft-max.com/
- Ejemplos de evaluacion: `eval_samples.json` en el repositorio del modelo
