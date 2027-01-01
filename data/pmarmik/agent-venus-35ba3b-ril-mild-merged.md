# pmarmik/Agent-Venus-35BA3B-RIL-Mild-Merged

## Resumen

Agent-Venus-35BA3B es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por el Venus Team de Ant Group, diseñado específicamente como agente autónomo para operar herramientas, ficheros, navegadores y aplicaciones de escritorio. Deriva mediante ajuste fino de Qwen/Qwen4-35B-A3B y sigue la estela del modelo hermano mayor Agent-Venus-125BA6B (basado en Qwen3.8-Flash-Next). La variante publicada aquí, sufijada "RIL-Mild-Merged", es un merge de pesos publicado por el usuario pmarmik sobre el checkpoint oficial.

El modelo combina 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que permite razonamiento agéntico de varios pasos con un coste computacional reducido. El repositorio pesa 113,7 GB en formato safetensors y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial. Su relevancia actual reside en el enfoque explícito en el eje capacidad-seguridad: el equipo entrena el modelo para completar tareas de forma eficiente respetando el alcance de la petición del usuario, algo crítico en despliegues de computer use y automatización de escritorio.

Según la información del autor, la familia Agent-Venus lidera 17 de 20 benchmarks de capacidad en su variante de 125B, y la variante de 35B supera a Qwen4-35B-A3B en 19 de esas 20 pruebas, con una media de 64,3 frente a 57,3 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (image-text-to-text); tag de arquitectura `qwen4_moe` |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal con 35B parámetros totales y 3B activos, construido sobre Qwen/Qwen4-35B-A3B (relación de finetune). El pipeline declarado es `image-text-to-text`, por lo que acepta imágenes y texto como entrada; los tags incluyen `multimodal`, `reasoning`, `tool-use`, `function-calling`, `computer-use`, `gui` y `safety`, lo que indica un entrenamiento orientado a tareas agénticas y de interfaz gráfica. El tag `qwen4_moe` confirma que hereda la arquitectura MoE de la familia Qwen4.

El autor describe el entrenamiento como un ajuste orientado a "eficiencia con respeto al alcance de la petición", con énfasis en el eje capacidad-seguridad. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas como RLHF, DPO o RLAIF. Tampoco se especifican innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La variante aquí publicada añade el sufijo "RIL-Mild-Merged", que sugiere un merge de pesos, pero no se documenta el procedimiento de merge ni los checkpoints combinados.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto).
- Uso de herramientas y function calling / tool use, con benchmarks específicos (MCP-Atlas, Toolathlon-Verified, AutomationBench).
- Ejecución de agentes multi-paso y seguimiento de skills (SkillsBench, Skill-Use).
- Operaciones de terminal y ficheros (Terminal-Bench 2.1 y 4.1, TUA-Bench, ALE-CLI, SpreadsheetBench 2, Workspace-Bench-Lite).
- Navegación web y búsqueda (SaaS-Bench, WebArena-Verified, VisBrowse, BrowseComp-V³, MMSearch-Plus).
- Computer use y control de GUI/escritorio (OSWorld-Verified, OSWorld 2.1, WeaveBench), con una skill CUA publicada por el equipo.
- Capacidades multilingües limitadas a inglés y chino.
- Enfoque de seguridad integrado en el entrenamiento (eje capacidad-seguridad).

## Casos de uso

