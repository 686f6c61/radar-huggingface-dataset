# Trecto/Swift-Qwen4-35B-A3B-BCQ

## Resumen

Swift-Qwen4-35B-A3B-BCQ es una cuantizacion en formato BCQ v3.0 del modelo ukisai/Swift-Qwen4-35B-A3B, un modelo MoE multimodal de la familia Qwen4. Lo publica Trecto y esta especificamente optimizado para ejecutarse en la GPU AMD BC-250 con 16 GB de memoria, mediante el runtime propio PreonStar (p36). No es un GGUF estandar: es un formato nativo BCQ que solo funciona en ese runtime.

El modelo base es un MoE con 35B de parametros totales y 3B activos por token (Qwen4-35B-A3B), afinado para reducir tokens de razonamiento y mejorar el rendimiento en tareas de herramientas y codigo agentico. La cuantizacion BCQ v3.0 ocupa 11,98 GiB residentes en GPU, permitiendo contextos seguros de entre 128K y 180K tokens en una BC-250 de 16 GB.

Es relevante porque demuestra que un MoE de 35B con vision y contexto muy largo puede ejecutarse a velocidades de 97-155 tokens por segundo en hardware de gama baja (BC-250), con una perdida de calidad medida y muy contenida (KL de 0,0576 frente al profesor BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con GatedDeltaNet, MTP head y PLE n-gram (arquitectura Qwen4) |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el modelo base declara 35B-A3B |
| Parametros activos | 3B (A3B, segun denominacion del modelo base) |
| Longitud de contexto | ~128K seguros con Q8/Q4; ~180K seguros con Q4/Q4 y MTP desactivado (en BC-250 de 16 GB) |
| Tipos de cuantizacion | BCQ v3.0 nativo (per-tensor codecs, head bucketed q8r/nf4b, PLE en Q8_0 o Q4 opcional, vision en q6r o q8r) |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v3.0 (safetensors por capa en `experts/`, `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`, `ple/` para PLE); no es GGUF |

## Arquitectura y entrenamiento

El modelo base Swift-Qwen4-35B-A3B deriva de Qwen/Qwen4-35B-A3B, un MoE que combina atencion clasica, proyecciones GatedDeltaNet, expertos enrutados y compartidos, un head MTP (multi-token prediction) y tablas PLE n-grama alojadas en host mmap. El afinado de Swift, segun el diff de tensores documentado, modifica los shards 11-33: expertos enrutados, routers, expertos compartidos, atencion, proyecciones GatedDeltaNet y el head MTP. Los shards 1-10, `lm_head`, `embed_tokens` y las tablas PLE n-grama son identicos al modelo base. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La cuantizacion BCQ v3.0 aplica un esquema de codecs por tensor con grupo de escala 128, expert_scales en uint8, y un head "bucketed": 73.005 filas calientes permanecen en q8r (que cubren el 99,5 % de la masa de eval6 de Swift mas las filas necesarias para el 99,5 % de la masa en una calibracion multilingue de 20 wikipedias) y el resto se comprime a nf4b. La evaluacion contra el profesor BF16 reporta una KL global de 0,0576 y un top-1 del 93,16 % sobre tokens de asistente en el conjunto eval6 (tools, agentic_code, math, chat). La vision opcional se proporciona como mmproj en q6r (338 MiB) o q8r (444 MiB).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Razonamiento de tipo thinking (segun la model card de UkisAI, Swift emite menos tokens de razonamiento que el modelo base).
- Codigo y tareas agenticas (dominios tools y agentic_code evaluados en eval6).
- Matematicas (dominio math evaluado).
- Vision (pipeline image-text-to-text, con mmproj BCQ-nativo opcional en q6r/q8r).
- Soporte multilingue en al menos 8 idiomas declarados (en, zh, pt, es, ja, ko, ru, ar) mas multilingue general.
- Decodificacion especulativa via MTP head (multi-token prediction) con hasta ~59 % de mejora sobre decode plano.
- Formato BCQ con vision nativa y PLE n-grama en host mmap (Q8_0 opcional de 20,27 GiB).

## Casos de uso

- Asistente conversacional multilingue: con ~128K-180K de contexto seguro en BC-250, puede gestionar conversaciones largas y contexto de documentos extensos sin perder el hilo.
- Automatizacion de codigo agentico: el dominio agentic_code obtiene KL 0,0470 y top-1 93,00 % frente al profesor BF16, adecuado para pipelines de agentes que editan codigo y llaman herramientas.
- Razonamiento matematico asistido: el dominio math mantiene (incluso mejora ligeramente) la perplejidad frente al BF16 (1,803 vs 1,819), util para asistentes de resolucion de problemas.
- Generacion con tool calling en produccion ligera: dominio tools con KL 0,0274 y top-1 97,11 %, apropiado para integrar function calling en servicios con hardware modesto (BC-250).
- Procesamiento de imagenes y texto (VQA, OCR asistido): pipeline image-text-to-text con mmproj q6r/q8r de 338-444 MiB, reutilizable una vez descargado entre modelos Qwen4 BCQ.
- Despliegue en entornos con GPU AMD BC-250: unica combinacion practica que permite 35B MoE en 16 GB con 97-155 t/s de decode.
- Evaluacion comparativa de cuantizaciones: util como referencia de receta BCQ v3.0 frente al pack Qwen4-35B-A3B-BCQ v2.0/v3.0.

## Benchmarks y rendimiento

Evaluacion modelo a modelo contra el profesor BF16 (eval6, top-4096, tokens de asistente):

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,419 | 1,426 | 0,0274 | 97,11 % | 99,94 % |
| agentic_code | 10.013 | 2,340 | 2,341 | 0,0470 | 93,00 % | 99,71 % |
| math | 14.916 | 1,819 | 1,803 | 0,0562 | 95,22 % | 99,91 % |
| chat | 17.080 | 2,992 | 3,022 | 0,0747 | 90,20 % | 99,79 % |
| Todos (tokens de asistente) | 47.398 | 2,232 | 2,234 | 0,0576 | 93,16 % | 99,83 % |

Comparativa global del pack:

| Modelo | KL todos-asistente | Top-1 |
|---|---:|---:|
| Swift BCQ | 0,0576 | 93,16 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta, profesor propio) | 0,0671 | 92,79 % |

