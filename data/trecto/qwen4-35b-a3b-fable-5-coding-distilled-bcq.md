# Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ es una cuantizacion en formato BCQ v3.0 del modelo banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF, un fine-tune orientado a codigo derivado de Qwen4-35B-A3B. Lo publica el usuario Trecto y no es un GGUF convencional: es un formato propietario disenado para ejecutarse exclusivamente en el runtime PreonStar (p36) sobre GPU AMD BC-250 con Vulkan.

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B (35B parametros totales, 3B activos) y los metadatos del Hub reflejan 20.480.458.752 parametros de pesos. Su relevancia practica reside en que comprime el modelo hasta 11,81 GiB de VRAM residente, permitiendo ejecutar un MoE de 35B en una GPU de 16 GB con contexto seguro de ~128K tokens y velocidades de decodificacion de 101 t/s sin MTP y ~159 t/s con MTP activado.

La cuantizacion se construye desde los pesos BF16 originales con el adaptador LoRA fusionado (no re-cuantizando los GGUF ya cuantizados), e incluye una cabeza de salida "bucketed" que mantiene en q8r las 71.201 filas calientes y degrada a nf4b las 177.119 filas frias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (20.480.458.752 parametros de pesos en metadatos Hub) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | ~128K seguro en BC-250 de 16 GB con Q8/Q4; ~180K con Q4/Q4 y MTP desactivado |
| Tipos de cuantizacion | BCQ v3.0 (formato propietario); q8r y nf4b en la cabeza bucketizada; PLE opcional en Q8_0 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v3.0 nativo (no GGUF); requiere PreonStar (p36) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4-35B-A3B con 35B parametros totales y 3B activos. Sobre el se aplico un fine-tune de destilacion orientado a codigo (Fable-5 Coding Distilled) entregado como adaptador LoRA de rango 32 y alpha 32. La cuantizacion BCQ v3.0 se genero desde los pesos BF16 originales de Qwen/Qwen4-35B-A3B con el adaptador fusionado, evitando el doble redondeo que supondria re-cuantizar los GGUF del repositorio fuente.

La innovacion tecnica destacable es la cabeza de salida bucketizada: 71.201 filas calientes (que concentran el 99,5 % de la masa de eval6 del fine-tune, mas filas calientes en los packs Swift y ThinkingCap) permanecen en q8r, mientras que las 177.119 filas frias pasan a nf4b con un error de fila fria de 0,093. `lm_head` y `embed_tokens` son identicos al modelo base, por lo que la cobertura multilingue se hereda. El formato admite decodificacion especulativa MTP (draft head del modelo base, `--mtp-draft 5 --mtp-margin 1.0`), que aporta aproximadamente un 57 % de velocidad extra en decodificacion. Incluye soporte opcional de vision mediante mmproj nativo BCQ (q6r de 338 MiB o q8r de 444 MiB).

## Capacidades

- Generacion de texto y razonamiento en dominios de codigo, matematicas, chat y uso de herramientas.
- Soporte de tool calling / function calling (dominio "tools" evaluado con PPL 1,373 y KL 0,0200 frente al profesor BF16).
- Razonamiento agente y multi-paso orientado a codigo (dominio "agentic_code" con KL 0,0345).
- Capacidades multilingues heredadas del modelo base (en, zh, pt, es, ja, ko, ru, ar).
- Vision opcional mediante mmproj BCQ nativo (q6r o q8r) o mmproj GGUF.
- Decodificacion especulativa MTP para acelerar la generacion.
- Contexto largo: ~128K tokens seguros en BC-250 de 16 GB.

## Casos de uso

- Autocompletado y generacion de codigo en IDE local: el modelo cabe en 11,81 GiB de VRAM y decodifica a ~159 t/s con MTP, lo que permite integrarlo en extensiones de editor con latencia interactiva en una GPU BC-250.
- Agentes de codigo multi-paso: el soporte de tool calling y el dominio agentic_code evaluado (KL 0,0345, top-1 93,59 %) lo hacen adecuado para pipelines que encadenan llamadas a herramientas y edicion de ficheros.
- Asistente de programacion en produccion con contexto largo: los ~128K tokens seguros permiten cargar repositorios completos o ficheros extensos sin truncar, util en tareas de refactorizacion y revision de codigo.
- Atencion al cliente tecnica multilingue: la herencia de `lm_head` y `embed_tokens` del base mantiene cobertura en ocho idiomas, adecuada para soporte en es, en, pt, zh, ja, ko, ru y ar.
- Analisis de imagenes de codigo o diagramas: con el mmproj opcional (q6r, 338 MiB) puede procesar capturas de pantalla, diagramas de arquitectura o errores visuales, con codificacion de imagen aproximadamente 2x mas rapida que el mmproj GGUF.
- Evaluacion de modelos en hardware de bajo presupuesto: al reducir un MoE de 35B a 11,81 GiB, permite a investigadores probar modelos grandes en GPUs consumer de 16 GB sin depender de A100/H100.
- Despliegue de inferencia local con contexto extendido: el modo Q4/Q4 con MTP desactivado alcanza ~180K tokens seguros, util para tareas de resumen de documentos largos o analisis de codigo extenso.

