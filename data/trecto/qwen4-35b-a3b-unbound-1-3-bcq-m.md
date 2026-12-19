# Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-1.3-BCQ-M es una cuantizacion en formato BCQ (variante M, tamano medio) del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, un fine-tune sin censura de Qwen4-35B-A3B publicado por nokeep.ai. El modelo base es un transformer MoE de Qwen con aproximadamente 20.480 millones de parametros totales y unos 3.000 millones activos por token (designacion A3B), con 40 capas de expertos enrutados, atencion GDN y hyper-connection en el trunk. Trecto solo cambia el formato de pesos; el merito del modelo corresponde a nokeep labs.

La relevancia de esta build es que comprime el modelo hasta 12,43 GiB de pesos residentes en GPU (13.351.920.920 bytes) con 2,836 bits por peso en los expertos enrutados, lo que permite ejecutar un MoE de 35B en una placa AMD BC-250 con 16 GB de memoria unificada. Segun las mediciones del autor, la cuantizacion mantiene una KL de 0,0419 frente al profesor BF16 en tokens de asistente (47.398 tokens en seis dominios), con top-1 del 94,41 % y top-5 del 99,87 %, y alcanza 99,2-100,4 tokens/s en decodificacion (139,9-141,2 tokens/s con MTP activado).

Es una build de archivo: el autor recomienda usar la version 1.4-BCQ-M para instalaciones nuevas. Ademas, el modelo hereda la ausencia de capa de seguridad del fine-tune Unbound, por lo que no debe exponerse directamente a usuarios finales sin moderacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con atencion GDN, hyper-connection y router; 40 capas de expertos enrutados |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (el benchmark de velocidad se ejecuto con contexto de 2K) |
| Tipos de cuantizacion | BCQ-M: expertos enrutados a 2,836 bpw (codigos XCOAL + escalas de grupo u8 + super-escalas de fila f16); trunk en q8r/q6r; lm_head con 72.700 filas calientes q8r y 175.620 filas frias nf4b; PLE en q4 o Q8_0; embed_tokens en BF16 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingue |
| Licencia | apache-2.0 (con NOTICE de nokeep y sus terminos de atribucion) |
| Formato de pesos | BCQ v3 (manifest bcq.json y bcq.q8_0.json, experts_00..39.safetensors, trunk.safetensors, head.safetensors, ple_ngram.bin, mtp.safetensors); no es GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4: 40 capas con expertos enrutados almacenadas por separado (experts_00..39.safetensors), un trunk con atencion, capas GDN y hyper-connection, y un router. Unbound anade un lm_head propio (correccion multilingue de nokeep) y conserva la actualizacion MTP de Qwen del 2026-12-07, con los 31 tensores MTP identicos byte a byte a los de Qwen4-35B-A3B. El modelo tambien incluye una tabla PLE de n-gramas de 10,13 GiB en q4 (o Q8_0 como alternativa) mapeada en host.

La cuantizacion BCQ-M reparte el presupuesto de 12,43 GiB priorizando los expertos enrutados a 2,836 bpw, frente a los 2.670 bpw de la variante BCQ-S. El head usa un esquema de filas calientes y frias: 72.700 filas q8r seleccionadas sobre Qwen4 base (99,5 % de la masa de eval6 y 99,5 % de la masa de Wikipedia en 20 idiomas) y 175.620 filas frias nf4b con error de fila fria de 0,094. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base Unbound.

## Capacidades

