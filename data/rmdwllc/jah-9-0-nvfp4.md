# RMDWLLC/Jah-9.0-NVFP4

## Resumen

Jah 9.0 NVFP4 es la cuantizacion para una sola GPU Blackwell del modelo Jah 9.0, desarrollado por RMDW LLC (Richard Echols). Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 26.400 millones de parametros totales y 3.400 millones activos por token, disenado especificamente para ciberseguridad, generacion de codigo seguro, uso de herramientas (tool-use) y flujos agenticos. Su ventana de contexto alcanza los 128.000 tokens.

El modelo se distribuye en un formato mixto que combina NVFP4 para los expertos enrutados del MoE y MXFP8 para las capas de atencion y compartidas, lo que reduce el peso total a 19,53 GB y permite ejecutarlo en una unica GPU con 24 GB o mas. El autor declara una verificacion de paridad de 1.244 de 1.244 tensores frente al maestro BF16, con un RMSE de 0,0049 para NVFP4 y 0,0039 para MXFP8.

La relevancia actual del modelo reside en su enfoque verticalizado hacia tareas de seguridad y codigo, con evaluaciones en suites cerradas (Cyber-40, Hard Adversarial Security-38, Tool-Use-30) y una licencia Apache 2.0 que facilita su uso comercial. No obstante, el repositorio de Hugging Face se presenta como un espejo archivado, y el autor redirige las nuevas versiones a su propia plataforma (rmdw.ai).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 3,4 mil millones por token |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados) + MXFP8 (atencion y capas compartidas); el maestro BF16 esta disponible por separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion NVFP4/MXFP8); el maestro BF16 y la variante MLX se distribuyen en repos separados |

## Arquitectura y entrenamiento

Jah 9.0 emplea una arquitectura Mixture of Experts con 26.400 millones de parametros totales y 3.400 millones activos por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo denso de mayor tamano. La ventana de contexto es de 128.000 tokens. La cuantizacion NVFP4 se aplica a los expertos enrutados y MXFP8 a las capas de atencion y compartidas, una estrategia mixta pensada para preservar la fidelidad en las partes mas sensibles del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO. El autor declara una verificacion de paridad tensor a tensor frente al maestro BF16 (1.244 de 1.244 tensores, con RMSE de 0,0049 en NVFP4 y 0,0039 en MXFP8), lo que constituye el principal dato tecnico verificable sobre el proceso de cuantizacion. Tampoco se detallan innovaciones de decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento orientado a ciberseguridad: analisis de vulnerabilidades, remediacion y generacion de parches de codigo verificados.
- Generacion y revision de codigo seguro, incluyendo aplicaciones full-stack (Node) y forense SQL/SIEM.
- Tool calling y function calling, con soporte para flujos agenticos de varios pasos.
- Integracion en entornos MCP (Model Context Protocol), aunque con rendimiento limitado segun las evaluaciones del autor.
- Capacidad de grounding o fundamentacion en fuentes, evaluada en la suite Faith and Grounding-24.
- Control de filtraciones de prompt y de formato (sin guiones largos ni medios, segun la suite Silence-8).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Analisis y remediacion de vulnerabilidades: el modelo puede recibir fragmentos de codigo o informes de seguridad y generar parches verificados, apoyandose en su entrenamiento especifico y en la suite Cyber-40 (92,5% de acierto declarado).
- Revision de codigo en pipelines de CI/CD: integrado mediante tool calling, puede inspeccionar diffs y proponer correcciones de seguridad antes del merge, con un contexto de 128.000 tokens que cubre repositorios de tamano medio.
- Forense de seguridad y analisis de logs SIEM: la suite Tool-Use-30 reporta 10/10 en consultas SQL sobre SIEM, lo que lo hace adecuado para consultas automatizadas sobre eventos de seguridad.
- Asistente agentico de operaciones de seguridad: con soporte de tool-use multi-paso, puede orquestar llamadas a APIs de escaneo, ticketing y despliegue en flujos de respuesta a incidentes.
- Generacion de codigo backend seguro: orientado a aplicaciones full-stack Node, puede asistir en la escritura de endpoints y validaciones con practicas de seguridad por defecto.
- Despliegue en infraestructura de una sola GPU: al ocupar 19,53 GB en NVFP4, es viable en estaciones de trabajo con GPU Blackwell de 24 GB, lo que facilita entornos de desarrollo locales o edge para equipos de seguridad.
- Evaluacion de robustez adversarial: la suite Hard Adversarial Security-38 (84,2%) sugiere su uso en pruebas de resistencia frente a prompts maliciosos y escenarios AppSec, C-ASan y cloud security.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el maestro BF16, en suites cerradas sin solapamiento con entrenamiento:

| Suite | Puntuacion | Precision | Desglose |
|---|---|---|---|
| Cyber-40 (remediacion de seguridad) | 37 / 40 | 92,5% | Analisis de vulnerabilidades y parches verificados |
| Hard Adversarial Security-38 | 32 / 38 | 84,2% | 14/16 AppSec, 10/12 C-ASan, 8/10 Cloud Security |
| Enterprise Multi-Turn Tool-Use-30 | 27 / 30 | 90,0% | 10/10 SQL SIEM, 15/15 Node Security, 2/5 MCP |
| Business and Coding Silence-8 | 8 / 8 | 100,0% | Sin filtracion de prompt ni guiones largos/medios |
| Faith and Grounding-24 | 16 / 24 | 66,7% | Precision factual fundamentada en fuentes |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores corresponden a suites propias del autor y no son directamente comparables con evaluaciones publicas independientes.

## Requisitos de hardware

- VRAM estimada: 19,53 GB para los pesos en NVFP4/MXFP8, mas espacio para cache KV segun la longitud de contexto; el autor indica que cabe con holgura en GPU Blackwell de 24 GB o mas.
- GPU recomendadas: cualquier GPU Blackwell con 24 GB o mas (el formato NVFP4 requiere soporte de hardware Blackwell); el maestro BF16 (50 GB) requiere multiples GPU o fine-tuning.
- GPU de consumo: viable en Blackwell de gama alta con 24 GB; no se garantiza en generaciones anteriores por la dependencia de NVFP4.
- Opciones de despliegue: SGLang y vLLM (el autor proporciona un ejemplo de lanzamiento con SGLang en el puerto 30000); para Apple Silicon existe la variante MLX 8-bit/4-bit en repos separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks publicos comparables ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo se situa en la categoria de MoE de ~26B totales y ~3,4B activos con contexto de 128K, pero no se aportan resultados de terceros para contrastar.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jah 9.0 NVFP4 | 26,4B | 3,4B | 128K | Apache 2.0 | Hugging Face (espejo archivado) y rmdw.ai |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- La suite Faith and Grounding-24 obtiene un 66,7%, lo que indica un riesgo apreciable de alucinacion en tareas que requieren fundamentacion factual en fuentes.
- El rendimiento en MCP es bajo (2/5 en Tool-Use-30), por lo que la integracion con ese protocolo no es fiable sin validacion adicional.
- Los benchmarks son propios del autor, en suites cerradas y sin verificacion independiente; no deben compararse directamente con evaluaciones publicas estandar.
- El repositorio de Hugging Face figura como espejo archivado (diciembre de 2026); las versiones nuevas y el resto de la familia se distribuyen desde rmdw.ai, lo que puede afectar a la disponibilidad y a la reproducibilidad a largo plazo.
- La cuantizacion NVFP4 depende de hardware Blackwell; en GPU anteriores el modelo no es ejecutable en ese formato.
- Aunque la licencia es Apache 2.0, el acceso a la plataforma del autor se anuncia con un coste de 200 dolares anuales para los pesos de la familia; conviene verificar los terminos exactos de distribucion antes de un uso comercial.
- No se documentan sesgos conocidos ni datos de entrenamiento, lo que limita la evaluacion de riesgos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RMDWLLC/Jah-9.0-NVFP4
- Maestro BF16: https://huggingface.co/RMDWLLC/Jah-9.0
- Variante MLX para Apple Silicon: https://huggingface.co/RMDWLLC/Jah-9.0-MLX
- Plataforma del autor: https://rmdw.ai
