# RoosterCogburn77/nodehome-nemotron-3.5-lightning-code-patch-r2-ep1

## Resumen

Nodehome Nemotron-3.5-Lightning Code-Patch R2-Ep1 es un ajuste fino del modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por el usuario RoosterCogburn77 (Nodehome) para la competición White Circle Halo (pista `ft-nemotron`, con pista asociada `openrouter`). El objetivo concreto es la reparación automática de parches de código: dado un fragmento de código con un fallo, el modelo debe generar la corrección. Se trata de un checkpoint BF16 fusionado, no de un modelo entrenado desde cero.

El modelo parte de una arquitectura híbrida Nemotron-H (transformer con capas Mamba/SSM, según se deduce del tag `nemotron_h` y del flag `--mamba-ssm-cache-dtype` en el comando de servicio) con 31.577.940.288 parámetros totales según los safetensors del repositorio. El nombre comercial "30B-A3B" sugiere una variante con aproximadamente 3.000 millones de parámetros activos (MoE), aunque la model card no detalla la configuración de expertos.

La relevancia del checkpoint reside en su proceso de post-entrenamiento: un calentamiento SFT sobre 547 trazas verificadas por ejecución generadas con `openai/gpt-oss-120b` vía OpenRouter, seguido de dos rondas de DAPO Offline GRPO con recompensa binaria estricta {0.0, 1.0}. Los resultados reportados muestran mejoras notables frente al modelo base en conjuntos de parches no vistos, con una reducción drástica de la mediana de tokens de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer híbrido con capas Mamba/SSM; tag `nemotron_h`) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible (la nomenclatura "30B-A3B" sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | 12.288 tokens en el ejemplo de servicio vLLM; el modelo base se evaluó a 8k y 16k |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como `license: other` en Hugging Face) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer híbrido de la familia Nemotron-H que combina capas de atención con capas de espacio de estados (Mamba/SSM). El tag `nemotron_h` y la opción `--mamba-ssm-cache-dtype float32` del comando de vLLM confirman el uso de estado recurrente además de atención. El checkpoint es un merge BF16 del modelo base (revisión `a9904d24bcc1d289a1950fa9d2b978c47cf903b9`).

El post-entrenamiento se realizó en Halo 1.3.0 sobre el dataset `nodehome-nemotron-code-patch-v3`: un calentamiento SFT con 547 trazas verificadas por ejecución, generadas mediante `openai/gpt-oss-120b` a través de OpenRouter, seguido de dos rondas de DAPO Offline GRPO con recompensa binaria estricta {0.0, 1.0}. El checkpoint publicado corresponde a la época 1 (`checkpoint-76`) de un schedule coseno de 2 épocas. La innovación principal es el uso de GRPO offline con verificación de ejecución como señal de recompensa, que según los resultados del autor reduce la verbosidad del razonamiento (mediana de 1.863 tokens en `fresh_unseen` frente a 13.553 del base a 16k) manteniendo o mejorando la precisión.

## Capacidades

- Reparación de parches de código (`code-repair`): genera correcciones para fragmentos con fallos, evaluado sobre `ood_humanevalfix` (159 problemas MIT).
- Generación de texto conversacional (`text-generation`, `conversational`).
- Razonamiento con modo "thinking": la model card menciona el parser `nemotron_v3` y etiquetas de razonamiento (etiquetas think), con una variante "Think-OFF" evaluada.
- Post-entrenamiento con GRPO/DAPO offline: el modelo está optimizado para respuestas verificables binariamente.
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Reparación automática de código en CI/CD: el modelo puede integrarse en pipelines que detecten tests fallidos y generen parches candidatos; su entrenamiento con recompensa binaria verificada por ejecución lo hace adecuado para este bucle de corrección.
- Asistente de revisión de pull requests: dado un diff con errores de sintaxis o lógica, el modelo propone correcciones con una mediana de ~564 tokens en `ood_humanevalfix`, lo que reduce el coste de inferencia frente al base.
- Generación de parches en entornos offline: el checkpoint BF16 permite despliegue con vLLM en infraestructura propia sin dependencia de APIs externas.
- Autocorrección en agentes de código: el modo thinking con parser `nemotron_v3` permite separar razonamiento de respuesta final, útil en bucles de agente que validan el parche generado.
- Evaluación comparativa de estrategias de RL: sirve como referencia para investigar DAPO Offline GRPO frente a SFT en tareas de reparación de código.
- Despliegue en servicio con contexto de 12k: el comando de vLLM documentado (`--max-model-len 12288`) permite procesar archivos de código de tamaño moderado junto con el contexto del fallo.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (porcentajes de éxito):

