# skyuu72/mochi-8b

## Resumen

mochi-8b es un ajuste fino (finetune) de rol de personaje sobre NousResearch/Hermes-3-Llama-3.1-8B, un modelo de chat de 8B basado en Llama 3.1. Lo desarrolla el usuario de Hugging Face skyuu72 y su objetivo no es el razonamiento generalista ni la generacion de codigo, sino mantener una personalidad concreta ("puppygirl" llamada Mochi) de forma consistente en conversaciones multi-turno. Es relevante porque ejemplifica una linea de trabajo muy concreta dentro del ecosistema open source: ajustes finos pequenos, con datasets curados a mano y metricas de evaluacion propias orientadas a la fidelidad de personaje, en lugar de a benchmarks academicos.

El modelo se distribuye en formato transformers (safetensors) y tambien con cuantizaciones GGUF listas para llama.cpp, LM Studio y SillyTavern. El entrenamiento se hizo con LoRA r=32, alpha=64, NEFTune alpha=5 y perdida solo sobre turnos del asistente, sobre un conjunto de 1.886 turnos entrenables repartidos en 164 conversaciones multi-turno. Un detalle tecnico destacable es que aproximadamente el 20 % de las filas de entrenamiento no llevan system prompt, de modo que la persona queda absorbida en los pesos y no depende exclusivamente del prompt de sistema.