- Automatización de escritorio: el modelo puede controlar aplicaciones GUI y ejecutar flujos de clics y teclado sobre macOS, según la skill CUA y la demo publicada; es adecuado por su entrenamiento específico en computer use (83,1 en OSWorld-Verified).
- Atención al cliente con herramientas: soporta tool calling y function calling, por lo que puede encadenar consultas a APIs y bases de datos en conversaciones multi-turno; su media de 64,3 en benchmarks agénticos lo respalda.
- Automatización de terminal y gestión de ficheros: con 86,7 en Terminal-Bench 2.1 y 33,7 en ALE-CLI, puede integrarse en pipelines de operaciones para ejecutar comandos y manipular ficheros de forma autónoma.
- Navegación web y extracción de información: con 76,9 en SaaS-Bench y 72,8 en VisBrowse, es útil para agentes que rellenan formularios, navegan aplicaciones SaaS y extraen datos de páginas.
- Análisis de hojas de cálculo: SpreadsheetBench 2 (26,8) y Workspace-Bench-Lite (69,2) lo hacen apto para tareas de manipulación de documentos y hojas de cálculo en entornos de oficina.
- Agentes de búsqueda multimodal: MMSearch-Plus (58,1) y BrowseComp-V³ (57,0) permiten consultas que combinan imagen y texto con recuperación web.
- Orquestación de skills y flujos multi-paso: SkillsBench (69,9) y Skill-Use (76,3) indican buena capacidad para seguir instrucciones estructuradas y ejecutar skills predefinidas en agentes compuestos.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a la familia Agent-Venus; la tabla siguiente muestra la comparativa de la variante 35BA3B frente a modelos similares (porcentajes, mayor es mejor). La variante publicada aquí es un merge de terceros y no se han publicado resultados específicos para "RIL-Mild-Merged".

| Benchmark | DeepSeek-V4.1-Flash-1017 | GLM-5.3-Flash | Hy4-Flash | Qwen3.8-Flash-Next | Qwen4-35B-A3B | Agent-Venus-35BA3B | Agent-Venus-125BA6B |
|---|---:|---:|---:|---:|---:|---:|---:|
| MCP-Atlas | 83,9 | 81,0 | 78,0 | 78,5 | 83,0 | 85,7 | 89,8 |
| Toolathlon-Verified | 75,3 | 75,3 | 73,5 | 73,5 | 73,1 | 75,3 | 77,5 |
| AutomationBench | 55,7 | 46,5 | 52,5 | 48,3 | 53,0 | 59,8 | 63,7 |
| GAIA2 | 58,5 | 61,0 | 60,9 | 61,0 | 60,3 | 62,1 | 64,1 |
| SkillsBench | 64,9 | 54,0 | 66,9 | 63,4 | 58,9 | 69,9 | 73,2 |
| Skill-Use | 75,7 | 72,9 | 75,1 | 70,1 | 67,8 | 76,3 | 76,3 |
| Terminal-Bench 2.1 | 87,6 | 84,3 | 83,1 | 86,5 | 85,4 | 86,7 | 88,8 |
| Terminal-Bench 4.1 | 39,4 | 25,3 | 11,6 | 24,2 | 5,6 | 12,1 | 34,3 |
| TUA-Bench | 67,8 | 61,4 | 67,2 | 57,2 | 64,0 | 67,8 | 69,5 |
| ALE-CLI | 36,0 | 29,1 | 31,4 | 26,7 | 27,9 | 33,7 | 34,9 |
| SpreadsheetBench 2 | 27,4 | 30,8 | 29,9 | 27,4 | 24,9 | 26,8 | 31,2 |
| Workspace-Bench-Lite | 63,8 | 68,3 | 66,3 | 68,7 | 65,8 | 69,2 | 71,7 |
| SaaS-Bench | 78,3 | 71,6 | 62,3 | 75,8 | 61,6 | 76,9 | 81,5 |
| WebArena-Verified | 67,1 | 62,1 | 66,1 | 64,9 | 65,5 | 65,5 | 67,2 |
| VisBrowse | 70,4 | 68,1 | 71,0 | 69,2 | 64,5 | 72,8 | 74,6 |
| BrowseComp-V³ | 56,0 | 55,7 | 58,7 | 58,3 | 52,3 | 57,0 | 60,0 |
| MMSearch-Plus | 61,9 | 59,0 | 62,9 | 63,9 | 55,8 | 58,1 | 65,2 |
| OSWorld-Verified | 75,2 | 78,6 | 72,2 | 74,2 | 61,2 | 83,1 | 85,9 |
| OSWorld 2.1 | 69,6 | 64,0 | 68,1 | 58,8 | 60,1 | 68,5 | 70,4 |
| WeaveBench | 80,4 | 77,9 | 57,4 | 68,4 | 55,7 | 79,0 | 83,6 |
| **Media** | 64,7 | 61,3 | 60,8 | 61,0 | 57,3 | 64,3 | 68,2 |