## Benchmarks y rendimiento

Evaluacion eval6 (tokens de turno de asistente, profesor BF16 del fine-tune, top-4096):

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,362 | 1,373 | 0,0200 | 97,22 % | 99,98 % |
| agentic_code | 10.013 | 2,221 | 2,236 | 0,0345 | 93,59 % | 99,76 % |
| math | 14.916 | 1,699 | 1,708 | 0,0442 | 95,66 % | 99,89 % |
| chat | 17.080 | 2,848 | 2,873 | 0,0631 | 91,00 % | 99,80 % |
| All assistant tokens | 47.398 | 2,112 | 2,127 | 0,0462 | 93,72 % | 99,84 % |

Comparativa de calidad frente a otros packs BCQ:

| Modelo | All-assistant KL | Top-1 |
|---|---:|---:|
| Fable-5 Coding BCQ | 0,0462 | 93,72 % |
| Swift-Qwen4-35B-A3B-BCQ | 0,0576 | 93,16 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 | 0,0671 | 92,79 % |

Check GPTQ: 0,1062 KLD, 88,8 % top-1 (base 0,1525, 87,6 %). El eval6 no se repitio en el runtime p36 y la cabeza bucketizada no se re-evaluo en eval6.

Velocidad en AMD BC-250 (p36-bench, contexto 2K, 128 tokens, build PreonStar del 2026-12-14):

| Decodificacion | Swift BCQ | Fable-5 Coding BCQ |
|---|---:|---:|
| MTP off | 101,0–101,8 t/s | 101,0–101,3 t/s |
| MTP on (draft 5, margin 1.0) | 166,5–168,7 t/s | 158,9–159,2 t/s |

## Requisitos de hardware

- VRAM residente: 11,81 GiB en BC-250 de 16 GB.
- GPU objetivo: AMD BC-250 con Vulkan; el formato BCQ v3.0 esta disenado especificamente para esta GPU.
- No hay soporte documentado para NVIDIA (A100, H100, RTX 4090) ni para GPUs consumer estandar; el runtime PreonStar es el unico compatible.
- Opciones de despliegue: PreonStar (p36-server) con Vulkan, commit minimo `4882b3d` para cabeza bucketizada y `9c7d94e` para PLE Q8_0.
- PLE Q8_0 opcional: 20,27 GiB de mmap en host.
- Vision opcional: mmproj q6r (338 MiB) o q8r (444 MiB).
- Latencia y throughput: ~101 t/s sin MTP, ~159 t/s con MTP en BC-250 a contexto 2K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL / Top-1) | Licencia | Formato / Runtime |
|---|---|---|---|---|---|
| Fable-5 Coding BCQ | 35B (3B activos) | ~128K–180K | 0,0462 / 93,72 % | Apache 2.0 | BCQ v3.0 / PreonStar |
| Swift-Qwen4-35B-A3B-BCQ | 35B (3B activos) | no disponible | 0,0576 / 93,16 % | Apache 2.0 | BCQ v3.0 / PreonStar |
| Qwen4-35B-A3B BCQ v2.0/v3.0 | 35B (3B activos) | no disponible | 0,0671 / 92,79 % | Apache 2.0 | BCQ v3.0 / PreonStar |

El modelo supera a los otros dos packs BCQ en KL y top-1 en eval6. La comparativa se limita a packs BCQ del mismo autor; no hay datos publicados frente a GGUF o modelos de otras familias.

## Limitaciones y advertencias

- Formato propietario: BCQ v3.0 no es GGUF y solo funciona en PreonStar (p36); no se puede cargar en llama.cpp, Ollama, vLLM ni TGI.
- Dependencia de hardware: disenado y validado solo para AMD BC-250 con Vulkan; no hay soporte documentado para NVIDIA.
- Requiere commits concretos de PreonStar (`4882b3d`+ para cabeza bucketizada, `9c7d94e`+ para PLE Q8_0); builds antiguos pueden no cargar el pack correctamente.
- El eval6 no se repitio en el runtime p36 y la cabeza bucketizada no se re-evaluo en eval6, por lo que las metricas de calidad corresponden a la version previa al bucketing de la cabeza.
- No se ejecuto una comprobacion KL multilingue especifica en este pack; la cobertura multilingue se asume heredada por identidad de `lm_head` y `embed_tokens` con el base.
- El MTP aporta menos aceleracion que en Swift (158,9 vs 166,5 t/s) porque la draft head es la del modelo base y el cuerpo fine-tuneado acepta sus tokens con menor frecuencia.
- Sin datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad publicadas.
- El modelo es un fine-tune de terceros (banyohavlusu23) re-cuantizado por Trecto; el credito del modelo base corresponde a su autor.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ
- Modelo base (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Pack comparable Swift-Qwen4-35B-A3B-BCQ: https://huggingface.co/Trecto/Swift-Qwen4-35B-A3B-BCQ
