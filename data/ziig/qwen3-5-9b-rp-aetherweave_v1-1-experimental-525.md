# ziig/Qwen3.5-9B-RP-Aetherweave_V1.1-Experimental-525

## Resumen

Aetherweave V1.1-Experimental-525 es un fine-tune por LoRA del modelo Qwen3.5-9B, publicado por el usuario ziig en Hugging Face. Se trata de un checkpoint intermedio (el numero 525) de la rama experimental V1.1 de Aetherweave, orientado especificamente a roleplay, interaccion con personajes y escritura creativa. El modelo deriva, a su vez, del fine-tune de terceros DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP.

El modelo resuelve un nicho concreto: conversaciones de rol con coherencia a lo largo de ventanas largas (el entrenamiento se realizo principalmente con 32K tokens de contexto) y prosa creativa. Su relevancia actual radica en que se distribuye en un amplio catalogo de cuantizaciones GGUF (desde q2_k_xs hasta f32), lo que permite ejecutarlo en hardware muy variado, desde GPUs consumer de gama media hasta servidores. El repositorio pesa 115,9 GB, coherente con la inclusion de decenas de variantes cuantizadas.

Es un modelo experimental, sin benchmarks publicados ni dataset divulgado, y con advertencias explicitas del autor sobre posibles errores en algunas cuantizaciones. Su uso esta pensado para entornos de generacion de texto conversacional con plantillas tipo ChatML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer) |
| Parametros totales | 9B |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens (contexto de entrenamiento principal); longitud maxima nativa no disponible |
| Tipos de cuantizacion | GGUF: q2_k_xs, q2_k_s, q2_k, q2_k_m, q2_k_l, q2_k_xl, q3_k_xs, q3_k_s, q3_k_m, q3_k_l, q3_k_xl, q4_k_s, q4_k_m, q4_k_l, q5_k_s, q5_k_m, q5_k_l, q6_k_s, q6_k, q6_k_m, q6_k_l, q8_0, f16, bf16, f32 (no todas necesariamente presentes en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio principal); safetensors en el repositorio par ziig/aetherweave-v1.1-experimental-safetensors |

## Arquitectura y entrenamiento

Se trata de un fine-tune por LoRA sobre Qwen3.5-9B, partiendo concretamente del checkpoint DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP. La arquitectura subyacente es la de Qwen3.5, un transformer de 9.000 millones de parametros, entrenado en precision FP16 y con una ventana de contexto de trabajo de 32K tokens. El entrenamiento se realizo con Unsloth sobre PyTorch.

El autor documenta aproximadamente 425 pasos de entrenamiento (~25 horas) en una GTX 1050 Mobile de 3 GB de VRAM, mas unos 100 pasos adicionales (~2,5 horas) en una T4 de Google Colab (15 GB). Tambien menciona una etapa DPO cuyo ritmo corrigio en esta version. El dataset de entrenamiento no ha sido publicado. No se detallan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del proceso de ajuste LoRA y la posterior cuantizacion sistematica a GGUF.

## Capacidades

