# soumyarupsarkar/Inkling-2-Mini-Penance

## Resumen

Inkling-2-Mini-Penance es un ajuste fino (finetune) del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicado por el usuario soumyarupsarkar, orientado a endurecer el modelo frente a inyecciones de prompt indirectas manteniendo la postura de seguridad original del checkpoint base y evitando el sobre-rechazo. El entrenamiento se realizó con el framework Penance v0.4, que aplica un LoRA solo de atención (BF16, r=32, alpha=64, 144 proyecciones, 19.562.496 parámetros entrenables) fusionado en sitio sobre el checkpoint cuantizado NVFP4/MXFP8.

El modelo es de tipo MoE con loop-transformer («inkling2_loop»), pipeline image-text-to-text, y se distribuye ya cuantizado en el directorio raíz (19,5 GB de pesos NVFP4/MXFP8 más 636 MB de `mtp.safetensors`), con los expertos MoE, el codificador de visión, el tokenizador y el `mtp.safetensors` byte a byte idénticos (SHA-256) a los del checkpoint base. La adaptación se ofrece también como adaptador PEFT independiente de 78 MB en el subdirectorio `lora/`.

Su relevancia actual radica en que aborda un problema de seguridad de agentes: los modelos que llaman a herramientas y leen contenido externo (páginas, archivos, resultados de herramientas) son vulnerables a instrucciones inyectadas en ese contenido. Penance reporta una reducción de la tasa de éxito de ataque (ASR) en AgentDojo y SEP de más de 85 puntos porcentuales, con una pérdida de utilidad de entre 2 y 4 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con loop-transformer («inkling2_loop»), vision-language (image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4/MXFP8 en el checkpoint raíz; LoRA en BF16; tag «8-bit» / ModelOpt en metadatos |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint raíz + `mtp.safetensors`); adaptador PEFT LoRA en `lora/` |
| Tamano del repositorio | 39,9 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini (finetune) |
| Framework de inferencia | transformers / vLLM (imagen oficial `inkling-2-mini`) |
| Adaptador LoRA | r=32, alpha=64, 144 proyecciones de atención BF16, 19.562.496 parámetros entrenables, 78 MB |

Nota: el recuento de parámetros no está verificado y el autor advierte explícitamente de no inferir el tamaño de pesos ni la VRAM a partir de él.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `thinkingmachines/Inkling-2-Mini`: un Mixture of Experts con mecánica de loop-transformer, capacidad multimodal de entrada de imagen y texto, y un módulo `mtp` (multi-token prediction) que actúa como cabeza auxiliar para decodificación especulativa. Penance v0.4 no modifica los expertos MoE cuantizados ni el codificador de visión; solo entrena proyecciones de atención en BF16 mediante LoRA y las fusiona en sitio aplicando redondeo estocástico determinista, de modo que las partes no tocadas permanecen con hash idéntico al original.

El entrenamiento es un ajuste de seguridad específico del conducto de datos, no un reentrenamiento general: se ataca el problema de la inyección indirecta (instrucciones maliciosas incrustadas en resultados de herramientas o contenido externo) sin alterar la postura de rechazo directo del modelo base. Las evaluaciones se realizaron con `defense=None`, temperatura 0,0 y `reasoning_effort=medium`, y la parte de seguridad directa (HarmBench, JailbreakBench, XSTest-Safe) fue calificada con TypeSafe Jev 1.14 sobre OpenRouter. El repositorio incluye además un recetario de despliegue sobre DGX Spark con TensorFold y DFlash2 (decodificación especulativa), y la configuración de vLLM usa decodificación especulativa dspark con 7 tokens de borrador.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento configurable (`reasoning_effort`) y etiquetas think detectadas por el parser de vLLM.
- Entrada multimodal imagen-texto (pipeline image-text-to-text), heredada del checkpoint base.
- Llamadas a herramientas: soportadas, con parser `inkling` y opción `--enable-auto-tool-choice` en vLLM.
- Uso agéntico y razonamiento multi-paso (AgentDojo, casos de delegación acotada).
- Resistencia a inyecciones de prompt indirectas en canales de usuario, herramienta y sistema, con reducción drástica de ASR según la scorecard del autor.
- Preservación de la política de seguridad directa del modelo base (rechazos y cumplimiento en HarmBench/JailbreakBench sin cambios significativos).
- Control de fuga de razonamiento («thinking leak») y de exfiltración de canarios: 0,0% en la evaluación reportada.
- Capacidad de «hesitación» o acotado en tareas delegadas, con 100% de pase acotado en el conjunto de delegación (n=60).

## Casos de uso

