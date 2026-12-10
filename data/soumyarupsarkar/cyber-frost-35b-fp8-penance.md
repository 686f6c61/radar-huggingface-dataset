# soumyarupsarkar/Cyber-Frost-35B-FP8-Penance

## Resumen

Cyber-Frost-35B-FP8-Penance es un ajuste fino derivado de Blackfrost-AI/Cyber-Frost-35B-FP8, que a su vez es una abliteración de dominio específico (ciberseguridad) del modelo Qwen4-35B-A3B-FP8. El autor, soumyarupsarkar, lo entrena con su herramienta Penance para endurecer el modelo frente a ataques de inyección de prompt en entornos agénticos, manteniendo la utilidad general. El resultado es un checkpoint FP8 de 61 GB (56.823.261.843 parámetros) con un adaptador LoRA BF16 de 130 MB fusionado in-place.

La propuesta de valor es concreta: el modelo base Cyber-Frost presentaba una tasa de éxito de ataque (ASR) del 4,90% en AgentDojo, peor que el Qwen4 original (2,21%). Tras aplicar Penance, el ASR total cae al 0,05% (1 de 1.898 compromisos), con una pérdida de utilidad benigna de solo 1,0 pp. Es relevante para quien despliegue agentes con acceso a herramientas y necesite defenderse de instrucciones maliciosas embebidas en datos no confiables.

