# paulmonday/Qwen4-35B-A3B-Hammett-LoRA

## Resumen

`paulmonday/Qwen4-35B-A3B-Hammett-LoRA` es un adaptador LoRA publicado en Hugging Face que se aplica sobre el modelo base `Qwen/Qwen4-35B-A3B` para generar pasajes breves de ficcion en el estilo del escritor estadounidense Dashiell Hammett (novela negra de los anos veinte y treinta). No es un modelo autonomo: el propio autor lo presenta como el paso 2 de un proceso de tres fases en el que un LLM general mas potente elabora primero un esquema detallado de escenas y revisa despues los borradores producidos por el adaptador.

El adaptador fue entrenado con 1.279 pasajes extraidos de tres novelas y 28 relatos de Hammett procedentes de Standard Ebooks, con un metodo LoRA de rango 32 y una unica epoca. Su interes practico reside en que demuestra un patron de uso muy concreto: especializar un modelo MoE grande y abierto en un estilo literario muy marcado mediante un adaptador ligero (el repositorio ocupa 2,3 GB frente a las decenas de GB del modelo base) y orquestarlo con un modelo general que aporta la coherencia narrativa.

La relevancia actual es doble: por un lado, ilustra el flujo de trabajo de LoRA sobre modelos MoE con expertos compartidos y capa de salida adaptada, que requiere flags especificos en vLLM; por otro, documenta de forma honesta las limitaciones del adaptador (pierde el hilo argumental si se usa solo), lo que resulta util para quien disene pipelines de generacion creativa con modelos especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base MoE (Qwen/Qwen4-35B-A3B); rango 32 (96 en `in_proj_qkv` por fusion de tres adaptadores) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 35B-A3B (35.000 millones totales, 3.000 millones activos, segun su nomenclatura) |
| Parametros activos | 3.000 millones (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | 8.192 tokens en la configuracion de servicio de referencia (`--max-model-len 8192`) |
| Tipos de cuantizacion | No disponible (el autor indica que las versiones cuantizadas no han sido probadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen4-35B-A3B`, un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. El LoRA cubre no solo las capas de atencion, sino tambien los expertos compartidos y los modulos de embedding de salida, lo que obliga a activar en vLLM las opciones `--enable-moe-shared-loras`, `--enable-lora-embedding-modules` y `--max-expert-lora-rank 32`. La capa `in_proj_qkv` aparece con rango 96 porque almacena tres adaptadores de rango 32 fusionados en uno, tal y como exige vLLM.

El entrenamiento uso 1.279 pasajes de tres novelas (*Red Harvest*, *The Dain Curse*, *The Maltese Falcon*) y 28 relatos de Hammett obtenidos de Standard Ebooks, con 40 pasajes adicionales reservados como conjunto de validacion. Para cada pasaje, un LLM genero un breve esquema (brief) y el adaptador aprendio a escribir el pasaje a partir de ese esquema. Se empleo LoRA de rango 32, una epoca, tasa de aprendizaje 1,9e-4 y tamano de lote 16, entrenado en la plataforma Tinker. El formato de entrada es fijo y consta de cinco etiquetas en orden obligatorio: `Setting`, `Characters`, `Narration`, `Context` y `Events` (entre cinco y siete eventos concretos). El autor indica que los esquemas detallados funcionan mucho mejor que los escuetos, porque el adaptador no inventa por si solo una trama coherente. No se ha probado el adaptador con PEFT/transformers, SGLang, llama.cpp ni su fusion en el modelo base.

## Capacidades

- Generacion de texto en ingles con estilo literario especifico: prosa de novela negra en la manera de Dashiell Hammett.
- Generacion de pasajes breves de 250 a 450 palabras a partir de un esquema estructurado de escena.
- Transferencia de estilo: reproduce rasgos de estilo (fraseo, ritmo, registro) de los textos de entrenamiento.
- Integracion en pipelines multi-modelo: el adaptador actua como generador de borradores dentro de un proceso en el que un LLM general planifica y revisa.
- Servido mediante vLLM con soporte de LoRA dinamico (`--lora-modules`).
- No dispone de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento; el prompt de entrenamiento se envia con el pensamiento desactivado.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de relatos negros en estilo clasico: el adaptador redacta escenas de 250 a 450 palabras a partir de un esquema con personajes, escenario y eventos, y un LLM general completa el esquema y revisa el resultado final. Es el flujo documentado por el autor, con un 84 % de las palabras del texto final procedentes de los borradores del adaptador.
- Escritura asistida por capitulos con control editorial: el guionista escribe los esquemas de escena, el adaptador produce el borrador y el editor humano o un LLM corrige coherencia y continuidad, manteniendo el estilo de forma consistente entre escenas.
- Prototipado rapido de ficcion de genero: para autores que quieren explorar variaciones de una escena (distintos esquemas de eventos) con un tono homogeneo, generando dos borradores por escena como en el ejemplo del repositorio.
- Experimentacion academica en transferencia de estilo: el adaptador sirve como caso de estudio reproducible de LoRA sobre un MoE con expertos compartidos, con datos y prompts publicados en el repositorio.
- Evaluacion de pipelines de generacion creativa multi-agente: permite medir cuanto de la calidad final depende del modelo planificador frente al especialista de estilo, con la metrica de palabras compartidas que usa el autor.
- Generacion de dialogos y descripciones para narrativa interactiva o juegos de rol: los esquemas de escena encajan con la estructura de nodos de una aventura, y el adaptador produce la prosa de cada nodo.
- Demostracion tecnica de despliegue LoRA en vLLM: el repositorio documenta los flags necesarios para servirlo junto al modelo base en una GPU de 96 GB, util como referencia de configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una metrica interna del proceso: en sus relatos de prueba, el 84 % de las palabras del texto final de Hammett proceden de los borradores del adaptador, medido como secuencias compartidas de cuatro palabras.

## Requisitos de hardware

- VRAM estimada: el autor probo una GPU de 96 GB (RTX PRO 6000) con un uso de aproximadamente 87 GB con la configuracion de referencia, manteniendo la tabla de n-gramas del modelo base (unos 41 GB) en RAM convencional mediante `--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`.
- GPU recomendadas: RTX PRO 6000 de 96 GB (probada); no se han probado tarjetas mas pequenas ni versiones cuantizadas.
- Compatibilidad con GPU de consumo: no verificada por el autor.
- Opciones de despliegue: vLLM en build nocturna `0.36.0rc1.dev304+g11fe12931` con transformers 5.27.1; la version estable vLLM 0.35.0 no soporta este modelo base. PEFT/transformers, SGLang y llama.cpp no han sido probados.
- Flags necesarios en vLLM: `--trust-remote-code`, `--language-model-only`, `--enable-lora`, `--max-lora-rank 128`, `--max-expert-lora-rank 32`, `--enable-moe-shared-loras`, `--enable-lora-embedding-modules`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros adaptadores de estilo o modelos de generacion creativa.

## Limitaciones y advertencias

- El adaptador no debe usarse solo: el autor advierte que tiene buen oido para la prosa pero mal criterio para la trama, pierde el rastro de quien sabe que y sus historias no cuadran. Requiere un modelo general para el esquema previo y la revision posterior.
- Formato de entrada rigido: solo funciona con las cinco etiquetas (`Setting`, `Characters`, `Narration`, `Context`, `Events`) en ese orden; desviarse del formato puede degradar la calidad.
- Solo ingles: el adaptador fue entrenado y etiquetado unicamente para ingles.
- Dependencia de esquemas detallados: con esquemas escuetos el resultado empeora; los eventos concretos deben estar en el brief.
- Temperatura recomendada de 0,7; el prompt debe replicar exactamente la plantilla de entrenamiento (`TEMPLATE` en `pipeline.py`) con el pensamiento desactivado.
- Requisitos de despliegue exigentes: necesita una build nocturna concreta de vLLM y una GPU de 96 GB en la configuracion probada; las versiones cuantizadas no estan validadas.
- `--trust-remote-code` ejecuta codigo Python del repositorio del modelo base, lo que implica un riesgo de seguridad a evaluar en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los textos fuente de Standard Ebooks.
- Riesgo de alucinacion narrativa: al no gestionar la coherencia argumental, puede introducir contradicciones en la trama si no se revisa.
- Sin soporte verificado en PEFT/transformers, SGLang, llama.cpp ni fusion de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Hammett-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ejemplo completo del proceso (esquema, borradores y relato final): `examples/teller/story.md` y `examples/teller/drafts.md` en el repositorio
- Plantillas de prompt: `prompts/outline.md` y `prompts/refine.md` en el repositorio
- Script del pipeline: `pipeline.py` en el repositorio
- Fuente de los textos de entrenamiento: Standard Ebooks (https://standardebooks.org)
