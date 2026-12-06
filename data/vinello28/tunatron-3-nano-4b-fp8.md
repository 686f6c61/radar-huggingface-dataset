# vinello28/Tunatron-3-Nano-4B-FP8

## Resumen
Tunatron-3-Nano-4B-FP8 es un ajuste fino del modelo NVIDIA Nemotron-3-Nano-4B orientado a la triage automatizada de hallazgos de SAST (static application security testing). Dado un identificador CWE, un sink candidato y la porcion de codigo (backward slice) que llega hasta el, el modelo decide si el sink es realmente vulnerable y emite un hallazgo estructurado en JSON con los campos `vulnerable`, `vex_status`, `severity`, `reasoning` y `suggested_fix`. Lo desarrolla el usuario vinello28 sobre la base de Unsloth y emplea DoRA para el ajuste.

El modelo resuelve un problema concreto de los pipelines de seguridad: reducir el ruido de falsos positivos que generan los analizadores estaticos, aportando una decision razonada y una propuesta de parche. Esta publicado en tres formatos (BF16, FP8 y NVFP4) generados con NVIDIA ModelOpt, y el checkpoint FP8 es el que ocupa esta ficha. El repositorio pesa 10,6 GB y acumula 83 descargas.

La relevancia actual viene de su tamano contenido (3.973.556.832 parametros, es decir, unos 4B) y de su enfoque de salida estrictamente estructurada, pensado para integrarse como paso de triage dentro de herramientas de analisis de codigo en C, C++ y Python. La licencia es la NVIDIA Nemotron Open Model License, no una licencia de codigo abierto permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida, tag `nemotron_h`), con soporte de `mamba_ssm_cache_dtype` en vLLM |
| Parametros totales | 3.973.556.832 (aproximadamente 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en la configuracion de referencia de vLLM (`--max-model-len 8192`) |
| Tipos de cuantizacion | BF16, FP8 y NVFP4 (NVIDIA ModelOpt); esta ficha corresponde a FP8 |
| Idiomas soportados | en, it (segun metadatos); prompt de sistema y salida en ingles |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |
| Modelo base | unsloth/NVIDIA-Nemotron-3-Nano-4B |
| Ajuste fino | DoRA (PEFT/TRL) |
| Longitud de contexto | 8.192 tokens |
| Tamano del repositorio | 10,6 GB |
| Descargas | 83 |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Nemotron H del checkpoint base de Unsloth, identificada en los tags como `nemotron_h`. Se sirve con `--trust-remote-code` y requiere configurar `mamba_ssm_cache_dtype float32` en vLLM, lo que indica un componente de espacio de estados (SSM) tipo Mamba dentro de un diseno hibrido. El ajuste se realizo con DoRA sobre el modelo base, con prompts en formato de chat y con el modo de razonamiento desactivado durante el entrenamiento.

La especializacion es de dominio: el modelo recibe una regla CWE con descripcion, indicadores de vulnerabilidad y patrones seguros, junto con el sink candidato y la traza de codigo que llega hasta el. La evaluacion de referencia usa decodificacion guiada por esquema JSON a temperatura 0. No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades
- Triage de vulnerabilidades SAST: clasifica un sink como vulnerable o no vulnerable frente a una regla CWE concreta.
- Salida JSON estructurada con los campos `vulnerable`, `cwe_id`, `severity`, `sink_function`, `sink_file`, `sink_line`, `vex_status`, `reasoning` y `suggested_fix`.
- Razonamiento sobre flujo de datos: determina si una entrada no confiable alcanza el sink sin validacion ni saneamiento adecuados.
- Generacion de parches sugeridos (`suggested_fix`) en ingles, citando ficheros y lineas.
- Clasificacion de severidad en cinco niveles: NONE, LOW, MEDIUM, HIGH y CRITICAL.
- Estado VEX (`affected` / `not_affected`) para cada hallazgo.
- Analisis de codigo en C, C++ y Python.
- Compatibilidad con decodificacion guiada por esquema JSON en vLLM.
- No se documenta soporte de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso
- Triage de falsos positivos en pipelines de SAST: el modelo recibe cada hallazgo del analizador estatico con su slice de codigo y emite una decision binaria con justificacion, reduciendo la cola de revision manual del equipo de seguridad.
- Generacion de informes VEX: el campo `vex_status` permite etiquetar automaticamente cada componente como afectado o no afectado, util para cumplir requisitos de divulgacion de vulnerabilidades en la cadena de suministro.
- Priorizacion por severidad en paneles de seguridad: la clasificacion en cinco niveles permite ordenar la cola de remediacion sin intervencion humana previa.
- Sugerencia de parches en revision de codigo: `suggested_fix` aporta una propuesta concreta citando fichero y linea, que el revisor puede aceptar o adaptar antes de abrir un pull request.
- Integracion en CI/CD: al servirse con vLLM y salida JSON validada por esquema, el modelo encaja como paso automatizado tras el analizador estatico en cada build, con temperatura 0 para resultados deterministas.
- Analisis de codigo heredado en C y C++: los slices permiten evaluar funciones con flujos de datos complejos sin necesidad de ejecutar el binario, algo relevante en bases de codigo sin tests.
- Formacion y auditoria interna: el campo `reasoning` documenta por que un sink se considera seguro o vulnerable, lo que sirve como material de revision para equipos de AppSec.

## Benchmarks y rendimiento
La model card reporta unicamente resultados de validez del JSON con decodificacion guiada por esquema. No se publican cifras de MMLU, HumanEval, GSM8K ni de deteccion de vulnerabilidades (precision, recall o F1).

| Metrica | Resultado |
|---|---|
| Respuestas JSON invalidas en Juliet (600 respuestas) | 6 |
| Respuestas JSON invalidas en pygoat (80 respuestas) | 3 |
| Entorno de evaluacion | vLLM 0.33.0, NVIDIA GeForce RTX 5070 Ti (16 GB) |
| Checkpoint evaluado | solo NVFP4 |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el checkpoint FP8 ocupa aproximadamente 4 GB de pesos; con cache KV y overhead de vLLM conviene reservar entre 8 y 12 GB. El repositorio completo pesa 10,6 GB porque incluye varios formatos.
- GPU recomendadas: el unico entorno evaluado es una NVIDIA GeForce RTX 5070 Ti de 16 GB con el checkpoint NVFP4. Para FP8 se requiere soporte de FP8 en hardware (Ada Lovelace o posterior, por ejemplo RTX 4090, L40S, H100). No se han probado A100 ni H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM para FP8; el formato NVFP4 esta pensado para Blackwell y no se probo en otras GPU.
- Despliegue: vLLM 0.33.0 es el unico motor documentado, con `--trust-remote-code`, `--max-model-len 8192`, `--gpu-memory-utilization 0.80`, `--max-num-seqs 8` y `--mamba_ssm_cache_dtype float32`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tunatron-3-Nano-4B-FP8 | 3.973.556.832 | 8.192 | Triage SAST especializado | NVIDIA Nemotron Open Model | Hugging Face |
| unsloth/NVIDIA-Nemotron-3-Nano-4B (base) | aproximadamente 4B | no disponible | Proposito general | NVIDIA Nemotron Open Model | Hugging Face |
| Modelos de triage SAST de proposito general | no disponible | no disponible | Seguridad generica | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Ambito restringido: solo cubre C, C++ y Python; no se ha validado en otros lenguajes.
- Salida no perfecta: incluso con decodificacion guiada por esquema, 6 de 600 respuestas de Juliet y 3 de 80 de pygoat no fueron JSON valido con campo booleano `vulnerable` (por ejemplo, truncadas por limite de tokens). Hay que validar la salida en produccion.
- Solo se ha evaluado el checkpoint NVFP4; el rendimiento del FP8 que ocupa esta ficha no esta verificado en la model card.
- NVFP4 esta pensado para GPU Blackwell; no se probo en otras arquitecturas.
- El prompt de sistema, `reasoning` y `suggested_fix` estan en ingles; los metadatos declaran en e it, pero el uso esta pensado en ingles.
- Riesgo de alucinacion en el razonamiento y en los parches sugeridos: las propuestas de `suggested_fix` deben revisarse antes de aplicarse.
- Licencia NVIDIA Nemotron Open Model: no es una licencia de codigo abierto permisiva; conviene revisar las condiciones antes de uso comercial.
- Modelo con 83 descargas y 0 likes: ecosistema muy pequeno, sin validacion externa independiente.
- No se documentan sesgos especificos, pero al ser un ajuste de dominio sobre codigo, su comportamiento fuera del triage SAST no esta caracterizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/vinello28/Tunatron-3-Nano-4B-FP8
- Modelo base: https://huggingface.co/unsloth/NVIDIA-Nemotron-3-Nano-4B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- vLLM: https://github.com/vllm-project/vllm
- NVIDIA TensorRT Model Optimizer (ModelOpt): https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Transformers: https://huggingface.co/docs/transformers
- Papers referenciados en los tags: arxiv:2403.18624, arxiv:2505.19828, arxiv:2509.04260