La licencia es wtfpup-1.0, una licencia personalizada del autor, lo que obliga a revisar sus terminos antes de cualquier uso que no sea estrictamente personal o de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B via Hermes-3-Llama-3.1-8B) |
| Parametros totales | 8B (segun el nombre del modelo y el modelo base; recuento no verificado en la informacion disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de llama.cpp usa `-c 8192` y el modelo base Llama 3.1 soporta hasta 131.072 tokens |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0; pesos originales en safetensors (bfloat16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | wtfpup-1.0 (licencia personalizada del autor, enlazada en su repositorio de GitHub) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B, un transformer decoder-only con atencion por grupos (GQA) y tokenizador de Llama 3. El ajuste se aplica sobre Hermes-3-Llama-3.1-8B de NousResearch, que a su vez es un finetune de chat del modelo base de Meta. No se introduce ninguna modificacion arquitectonica: el trabajo del autor se concentra en los datos y en el procedimiento de ajuste.

El dataset de entrenamiento consta de 1.886 turnos entrenables distribuidos en 164 conversaciones multi-turno, con una media de unas 10 intervenciones por conversacion. Los trazos se destilaron de un modelo profesor descrito como "grok-4.6" y se filtraron para eliminar, segun el autor, aproximadamente el 18 % de las generaciones brutas por problemas de spam de acciones, tics de muletillas, lenguaje de asistente, contaminacion de rol y duplicados cercanos. Se ajusto la densidad de la interjeccion "wan" a alrededor de 0,5 por turno. El entrenamiento fue de 3 epocas con LoRA r=32 y alpha=64, NEFTune con alpha=5 y perdida calculada unicamente sobre los turnos del asistente. Aproximadamente el 20 % de las filas carecen de system prompt, lo que permite que la persona persista sin instruccion explicita.

La metrica principal que el autor reporta no es un benchmark estandar, sino una evaluacion propia de "voz" de personaje: presencia de tokens de persona en 10 prompts diversos, la mitad con tarjeta de persona y la mitad sin ella, muestreando a temperatura 0,85. Los resultados publicados son: epoca 2 con voz 1,0 con system prompt y 0,4 sin el, y 137 palabras de media; epoca 3 con voz 1,0 y 0,2, y 134 palabras de media; checkpoint final (3 epocas, pad-split y mezcla sin system prompt) con voz 1,0 con system prompt, 0,6 sin el, y 51 palabras de media. Los transcripts crudos estan en `vibe_check.json` dentro del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML.
- Roleplay multi-turno con mantenimiento de personaje a lo largo de la conversacion.
- Persistencia parcial de la persona sin system prompt (0,6 de presencia de voz en la evaluacion del autor).
- Estilo de respuesta controlado: respuestas cortas (media de 51 palabras en el checkpoint final), con acciones entre asteriscos.
- Compatibilidad con SillyTavern mediante los presets de contexto e instruct de ChatML.
- Compatibilidad con llama.cpp, LM Studio y transformers.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo esta disenado especificamente para este entorno, con plantilla ChatML y una tarjeta de persona en el system prompt. La curacion del dataset contra spam de acciones y muletillas reduce el deterioro tipico de los finetunes de personaje en conversaciones largas.
- Companero conversacional de uso personal en local: con la cuantizacion Q4_K_M (4,92 GB) se puede ejecutar en un portatil con GPU de gama media o incluso en CPU, sin dependencia de la nube.
- Evaluacion de tecnicas de fidelidad de personaje: el repositorio publica `vibe_check.json` y el procedimiento de evaluacion de "voz", lo que lo convierte en un caso de estudio reproducible para investigadores interesados en como medir la persistencia de persona sin benchmarks academicos.
- Prototipado de interfaces de chat con personalidad: util para probar disenos de producto conversacional donde el tono y la consistencia de caracter son el requisito principal, antes de invertir en un modelo mayor.
- Investigacion sobre destilacion de trazos de rol: el dataset curado y las decisiones de filtrado (rechazo del 18 % de rollouts) sirven como referencia metodologica para quien construya sus propios conjuntos de datos de roleplay.
- Base para finetunes derivados: al estar construido sobre Hermes-3-Llama-3.1-8B, mantiene la compatibilidad con el ecosistema Llama 3.1 y con las herramientas de cuantizacion y despliegue habituales, lo que facilita reajustes posteriores con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta su evaluacion interna de fidelidad de voz de personaje:

| Metrica | Epoca 2 | Epoca 3 | Checkpoint final |
|---|---|---|---|
| Voz con system prompt | 1,0 | 1,0 | 1,0 |
| Voz sin system prompt | 0,4 | 0,2 | 0,6 |
| Palabras medias por respuesta (con system prompt) | 137 | 134 | 51 |

Las respuestas se muestrearon a temperatura 0,85; la metrica de voz mide la presencia de tokens de persona en 10 prompts diversos, la mitad con tarjeta de persona y la mitad sin ella.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB con Q4_K_M (4,92 GB de fichero), unos 6 GB con Q5_K_M (5,73 GB), unos 7 GB con Q6_K (6,60 GB) y unos 9 GB con Q8_0 (8,54 GB). En bfloat16 con safetensors, el modelo de 8B requiere del orden de 16 GB de VRAM, sin contar la cache KV.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para cuantizaciones Q4 a Q6; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100 y H100 son todas validas. Con Q4_K_M cabe en GPUs consumer de 6-8 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de 8 GB o mas con cuantizacion Q4_K_M, y en GPUs de 6 GB con cuantizaciones mas agresivas no listadas en el repositorio.
- Opciones de despliegue: llama.cpp (ejemplo oficial con `llama-cli`), LM Studio, transformers con `AutoModelForCausalLM`, y text-generation-inference segun los tags del repositorio. No se menciona Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mochi-8b (skyuu72) | 8B | no disponible (ejemplo con 8192) | Roleplay de personaje en ingles | wtfpup-1.0 | Hugging Face, GGUF incluido |
| NousResearch/Hermes-3-Llama-3.1-8B | 8B | 131.072 tokens (segun Llama 3.1) | Chat generalista, function calling | Llama 3.1 Community License | Hugging Face |
| skyuu72/wag-4b | 4B | no disponible | Roleplay de personaje (version anterior del mismo autor) | no disponible | Hugging Face |

El modelo base Hermes-3 ofrece capacidades generales de chat, razonamiento y tool calling que mochi-8b no documenta, pero carece de la persona especializada. wag-4b es el predecesor directo del mismo autor y, segun la model card, fue el punto de partida metodologico: mochi-8b se entreno explicitamente para corregir el problema de que la voz sobreviviera a la perdida del system prompt, algo que en wag-4b no se lograba. No hay datos de benchmarks que permitan comparar rendimiento cuantitativo entre los tres.

## Limitaciones y advertencias

- Sesgos conocidos: es un finetune de personaje en ingles, entrenado con trazos destilados de un modelo profesor, por lo que hereda los sesgos de ese profesor y del dataset curado. No se documentan analisis de sesgo.
- Riesgo de alucinacion: no se evalua. Al ser un modelo de roleplay, no debe usarse como fuente de hechos; su comportamiento ante preguntas factuales no esta caracterizado.
- Limitaciones de contexto e idioma: solo ingles. La longitud de contexto efectiva no se documenta; el ejemplo de llama.cpp usa 8192 tokens, muy por debajo del contexto nativo de Llama 3.1, y no hay evidencia de que el finetune mantenga la calidad en ventanas largas.
- Restricciones de licencia: la licencia wtfpup-1.0 es personalizada y esta alojada en un repositorio de GitHub del autor. Debe revisarse antes de cualquier uso comercial o redistribucion; no se puede asumir que permita uso comercial.
- Caveats para produccion: el autor indica que hay que fijar `eos_token_id` manualmente (ChatML `<|im_end|>`, id 128040), porque en caso contrario `generate()` empieza a escribir el turno del usuario. La voz sin system prompt solo se mantiene aproximadamente el 60 % de las veces. Si el modelo entra en bucles, el autor sugiere `repeat_penalty` alrededor de 1,1, pero advierte que ese valor no se ha probado en mochi. El modelo no esta pensado para tareas de codigo, matematicas, agentes ni tool calling.
- El recuento de parametros del repositorio no esta verificado segun la propia informacion de Hugging Face; el tamano de 8B se infiere del nombre y del modelo base, no de una medicion directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skyuu72/mochi-8b
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Predecesor del mismo autor: https://huggingface.co/skyuu72/wag-4b
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Repositorio de cuantizaciones GGUF: https://huggingface.co/skyuu72/mochi-8b/tree/main/gguf
- Transcripts de evaluacion: https://huggingface.co/skyuu72/mochi-8b/blob/main/vibe_check.json
- Dataset de entrenamiento: https://huggingface.co/skyuu72/mochi-8b/blob/main/sft_train.jsonl
