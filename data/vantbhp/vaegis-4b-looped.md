# vantbhp/VAegis-4B-Looped

## Resumen

VAegis-4B-Looped es un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) especializado en ciberseguridad, operaciones de seguridad (SecOps) y cumplimiento normativo vietnamita, desarrollado por el usuario vantbhp. Se construye sobre el modelo base Qwen/Qwen3.5-4B mediante un proceso de ajuste supervisado (SFT) y una arquitectura hibrida con nucleo "looped" (recurrente con rutas de bucle), orientada a despliegues en entornos aislados (air-gapped) como parte de la familia de appliances de seguridad VAegis.

El modelo resuelve tareas concretas de triaje de alertas, generacion de parches minimos en formato diff, filtrado de falsos positivos en informes SARIF y mapeo de requisitos legales vietnamitas (Luat ANM 116/2025/QH15, Luat BVDLCN 91/2025/QH15, entre otras). Su relevancia actual reside en la combinacion de un tamano contenido (4B) que permite inferencia local en hardware de consumo, una licencia Apache-2.0 permisiva y un enfoque explicito en seguridad y cumplimiento normativo para el mercado vietnamita, un nicho poco cubierto por modelos generalistas.

La arquitectura declarada es un transformer hibrido de 32 capas (4 de preludio, 24 de nucleo con 6 repeticiones de una mezcla 3:1 entre Gated DeltaNet y atencion completa, y 4 de coda), con enrutamiento de bucle de inicializacion cero y estado DeltaNet por bucle. El modelo soporta ingles y vietnamita, y se distribuye en formatos safetensors (BF16) y GGUF (Q4_K_M y Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 32 capas: 4 preludio + 24 nucleo looped (6x mezcla 3:1 Gated DeltaNet:atencion completa) + 4 coda, con enrutamiento de bucle zero-init (k=1..3) y estado DeltaNet por bucle |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el benchmark GGUF usa `-c 8192`, lo que sugiere soporte al menos de 8192 tokens, pero no se confirma el maximo oficial) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; safetensors BF16 |
| Idiomas soportados | Ingles (en) y vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, `base_safetensors/model.safetensors` + `vaegis_loop_delta.safetensors`) y GGUF (Q4_K_M, Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se reentrena con una arquitectura hibrida que combina capas de atencion completa con capas Gated DeltaNet (un tipo de atencion lineal con estado recurrente). El nucleo "looped" repite seis veces un bloque de 3:1 DeltaNet:atencion completa, con un mecanismo de enrutamiento de bucle de inicializacion cero que permite iteraciones k=1..3 y un estado DeltaNet independiente por bucle. Esta estructura busca reducir el coste computacional en contextos largos manteniendo capacidad de recuperacion de informacion.

El entrenamiento se realizo mediante SFT sobre 7.747 filas depuradas, tras eliminar 253 filas asociadas a "Meta Llama Primus" (segun la model card, quedan 0 filas de ese origen). El autor declara un estado de "clean retrain verified" a fecha 2026-12-13. No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El repositorio distribuye exclusivamente pesos y manifiestos de checksums SHA-256, sin datasets de entrenamiento ni evaluacion.

## Capacidades

- Generacion de texto conversacional en ingles y vietnamita.
- Triaje de alertas de seguridad (log triage) con mapeo a MITRE ATT&CK.
- Generacion de parches minimos en formato unified diff (minimal patch diff).
- Filtrado de falsos positivos en informes SARIF (SAST).
- Mapeo de requisitos legales y regulatorios vietnamitas (Luat ANM, Luat BVDLCN, ND 13, TT 09/2020, TT 50/2024, Luat CNCNS, Luat AI).
- Razonamiento multi-paso orientado a tareas de SecOps.
- Capacidad de ejecucion en entornos air-gapped (sin conexion a red).
- No se menciona soporte explicito de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Triaje de alertas SIEM: el modelo recibe eventos de log y genera una clasificacion con mapeo a tecnicas MITRE ATT&CK, adecuado para equipos SOC que necesitan priorizar alertas en entornos aislados sin enviar datos a la nube.
- Filtrado de falsos positivos en SAST: integrado en un pipeline CI/CD, procesa informes SARIF y emite veredictos sobre que alertas son ruido, reduciendo la carga de revision manual en repositorios con alto volumen de hallazgos.
- Generacion de parches minimos: dado un hallazgo de seguridad, produce un diff unificado con el cambio minimo necesario, util para herramientas de remediacion automatizada que requieren parches revisables y de bajo riesgo.
- Cumplimiento normativo vietnamita: asiste a equipos de compliance en la traduccion de requisitos de la Luat ANM 116/2025/QH15 o la Luat BVDLCN 91/2025/QH15 a controles tecnicos concretos, gracias a su entrenamiento especifico en esas normativas.
- Despliegue en appliance de seguridad air-gapped: al distribuirse en GGUF Q4_K_M (2,55 GiB), puede ejecutarse en hardware modesto dentro de redes aisladas, sin dependencia de APIs externas.
- Analisis de inteligencia de amenazas (CTI): responde preguntas de opcion multiple sobre conceptos de ciberseguridad (CyberMetric, CTI-Bench) y extrae relaciones de informes CTI, adecuado para enriquecer bases de conocimiento internas.
- Formacion y concienciacion: genera explicaciones de conceptos de seguridad en ingles y vietnamita para materiales de entrenamiento interno.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre VN-SecBench v1 (35 casos bilingues EN/VI), en BF16 con loop_k=2:

| Eje del benchmark | Aprobados / Total | Tasa de exito |
|---|---:|---:|
| Global (VN-SecBench v1) | 22 / 35 | 62,86% |
| minimal_patch_diff | 7 / 7 | 100,00% |
| sarif_fp_filter | 4 / 7 | 57,14% |
| vn_legal_mapping | 4 / 7 | 57,14% |
| guard_envi_hardneg | 4 / 7 | 57,14% |
| log_triage | 3 / 7 | 42,86% |

Latencia de referencia en servidor Python BF16: p50 = 52.859,03 ms, p95 = 93.259,01 ms.

Resultados en Apple M4 (Metal, llama-server v1.1.1, GGUF Q4_K_M, `-ngl 99 -c 8192 --parallel 2 --flash-attn on`):

| Benchmark | Resultado | Puntuacion | Latencia p50 en M4 |
|---|---|---:|---:|
| Compuesto externo (350 casos) | — | 60,59% | 1.170,23 s total (2 workers) |
| CTI-Bench MCQ (100 casos) | 78 / 100 | 78,00% | 1.475,0 ms |
| CyberMetric-100 (100 casos) | 92 / 100 | 92,00% | 1.388,9 ms |
| CTI-RCM (100 casos) | 47 / 100 | 47,00% | 9.083,0 ms |
| CTI-ATE (50 casos, micro-F1) | TP=61, FP=92, FN=267 | 25,36% (P=39,87%, R=18,60%) | 22.240,0 ms |

VN-SecBench v1 en M4 con Q4_K_M (k=1): 19 / 35 (54,29%), frente a 22 / 35 (62,86%) en BF16 con k=2. El desglose por ejes en esta configuracion esta truncado en la informacion disponible (solo se muestra `7/7` para el primer eje).

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,55 GiB para GGUF Q4_K_M, 4,17 GiB para GGUF Q8_0 y 7,83 GiB para safetensors BF16 (pesos en disco).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para Q4_K_M; A100/H100 no son necesarias dado el tamano, pero permiten mayor paralelismo y throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) usando Q4_K_M o Q8_0.
- Despliegue: llama.cpp / llama-server (probado en Apple M4 Metal con `-ngl 99 -c 8192 --parallel 2 --flash-attn on`), y compatible con transformers (safetensors). No se confirma soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: en Apple M4 con Q4_K_M y 2 workers, p50 de 1.388,9-1.475,0 ms en benchmarks MCQ de 100 casos; 9.083,0 ms en CTI-RCM; 22.240,0 ms en CTI-ATE. En servidor BF16, p50 de 52.859,03 ms y p95 de 93.259,01 ms sobre el conjunto VN-SecBench.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VAegis-4B-Looped | 4,2B | No disponible (al menos 8.192 en pruebas) | Ciberseguridad + cumplimiento vietnamita | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3.5-4B (base) | 4B | No disponible | Generico multilingue | Apache-2.0 | Hugging Face |
| Modelos de seguridad genericos de 7B-8B | 7-8B | Variable | Ciberseguridad general | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con alternativas en la informacion proporcionada. La comparacion se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- Modelo de nicho: el ajuste esta orientado a ciberseguridad y normativa vietnamita; su rendimiento en tareas generales puede degradarse respecto al Qwen3.5-4B base.
- Riesgo de alucinacion: en tareas de mapeo legal y generacion de parches, el modelo puede producir referencias normativas o diffs incorrectos; requiere validacion humana antes de aplicar cambios en produccion.
- Cobertura limitada de benchmarks: VN-SecBench v1 consta de solo 35 casos y los benchmarks externos suman 350 casos; las tasas de exito (62,86% global, 25,36% en CTI-ATE) indican margen de mejora, especialmente en triaje de logs (42,86%).
- Idiomas: solo ingles y vietnamita declarados; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto: no se documenta la longitud maxima oficial de contexto; las pruebas usan 8.192 tokens, por lo que no se debe asumir una ventana mayor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la exactitud del cumplimiento normativo.
- El modelo base Qwen3.5-4B debe verificarse por separado; la model card no detalla la composicion del dataset de SFT mas alla de las 7.747 filas depuradas.

## Enlaces

- Hugging Face: https://huggingface.co/vantbhp/VAegis-4B-Looped
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