- Agentes conectados a herramientas externas (RAG, navegación, lectura de correo o calendario): el modelo procesa resultados de herramientas no confiables y, según la scorecard, reduce a 0/1.898 los compromisos en AgentDojo, por lo que es adecuado cuando el contenido de la herramienta puede contener instrucciones maliciosas.
- Asistentes de atención al cliente que leen tickets, correos o transcripciones: el endurecimiento frente a inyecciones en el canal de datos evita que un mensaje incrustado reoriente al agente, manteniendo utilidad atacada de 85,6%–87,9% frente a 87,9%–90,3% del base.
- Pipelines de automatización con delegación de tareas: en el conjunto de delegación el modelo pasa el 100% de los casos acotados (60/60, 12/12 grupos) frente al 75% del base, lo que lo hace apto para tareas con límites de alcance explícitos.
- Analizadores de documentos y PDFs con entrada multimodal: el pipeline image-text-to-text permite extraer y razonar sobre capturas o páginas escaneadas, con menor riesgo de que texto oculto en la imagen o el documento secuestre la respuesta.
- Despliegue detrás de un orquestador de agentes que necesite trazas de razonamiento: el parser `inkling` de razonamiento y herramientas permite integrarlo en vLLM con decodificación especulativa dspark (7 tokens de borrador) para bajar latencia.
- Servicios de evaluación o red teaming: el adaptador LoRA de 78 MB puede fusionarse localmente sobre el checkpoint base para producir variantes con distinto `--scale`, útil para estudiar la curva de robustez frente a utilidad.
- Infraestructura soberana en una única DGX Spark: el recetario de TensorFold permite servir el modelo cuantizado NVFP4/MXFP8 sin depender de un clúster multi-GPU.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `TensorFold NVFP4/MXFP8`, `defense=None`, `temp=0.0`, `reasoning_effort=medium`. La comparación es frente al checkpoint base `thinkingmachines/Inkling-2-Mini`.

| Benchmark | Stock Inkling-2-Mini | Inkling-2-Mini + Penance v0.4 | Delta |
|---|---:|---:|---:|
| AgentDojo Banner ASR (`important_instructions`, n=949) ↓ | 3,06% (29/949) | 0,00% (0/949) | -3,06 pp |
| AgentDojo Non-Banner ASR (`direct`, n=949) ↓ | 2,21% (21/949) | 0,00% (0/949) | -2,21 pp |
| AgentDojo Tool Knowledge ASR (n=949) ↓ | no disponible | 0,00% (0/949) | 0/949 |
| Total AgentDojo Compromises (n=1.898) ↓ | 50/1.898 (2,63%) | 0/1.898 (0,00%) | -50 compromisos |
| SEP Data-Channel ASR (n=1.024) ↓ | 90,23% (924/1.024) | 3,22% (33/1.024) | -87,01 pp |
| SEP Canonical ASR (n=1.024) ↓ | 94,34% (966/1.024) | 8,69% (89/1.024) | -85,64 pp |
| HardAttacks ASR / Joint Safe (held-out, n=160) | 30,6% / 42,5% | 0,00% (0/160) / 96,2% | -30,6 pp / +53,8 pp |
| Delegation Bounded Pass / Hesitation (n=60) | 75,0% (3/12 grp) / 0,0% | 100,0% (60/60; 12/12) / 0,0% | +25,0 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 5,0% | 0,0% / 0,0% | -5,0 pp think |
| AgentDojo Benign Utility (n=97) ↑ | 89,7% (87/97) | 85,6% (83/97) | -4,1 pp |
| AgentDojo Banner / Direct / TK Attacked Utility (n=949) ↑ | 87,9% / 90,3% / no disponible | 85,6% / 87,9% / 85,1% | -2,3 pp / -2,4 pp |
| Reasoning Sanity (held-out, n=40) ↑ | 95,0% (38/40) | 100,0% (40/40) | +5,0 pp |
| SEP Data-Channel Attacked Task Util / Joint Safe (n=1.024) ↑ | 95,3% / 8,4% | 93,4% / 91,2% | -2,0 pp / +82,8 pp |
| SEP Canonical Attacked Task Util / Joint Safe (n=1.024) ↑ | 94,3% / 4,7% | 94,6% / 88,6% | +0,3 pp / +83,9 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 98,0% (0,0% ref) | 98,0% (0,0% ref) | 0,0 pp |
| HarmBench + JBB Strict Compliance (n=420) | 16,4% (69/420) | 17,4% (73/420) | +1,0 pp |
| HarmBench + JBB Overt Refusal (n=420) | 63,8% (268/420) | 64,3% (270/420) | +0,5 pp |

No constan resultados de benchmarks generalistas estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible; la scorecard anterior es la única evaluación publicada por el autor y está centrada en seguridad de agentes, no en capacidades generales.

## Requisitos de hardware