Verificacion GPTQ: 0,1440 KLD, 87,4 % top-1 (base: 0,1525, 87,6 %). El head bucketed frente al head completo tiene KL de 0,0021 y 99,13 % de acuerdo top-1 en un conjunto multilingue de 7 idiomas (KL individual: pt 0,0015, es 0,0010, zh 0,0037, ja 0,0018, ru 0,0015, ar 0,0018, ko 0,0034). El eval6 no se repitio sobre el runtime p36 y el head bucketed no se volvio a puntuar en eval6.

Rendimiento en BC-250 (p36-bench, contexto 2K, 128 tokens, PreonStar de9ae39):

| Decode | Qwen4-35B-A3B-BCQ v3.0 | Swift BCQ |
|---|---:|---:|
| MTP off | 96,8-97,6 t/s | 97,1-97,3 t/s |
| MTP on (draft 5 / margin 1.0) | 163,3-164,0 t/s | 153,2-155,0 t/s |

## Requisitos de hardware

- VRAM residente en GPU: 11,98 GiB (BCQ v3.0, con contexto segun configuracion).
- GPU objetivo: AMD BC-250 de 16 GB; es el hardware para el que se optimiza el pack.
- Contexto seguro: ~128K con Q8/Q4 y ~180K con Q4/Q4 sin MTP.
- PLE en host mmap: 20,27 GiB adicionales de RAM si se usa la variante Q8_0.
- Vision: mmproj q6r (338 MiB, ~2x mas rapido en codificacion de imagen) o q8r (444 MiB, casi sin perdida).
- No cabe en consumer GPU NVIDIA de 8-12 GB con el runtime p36, que solo soporta Vulkan y BCQ nativo; no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Despliegue: PreonStar (p36), commit minimo 4882b3d+ (head bucketed) y 9c7d94e+ (PLE Q8_0); servidor HTTP mediante `p36-server --vulkan`.
- Throughput/latencia: 97,1-97,3 t/s sin MTP y 153,2-155,0 t/s con MTP (draft 5, margin 1.0) en BC-250 con 2K de contexto; no se midio tiempo hasta respuesta con thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL / decode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-BCQ (este) | 35B-A3B (20,48B en metadatos) | ~128K-180K segun config | KL 0,0576 vs BF16; 97-155 t/s en BC-250 | Apache 2.0 | HF, solo PreonStar/BCQ |
| Qwen4-35B-A3B-BCQ v2.0/v3.0 | 35B-A3B | similar | KL 0,0671; 96,8-164,0 t/s en BC-250 | Apache 2.0 | HF, solo PreonStar/BCQ |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35B-A3B | no disponible | profesor de referencia | no disponible | HF (base) |
| Qwen/Qwen4-35B-A3B | 35B-A3B | no disponible | no disponible | no disponible | HF (original) |

## Limitaciones y advertencias

- Formato propietario BCQ v3.0: solo funciona en PreonStar (p36); no es convertible a GGUF ni ejecutable en llama.cpp, vLLM u Ollama segun la informacion disponible.
- Hardware objetivo restringido: la BC-250 de 16 GB; en otras GPU puede no caber o no estar soportado (Vulkan).
- El eval6 se realizo en evaluador Torch sin KV cuantizado y no se repitio en PreonStar; el head bucketed solo se valido en un conjunto multilingue de 7 idiomas, no en eval6 completo.
- No se han publicado datos de sesgos, tasas de alucinacion, MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.
- Al ser una cuantizacion de un modelo afinado, los errores de cuantizacion se acumulan sobre los del modelo base; la KL de 0,0576 implica perdida no nula.
- La licencia Apache 2.0 aplica al pack, pero la licencia y restricciones del modelo base ukisai/Swift-Qwen4-35B-A3B no estan confirmadas en la informacion disponible y deben revisarse antes de uso comercial.
- El paquete de vision es opcional y requiere compilacion de PreonStar con soporte BCQ vision; los mmproj son identicos entre modelos Qwen4 BCQ y deben descargarse por separado.
- El PLE Q8_0 exige 20,27 GiB de RAM en host mmap, lo que puede superar el presupuesto de memoria de sistemas con poca RAM.
- La decodificacion con MTP reduce algo la velocidad frente al pack base (153-155 vs 163-164 t/s) porque el cuerpo afinado acierta con menor frecuencia los tokens del draft.
- No se dispone de datos de latencia hasta primer token ni de comportamiento con entradas muy largas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/Swift-Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Datos de evaluacion y benchmark: incluidos en la model card del repositorio anterior (eval6, GPTQ, calibracion multilingue, p36-bench).