- Generacion de texto conversacional con enfasis en roleplay e interpretacion de personajes.
- Escritura creativa y narrativa de ficcion.
- Interacciones de personaje a largo plazo gracias a la ventana de 32K tokens.
- Soporte de plantillas conversacionales tipo ChatML, ademas de plantillas basadas en persona/character.
- Compatibilidad declarada con razonamiento tipo chain-of-thought, que segun el autor mejora la calidad de respuesta incluso en roleplay.
- Compatible con runtimes que soporten la arquitectura Qwen3.5: llama.cpp, Ollama, LM Studio y vLLM.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Roleplay de personajes persistentes: el modelo puede mantener una voz de personaje coherente a lo largo de conversaciones de hasta 32K tokens, lo que permite sesiones largas sin perder el hilo del personaje.
- Escritura creativa asistida: generacion de escenas, dialogos y tramas de ficcion con un registro narrativo controlable mediante ajustes de sampling (temperatura 1.08, min-p 0.05).
- Simulacion de dialogos para guiones o novelas: el modelo puede interpretar varios personajes en turnos alternos para explorar conversaciones antes de fijarlas en un guion final.
- Prototipado de bots conversacionales de entretenimiento: integracion en aplicaciones de chat con llama.cpp u Ollama para pruebas de concepto de personajes virtuales.
- Generacion de contenido para juegos de rol de mesa: respuestas de PNJ, descripciones de escenarios y reacciones improvisadas usando plantillas de persona.
- Evaluacion comparativa de cuantizaciones: el catalogo masivo de GGUF (desde q2_k_xs hasta f32) permite estudiar el impacto de la cuantizacion en la coherencia de prosa y en el cambio de punto de vista (el autor advierte de confusion entre primera y tercera persona en cuantizaciones bajas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun el propio autor: FP16/F16 ~19,4 GB; Q8_0 ~10,3 GB; Q6_K ~7,9 GB (unos 6,5 bits por peso).
- El autor recomienda Q8_0 sobre FP16 para este modelo por la perdida de calidad virtualmente nula. Para cuantizaciones menores no se publican cifras exactas de VRAM, aunque por escala de bits Q4_K_M se situaria en torno a 5-6 GB y Q3_K_M en torno a 4-5 GB (estimacion no confirmada en la informacion proporcionada).
- GPU recomendadas: T4 (15 GB) usada durante el entrenamiento; en inferencia caben Q8_0 y FP16 en GPUs de 16-24 GB como RTX 4080/4090 o A10; las cuantizaciones Q4/Q5/Q6 caben en GPUs consumer de 6-8 GB.
- En GPU consumer: si cabe en RTX 3060 12 GB (hasta Q8_0), RTX 4060 Ti 8 GB (Q6_K), y GPUs de 6 GB con cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y vLLM, segun el autor.
- Latencia y throughput: no disponible.
- Ajustes de sampling recomendados por el autor: temperatura 1.08, top-p 1,0, min-p 0,05, repetition penalty desactivada, DRY con multiplicador 0,7, base 1,75, allowed length 2, penalty range 1024 y sequence breakers ["\n", ":", "\"", "*"].

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aetherweave V1.1-Experimental-525 | 9B | 32K (entrenamiento) | Apache 2.0 | Hugging Face (GGUF + safetensors) | Checkpoint experimental, sin benchmarks |
| Qwen3.5-9B base | 9B | no disponible | Apache 2.0 (Qwen) | Hugging Face | Modelo base generalista, sin ajuste de roleplay |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | 9B | no disponible | no disponible | Hugging Face | Modelo padre del fine-tune, tambien orientado a prosa sin censura |

La comparativa se limita a los modelos directamente relacionados en la informacion disponible; no se dispone de datos de rendimiento comparativo ni de alternativas verificadas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo califica como tal y advierte de que no es un lanzamiento estable.
- Dataset de entrenamiento no publicado, lo que impide auditar la composicion de los datos.
- Confusion de punto de vista (primera y tercera persona en la misma frase) documentada en cuantizaciones bajas.
- No hay garantia de que todas las cuantizaciones del catalogo sean correctas; el autor solo verifico q3_k_l, q4_k_m y q5_k_m.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente al modelo base.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Idiomas soportados no disponibles; se desconoce su cobertura multilingue real.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un fine-tune de DavidAU conviene revisar tambien las condiciones del modelo padre.
- El contenido generado es responsabilidad del usuario segun el autor; el modelo esta orientado a roleplay sin censura, lo que exige moderacion propia en produccion.
- Tamano del repositorio elevado (115,9 GB) por la multiplicidad de cuantizaciones.

## Enlaces

- Repositorio principal (GGUF): https://huggingface.co/ziig/Qwen3.5-9B-RP-Aetherweave_V1.1-Experimental-525
- Repositorio safetensors: https://huggingface.co/ziig/aetherweave-v1.1-experimental-safetensors
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
