# Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ es un paquete de cuantizacion en formato BCQ (BC-250-native Quantization) creado por el usuario Trecto a partir del fine-tune de codigo Qwen4-35B-A3B-Fable-5-Coding-Distilled, distribuido originalmente en GGUF por banyohavlusu23. El modelo subyacente es un transformer MoE derivado de Qwen4-35B-A3B (35B parametros totales, 3B activos) ajustado con un LoRA de rango 32 orientado a generacion de codigo y tareas agenticas. La contribucion de este repositorio no es el modelo en si, sino el formato de pesos: BCQ, disenado especificamente para ejecutarse en la GPU AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada) mediante el runtime PreonStar (p36).

La relevancia de este paquete es que comprime un MoE de 35B hasta 11,81 GiB de pesos residentes en GPU, mas una tabla PLE n-gram de 10,13 GiB mapeada desde host, lo que permite ejecutar el modelo completo en hardware de gama baja con memoria unificada. La cuantizacion se genero desde los pesos BF16 originales de Qwen/Qwen4-35B-A3B con el adaptador fusionado, evitando el doble redondeo que supondria recuantizar un GGUF ya cuantizado. El resultado reporta una perplexidad de 2,127 frente a 2,112 del profesor BF16 en tokens de asistente, con un KL de 0,0462 y un top-1 del 93,72 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet (hibrida atencion/GDN), hiper-conexiones y MTP draft head |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BCQ v3.0 (xcoal): expertos enrutados a 2,670 bpw, trunk q8r/q6r, head con filas calientes q8r y frias nf4b, PLE n-gram q4 (opcional Q8_0) |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (no GGUF); safetensors por capa + binario PLE + manifiesto JSON |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa a lo largo de 40 capas, combinando capas de atencion clasica (10 capas) con capas GatedDeltaNet (30 capas) e hiper-conexiones. El fine-tune Fable-5 Coding se aplico mediante un LoRA de rango 32 y alpha 32 sobre los expertos compartidos (gate/up/down) y las proyecciones de atencion y GDN, modificando exactamente 250 tensores con cambios relativos del 0,1-0,4 %. Los 256 expertos enrutados, routers, normas, hiper-conexiones, `lm_head`, `embed_tokens` y las tablas PLE n-gram permanecen identicos al modelo base.

La cuantizacion BCQ se construyo desde los pesos BF16 de Qwen/Qwen4-35B-A3B con el adaptador fusionado a escala 1,0 (ajustada contra los tensores de experto compartido del GGUF Q8_0 del autor). El formato usa grupos de escala de 128, escalas de experto en u8, super-escalas de fila en f16 y un head "bucketed": 71.201 filas calientes en q8r (que cubren el 99,5 % de la masa eval6 del fine-tune mas las filas calientes de otros packs) y 177.119 filas frias en nf4b. No se documento el numero de tokens de entrenamiento ni la composicion del dataset del fine-tune. El MTP draft head no se reentreno: es el del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional multi-turno.
- Generacion de codigo y tareas de programacion agentica (el fine-tune esta orientado a coding).
- Tool calling y function calling, con un dominio de evaluacion especifico ("tools") que muestra PPL de 1,373 frente a 1,362 del profesor.
- Razonamiento matematico, con un dominio "math" evaluado (PPL 1,708 frente a 1,699).
- Capacidades multilingues heredadas del modelo base: 8 idiomas declarados (en, zh, pt, es, ja, ko, ru, ar) mas cobertura multilingue.
- Decodificacion especulativa mediante MTP draft head opcional, con incremento de velocidad de aproximadamente el 57 % en decodificacion.
- Soporte de contexto largo: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado y generacion de codigo en IDE local: el modelo cabe en 11,81 GiB de pesos GPU mas 10,13 GiB de tabla PLE en host, lo que permite ejecutarlo en una BC-250 con 15,34 GiB de memoria unificada y ofrecer sugerencias de codigo sin depender de la nube.
- Agentes de programacion multi-paso: el dominio "agentic_code" evaluado (10.013 tokens, KL 0,0345, top-1 93,59 %) indica que el fine-tune mantiene fidelidad al profesor en tareas de edicion de codigo con herramientas, adecuado para pipelines de correccion automatica de PRs.
- Asistente de refactorizacion en CI/CD: con tool calling y function calling, puede integrarse en un pipeline que invoque compiladores, linters y tests, usando el modelo como planificador de acciones.
- Evaluacion y benchmarking de cuantizaciones en hardware AMD: el paquete sirve como referencia reproducible para comparar calidad (KL, top-1) de BCQ frente a GGUF en la misma GPU BC-250.
- Generacion de codigo multilingue en equipos con requisitos de idioma: al heredar `lm_head` y `embed_tokens` del base, mantiene cobertura en 8 idiomas para documentacion, comentarios y respuestas de chat tecnicas.
- Despliegue en entornos con memoria unificada y sin GPU NVIDIA: el runtime PreonStar sobre Vulkan/RADV permite servir el modelo en hardware AMD de gama baja, util para laboratorios o prototipos con presupuesto reducido.
- Investigacion sobre cuantizacion de MoE: el desglose por dominios (tools, agentic_code, math, chat) y la comparativa con Swift-Qwen4 y el pack base permiten estudiar el impacto de la cuantizacion en cada tipo de tarea.

