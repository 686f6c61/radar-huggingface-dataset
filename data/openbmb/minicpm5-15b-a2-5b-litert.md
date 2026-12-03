# openbmb/MiniCPM5-15B-A2.5B-LiteRT

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) dispersa desarrollado por OpenBMB (ModelBest) dentro de la familia MiniCPM5. Con 15 mil millones de parametros totales y solo 2,5 mil millones activos por token, esta disenado especificamente para inferencia en dispositivo (on-device), es decir, ejecucion local en telefonos moviles y ordenadores personales sin depender de la nube. La variante LiteRT que nos ocupa empaqueta los pesos en formato TFLite, lo que permite desplegarlo en runtimes de Google orientados a edge.

El modelo aborda el problema de ofrecer capacidades de agente autonomo (agent harnesses tipo Codex, Claude Code o WorkBuddy) manteniendo los datos privados en el propio dispositivo. Segun la model card, alcanza 52 tokens/s de decodificacion en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso, gracias a una tecnica de prefetch-routing de expertos (LES 1.0) que mejora la precision de prediccion en torno a un 11%.

Es relevante por su densidad de capacidad: el autor afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y que obtiene medalla de oro en la Olimpiada Matematica China de 2026 (123/126) y supera el corte de oro en la IMO 2026 (32 frente a 29). Se distribuye bajo licencia Apache 2.0, con soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) dispersa, transformer; variante LiteRT (TFLite) |
| Parametros totales | 15B |
| Parametros activos | 2,5B por token |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | no disponible (formato TFLite; pesos del repo de 61,6 GB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT); tag de libreria transformers |
| Tamano del repositorio | 61,6 GB |
| Fecha de creacion | 2026-11-25 |
| Fecha de actualizacion | 2026-12-03 |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura transformer con capas MoE dispersas: de los 15B parametros totales solo se activan 2,5B por token, lo que reduce el coste computacional de la decodificacion y hace viable la inferencia local. La innovacion tecnica destacada es el esquema LES 1.0 con entrenamiento nativo de prefetch-routing, que anticipa que expertos seran necesarios en pasos posteriores para precargarlos en memoria; el autor reporta una mejora media de aproximadamente un 11% en la precision de prediccion de expertos, lo que se traduce directamente en menor latencia y menor consumo de memoria en dispositivos con recursos limitados.

El entrenamiento utiliza un conjunto de datos propietario de OpenBMB (familia UltraData), que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, asi como datasets de SFT y RL especificos: UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de estos ultimos indica fases de ajuste supervisado orientado a agentes y aprendizaje por refuerzo. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset.

## Capacidades

- Generacion de texto general y razonamiento de multiples pasos.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en la CMO 2026 (123/126) y puntuacion de 32 en la IMO 2026 (corte de oro en 29).
- Generacion de codigo y capacidades de agente de programacion (coding-agent).
- Soporte de tool calling / function calling (etiqueta explicita en el repositorio).
- Integracion con agent harnesses: Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Capacidades de agente de trabajo general (work-agent) con razonamiento multi-paso.
- Ventana de contexto larga (etiqueta long-context; longitud exacta no disponible).
- Multilinguee limitado a ingles y chino.
- Inferencia on-device con preservacion de privacidad (datos no salen del dispositivo).

## Casos de uso

- Asistentes personales en telefono movil: el modelo puede ejecutarse localmente en un iPhone o dispositivo Android de gama alta con unos 3 GB de memoria, gestionando conversaciones y tareas sin enviar datos a la nube, lo que resulta adecuado para usuarios con requisitos estrictos de privacidad.
- Agente de programacion en el portatil del desarrollador: al ser compatible con Codex y Claude Code, puede integrarse en el flujo de trabajo local para autocompletar, refactorizar y explicar codigo sin conexion.
- Automatizacion de tareas de oficina (work-agent): con soporte de tool calling, puede orquestar llamadas a APIs locales, gestion de ficheros y calendarios dentro de un harness como WorkBuddy.
- Tutoria matematica interactiva: su rendimiento a nivel de olimpiada permite resolver y explicar problemas de matematicas de competicion paso a paso en un dispositivo educativo sin coste de API.
- Atencion al cliente en kiosco o terminal local: la ventana de contexto larga y el soporte bilingue (en/zh) permiten conversaciones multi-turno en entornos minoristas sin infraestructura de servidor.
- Procesamiento de documentos sensibles en el puesto de trabajo: resumen y extraccion de informacion de contratos o informes medicos que no pueden salir de la red corporativa, aprovechando el despliegue TFLite local.
- Prototipado rapido en edge AI: desarrolladores que necesitan validar pipelines de agentes en hardware embebido pueden usar la variante LiteRT como base sin reentrenar.

