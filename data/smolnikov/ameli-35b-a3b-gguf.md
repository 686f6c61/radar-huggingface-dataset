# smolnikov/Ameli-35B-A3B-GGUF

## Resumen

Ameli-35B-A3B es un modelo de lenguaje multimodal y "agentico" de arquitectura MoE (mixture of experts) desarrollado por el centro de investigacion de Smolnikov (Kirill Smolnikov / CapyAgent). La version publicada aqui es la cuantizacion GGUF `Q4_K_M` de la release v0.9, pensada para ejecucion local con llama.cpp y con un proyector de vision independiente (`mmproj`). El modelo combina 35.505 millones de parametros totales con aproximadamente 3B parametros activos por token y 256 expertos, lo que le permite mantener velocidades propias de modelos mucho mas pequenos.

Su relevancia actual radica en que ofrece un perfil poco comun: prioridad explicita por el ruso, soporte multimodal (image-text-to-text), tool calling y comportamiento agentico (seleccion de herramientas, recuperacion de errores, ejecucion en sandbox) bajo licencia Apache-2.0, todo empaquetado en un GGUF de 21,91 GB que cabe en una GPU de 24 GB. Ademas incorpora Native MTP (multi-token prediction) integrado en el propio GGUF, lo que incrementa el throughput en llama-server.

El modelo base de partida es `Qwen/Qwen3.6-35B-A3B`, sobre el que el autor aplica adaptadores rsLoRA y entrenamiento posterior con GSPO. La longitud de contexto oficial no aparece declarada en la informacion disponible, aunque los experimentos de benchmark se ejecutaron con `ctx=40960`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con 256 expertos y Native MTP; derivada de Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | ~3B por token (segun la model card) |
| Longitud de contexto | No disponible (los benchmarks se ejecutaron con ctx=40960) |
| Tipos de cuantizacion | GGUF Q4_K_M con imatrix v7; proyectores vision mmproj Q8_0 y BF16; adaptador BF16 rsLoRA publicado aparte para cuantizaciones personalizadas (Q8_0, EXL2, AWQ, FP8) |
| Idiomas soportados | Ruso (prioritario) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano de fichero principal | 21,91 GB (`Ameli-35B-A3B-Q4_K_M.gguf`) |
| Projector vision | `mmproj` Q8_0 (614 MB) o BF16 (903 MB) |
| Capacidades declaradas | Agente, tool use, multimodal image-text-to-text, Native MTP |
| Fecha de creacion / actualizacion | 2026-12-08 / 2026-12-27 |

## Arquitectura y entrenamiento

Ameli-35B-A3B es una mezcla de expertos con 256 expertos, 35,5B parametros totales y aproximadamente 3B activos por token. La model card indica que parte de `Qwen/Qwen3.6-35B-A3B` y que el ajuste se realizo mediante un adaptador rsLoRA acumulativo, que el autor publica por separado en `smolnikov/Ameli-35B-A3B-LoRA` junto con un script `merge_to_bf16.py` para regenerar pesos BF16 o producir cuantizaciones propias (EXL2, AWQ, FP8, Q8_0). El paquete GGUF incorpora 20 tensores correspondientes a Native MTP (`nextn_predict_layers=1`), lo que habilita decodificacion multi-token especulativa dentro de llama-server con `--spec-type draft-mtp`.

El entrenamiento descrito es multi-etapa: SFT con rsLoRA en BF16, seguido de una etapa de optimizacion con GSPO orientada a exactitud, y finalmente una fase de GSPO con criterios de seguridad y penalizacion por longitud, usando `DAPO clip-higher` y sequence-level importance sampling. La cuantizacion se genero con `imatrix v7` sobre el modelo fusionado. La model card tambien reporta un "gate" interno de evaluacion agentica llamado Agent80 (tool_select 24/25, no_tool_safety 17/20, error_recovery 15/15, sandbox_exec 20/20) y una prueba de identidad de 20/20 sin fugas ni caracteres CJK.

## Capacidades

- Generacion de texto conversacional, con prioridad por el idioma ruso y buen soporte de ingles.
- Razonamiento matematico: GSM8K al 93,10% y MATH-500 al 72,80% (segun el autor).
- Generacion de codigo: HumanEval 87,8%, HumanEval+ 84,1%, MBPP 89,4%, MBPP+ 74,6%.
- Instrucciones complejas: IFEval 75,05% / 80,70% y IFBench 42,67% / 43,31%.
- Tool calling / function calling verificado en BFCL v3 Non-Live (macro AST 83,80%, micro AST 85,32%; simple 93,75%, multiple 94,50%, irrelevance 81,25%).
- Comportamiento agentico: seleccion de herramientas, rechazo seguro cuando no hace falta herramienta, recuperacion de errores y ejecucion en sandbox (datos de Agent80 del autor).
- Capacidades multimodales de tipo image-text-to-text mediante el proyector `mmproj` (el autor reporta 5/5 en pruebas de vision).
- Decodificacion multi-token (Native MTP) integrada, orientada a reducir latencia.
- No se menciona explícitamente un modo de "thinking" en la informacion disponible; la model card solo cita que la ejecucion de benchmarks uso `--reasoning-format deepseek` como parametro del servidor.