## Benchmarks y rendimiento

Evaluacion eval6 sobre tokens de asistente, profesor BF16 del fine-tune, top-4096, sin cuantizacion KV en runtime:

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,362 | 1,373 | 0,0200 | 97,22 % | 99,98 % |
| agentic_code | 10.013 | 2,221 | 2,236 | 0,0345 | 93,59 % | 99,76 % |
| math | 14.916 | 1,699 | 1,708 | 0,0442 | 95,66 % | 99,89 % |
| chat | 17.080 | 2,848 | 2,873 | 0,0631 | 91,00 % | 99,80 % |
| Todos los tokens de asistente | 47.398 | 2,112 | 2,127 | 0,0462 | 93,72 % | 99,84 % |

Comparativa de calidad de cuantizacion (misma receta, profesor propio de cada pack):

| Pack | KL todos-asistente | Top-1 |
|---|---:|---:|
| Fable-5 Coding BCQ | 0,0462 | 93,72 % |
| Swift-Qwen4-35B-A3B-BCQ | 0,0576 | 93,16 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 | 0,0671 | 92,79 % |

Verificacion GPTQ: 0,1062 KLD y 88,8 % top-1 (base: 0,1525 y 87,6 %).

Rendimiento en AMD BC-250 (p36-bench, contexto 2K, 128 tokens, build de PreonStar del 2026-12-14, 3 repeticiones intercaladas):

| Decodificacion | Swift BCQ | Fable-5 Coding BCQ |
|---|---:|---:|
| MTP off | 101,0-101,8 t/s | 101,0-101,3 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 166,5-168,7 t/s | 158,9-159,2 t/s |

## Requisitos de hardware

- VRAM: 11,81 GiB de pesos residentes en GPU (expertos enrutados 2,670 bpw, trunk 1,49 GiB, head bucketed 321 MiB) mas 10,13 GiB de tabla PLE n-gram en host mmap (opcional 20,27 GiB en Q8_0) y 259,7 MiB de MTP draft head opcional.
- GPU objetivo: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada). No se documenta soporte en otras GPU.
- GPU consumer: el paquete esta disenado para BC-250; no hay datos de ejecucion en RTX 4090, A100 u H100.
- Despliegue: exclusivamente en PreonStar (p36), commit `4882b3d` o superior (tag `bcq-v3.0`). No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que BCQ no es GGUF.
- Latencia y throughput: aproximadamente 101 t/s en decodificacion sin MTP y 159 t/s con MTP activado en BC-250, con contexto de 2K y 128 tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL / top-1) | Licencia | Formato |
|---|---|---|---|---|---|
| Fable-5 Coding BCQ (este) | 35B totales / 3B activos | no disponible | 0,0462 / 93,72 % | Apache 2.0 | BCQ |
| Swift-Qwen4-35B-A3B-BCQ | 35B / 3B activos | no disponible | 0,0576 / 93,16 % | Apache 2.0 | BCQ |
| Qwen4-35B-A3B BCQ v2.0/v3.0 | 35B / 3B activos | no disponible | 0,0671 / 92,79 % | Apache 2.0 | BCQ |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B / 3B activos | no disponible | no disponible | Apache 2.0 | GGUF (Q8_0 a IQ2_XXS) |

## Limitaciones y advertencias

- Formato propietario: BCQ no es GGUF y solo funciona en el runtime PreonStar (p36) commit `4882b3d` o superior; binarios antiguos rechazan el head bucketed al cargar. No hay soporte en llama.cpp, Ollama, vLLM ni TGI.
- Hardware restringido: disenado y medido unicamente en AMD BC-250 (RADV GFX1013); no hay datos de rendimiento en otras GPU, por lo que el uso en produccion sobre otro hardware no esta validado.
- Evaluacion no repetida en runtime: la eval6 se ejecuto con un evaluador Torch antes de bucketizar el head, y no se repitio en el runtime p36; el head bucketed no se re-puntuo en eval6.
- Verificacion multilingue incompleta: aunque `lm_head` y `embed_tokens` son identicos al base y se declara cobertura en 8 idiomas, no se ejecuto una comprobacion KL multilingue especifica sobre este pack.
- MTP draft head no reentrenado: es el del modelo base, por lo que el fine-tune acepta sus tokens con menor frecuencia y la ganancia de velocidad con MTP (aproximadamente 57 %) es ligeramente inferior a la de Swift BCQ.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion ni de seguridad para este pack; como cualquier modelo de codigo, puede generar APIs o funciones inexistentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune deben respetar sus propias condiciones; el autor del pack no reclama autoria del modelo.
- Sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ
- Modelo base en GGUF: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PreonStar (p36): https://github.com/Trecto34/PreonStar
- Pack BCQ de referencia: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Pack comparable Swift: https://huggingface.co/Trecto/Swift-Qwen4-35B-A3B-BCQ
