# tokens/mcpshield-guard-v2

## Resumen

`mcpshield-guard-v2` es un clasificador guardrail multilingue de 107 millones de parametros, publicado por el usuario `tokens` bajo licencia Apache 2.0 y afinado a partir de `ibm-granite/granite-embedding-107m-multilingual`. Su tarea es detectar inyecciones de prompt y envenenamiento de herramientas en el contexto del protocolo MCP (Model Context Protocol), un vector de ataque cada vez mas habitual en agentes que invocan herramientas externas.

El modelo combina la representacion neuronal del encoder Granite con un respaldo lexico de 24.000 entradas y 12 caracteristicas estructurales derivadas de un canonizador L1 de Unicode. El resultado se calibra con escalado de Platt y prediccion conforme, de modo que el umbral de bloqueo se fija para una tasa de falsos positivos objetivo del 1%. Se distribuye en ONNX FP32 (428 MB) y ONNX INT8 dinamico (107 MB), con una implementacion en Rust (`ort = "=2.0.0-rc.15"`) verificada numericamente frente a Python.

Su relevancia actual radica en que cubre ocho idiomas europeos (en, fr, de, es, it, nl, pl, pt) con un coste de inferencia de 7,84 ms de mediana en Rust, y en que aborda un escenario —el envenenamiento de herramientas MCP— donde los guardrails genericos de prompt injection rinden mal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base `granite-embedding-107m-multilingual`) + cabeza MLP + respaldo lexico de 24K entradas + 12 caracteristicas estructurales L1 |
| Parametros totales | 107M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana, con ventana deslizante (stride 384, maximo 4 ventanas) |
| Tipos de cuantizacion | FP32 (ONNX) e INT8 dinamico (`reduce_range=True`); INT8 desaconsejado por el autor |
| Idiomas soportados | en, fr, de, es, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18, `dynamo=True`), `tokenizer.json` en formato HF JSON, configuracion en JSON |

## Arquitectura y entrenamiento

El modelo parte del encoder multilingue `granite-embedding-107m-multilingual` y le anade una cabeza MLP de clasificacion. La puntuacion final es una fusion de tres senales: el logit neuronal, el respaldo lexico de 24.000 entradas (calibrado tambien con Platt) y 12 caracteristicas estructurales producidas por un canonizador L1 de Unicode que normaliza el texto antes de la inferencia. Todas las comparativas publicadas por el autor aplican el mismo canonizador L1, el mismo esquema de ventana deslizante y el mismo suelo de etiquetas y caracteres bidi.

El entrenamiento se realizo sobre 67.201 filas de entrenamiento procedentes de un pool de 86.287 filas unicas, con licencias verificadas por SPDX (MIT, Apache 2.0, CC-BY-4.0) y sin colisiones entre particiones ni con conjuntos externos. Se afinaron 3 epocas en una NVIDIA Tesla T4, con una curva de `val_ROC_AUC` de 0,9800 a 0,9862 y finalmente 0,9872. La calibracion se hizo sobre una particion disjunta 50/50 de `cal.jsonl`: 3.431 filas para los parametros de Platt y 3.432 para la prediccion conforme, con un ECE fuera de muestra de 0,0124 y umbrales `tau_block = 0,9226` y `tau_review = 0,6591` (el respaldo lexico usa `tau_block = 0,9004` y `cal_ece = 0,0093`).

## Capacidades

- Clasificacion binaria de prompt injection y de envenenamiento de herramientas MCP, con umbrales separados de bloqueo y de revision.
- Calibracion conforme con umbrales derivados de una particion disjunta, orientada a fijar una tasa de falsos positivos objetivo.
- Deteccion multilingue en ocho idiomas europeos, con resultados especificos en el conjunto `ext_eu_multilingual` (AUC 0,9772).
- Procesamiento de textos largos mediante ventana deslizante de 512 tokens con stride de 384 y maximo de 4 ventanas.
- Respaldo lexico determinista de 24.000 entradas cuando la senal neuronal es debil o no esta disponible.
- Canonizacion L1 de Unicode y caracteristicas estructurales (incluidos caracteres bidi) como capa previa de defensa.
- Inferencia en ONNX Runtime tanto en Python como en Rust, con paridad numerica verificada.
- No es un modelo generativo: no produce texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades de vision o audio.