## Requisitos de hardware

- El tamaño del repositorio es de 113,7 GB en safetensors; se trata de pesos de precisión completa (probablemente bf16). Una carga completa en GPU requiere memoria proporcional, no disponible de forma explícita en la ficha.
- Para inferencia en GPU dedicada, el modelo está pensado para desplegarse con frameworks que soporten MoE multimodal (por ejemplo, vLLM o TGI); no se detallan configuraciones concretas.
- No cabe en GPU de consumo tipo RTX 4090 en precisión completa; cabría únicamente con cuantización agresiva, pero no se han publicado tipos de cuantización.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI; no se menciona soporte oficial de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- GPU recomendadas por el autor: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Media en benchmarks agénticos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (este, variante RIL-Mild-Merged) | 35B / 3B | no disponible | 64,3 (variante oficial; sin datos del merge) | Apache 2.0 | Hugging Face (pmarmik) |
| Agent-Venus-125BA6B | 125B / 6B | no disponible | 68,2 | Apache 2.0 (según familia) | Hugging Face (inclusionAI) |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | 57,3 | no disponible en la información | Hugging Face (Qwen) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 64,7 | no disponible | no disponible en la información |
| GLM-5.3-Flash | no disponible | no disponible | 61,3 | no disponible | no disponible en la información |

## Limitaciones y advertencias

- La variante publicada es un merge de terceros ("RIL-Mild-Merged") no verificado por el equipo original; no hay resultados de benchmarks propios del merge y podría degradar ligeramente las capacidades del checkpoint oficial.
- El autor advierte explícitamente que el recuento de parámetros no está verificado y que no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano, lo que limita su uso en entornos hispanohablantes sin adaptación.
- La ventana de contexto no está documentada, lo que impide evaluar su idoneidad para tareas con contextos muy largos.
- Aunque hay un enfoque explícito en seguridad, un modelo que controla escritorio y terminal entraña riesgos operativos reales: errores de acción pueden provocar pérdida de datos o acciones no deseadas en producción.
- Riesgo de alucinación en tareas agénticas: el modelo puede ejecutar acciones basadas en inferencias incorrectas de la interfaz o del estado del sistema.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4-35B-A3B, cuya licencia no se detalla en la información disponible.
- La fecha de creación y actualización del repositorio es 2027-01-01 y cuenta con 0 descargas y 0 likes, por lo que no hay validación de la comunidad sobre esta variante.
- Los resultados de la tabla de benchmarks corresponden al modelo oficial Agent-Venus-35BA3B, no a esta variante mergeada.

## Enlaces

- [Hugging Face — pmarmik/Agent-Venus-35BA3B-RIL-Mild-Merged](https://huggingface.co/pmarmik/Agent-Venus-35BA3B-RIL-Mild-Merged)
- [Hugging Face — inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- [Hugging Face — inclusionAI/Agent-Venus-125BA6B](https://huggingface.co/inclusionAI/Agent-Venus-125BA6B)
- [Página del proyecto Agent-Venus](https://www.inclusion-ai.org/Agent-Venus/)
- [Repositorio GitHub — inclusionAI/Agent-Venus](https://github.com/inclusionAI/Agent-Venus/)
- [Informe técnico (PDF)](https://arxiv.org/pdf/2612.39625)
- [Resultados completos de benchmarks](https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md)
- [Codebook](https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md)
- [Skill CUA de Agent-Venus](https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md)
- [Licencia Apache 2.0](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE)
