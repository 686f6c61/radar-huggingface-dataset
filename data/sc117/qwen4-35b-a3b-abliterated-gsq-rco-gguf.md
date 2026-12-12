# SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF es una cuantizacion GGUF de la familia Qwen4, concretamente del checkpoint Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. El autor del repo, SC117, parte del modelo ya cuantizado por ISTA-DASLab (Qwen4-35B-A3B-GSQ-RCO-GGUF) y aplica una tecnica de "abliteracion" quirurgica sobre 78 tensores de las capas intermedias (L8-L33), reescribiendolos en BF16 sin perdida y recodificandolos a tipos GGML RCO exactos por tensor.

El resultado son dos builds de baja VRAM: IQ3_XXS de 14,03 GB en GPU (pensado para tarjetas de 16 GB) e IQ2_S de 11,88 GB en GPU (para tarjetas de 12 GB). El resto de tensores (833 de 911) se mantiene byte-identico al modelo upstream, incluida la capa MTP (multi-token prediction) de 30 tensores en Q4_K, lo que permite decodificacion especulativa nativa en llama.cpp. La licencia es Apache 2.0 y los idiomas soportados declarados son ingles y chino.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 35B con contexto amplio en GPUs de consumo, con una variante "uncensored" (abliterada) que elimina el rechazo sistematico del modelo base, y con una sincronizacion reciente (2026-12-07) de los pesos MTP oficiales de Qwen. Es una opcion practica para despliegues locales donde se prioriza control total sobre el modelo y bajo consumo de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con capa MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (14,03 GB), IQ2_S (11,88 GB); tensores RCO exactos por tensor; MTP en Q4_K |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, lo que reduce el coste computacional por token a pesar del tamano del checkpoint. Incluye una capa de multi-token prediction (MTP) de 30 tensores, que permite decodificacion especulativa dentro de llama.cpp y acelera la generacion. La cuantizacion upstream GSQ-RCO de ISTA-DASLab aplica tipos GGML RCO exactos por tensor y conserva el token_embd en BF16.

Sobre esa base, SC117 realiza una "abliteracion" selectiva: proyecta 78 tensores residuales de las capas L8-L33 desde BF16 sin perdida usando una receta Rank-2 fijada (P3), y los recodifica a tipos RCO exactos. El resto (833/911 tensores) queda byte-identico al upstream, incluyendo los pesos GSQ fuera de L8-L33, el embedding BF16 y la capa MTP. La sincronizacion del 2026-12-07 injerta los pesos MTP oficiales de Qwen/Qwen4-35B-A3B en blk.40.* (30/30 coincidentes, ±0 B), manteniendo la integridad blake2b de los 882 tensores no-MTP. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y codigo (heredados del modelo base Qwen4).
- Decodificacion especulativa mediante la capa MTP integrada, compatible con llama.cpp.
- Variante abliterada: elimina el rechazo sistematico del modelo base, permitiendo respuestas sin filtros de seguridad en las capas modificadas.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue local en GPU de 16 GB: el build IQ3_XXS (14,03 GB en GPU) permite ejecutar un MoE de 35B en tarjetas como RTX 4080 o 4090 con 16 GB, algo inviable con el checkpoint completo en BF16.
- Despliegue en GPU de 12 GB: el build IQ2_S (11,88 GB en GPU) cabe en tarjetas como RTX 3060 12 GB o RTX 4070, habilitando inferencia de un modelo grande en hardware de consumo.
- Generacion de texto sin filtros: la abliteracion de L8-L33 permite usar el modelo en tareas creativas, roleplay o investigacion sobre sesgos donde el rechazo del modelo base resulta limitante.
- Investigacion sobre alineacion y seguridad: comparar el comportamiento del modelo abliterado frente al original permite estudiar como se codifican los rechazos en las capas residuales intermedias.
- Procesamiento bilingue ingles-chino: traduccion, resumen y generacion en ambos idiomas declarados.
- Aceleracion con decodificacion especulativa: la capa MTP en Q4_K permite usar draft heads nativos en llama.cpp para aumentar el throughput en produccion local.
- Prototipado de agentes y pipelines: al ser GGUF compatible con llama.cpp, se integra en herramientas como Ollama o servidores OpenAI-compatibles para pruebas rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: IQ3_XXS 14,03 GB en GPU; IQ2_S 11,88 GB en GPU (cifras del autor, "On-GPU").
- GPU recomendadas para IQ3_XXS: RTX 4080, RTX 4090, RTX 5080, A4000 (16 GB o mas).
- GPU recomendadas para IQ2_S: RTX 3060 12 GB, RTX 4070, RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, en tarjetas de 12 GB y 16 GB segun el build.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con llama.cpp; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles; la capa MTP deberia mejorar la velocidad de decodificacion respecto a un GGUF sin MTP, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF, 2 builds |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (upstream) | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF 4-bit+ |
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF (Strata v1.2) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos del modelo base, lo que puede producir contenido inapropiado, ofensivo o peligroso; no es apto para aplicaciones publicas sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Longitud de contexto no documentada en la informacion disponible.
- Solo se ofrecen dos cuantizaciones de baja precision (IQ3_XXS e IQ2_S); la perdida de calidad respecto al BF16 no esta cuantificada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado en produccion.
- El repo ocupa 58,8 GB; la descarga completa requiere espacio en disco considerable.
- La sincronizacion MTP depende del checkpoint oficial Qwen/Qwen4-35B-A3B; cambios futuros en upstream podrian requerir resincronizacion manual.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base (upstream): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante UD-GGUF (4-bit+): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/README.zh-CN.md
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
