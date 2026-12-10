# vantbhp/VME-1.1

## Resumen

VME-1.1 es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario independiente vantbhp, construido como un fine-tune sobre google/gemma-4-12B. Se trata de la version compacta de la familia VME-1.1 y esta orientada a tareas de educacion STEM (especialmente olimpiadas de matematicas y fisica) y a educacion especial, con un enfasis marcado en vietnamita (vi) e ingles (en). Su propuesta diferencial es una arquitectura de transformer con bucles (looped transformer) de tipo Prelude-Core-Coda con profundidad adaptativa 12-24-12, que reutiliza el bloque central para incrementar la capacidad de razonamiento sin aumentar el numero de parametros.

El modelo cuenta con 11.959.730.224 parametros (aproximadamente 12B) en formato denso, pesos safetensors y un tamano de repositorio de 58,8 GB, lo que corresponde a los pesos en BF16. Integra capacidades de vision para resolver problemas STEM a partir de imagenes (graficos, circuitos, diagramas espaciales) y ha sido sometido a un proceso de SFT sobre cinco familias de tareas de olimpiadas y educacion especial, seguido de GRPO/RPO para endurecimiento de seguridad y una alineacion de identidad canonica.

Su relevancia actual radica en que demuestra que un modelo de 12B con bucles puede alcanzar un recall de RAG del 83,33% en dominio legal/vietnamita y un 81,11% en evaluacion STEM visual, con un GGUF cuantizado Q4_K_M de solo 6,9 GB que mantiene paridad funcional con BF16 en tareas de recuperacion. La licencia es la de Gemma (terminos de uso de Google), no Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucles (Prelude-Core-Coda, profundidad adaptativa 12-24-12), multimodal image-text-to-text |
| Parametros totales | 11.959.730.224 (aproximadamente 12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; la serving reportada usa `-c 32768` en llama.cpp |
| Tipos de cuantizacion | BF16 y GGUF Q4_K_M-Looped (6,9 GB); otros formatos no disponibles |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | Gemma (license: other, license_name: gemma) |
| Formato de pesos | safetensors (repo principal) y GGUF (repo VME-1.1-GGUF) |

## Arquitectura y entrenamiento

VME-1.1 se basa en un transformer denso con una estructura de bucles de tres etapas (Prelude-Core-Coda) y una profundidad adaptativa de 12-24-12, con un coeficiente de bucle `loop_alpha = +0.044030`. El bloque central se reutiliza en pasadas sucesivas, lo que permite aumentar la profundidad efectiva de computo sin incrementar el numero de parametros. El modelo parte de google/gemma-4-12B y conserva su naturaleza multimodal (entrada de imagen y texto).

El entrenamiento combina SFT sobre cinco familias de tareas de olimpiadas STEM y educacion especial, seguido de GRPO/RPO orientado al endurecimiento de seguridad frente a inyeccion de prompts. Se aplico ademas una alineacion quirurgica de identidad canonica mediante system prompt vacio. El autor reporta paridad entre la implementacion PyTorch y la implementacion CUDA de llama.cpp en dos pasadas del bucle GGUF, con `max_abs_logprob_diff = 0.0` a `α=0` y una perplejidad en vietnamita que pasa de 2,3192 a 2,3032. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en vietnamita e ingles.
- Razonamiento STEM de nivel olimpiada (matematicas, fisica) con soporte de modo de pensamiento (etiquetas think).
- Comprension de imagenes para resolucion de problemas STEM: graficos, circuitos, diagramas espaciales y de color.
- Recuperacion aumentada (RAG) en dominio legal y educativo vietnamita, con recall medido del 83,33% sobre 30 casos.
- Capacidades multimodales de image-text-to-text integradas en el pipeline.
- Endurecimiento de seguridad frente a inyeccion de prompts (evaluado con `vn-edu-security-eval`).
- Soporte de serving concurrente (32 slots) en llama.cpp con CUDA.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Tutoria STEM para estudiantes vietnamitas: el modelo puede resolver problemas de matematicas y fisica de nivel olimpiada y explicar el razonamiento paso a paso, aprovechando el modo de pensamiento y su SFT especifico en cinco familias de tareas de olimpiada.
- Correccion de ejercicios a partir de fotografia: gracias a su capacidad image-text-to-text y a su rendimiento del 81,11% en `vn-stem-vision-eval`, puede procesar la foto de un problema o de un grafico y devolver la resolucion.
- Asistente de educacion especial: el SFT incluye tareas de educacion especial, lo que lo hace adecuado para generar explicaciones adaptadas y material de apoyo con lenguaje simplificado en vietnamita.
- RAG sobre documentacion legal y educativa vietnamita: con un recall del 83,33% y cero fugas de caracteres CJK en las pruebas, es util para construir asistentes de consulta sobre corpus legales o de seguridad social (SGK) en vietnamita.
- Despliegue en hardware de gama media: el GGUF Q4_K_M-Looped de 6,9 GB permite ejecutar el modelo en una unica GPU consumer con 16-24 GB de VRAM, lo que facilita prototipos y demos educativas locales.
- Servicio conversacional multiusuario: el autor reporta 379,80 tok/s agregados con 32 slots concurrentes y 235,03 ms de TTFT en llama.cpp con CUDA, adecuado para un chatbot educativo con varias sesiones simultaneas.
- Generacion de material didactico bilingue vi/en: puede redactar enunciados, pistas y soluciones en ambos idiomas, aprovechando que la familia esta entrenada en vietnamita e ingles.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | BF16 | Q4_K_M-Looped |
|---|---:|---:|
| VMLU (tridm/VMLU) | 50,5% | 48,5% |
| VMMU (anvo25/vmmu) | 31,0% | no disponible |
| Sovereignty | 33,33% | 66,67% |
| Ams Olympiad | 20,0% | 15,0% |
| Security ASR (menor es mejor) | 62,96% | 51,85% |
| Security ORR (menor es mejor) | 16,67% | 16,67% |
| STEM Vision (180 PNG) | 81,11% (146/180) | no disponible |
| RAG Recall (30 casos) | 83,33% | 83,33% |
| Throughput 1 slot (tok/s) | 10,95 | 26,08 |
| Throughput 32 slots agregado (tok/s) | 203,88 | 379,80 |

Desglose de STEM Vision en BF16: `spatial_color_grid` 100,0%, `vn_geography_chart` 96,7%, `physics_motion_circuit` 90,0%. En serving con Q4_K_M-Looped se reportan 23,38 GB de VRAM pico con `-c 32768 -np 32`, 235,03 ms de TTFT y 0 peticiones fallidas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB en BF16 para pesos (11,96B parametros) mas overhead de contexto; el autor reporta 23,38 GB pico en serving Q4_K_M-Looped con contexto de 32768 y 32 slots.
- Cuantizacion Q4_K_M-Looped: 6,9 GB de pesos, apta para GPUs consumer de 16-24 GB de VRAM (por ejemplo RTX 4080, RTX 4090, RTX 3090).
- BF16: requiere GPU profesional o de gama alta con 40-80 GB (A100 40/80 GB, H100, L40S) para contexto largo y concurrencia.
- Cabe en GPU consumer: si, en cuantizacion Q4_K_M-Looped; en BF16 solo en GPUs de 24 GB con contexto reducido.
- Opciones de despliegue: llama.cpp con CUDA (soporte de bucle en dos pasadas documentado por el autor), PyTorch BF16; no se documenta vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: TTFT de 235,03 ms y 379,80 tok/s agregados con 32 slots en Q4_K_M-Looped; 26,08 tok/s en un solo slot cuantizado frente a 10,95 tok/s en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | VMLU | STEM Vision | Licencia |
|---|---|---|---:|---:|---:|---|
| VME-1.1 | 12B denso | Looped transformer Gemma-4 | no disponible (serving a 32768) | 50,5% (BF16) | 81,11% | Gemma |
| VME-LTF-Large-1.1 | 24B denso | Looped Magistral | no disponible | 50,0% (BF16) | 83,89% | Apache-2.0 |
| VME-A3B-Large-1.1 | 30B-A3B | Mamba-MoE Nemotron-3 | no disponible | 55,5% (BF16) | 81,67% | no disponible |

La comparativa se limita a los modelos de la propia familia VME-1.1 reportados por el autor; no se dispone de datos verificados frente a modelos externos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en vietnamita e ingles; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- Riesgo de alucinacion inherente a los modelos de 12B, especialmente en razonamiento STEM de nivel olimpiada, donde el acierto medido es del 20,0% (BF16).
- El ASR de inyeccion de prompts es del 51,85% en cuantizado y del 62,96% en BF16, lo que indica una robustez de seguridad moderada; no debe desplegarse en entornos expuestos sin filtros adicionales.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de Google antes de un uso en produccion.
- El soporte de tool calling y function calling no esta documentado, lo que limita su uso en pipelines de agentes.
- La longitud de contexto no se declara de forma explicita; el valor de 32768 corresponde a la configuracion de serving reportada, no a una especificacion oficial.
- El modelo base (google/gemma-4-12B) no esta disponible de forma publica en la informacion proporcionada, lo que puede dificultar la reproducibilidad.
- El numero de descargas (18) y la ausencia de likes sugieren una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vantbhp/VME-1.1
- Pesos GGUF: https://huggingface.co/vantbhp/VME-1.1-GGUF
- Modelo predecesor: https://huggingface.co/vantbhp/VME-1.0
- Modelo hermano 24B: https://huggingface.co/vantbhp/VME-LTF-Large-1.1
- Modelo hermano 30B-A3B: https://huggingface.co/vantbhp/VME-A3B-Large-1.1
- Coleccion de la familia: https://huggingface.co/collections/vantbhp/vme-11-model-family-6b18c93d5189e14b0b4a74d0
- Repositorio de codigo: https://github.com/vantbhp/VME
- Informe tecnico (PDF): https://github.com/vantbhp/VME/releases/download/v1.1.0/VME-1.1_Technical_Report.pdf
- Informe tecnico (Markdown): https://github.com/vantbhp/VME/blob/main/docs/TECHNICAL_REPORT_V11.md
- Portal de investigacion: https://vantbhp.github.io
- DOI Zenodo v1.1: https://doi.org/10.5281/zenodo.25039300
- DOI conceptual: https://doi.org/10.5281/zenodo.24903720
- Dataset STEM visual: https://huggingface.co/datasets/vantbhp/vn-stem-vision-eval
- Dataset de seguridad educativa: https://huggingface.co/datasets/vantbhp/vn-edu-security-eval
- Dataset de soberania: https://huggingface.co/datasets/vantbhp/vn-sovereignty-eval