- Generacion de texto y conversacion multilingue en al menos ocho idiomas (en, zh, pt, es, ja, ko, ru, ar).
- Razonamiento, matematicas y generacion de codigo: eval6 incluye dominios de math y agentic_code con KL de 0,0394 y 0,0347 respectivamente frente al profesor BF16.
- Tool calling y uso de herramientas: el dominio tools obtiene KL de 0,0159 y top-1 del 97,49 %; las pruebas pass@1 del autor sobre 5 tareas de tool, 5 de codigo y 6 de QA dieron 1,0/1,0 sin bucles.
- Razonamiento agente y multi-paso: el dominio agentic_code esta evaluado especificamente.
- Decodificacion especulativa mediante MTP: el archivo mtp.safetensors permite acelerar la decodificacion con `--mtp-draft 5 --mtp-margin 1.0`.
- Modo sin censura: el fine-tune Unbound sigue instrucciones que Qwen4-35B-A3B rechaza, sin capa de seguridad anadida.
- Capacidades de vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en hardware de bajo consumo: con 12,43 GiB de pesos residentes en GPU y 99-141 tokens/s en una AMD BC-250, el modelo permite conversacion interactiva en un equipo de escritorio con memoria unificada de 16 GB, sin depender de la nube.
- Automatizacion de agentes con tool calling: el dominio tools muestra la menor degradacion de la cuantizacion (KL 0,0159, top-1 97,49 %), lo que lo hace adecuado para pipelines de function calling y agentes que encadenan llamadas a APIs.
- Generacion de codigo asistida: el dominio agentic_code mantiene top-1 del 94,00 % y top-5 del 99,75 % frente al BF16, suficiente para autocompletado y generacion de parches en entornos de desarrollo locales.
- Procesamiento multilingue en produccion: el lm_head propio de Unbound y la seleccion de filas calientes sobre Wikipedia en 20 idiomas estan pensados para cargas multilingues; cubre espanol, portugues, chino, japones, coreano, ruso y arabe.
- Evaluacion de tecnicas de cuantizacion: el repo incluye evaluaciones reproducibles (eval6, KL, top-1/top-5, PPL) frente al profesor BF16, util para investigadores que comparan esquemas de cuantizacion en MoE.
- Investigacion sobre modelos sin censura: el modelo sirve para estudiar el comportamiento de fine-tunes sin capa de seguridad en entornos controlados, con moderacion propia obligatoria.
- Despliegue en placas AMD BC-250: el formato BCQ v3 y el runtime PreonStar estan disenados especificamente para esta placa, lo que permite reutilizar hardware de mineria o consolas como nodos de inferencia.

## Benchmarks y rendimiento

Evaluacion eval6 sobre tokens de turno de asistente (47.398 tokens), profesor BF16 de Unbound v1.3, top-4096, evaluador torch sin cuantizacion de KV:

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 | KL BCQ-S |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,427 | 1,433 | 0,0159 | 97,49 % | 99,98 % | 0,0200 |
| agentic_code | 10.013 | 2,382 | 2,397 | 0,0347 | 94,00 % | 99,75 % | 0,0400 |
| math | 14.916 | 1,803 | 1,792 | 0,0394 | 96,19 % | 99,91 % | 0,0470 |
| chat | 17.080 | 3,157 | 3,177 | 0,0566 | 92,13 % | 99,87 % | 0,0714 |
| Todos los tokens de asistente | 47.398 | 2,278 | 2,283 | 0,0419 | 94,41 % | 99,87 % | 0,0513 |

Otros datos del autor: PPL de prosa 6,775 frente a 6,619 en BF16; IC 95 % emparejado de la mejora de KL frente a BCQ-S de [+0,0077, +0,0111]; pass@1 de 1,0/1,0 en 6 tareas de QA, 5 de codigo y 5 de tool en BC-250, sin bucles. La comprobacion GPTQ dio 0,1167 de KLD y 89,3 % de top-1. No medido en esta build: eval6 en el runtime p36 (en el modelo base dio 0,0539 frente a 0,0531 en torch) ni la comprobacion del head multilingue.

Velocidad en AMD BC-250 (p36-bench, contexto 2K, 128 tokens, PreonStar b329f43, PLE Q8_0, 2026-12-17):