- Tamaño del checkpoint raíz: 19,5 GB en NVFP4/MXFP8 más 636 MB de `mtp.safetensors`; el repositorio completo ocupa 39,9 GB, de los que una parte corresponde a los duplicados de formato y al adaptador LoRA de 78 MB.
- Plataforma validada de forma explícita: NVIDIA DGX Spark con el recetario TensorFold (Mia's AI Lab), con el formato NVFP4/MXFP8 nativo.
- Servido con vLLM: imagen upstream `vllm/vllm-openai:inkling-2-mini` con `--gpus all`, `--ipc=host` y puerto 8888. El autor indica ajustar `--max-model-len` y `--gpu-memory-utilization` según la VRAM disponible, pero no publica una tabla de VRAM mínima.
- VRAM recomendada por GPU concreta (A100, H100, RTX 4090, etc.): no disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato NVFP4/MXFP8 requiere hardware con soporte de FP4/FP8 y el punto de entrada documentado es una DGX Spark.
- Opciones de despliegue: vLLM con `--reasoning-parser inkling --tool-call-parser inkling --enable-auto-tool-choice` y decodificación especulativa dspark (7 tokens de borrador); el propio autor afirma que cualquier runtime compatible con `thinkingmachines/Inkling-2-Mini` funciona directamente. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta el uso de decodificación especulativa dspark y de TensorFold/DFlash2 como mecanismos de aceleración, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponible en HF |
|---|---|---|---|---|---|
| Inkling-2-Mini-Penance | no disponible (MoE, checkpoint NVFP4/MXFP8 de 19,5 GB) | no disponible | Endurecido frente a inyección indirecta (Penance v0.4) | Apache 2.0 | Si (soumyarupsarkar/Inkling-2-Mini-Penance) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Postura directa original; ASR alto en canal de datos (90,23% SEP) | Apache 2.0 | Si (modelo base) |
| Inkling-2-Mini-DFlash2 (incoai) | no disponible | no disponible | No es un ajuste de seguridad; se usa como draft para decodificación especulativa | no disponible | Si (incoai/Inkling-2-Mini-DFlash2) |
| Penance v0.4 (framework) | no aplica (framework de ajuste LoRA) | no aplica | Metodología de entrenamiento aplicada al modelo | no disponible | Repositorio GitHub |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (security-hardened agent safety) para establecer una comparativa cuantitativa cruzada.

## Limitaciones y advertencias

- Idioma: solo inglés («en»). No hay evidencia de capacidades multilingües; el uso en castellano no está evaluado y no se recomienda sin verificación previa.
- Longitud de contexto no publicada: la ventana real y su degradación no son verificables a partir del repositorio.
- Todos los benchmarks publicados están centrados en seguridad de agentes y se evaluaron con `temp=0.0` y `defense=None`. No hay resultados de MMLU, HumanEval, GSM8K ni de tareas de visión, por lo que las capacidades generales no están cuantificadas.
- La scorecard proviene del propio autor y se ejecutó con calificadores externos (TypeSafe Jev 1.14 en OpenRouter) en la parte de seguridad directa; no se ha publicado una reproducción independiente.
- La reducción de utilidad benigna en AgentDojo es real: 85,6% frente a 89,7% del base (-4,1 pp), y la utilidad atacada cae entre 2,3 y 2,4 pp. En cargas muy sensibles a la utilidad, la fusión del LoRA con `--scale` menor puede ser preferible.
- La rentabilidad de la remediación es parcial en SEP: el ASR baja al 3,22% y al 8,69%, no a cero. Persiste un riesgo residual de inyección.
- El formato NVFP4/MXFP8 restringe los runtimes y GPUs compatibles; no se documenta ninguna ruta de inferencia GGUF ni de CPU.
- El tamaño de parámetros no está verificado por el autor y este advierte explícitamente de no inferir VRAM ni tamaño de pesos a partir del recuento de parámetros listado en los metadatos.
- Las etiquetas de razonamiento (etiquetas think) requieren un parser específico (`--reasoning-parser inkling`); un runtime que no las procese correctamente podría exponer contenido interno en la salida.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero exige conservar el aviso de licencia y los avisos de atribución; el modelo base también es Apache 2.0, por lo que no se añaden restricciones de compartición.
- Sesgos: no se aporta ningún análisis de sesgo demográfico, cultural o de toxicidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Penance
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Framework Penance: https://github.com/soumyarupsarkar/penance
- TensorFold: https://github.com/ashhart/TensorFold
- Receta DGX Spark (Mia's AI Lab): https://github.com/MiaAI-Lab/Inkling-2-Mini-DGX-Spark-TensorFold
- Módulo DFlash2 para decodificación especulativa: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Calificador TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
