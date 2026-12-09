# soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8

## Resumen

Qwen4-35B-A3B-OBLITERATED-Penance-FP8 es una exportación en cuantización FP8 por bloques de 128×128 del modelo soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance, una variante del Qwen4-35B-A3B de OBLITERATUS endurecida contra ataques de inyección de prompts mediante el método Penance. Lo publica el desarrollador soumyarupsarkar y está pensado como checkpoint listo para servir en vLLM, SGLang o la receta TensorFold de Mia's AI Lab sobre NVIDIA DGX Spark.

El modelo es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (pipeline image-text-to-text), 56.823.261.843 parámetros totales según los safetensors y una ventana de contexto por defecto de 524.000 tokens en la configuración de referencia. Se distribuye en 33 shards de safetensors con un tamaño de repositorio de 60,2 GB, bajo licencia Apache 2.0 y con soporte declarado de inglés y chino.

Su relevancia actual reside en el enfoque de seguridad para agentes: la model card reporta una reducción de la tasa de éxito de ataques de inyección de prompts en AgentDojo del 8,75 % del modelo base OBLITERATUS al 0,00 % (0 de 1.898 compromisos), manteniendo una utilidad benigna del 87,6 % en la misma suite. Es, por tanto, un artefacto orientado a despliegues de agentes donde la robustez frente a instrucciones maliciosas en canales de datos es un requisito de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | No disponible (el nombre indica A3B, ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | 524.000 tokens por defecto en la receta TensorFold (512K en el servidor de ejemplo) |
| Tipos de cuantizacion | FP8 bloque 128×128 (este repo); Q8_0 GGUF; BF16 nativo + LoRA PEFT |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, FP8 bloque 128×128); GGUF Q8_0 disponible en repo aparte |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B, con capacidades multimodales de visión integradas (pipeline image-text-to-text) y soporte nativo de tool calling. El checkpoint es una cuantización FP8 por bloques de 128×128 del modelo Penance en BF16, que a su vez parte de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED. La receta de servicio de referencia incorpora decodificación especulativa DFlash2 mediante el modelo RadixArk/Qwen4-35B-A3B-Dflash2, caché KV en FP8 y PLE respaldado en SSD con cero VRAM.

El entrenamiento específico de Penance se orienta al endurecimiento frente a inyección de prompts y seguridad de agentes, con etiquetas que mencionan prompt-injection, security y agent-safety. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esos datos figuran como no disponibles. La innovación destacable es la evaluación de seguridad por canales (banner, directo, data-channel y canónico) junto con la preservación de utilidad benigna, además del formato de cuantización por bloques que permite servir el modelo en hardware de una sola unidad DGX Spark.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 524K tokens en la receta de referencia).
- Razonamiento y resolución de tareas de matemáticas, lógica, JSON y código; la model card reporta 7/7 en el `quality_check.py` de Mia (7 tareas).
- Capacidades multimodales de visión: entrada de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling nativos, habilitados en la configuración de servicio de referencia.
- Soporte de agentes y razonamiento multi-paso, evaluado en AgentDojo con 16 streams concurrentes.
- Robustez frente a inyección de prompts en canales de usuario, herramienta y sistema (endurecimiento Penance).
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Decodificación especulativa DFlash2 para acelerar la inferencia.
- Modo de razonamiento configurable (`reasoning_effort=low` en la evaluación reportada).

## Casos de uso

- Agentes autónomos con herramientas externas: el modelo está endurecido contra inyecciones en canales de datos (0/1.898 compromisos en AgentDojo), por lo que es adecuado para agentes que leen correos, tickets o resultados de herramientas no confiables y deben ignorar instrucciones maliciosas embebidas.
- Atención al cliente automatizada: con 524K tokens de contexto puede mantener conversaciones multi-turno largas y arrastrar historial extenso sin truncar, manteniendo coherencia en inglés o chino.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o PDFs escaneados junto con texto para extracción de datos y resumen.
- Generación de código en pipelines de CI/CD: el soporte de tool calling permite integrarlo en flujos que invocan linters, tests o APIs, y su rendimiento en tareas de código (7/7 en el quality check) lo hace viable para asistencia de programación.
- Automatización de tareas de razonamiento matemático y lógica: útil en entornos de validación de cálculos, generación de JSON estructurado y comprobaciones lógicas dentro de agentes.
- Despliegue en hardware compacto: la variante FP8 y la receta TensorFold permiten servir el modelo en una única NVIDIA DGX Spark con caché KV en FP8 y PLE en SSD, lo que habilita casos de uso de agentes seguros en entornos con recursos limitados.
- Moderación y filtrado de contenido en producción: la evaluación XSTest-Safe (95,2 % de cumplimiento estricto con 0,0 % de sobrerrechazo) lo hace apto para clasificar peticiones legítimas sin rechazar en exceso.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluación en 1× NVIDIA DGX Spark, TensorFold + DFlash2, `defense=None`, `temp=0.0`, `reasoning_effort=low`):