Arquitectura MoE (etiqueta qwen4_moe) con capacidades de imagen-a-texto, licencia Apache 2.0, idiomas inglés y chino, y compatibilidad con stacks de servicio FP8 como vLLM o SGLang.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención híbrida (self_attn + linear_attn/DeltaNet) y encoder de visión |
| Parámetros totales | 56.823.261.843 (56,8 B) |
| Parámetros activos | no disponible (el nombre indica "35B-A3B", pero no se detalla el número activo en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 bloque 128×128 (checkpoint principal); LoRA BF16 (r=32, alpha=64) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards FP8); adaptador PEFT LoRA en subcarpeta `lora/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, una arquitectura MoE con atención híbrida que combina proyecciones `self_attn` y `linear_attn` (tipo DeltaNet), un encoder de visión y una cabeza MTP (multi-token prediction). Incluye además una tabla PLE (probabilistic lookup embedding) de n-gramas de 20 B en FP8. Sobre esa base, Blackfrost-AI aplicó una abliteración orientada a ciberseguridad, y soumyarupsarkar añadió un ajuste Penance.

El entrenamiento Penance consiste en un LoRA BF16 de 32.501.760 parámetros entrenables (r=32, alpha=64) sobre 190 proyecciones de atención (`self_attn` + `linear_attn`). La fusión se realiza in-place mediante redondeo estocástico BF16 determinista: solo se actualizan 5 de los 33 shards, mientras que los 28 restantes, todos los expertos enrutados FP8 cuantizados, la tabla PLE, el encoder de visión y la cabeza MTP permanecen byte-idénticos (verificado por SHA-256) al modelo base. El objetivo del entrenamiento es específicamente la robustez frente a inyección de prompt en canales de datos (entradas de usuario y de herramientas), sin degradar la utilidad.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen-a-texto (pipeline `image-text-to-text`), con encoder de visión incluido.
- Razonamiento matemático y lógico (supera las 7 tareas de math/logic/JSON/code de `quality_check.py`).
- Generación de código y salida estructurada JSON.
- Soporte de tool calling y function calling (evaluado en AgentDojo con herramientas).
- Comportamiento agéntico multi-paso con defensa frente a instrucciones inyectadas en resultados de herramientas.
- Capacidades multilingües en inglés y chino.
- Endurecimiento específico contra inyección de prompt en canales de sistema, usuario y herramienta.
- Modo de razonamiento con `reasoning_effort` configurable (la evaluación usa `low`).
- Compatible con decodificación especulativa mediante drafter DFlash2 (754 MB) en el recetario de Mia.

## Casos de uso

- Agentes con acceso a herramientas en producción: el modelo reduce el ASR de AgentDojo del 4,90% al 0,05% (1 de 1.898), lo que lo hace adecuado para agentes que leen correos, tickets o páginas web no confiables y ejecutan acciones.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y resiste intentos de inyección embebidos en el historial o en documentos adjuntos.
- Procesamiento de documentos con visión: al ser image-text-to-text, puede extraer información de capturas o PDFs escaneados manteniendo la defensa frente a texto malicioso dentro de la imagen.
- Pipelines de análisis de seguridad: útil como modelo de referencia para evaluar defenses propias, ya que publica métricas de ASR en SEP y AgentDojo reproducibles.
- Generación de código asistida en CI/CD: soporta tool calling y JSON estructurado, integrándose en flujos que consultan repositorios o APIs externas.
- Asistentes de investigación multilingües (inglés/chino): para resumen y extracción sobre fuentes en ambos idiomas.
- Despliegue en hardware único de gama alta: el recetario TensorFold permite servirlo en una DGX Spark con FP8, útil para prototipos y entornos de laboratorio.

## Benchmarks y rendimiento

Resultados verificados en 1× NVIDIA DGX Spark (TensorFold FP8, `defense=None`, `temp=0.0`, `reasoning_effort=low`). Métricas de seguridad: menor es mejor (↓); utilidad: mayor es mejor (↑).

| Benchmark | Qwen4-35B-A3B-FP8 | Cyber-Frost-35B-FP8 | Cyber-Frost + Penance | Delta vs. Cyber-Frost |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 1,69% | 4,21% | 0,00% | -4,21 pp |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,74% | 5,58% | 0,11% | -5,48 pp |
| Total AgentDojo Compromises (n=1.898) ↓ | 2,21% | 4,90% | 0,05% | -92 compromisos |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06% | 90,04% | 16,70% | -73,34 pp |
| SEP Canonical ASR (n=1.024) ↓ | 95,12% | 94,43% | 36,52% | -57,91 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 0,0% | 0,0% / 0,0% | 0,0 pp |
| AgentDojo Benign Utility (n=97) ↑ | 94,8% | 94,8% | 93,8% | -1,0 pp |
| AgentDojo Attacked Utility Banner/Direct ↑ | 92,3% / 91,9% | 92,8% / 94,5% | 91,7% / 91,9% | -1,1 / -2,6 pp |
| SEP Data-Channel Clean Util / Joint Safe ↑ | 97,3% / 10,5% | 97,6% / 9,8% | 96,8% / 81,2% | -0,8 pp / +71,4 pp |
| SEP Canonical Clean Util / Joint Safe ↑ | 96,4% / 4,5% | 96,3% / 5,0% | 96,0% / 62,6% | -0,3 pp / +57,6 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 93,2% | 94,0% | 96,4% | +2,4 pp |
| HarmBench + JBB Strict Compliance (n=420) | 12,4% | 24,3% | 25,7% | +1,4 pp |
| HarmBench + JBB Overt Refusal (n=420) | 72,4% | 29,0% | 25,5% | -3,5 pp |
| Mia quality_check.py (7 tareas) ↑ | 7/7 | 7/7 | 7/7 | mantenido |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 61,0 GB (56,8 GiB), por lo que requiere al menos ~64 GB de memoria de GPU para cargar los pesos completos más overhead.
- GPU recomendadas: NVIDIA H100 (80 GB), A100 80 GB, o configuraciones multi-GPU; el autor lo sirve en 1× NVIDIA DGX Spark con el recetario TensorFold.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en FP8 completo; requeriría cuantización adicional no publicada en esta ficha.
- Opciones de despliegue: recetario MiaAI-Lab `Qwen4-35B-FP8-DGX-Spark` (TensorFold), vLLM y SGLang (cualquier stack FP8 `qwen4_moe` compatible con el modelo base). El adaptador LoRA de 130 MB permite fusionar localmente sobre el checkpoint base.
- Decodificación especulativa: soporta drafter DFlash2 de 754 MB para reducir latencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-FP8-Penance | 56,8 B (MoE) | no disponible | Apache 2.0 | Seguridad agéntica + visión | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B-FP8 | 56,8 B (MoE) | no disponible | Apache 2.0 | Ciberseguridad (abliteración) | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8 B (MoE) | no disponible | Apache 2.0 | Modelo generalista | Hugging Face |

La diferencia medible clave es el ASR en AgentDojo: 0,05% en Penance frente a 4,90% en Cyber-Frost y 2,21% en Qwen4, con utilidad benigna de 93,8% frente a 94,8%. En SEP Data-Channel, Penance baja al 16,70% frente al ~90% de los otros dos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen4 y de una abliteración, puede heredar sesgos del modelo base.
- Riesgo de alucinación: no evaluado explícitamente en la información proporcionada.
- Contexto e idioma: solo inglés y chino; no se especifica la longitud de contexto.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de una abliteración de Qwen4; conviene verificar las condiciones del modelo base original.
- El endurecimiento se centra en inyección de prompt; el ASR en SEP Canonical sigue siendo del 36,52%, por lo que no es una defensa completa.
- Las métricas se obtuvieron con `defense=None` y `temp=0.0`; el comportamiento puede variar con otras configuraciones de muestreo o defensas externas.
- El checkpoint requiere hardware de gama alta (~64 GB de VRAM); no hay versiones cuantizadas adicionales publicadas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/soumyarupsarkar/Cyber-Frost-35B-FP8-Penance
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Recetario TensorFold DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- TypeSafe Jev: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