## Benchmarks y rendimiento

| Benchmark | MiniCPM5-15B-A2.5B | Referencia |
|---|---|---|
| AA-Index | 11 | Primero entre modelos < 20B (segun autor) |
| CMO 2026 | 123/126 (oro) | Certificacion oficial |
| IMO 2026 (autoevaluacion) | 32 | Corte de oro: 29 |
| Capacidad global vs Qwen3.6-35B-A3B | Superior (segun autor) | Con menos de la mitad de parametros totales |
| Velocidad decodificacion (iPhone 18 Pro Max, sin limite memoria) | 52 tokens/s | — |
| Velocidad decodificacion (iPhone 18 Pro Max, ~3 GB) | 30 tokens/s | — |

No se han publicado en la informacion disponible resultados numericos de MMLU, HumanEval o GSM8K. Los datos de la tabla anterior proceden exclusivamente de la model card del autor.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 3 GB en el escenario de inferencia on-device reportado (iPhone 18 Pro Max, 30 tokens/s); el repositorio completo ocupa 61,6 GB, por lo que el despliegue en servidor requiere cuantizacion o seleccion de la variante TFLite adecuada.
- GPU recomendadas: no disponible en la informacion (el foco es edge). Para servidor, GPUs de clase A100/H100 o RTX 4090 serian suficientes para un modelo de 15B totales con 2,5B activos, pero no se confirman requisitos oficiales.
- Consumer GPU: si, el modelo esta disenado para ejecutarse en telefonos y PCs; cabe en GPUs consumer con cuantizacion, aunque no se especifican formatos.
- Opciones de despliegue: LiteRT (TFLite) para edge; la etiqueta de libreria es transformers, lo que sugiere compatibilidad con el ecosistema Hugging Face Transformers. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 52 tokens/s (sin limite de memoria) y 30 tokens/s (~3 GB) en iPhone 18 Pro Max, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | 2,5B | no disponible | Apache 2.0 | On-device, IMO/CMO oro, AA-Index 11 |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible | Referencia del autor; superado en capacidad global segun la model card |
| Gemma-4-26B-A4B-it | 26B | 4B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| LFM2.5-24B-A2B | 24B | 2B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Nemotron-Lightning-30B-A3B | 30B | 3B | no disponible | no disponible | Incluido en el radar comparativo del autor |

Los datos de los modelos comparables provienen unicamente de las etiquetas del radar publicado por el autor; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se reportan tasas de calibracion ni evaluaciones de factualidad.
- Los resultados de IMO 2026 son una autoevaluacion del autor, no una certificacion oficial como en el caso de la CMO 2026.
- La superioridad frente a Qwen3.6-35B-A3B se afirma en la model card sin detalle de los benchmarks empleados.
- Longitud de contexto no especificada numericamente; conviene verificarla antes de disenar pipelines con documentos largos.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo se distribuye en formato TFLite, lo que puede limitar su portabilidad a stacks de servidor convencionales.
- El rendimiento on-device depende de hardware muy reciente (iPhone 18 Pro Max); en dispositivos mas antiguos la latencia y la memoria pueden degradarse significativamente.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-LiteRT
- Version en chino de la model card: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-LiteRT/blob/main/README-cn.md
- Informe tecnico MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Referencia arXiv 2602.09003 (citada en las etiquetas): https://arxiv.org/abs/2602.09003
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