## Casos de uso

- Atencion al cliente en ruso: el modelo esta entrenado con prioridad sobre ruso y soporta conversaciones multi-turno; con el proyector de vision puede atender consultas con capturas o imagenes adjuntas. Su politica de "no_tool_safety" es relevante para flujos donde no siempre hay que invocar una herramienta.
- Agentes con llamadas a herramientas: BFCL v3 lo situa como un modelo competente en seleccion de funciones (simple 93,75%, multiple 94,50%), ideal para asistentes que deban decidir entre APIs disponibles en cada turno.
- Generacion de codigo en pipelines de CI/CD: HumanEval+ de 84,1% y MBPP+ de 74,6% lo hacen util como asistente de codigo en servidores modestos, siempre que se valide el codigo generado con tests.
- Orquestacion agentica en sandbox: el autor reporta 20/20 en `sandbox_exec`, lo que permite plantear bucles donde el modelo escribe y ejecuta codigo en un entorno aislado para tareas de data processing o scripting.
- Documentos e imagenes: al ser image-text-to-text, admite OCR u analisis de capturas en flujos internos (informes, tickets, documentacion escaneada) con el `mmproj` Q8_0 de 614 MB.
- Asistentes de programacion con tool calling: integrable en editores o CLIs usando llama-server en modo chat completions, gracias a que la model card menciona endpoints compatibles y soporte de tool calls.
- Generacion de altas tasas en local: 274,1 tok/s en llama-server sin MTP y 371,1 tok/s con Native MTP (730 ms de latencia media, segun el autor en RTX PRO 6000 Blackwell) lo hacen util para prototipos que requieran gran volumen de generacion.
- Razonamiento matematico en ruso: MGSM (ru) 81,60% y GSM8K 93,10% lo convierten en opcion razonable para asistente educativo o resolucion de ejercicios en ruso.

## Benchmarks y rendimiento

Los resultados los declara el autor, sin verificacion independiente (`verified: false` en el model-index). Se ejecutaron con `Ameli-35B-A3B-Q4_K_M.gguf` en `llama-server` sobre NVIDIA RTX PRO 6000 Blackwell, `slots=2`, `ctx=40960`, `--spec-type draft-mtp`, `--reasoning-format deepseek` y `temperature=0.0`.

| Benchmark | Split / tamano | Metrica | Resultado |
|---|---|---|---|
| GSM8K | 1.319 tareas | Accuracy | 93,10% (1228/1319) |
| MATH-500 | completo | Accuracy | 72,80% |
| MGSM (ru) | completo | Accuracy | 81,60% |
| HumanEval | 164 tareas | pass@1 base | 87,80% |
| HumanEval+ | 164 tareas | pass@1 plus | 84,10% |
| MBPP | 378 tareas | pass@1 base | 89,40% |
| MBPP+ | 378 tareas | pass@1 plus | 74,60% |
| IFEval | completo | Prompt Strict | 75,05% |
| IFEval | completo | Inst Strict | 80,70% |
| IFBench | allenai/IFBench_test | Prompt Strict | 42,67% |
| IFBench | allenai/IFBench_test | Inst Strict | 43,31% |
| BFCL v3 Non-Live | completo | macro AST | 83,80% |
| BFCL v3 Non-Live | completo | micro AST | 85,32% |

Resultados adicionales (no formales) que el autor cita en la model card:

| Prueba interna | Resultado |
|---|---|
| Agent80 (gate agentico) | 76/80 = 95,0% |
| tool_select | 24/25 |
| no_tool_safety | 17/20 |
| error_recovery | 15/15 = 100% |
| sandbox_exec | 20/20 = 100% |
| Identity | 20/20 (0 fugas, 0 CJK) |
| Vision (mmproj) | 5/5 |

Throughput y latencia declarados (NVIDIA RTX PRO 6000 Blackwell, llama-server): 274,1 tok/s sin MTP y 371,1 tok/s con Native MTP; latencia media 730 ms.

## Requisitos de hardware