| Modo | Tokens/s |
|---|---:|
| MTP desactivado | 99,2-100,4 |
| MTP activado (`--mtp-draft 5 --mtp-margin 1.0`) | 139,9-141,2 |

## Requisitos de hardware

- VRAM: 12,43 GiB de pesos residentes en GPU (13.351.920.920 bytes) mas la tabla PLE de 10,13 GiB en q4 mapeada en host; con PLE Q8_0 el requisito de host aumenta.
- GPU recomendadas: AMD BC-250 (16 GB de memoria unificada) es el objetivo declarado; no hay datos de rendimiento en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en placas con 16 GB o mas de memoria unificada o VRAM; no cabe en GPUs de 8-12 GB sin offload.
- Despliegue: exclusivamente runtime PreonStar (`p36`), commit `4882b3d` o posterior (bucketed head) y `9c7d94e` o posterior para la tabla PLE Q8_0. No es compatible con llama.cpp, Ollama, vLLM ni TGI porque BCQ no es GGUF.
- Latencia y throughput: 99,2-100,4 tokens/s sin MTP y 139,9-141,2 tokens/s con MTP en BC-250 a contexto 2K; no hay mediciones en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-1.3-BCQ-M (este) | 20.480 M totales, ~3.000 M activos | No disponible | KL 0,0419; top-1 94,41 % (eval6); 99-141 t/s en BC-250 | apache-2.0 | Hugging Face, runtime PreonStar |
| Qwen4-35B-A3B-Unbound-1.3-BCQ (BCQ-S v3.0) | Mismo modelo base | No disponible | KL 0,0513; top-1 93,87 %; 146,5-148,4 t/s con MTP (build antiguo) | apache-2.0 | Hugging Face, runtime PreonStar |
| Qwen4-35B-A3B-Unbound-1.4-BCQ-M | Mismo modelo base, revision 1.4 | No disponible | No disponible | apache-2.0 | Hugging Face, runtime PreonStar |
| Qwen4-35B-A3B-BCQ-M (base sin fine-tune) | Mismo modelo base | No disponible | No disponible | apache-2.0 | Hugging Face, runtime PreonStar |

La variante BCQ-S ocupa 11,80 GiB frente a 12,43 GiB de BCQ-M y empeora en todos los dominios de eval6; BCQ-M es la opcion recomendada dentro de la misma revision. La version 1.4-BCQ-M es la recomendada por el autor para instalaciones nuevas, pero no hay datos de calidad publicados en la informacion disponible.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones daninas que Qwen4-35B-A3B rechaza y no incorpora capa de seguridad; no debe exponerse a usuarios finales sin moderacion propia.
- Build de archivo: el autor recomienda la version 1.4-BCQ-M para instalaciones nuevas; esta build se mantiene solo para comparar con BCQ-S v3.0.
- Riesgo de alucinacion: no hay evaluaciones de factualidad en la informacion proporcionada; la cuantizacion a 2,836 bpw en expertos introduce degradacion medible (KL 0,0419 frente a BF16).
- Compatibilidad restringida: BCQ no es GGUF y solo funciona en PreonStar con los commits minimos indicados; no hay soporte en llama.cpp, Ollama, vLLM ni TGI.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible; las mediciones de velocidad se hicieron a 2K.
- Evaluaciones incompletas: no se midio eval6 en el runtime p36 ni la comprobacion del head multilingue en esta build.
- Licencia: apache-2.0, pero el NOTICE de nokeep y sus terminos de atribucion se aplican a esta build; conviene revisarlos antes de uso comercial.
- Idiomas: el soporte multilingue esta declarado para ocho idiomas, pero la comprobacion del head multilingue no se ejecuto en esta build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Version recomendada 1.4-BCQ-M: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M
- Variante BCQ-S v3.0: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ
- Build BCQ-M del modelo base: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Documentacion de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Formato BCQ: https://github.com/Trecto34/bcq-quant
- Web de nokeep: https://nokeep.ai