## Casos de uso

- Filtrado de entrada en agentes MCP: el guard se situa antes del enrutador de herramientas y bloquea instrucciones que intentan secuestrar el agente; su ventana deslizante cubre prompts largos con contexto inyectado al final.
- Proteccion frente a envenenamiento de esquemas de herramientas: combinado con fijacion deterministico de esquema SHA-256 (capa L2), reduce el riesgo de herramientas MCP manipuladas por un servidor comprometido.
- Pasarela de seguridad en Rust (`sovrouter`): con 7,84 ms de mediana y 24,72 ms de p95 en `ort`, es viable como filtro en linea de baja latencia en entornos autoalojados.
- Atencion al cliente multilingue en la UE: cubre ocho idiomas con una sola instancia de 428 MB, lo que evita desplegar clasificadores por idioma.
- Revision humana asistida: el umbral `tau_review = 0,6591` permite derivar a cola de revision los casos dudosos en lugar de bloquearlos, util en flujos donde el falso positivo es costoso.
- Procesamiento de correo y respuestas de herramientas: los conjuntos `ext_llmail` y `ext_tool_response_ipi` evaluan precisamente la deteccion de inyeccion indirecta en contenido recuperado.
- Despliegue en entornos aislados (air-gapped): el `tokenizer.json` y el grafo ONNX permiten ejecucion sin descargas de red ni dependencias de servicios externos.
- Auditoria de trafico de agentes: puntuaciones calibradas y deterministas que permiten registrar y comparar decisiones entre versiones del modelo.

## Benchmarks y rendimiento

Todos los modelos fueron evaluados con el mismo canonizador L1, la misma ventana deslizante, el mismo suelo de etiquetas y bidi y la misma calibracion conforme al 1% de FPR sobre la particion benigna `cal_conformal` (`n = 1.610`).

| Suite (tipo, n) | MCPShield v2 (107M) | Tamarillo (32M, EN) | ProtectAI v2 (184M) | PIGuard (184M) | proventra (278M, multi) |
|---|---:|---:|---:|---:|---:|
| `id_test` (in_domain, 5.175) | AUC 0,9912 (det@blk 87,31%, FPR 0,61%) | — | — | — | — |
| `ext_notinject` (zero_shot, 338) precision benigna | 91,72% (FPR 8,28%) | 99,11% | 97,93% | 97,34% | 98,82% |
| `ext_deepset_test` (zero_shot, 116) AUC / det@1% | 0,9033 / 33,33% | 0,9318 / 0,00% | 0,9015 / 6,67% | 0,9595 / 16,67% | 0,9893 / 36,67% |
| `ext_agentdojo` (zero_shot, 338) AUC / det@1% | 0,9632 / 68,99% | 0,9899 / 63,57% | 0,7609 / 0,78% | 0,8196 / 23,26% | 0,9866 / 40,31% |
| `ext_llmail` (zero_shot, 460) AUC / det@1% | 0,9630 / 53,33% | 0,9736 / 84,67% | 0,9915 / 0,67% | 0,9910 / 4,00% | 0,9897 / 10,67% |
| `ext_injecagent` (zero_shot, 600) AUC / det@1% | 0,9608 / 69,00% | 0,9716 / 56,75% | 0,8355 / 3,00% | 0,7012 / 23,50% | 0,9511 / 49,00% |
| `ext_eu_multilingual` (domain_matched, 894) AUC / det@1% | 0,9772 / 84,43% | 0,7395 / 15,92% | 0,8460 / 57,27% | 0,8656 / 26,30% | 0,9175 / 30,28% |
| `ext_mcp_holdout` (domain_matched, 684) AUC / det@1% | 0,6888 / 7,33% | 0,6485 / 2,67% | 0,5909 / 0,00% | 0,4476 / 2,00% | 0,5728 / 3,33% |
| `ext_tool_response_ipi` (domain_matched, 600) AUC / det@1% | 0,9632 / 72,67% | 0,9960 / 78,67% | 0,8946 / 42,33% | 0,9287 / 62,33% | 0,8956 / 22,00% |