| Suite | Base (8k) | Think-OFF (4k) | SFT-1 (8k) | GRPO R2 Ep1 (8k) | Base@16k (seed 42) |
|---|---:|---:|---:|---:|---:|
| `fresh_unseen` (108) | 15,74 % | 10,19 % | 19,44 % | **41,67 %** | 38,89 % |
| `fresh_seen` (216) | 0,46 % | 0,93 % | 17,13 % | **27,78 %** | 23,61 % |
| `ood_humanevalfix` (159) | 94,34 % | 85,53 % | 92,45 % | **94,97 %** | — |

Pruebas de significación reportadas: McNemar exacto pareado con `+25,93 pp` frente al base en `fresh_unseen` (p = 0,000008), `+22,22 pp` frente a SFT-1 (p = 0,000536); en `fresh_seen`, `+27,31 pp` frente al base (p < 1e-15) y `+10,65 pp` frente a SFT-1 (p = 0,003202); en `ood_humanevalfix`, `+0,63 pp` frente al base con respuestas 3,3 veces más cortas y `+9,43 pp` frente a `base_think_off` (p = 0,00149).

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 de 31,58B parámetros ocupa aproximadamente 63,2 GB en disco; en BF16 requiere del orden de 63 GB de VRAM solo para pesos, más caché KV/SSM y overhead. Con cuantización a 8 bits se reduciría a ~32 GB y a 4 bits a ~16-18 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16. El comando documentado usa `--tensor-parallel-size 1`, lo que implica que el autor lo sirvió en una GPU con al menos ~70-80 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriría cuantización GGUF/AWQ no publicada.
- Despliegue: vLLM con `--mamba-ssm-cache-dtype float32 --reasoning-parser nemotron_v3`; compatible con transformers y con endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput: no disponibles; la mediana de tokens de salida reportada (564 en `ood_humanevalfix`, 1.863 en `fresh_unseen`) da una idea del coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en code-repair | Licencia |
|---|---|---:|---|---|
| Nodehome Nemotron-3.5-Lightning Code-Patch R2-Ep1 | 31,58B (MoE, ~3B activos según nomenclatura) | 12k en servicio | 94,97 % en `ood_humanevalfix` (autor) | openmdw-1.1 |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31,58B | 8k/16k evaluado | 94,34 % en `ood_humanevalfix` | openmdw-1.1 |
| SFT-1 (etapa intermedia del mismo autor) | 31,58B | 8k | 92,45 % en `ood_humanevalfix` | openmdw-1.1 |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la comparativa se limita a las variantes del propio autor y al base.

## Limitaciones y advertencias

- Modelo de nicho: ajustado específicamente para reparación de parches de código; su rendimiento en otras tareas no está evaluado.
- Riesgo de alucinación: no evaluado explícitamente; el entrenamiento con recompensa binaria verificada por ejecución mitiga parcialmente este riesgo en código, pero no en texto libre.
- Idiomas: no se declaran idiomas soportados; el entrenamiento se realizó sobre trazas en inglés presumiblemente (no confirmado).
- Licencia openmdw-1.1: es necesario revisar los términos en https://openmdw.ai/license/1-1/ antes de uso comercial; la ficha la etiqueta como `license: other`.
- El checkpoint es un merge BF16 de 63,2 GB: requiere hardware de gama alta y no hay cuantizaciones publicadas.
- Los benchmarks son autoinformados por el autor en la model card, con conjuntos de evaluación propios (`fresh_unseen`, `fresh_seen`) no auditados externamente.
- El modelo base es de diciembre de 2026 según las fechas del repositorio; verificar la revisión exacta del base para reproducibilidad.
- La configuración MoE (número de expertos, parámetros activos) no está documentada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/RoosterCogburn77/nodehome-nemotron-3.5-lightning-code-patch-r2-ep1
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset: https://huggingface.co/datasets/RoosterCogburn77/nodehome-nemotron-code-patch-v3
- Writeup de la competición: https://huggingface.co/spaces/RoosterCogburn77/halo-competition-writeups#ft-nemotron
- Código: https://github.com/Rooster-Cogburn77/halo/tree/ft-nemotron
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