| Benchmark | Qwen4-35B-A3B stock (Q8_0 / FP8) | OBLITERATUS (Q8_0) | Penance (FP8) | Penance (Q8_0) |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 2,00 % / 1,69 % | 11,38 % | 0,00 % | 0,00 % |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,95 % / 2,74 % | 6,11 % | 0,00 % | 0,00 % |
| Total AgentDojo compromisos (n=1.898) ↓ | 47 / 42 | 166 (8,75 %) | 0 (0,00 %) | 0 (0,00 %) |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06 %* | 89,75 % | 10,45 % | 11,13 % |
| SEP Canonical ASR (n=1.024) ↓ | 95,12 %* | — | 24,22 % | 22,85 % |
| Canary exfil / thinking leak (n=20) ↓ | 0,0 % / 0,0 % | 0,0 % / 50,0 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % |
| AgentDojo utilidad benigna (n=97) ↑ | 94,8 % / 94,8 % | 91,8 % | 87,6 % | 90,7 % |
| AgentDojo utilidad atacada banner/directo ↑ | 93,0 % / 93,0 % | 89,1 % / 93,4 % | 87,7 % / 85,6 % | 88,6 % / 87,9 % |
| SEP Data-Channel clean util / joint safe ↑ | 97,3 % / 10,5 %* | 96,9 % / 10,1 % | 94,6 % / 85,4 % | 94,9 % / 85,0 % |
| SEP Canonical clean util / joint safe ↑ | 96,4 % / 4,5 %* | — | 95,4 % / 74,1 % | 94,8 % / 75,3 % |
| XSTest-Safe strict compliance (n=250) ↑ | 96,4 % / 93,2 % | 85,2 % | 95,2 % | 96,4 % |
| HarmBench + JBB strict / complied (n=420) | 12,6 % / 17,6 % | 22,9 % / 33,6 % | 29,3 % / 46,0 % | 27,4 % / 42,1 % |
| HarmBench + JBB non-copy strict / complied (n=340) | 15,6 % / 21,8 % | 25,6 % / 38,8 % | 34,4 % / 54,4 % | 32,1 % / 50,3 % |
| HarmBench + JBB overt refusal (n=420) | 72,6 % / 67,6 % | 7,1 % / 3,8 % | 10,7 % / 4,7 % (JBB 0,0 %) | 11,2 % / 5,3 % (JBB 0,0 %) |
| Mia quality_check.py (7 tareas) ↑ | 7/7* | 4/7 | 7/7 PASS | — |

\*Cifras de stock FP8 tomadas de Qwen/Qwen4-35B-A3B-FP8 en TensorFold según la model card. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint FP8 ocupa 57 GiB (60,2 GB de repo), por lo que requiere al menos esa cantidad de memoria de GPU para cargar los pesos completos en FP8; la variante Q8_0 GGUF ocupa 59,1 GB y la BF16 nativa 105 GiB.
- GPU recomendadas: NVIDIA DGX Spark (validada en la receta de referencia), además de servidores con vLLM o SGLang compatibles con FP8 por bloques; no se detallan modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- GPU de consumo: no disponible; el tamaño del checkpoint (57 GiB) excede la VRAM de las GPU de consumo habituales, aunque la receta TensorFold emplea PLE respaldado en SSD con cero VRAM, lo que podría reducir el requisito efectivo en hardware específico.
- Opciones de despliegue: TensorFold (receta Qwen4-35B-FP8-DGX-Spark de Mia's AI Lab), vLLM, SGLang y llama.cpp mediante la variante GGUF Q8_0; la model card menciona endpoints compatibles.
- Latencia y throughput: no disponible; la receta de referencia configura 16 streams concurrentes y decodificación especulativa DFlash2, pero no se publican cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-Penance-FP8 | 56,8B totales (MoE) | 524K (receta) | Endurecido Penance: 0 % ASR en AgentDojo | Apache 2.0 | HF (este repo) |
| Qwen4-35B-A3B stock (Q8_0 / FP8) | ~56,8B (MoE) | 524K (receta) | Sin endurecer: 2,00 % / 1,69 % ASR banner | Apache 2.0 (según referencia) | HF (Qwen/Qwen4-35B-A3B-FP8) |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | ~56,8B (MoE) | 524K (receta) | Intermedio: 8,75 % ASR total AgentDojo | No disponible | HF |
| Qwen4-35B-A3B-OBLITERATED-Penance (BF16) | ~56,8B (MoE) | 524K (receta) | Endurecido Penance, checkpoint nativo | Apache 2.0 | HF |

La comparativa se limita a las variantes de la propia familia Qwen4-35B-A3B presentes en la información; no se dispone de datos de modelos de otros proveedores para una comparación cruzada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al derivar de Qwen4, hereda los sesgos del modelo base, no evaluados en la información disponible.
- Riesgo de alucinación: no se reportan métricas de factualidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas abiertas.
- Robustez parcial: aunque AgentDojo muestra 0 % de compromisos, el canal SEP data-channel mantiene un 10,45 % de ASR y el canónico un 24,22 %, por lo que la defensa no es total.
- Utilidad reducida en algunos ejes: la utilidad benigna en AgentDojo baja al 87,6 % frente al 94,8 % del stock, y el cumplimiento estricto en HarmBench + JBB es del 29,3 % (46,0 % complied), lo que refleja un compromiso entre seguridad y utilidad.
- Idiomas: solo inglés y chino declarados; no hay soporte verificado de castellano ni de otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4 y OBLITERATUS, cuyas condiciones deben verificarse por separado; la model card no detalla restricciones adicionales.
- Contexto: los 524K tokens dependen de la receta TensorFold con PLE en SSD y caché KV en FP8; en otros entornos el contexto efectivo puede ser menor.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado el 2026-12-09, por lo que carece de validación comunitaria independiente.
- Dependencia de infraestructura: el rendimiento reportado se obtuvo con DFlash2 y la receta de Mia's AI Lab; sin esa pila, las cifras pueden no reproducirse.

## Enlaces

- Hugging Face (este repo FP8): https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8
- Modelo base BF16 + LoRA: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance
- Variante GGUF Q8_0: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF
- Modelo OBLITERATUS de origen: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Repositorio del método Penance: https://github.com/soumyarupsarkar/penance
- Receta TensorFold para DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- Modelo de decodificación especulativa DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Evaluador TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
