# Rumiii/Qwen4-35B-A3B-CyberDefence-GGUF

## Resumen

Qwen4-35B-A3B-CyberDefence-GGUF es la version cuantizada en formato GGUF del modelo Rumiii/Qwen4-35B-A3B-CyberDefence, un ajuste fino de Qwen4-35B-A3B orientado a ciberseguridad defensiva (blue team). Lo publica el usuario Rumiii y esta pensado para analistas de SOC, respondedores a incidentes, threat hunters e ingenieros de deteccion que quieran un asistente local y privado. El modelo original se entreno sobre el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset y se distribuye bajo licencia Apache 2.0.

Arquitectura de mezcla de expertos (MoE) con unos 35.000 millones de parametros regulares, de los que solo unos 3.000 millones se activan por token, mas una tabla de n-gramas de unos 20.000 millones de parametros que solo se consulta. La longitud de contexto declarada alcanza 1.048.576 tokens, aunque la configuracion recomendada en la model card arranca en 8.192 tokens por consumo de memoria. El repositorio GGUF ocupa 395 GB e incluye diez ficheros de cuantizacion entre 25 GB (Q2_K) y 60 GB (Q8_0).

Su relevancia actual radica en que ofrece un asistente de ciberseguridad con enfoque defensivo (rechaza peticiones de malware funcional o acceso no autorizado) y ejecutable en hardware local mediante llama.cpp, Ollama o LM Studio, con soporte de offload de expertos MoE y de la tabla de n-gramas en SSD para reducir requisitos de RAM y VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y tabla de n-gramas auxiliar (arquitectura Qwen4) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B regulares + ~20B en tabla de n-gramas |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens; 8.192 tokens recomendados en la configuracion de ejemplo |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K, Q4_K_XL, Q3_K_XL, Q2_K_XL |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 completos en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos: de los aproximadamente 35.000 millones de parametros regulares solo se activan unos 3.000 millones por token, lo que reduce el coste computacional por token. Ademas incorpora una tabla de n-gramas de unos 20.000 millones de parametros que solo se consulta (no se computa), por lo que puede residir en disco y leerse bajo demanda, ahorrando mas del 30 % de RAM y VRAM segun Unsloth.

El ajuste fino CyberDefence se realizo sobre el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, orientado a instrucciones de ciberseguridad defensiva. La model card indica que el modelo se entreno con el modo de razonamiento (thinking) desactivado, por lo que recomienda desactivarlo explicitamente en tiempo de inferencia mediante el parametro `enable_thinking: false`. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con enfoque en ciberseguridad defensiva.
- Mapeo de amenazas a MITRE ATT&CK y a controles NIST.
- Soporte para respuesta a incidentes, DFIR, threat hunting y deteccion (detection engineering).
- Asistencia en tareas de SOC, zero trust, seguridad en la nube y DevSecOps.
- Enfoque de rechazo: declina peticiones de malware funcional o acceso no autorizado y propone alternativas defensivas.
- Modo thinking disponible en la arquitectura Qwen4, aunque el ajuste se entreno con thinking desactivado y se recomienda desactivarlo.
- Capacidades multilingues limitadas al ingles segun la metadata del modelo.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni de agentes multi-paso.

## Casos de uso

- Analisis en un SOC: el modelo puede ayudar a interpretar alertas y mapear tecnicas observadas a MITRE ATT&CK, ejecutandose de forma local para no exponer datos sensibles de la organizacion a servicios en la nube.
- Respuesta a incidentes y DFIR: asistencia en la redaccion de informes, cronologias y recomendaciones de contencion, con la ventaja de que los datos del incidente permanecen en la maquina del analista.
- Threat hunting: generacion de hipotesis de busqueda y consultas orientadas a deteccion a partir de descripciones de comportamiento sospechoso.
- Ingenieria de deteccion: apoyo en la redaccion y revision de reglas de deteccion y en la traduccion de tecnicas MITRE a controles NIST.
- Formacion y simulacion defensiva: escenarios de mesa (tabletop exercises) y explicaciones de conceptos de seguridad para equipos blue team.
- Asistencia DevSecOps y seguridad en la nube: revision de configuraciones y recomendaciones de controles de zero trust en entornos de desarrollo y nube.
- Despliegue en entornos aislados (air-gapped): al ejecutarse con llama.cpp u Ollama sin conexion, es adecuado para redes segregadas donde no se permite salida a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada (con la tabla de n-gramas en SSD, suma de RAM y VRAM): ~18 GB para Q2_K, ~21 GB para Q3_K_M, ~22 GB para IQ4_XS, ~26 GB para Q4_K_M, ~29 GB para Q5_K_M, ~35 GB para Q6_K y ~41 GB para Q8_0.
- VRAM/RAM estimada (todo cargado en memoria): ~31 GB para Q2_K, ~35 GB para Q3_K_M, ~37 GB para IQ4_XS, ~42 GB para Q4_K_M, ~47 GB para Q5_K_M, ~58 GB para Q6_K y ~66 GB para Q8_0.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; con Q4_K_M (~26 GB en modo SSD) encaja en GPU de 24 GB o superiores combinadas con RAM del sistema, y en GPUs de 40-80 GB (A100, H100) con mayor margen.
- Opciones de offload: `--n-cpu-moe N` o `--cpu-moe` mantienen los pesos de expertos en RAM del sistema; `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU` mantiene la tabla de n-gramas en disco.
- En Mac con memoria unificada, la GPU suele disponer de aproximadamente tres cuartas partes de la memoria total.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (requiere build con soporte para la arquitectura Qwen4 y ficheros de cuantizacion de un solo archivo) y LM Studio.
- Requisito de version: llama.cpp mainline desde el PR #33626; si aparece el error "unknown architecture", actualizar llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas directas en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-CyberDefence-GGUF | ~35B MoE (~3B activos) + ~20B tabla n-gramas | Hasta 1.048.576 tokens | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | ~35B MoE (~3B activos) | No disponible | No disponible | Pesos base en Hugging Face |
| Qwen4-35B-A3B-CyberDefence (BF16) | ~35B MoE (~3B activos) | No disponible | Apache 2.0 | Pesos BF16 en Hugging Face |

No se identifican en la informacion disponible otros modelos comparables de ciberseguridad defensiva con arquitectura MoE y cuantizacion GGUF.

## Limitaciones y advertencias

- Modelo de investigacion y soporte a la decision: puede inventar identificadores de tecnicas, detalles de CVE o numeros de control; debe verificarse cualquier accion antes de aplicarla y mantener supervisión humana.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: explicitamente advertido por el autor en la model card.
- Idioma: solo ingles; el rendimiento en castellano no esta garantizado.
- Contexto: aunque soporta hasta 1.048.576 tokens, la configuracion recomendada es de 8.192 tokens por consumo de memoria; ampliarlo requiere mas RAM/VRAM.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- Requiere llama.cpp reciente (PR #33626 o posterior); versiones antiguas fallan con "unknown architecture".
- El ajuste se entreno con thinking desactivado; usar el modo thinking puede degradar la calidad respecto al comportamiento esperado.
- En Ollama se necesitan ficheros de cuantizacion de un solo archivo y un build con soporte para Qwen4.
- Las estimaciones de memoria con la tabla de n-gramas en SSD son aproximadas y deben medirse en la maquina objetivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rumiii/Qwen4-35B-A3B-CyberDefence-GGUF
- Modelo base (BF16): https://huggingface.co/Rumiii/Qwen4-35B-A3B-CyberDefence
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Documentacion de Unsloth sobre Qwen4: https://unsloth.ai/docs/models/qwen4
- PR de llama.cpp con soporte para Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