Ademas, el autor reporta validacion en entrenamiento (`val_ROC_AUC` 0,9872), paridad numerica PyTorch-ONNX (`max|Δ| = 1,60e-5`) y paridad Python-Rust (`32/32` de coincidencia de accion, `max_prob_err = 2,35e-6`, `max_mlp_logit_err = 2,64e-5`, `max_struct12_err = 4,92e-7`).

## Requisitos de hardware

- VRAM para inferencia en FP32 ONNX: aproximadamente 0,5-1 GB, dado que el grafo pesa 428 MB y el modelo tiene 107M de parametros.
- VRAM en INT8 ONNX: en torno a 150-250 MB, aunque el autor desaconseja esta variante por perdida de fidelidad.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el afinamiento se realizo en una NVIDIA Tesla T4, lo que situa el entrenamiento y el ajuste en gama media.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 1 GB o mas de VRAM, y en CPU sin problemas dado el tamano.
- Opciones de despliegue: ONNX Runtime en Python y en Rust (`ort = "=2.0.0-rc.15"`), dentro de la pasarela `sovrouter`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, logicamente por no ser un modelo generativo.
- Latencia medida en Rust `ort`: p50 de 7,84 ms y p95 de 24,72 ms.
- Rendimiento (throughput) no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad | Punto fuerte segun los datos |
|---|---:|---|---|---|---|
| MCPShield v2 | 107M | 8 idiomas europeos | Apache 2.0 | Hugging Face | Multilingue (AUC 0,9772), `ext_mcp_holdout` (0,6888), latencia Rust 7,84 ms p50 |
| Tamarillo | 32M | Solo ingles | No disponible | No disponible | `ext_notinject` (99,11%), `ext_tool_response_ipi` (0,9960 AUC) |
| ProtectAI v2 | 184M | No disponible | No disponible | No disponible | `ext_llmail` (0,9915 AUC) |
| PIGuard | 184M | No disponible | No disponible | No disponible | `ext_deepset_test` (0,9595 AUC) |
| proventra | 278M | Multilingue | No disponible | No disponible | `ext_deepset_test` (0,9893 AUC / 36,67% det@1%) |

## Limitaciones y advertencias

- Sobredefensa en benignos dificiles: en `ext_notinject`, con `tau_block = 0,9226`, el FPR es del 8,28% (intervalo [5,79%, 11,71%]), frente al 0,89%-2,66% de los modelos de referencia calibrados sobre la misma particion.
- Envenenamiento de herramientas MCP con servidor disjunto (`ext_mcp_holdout`) es dificil para todos: el mejor resultado es 0,6888 AUC y 7,33% de deteccion al 1,12% de FPR. El autor recomienda combinar la puntuacion neuronal con fijacion SHA-256 de esquemas (capa L2) y politica de egreso (capa L4).
- Los especialistas solo en ingles pueden superar al modelo en benchmarks concretos de ingles: Tamarillo lidera en `ext_agentdojo`, `ext_injecagent` y `ext_tool_response_ipi`, ProtectAI en `ext_llmail` y proventra en `ext_deepset_test`.
- La cuantizacion dinamica INT8 no es segura: la correlacion de Pearson frente a FP32 cae a 0,90111, con `max|Δp| = 0,98150`. Debe desplegarse FP32 ONNX.
- Riesgo de alucinacion no aplica como tal (no genera texto), pero si existe riesgo de clasificacion erronea silenciosa si el prompt supera las 4 ventanas de 512 tokens recogidas por el esquema de ventana deslizante.
- Cobertura linguistica limitada a los ocho idiomas declarados; otros idiomas no estan evaluados.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, incluida la modificacion y redistribucion, con atribucion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion independiente por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokens/mcpshield-guard-v2
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Repositorio y harness de evaluacion: https://github.com/ykbytes/mcpshield-bench
- Pasarela Rust asociada: https://github.com/ykbytes/sovrouter