- VRAM para inferencia: el fichero principal Q4_K_M pesa 21,91 GB; con los KV cache y overhead de llama-server se recomienda disponer de al menos 24 GB de VRAM. El proyector visual Q8_0 suma 614 MB (903 MB en BF16).
- GPU recomendadas: cualquier GPU con 24 GB o mas, como RTX 4090, RTX A6000, L40S o RTX PRO 6000. El autor reporto sus benchmarks en RTX PRO 6000 Blackwell.
- GPU de consumo: si cabe en tarjetas con 24 GB de VRAM. Para GPUs de 16 GB o menos sera necesario offload a CPU+RAM; la model card menciona explicitamente "24 GB GPU / 32 GB Mac / CPU+RAM offload" como escenarios objetivo.
- Opciones de despliegue: llama.cpp y llama-server (biblioteca y flags citados: `--spec-type draft-mtp`, `--reasoning-format deepseek`, `slots=2`); el modelo esta marcado como `endpoints_compatible`. No se documenta vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 274,1 tok/s base y 371,1 tok/s con Native MTP en RTX PRO 6000 Blackwell; latencia media de 730 ms segun el autor.
- Vision: requiere cargar adicionalmente el fichero `mmproj` en llama-server; se recomienda la variante Q8_0 para reducir tamano.

## Comparativa con modelos similares

Comparativa basada en los modelos mencionados en la propia informacion disponible; no hay datos de terceros en la ficha.

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| Ameli-35B-A3B v0.9 (Q4_K_M) | 35,5B / ~3B activos | No disponible (benchmarks con 40960) | Apache-2.0 | GGUF en HF + adaptador LoRA BF16 | Prioridad ruso, multimodal, agentico, Native MTP |
| Ameli-9B | No disponible | No disponible | Apache-2.0 | Coleccion de la familia Ameli | Segun el autor, Ameli-35B-A3B supera a Ameli-9B en IFBench (+20,3 p.p.), MBPP/MBPP+ (+15,3/+14,3 p.p.) |
| Ameli-27B (denso, referido en la model card) | 27B | No disponible | Apache-2.0 | Coleccion de la familia Ameli | El autor indica que 35B-A3B es ~5x mas rapido que modelos densos de 27B-32B |
| Qwen3.6-35B-A3B | 35,5B | No disponible | No disponible en la ficha | Disponible en HF (base de la LoRA) | Es el modelo base sobre el que se construye Ameli-35B-A3B |

Para otros modelos comparables de la misma categoria (por ejemplo, otros MoE de ~30B activos con licencia Apache-2.0) no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados estan marcados como no verificados (`verified: false`): los valores provienen del autor.
- Los idiomas oficialmente soportados son ruso e ingles. Para castellano u otros idiomas el rendimiento no esta evaluado en la informacion disponible.
- La ventana de contexto no se declara en la model card; los experimentos mencionados usan 40960 tokens, pero no es un limite oficial confirmado.
- Modelo derivado de Qwen3.6-35B-A3B: los sesgos y comportamiento residual del modelo base pueden persistir, aunque no hay informacion especifica de sesgos en esta ficha.
- Riesgo de alucinacion esperable en modelos de lenguajes; aunque el autor reporta pruebas de "Identity" (20/20) y "no_tool_safety" (17/20), estos indicadores son internos y no sustituyen validacion externa.
- La cuantizacion Q4_K_M introduce perdida respecto a BF16; para tareas sensibles a precision es recomendable regenerar el modelo con el adaptador DNA LoRA publicado y cuantizaciones mayores (Q8_0, FP8, EXL2, AWQ).
- La licencia Apache-2.0 permite uso comercial siempre que se conserven los avisos de copyright y la licencia; verificar si Qwen3.6-35B-A3B (modelo base) tiene condiciones adicionales que se propaguen (no disponibles en la informacion proporcionada).
- El proyector vision debe cargarse aparte; sin `mmproj` el modelo se comporta solo como texto. La variante Q8_0 de mmproj conserva "Vision + Native MTP" segun el autor.
- El modo MTP requiere `llama-server` con flag `--spec-type draft-mtp`; otros runtimes (vLLM, Ollama, TGI) no estan documentados en esta ficha.
- El modelo es una release v0.9: el autor no documenta soporte LTS ni garantias de mantenimiento; la actualizacion mas reciente en el Hub es del 2026-12-27.

## Enlaces

- Hugging Face del GGUF: https://huggingface.co/smolnikov/Ameli-35B-A3B-GGUF
- Adaptador LoRA BF16: https://huggingface.co/smolnikov/Ameli-35B-A3B-LoRA
- Coleccion familia Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Hub de la familia: https://huggingface.co/smolnikov/ameli
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
- Demo / prueba: https://ameliai.ru
- Benchmarks publicos JSON (referenciado en la model card): `./benchmarks_public.json` dentro del repositorio del modelo
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
