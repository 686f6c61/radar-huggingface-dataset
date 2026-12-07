# RoosterCogburn77/nodehome-nemotron-3.5-lightning-code-patch-r2-ep1

## Resumen

Nodehome Nemotron-3.5-Lightning Code-Patch R2-Ep1 es un ajuste fino (post-entrenamiento) del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por el usuario RoosterCogburn77 (Nodehome) en el marco de la White Circle Halo Competition, pista `ft-nemotron`. El modelo está especializado en reparación de código (code repair / code patching): dado un fragmento de código con errores, genera un parche que lo corrige. Se distribuye como checkpoint fusionado en BF16 con 31.577.940.288 parámetros totales.

El problema que aborda es la corrección automática de código defectuoso con alta precisión y bajo coste de generación. Para ello se aplicó un calentamiento SFT sobre 547 trazas verificadas por ejecución (generadas con `openai/gpt-oss-120b` vía OpenRouter) y dos rondas de DAPO Offline GRPO con recompensa binaria estricta `{0.0, 1.0}`. El resultado es un modelo que mejora notablemente al base en suites de parcheo inéditas y mantiene un rendimiento alto en HumanEvalFix.

Es relevante porque demuestra que el ajuste fino con GRPO offline sobre un modelo híbrido Mamba-Transformer (arquitectura `nemotron_h`) puede multiplicar la tasa de acierto en tareas de reparación de código (de 15,74 % a 41,67 % en `fresh_unseen`) reduciendo además la longitud media de las respuestas (de 13.553 a 1.863 tokens), lo que abarata la inferencia en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (híbrida Mamba-Transformer, según tag `nemotron_h`) |
| Parametros totales | 31.577.940.288 (31,58 B) |
| Parametros activos | no disponible (el nombre del base indica 30B-A3B, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 8k evaluado; configuración de servicio recomendada `--max-model-len 12288`; base evaluado a 16k |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, etiquetada como `nemotron_h`, que corresponde a un diseño híbrido con capas Mamba/SSM y atención Transformer (el comando de servicio incluye `--mamba-ssm-cache-dtype float32`, lo que confirma el componente de estado recurrente). El checkpoint se publica como fusión BF16 completa, con 31,58 B de parámetros totales.

El post-entrenamiento se realizó en Halo 1.3.0 sobre el dataset `nodehome-nemotron-code-patch-v3`: un calentamiento SFT con 547 trazas verificadas por ejecución generadas con `openai/gpt-oss-120b` a través de OpenRouter, seguido de dos rondas de DAPO Offline GRPO con recompensa binaria estricta `{0.0, 1.0}`. El checkpoint publicado es la época 1 (`checkpoint-76`) de un schedule coseno de 2 épocas. La innovación principal es el uso de GRPO offline con recompensa binaria verificada por ejecución, que prioriza parches correctos sobre respuestas largas y reduce drásticamente la mediana de tokens generados.

## Capacidades

- Generación de parches de código (code repair): recibe código defectuoso y produce una corrección verificable.
- Razonamiento de varios pasos orientado a depuración y localización de errores.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento configurable: dispone de variantes Think-ON y Think-OFF (la versión Think-OFF se evaluó a 4k de contexto).
- Integración con vLLM mediante el parser de razonamiento `nemotron_v3`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reparación automática de código en CI/CD: el modelo puede integrarse como paso de "auto-fix" tras fallos de tests, generando parches a partir del código y el error, con una tasa de acierto del 94,97 % en HumanEvalFix y una mediana de solo 564 tokens por parche.
- Asistente de revisión de pull requests: detecta y propone correcciones sobre diffs defectuosos, aprovechando su entrenamiento específico en parcheo y su formato conversacional.
- Migración y actualización de dependencias: reescribe llamadas a APIs obsoletas y corrige incompatibilidades, usando el contexto de 8k-12k para abarcar ficheros completos.
- Generación de parches para vulnerabilidades conocidas: dado un fragmento vulnerable y una descripción del fallo, produce una corrección candidata que luego se valida con tests.
- Servicio de inferencia de bajo coste: gracias a la reducción de la mediana de tokens (1.863 frente a 13.553 del base), es adecuado para despliegues con alta concurrencia y presupuesto de latencia ajustado.
- Formación y evaluación de pipelines de RL: sirve como referencia de GRPO offline con recompensa binaria para experimentos de post-entrenamiento en modelos híbridos Mamba-Transformer.
- Corrección de código en entornos offline o air-gapped: al ser un checkpoint BF16 desplegable con vLLM en una sola GPU (`--tensor-parallel-size 1`), puede ejecutarse sin dependencia de APIs externas.

## Benchmarks y rendimiento

| Suite | Base (8k) | Think-OFF (4k) | SFT-1 (8k) | GRPO R2 Ep1 (8k) | Base@16k (seed 42) |
|---|---:|---:|---:|---:|---:|
| `fresh_unseen` (108) | 15,74 % (75,93 % tr) | 10,19 % | 19,44 % (34,26 % tr) | **41,67 %** (0,93 % tr, med 1.863) | 38,89 % (38,89 % tr, med 13.553) |
| `fresh_seen` (216) | 0,46 % (98,15 % tr) | 0,93 % | 17,13 % (34,72 % tr) | **27,78 %** (1,85 % tr, med 2.651) | 23,61 % (58,33 % tr, med 16.384) |
| `ood_humanevalfix` (159, MIT) | 94,34 % (med 1.859) | 85,53 % | 92,45 % | **94,97 %** (151/159, med 564) | — |

Pruebas pareadas exactas de McNemar: `fresh_unseen` +25,93 pp frente al base (p=0,000008) y +22,22 pp frente a SFT-1 (p=0,000536); `fresh_seen` +27,31 pp frente al base (p<1e-15) y +10,65 pp frente a SFT-1 (p=0,003202); `ood_humanevalfix` +0,63 pp frente al base con respuestas 3,3 veces más cortas y +9,43 pp frente a `base_think_off` (p=0,00149).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos, más caché KV y estado SSM; se recomienda al menos 80 GB para servicio con contexto de 12k.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con tensor parallelism si se necesita mayor contexto.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; sería necesaria cuantización a 4 bits (no publicada en el repo) para aproximarse.
- Despliegue recomendado: vLLM con `--tensor-parallel-size 1 --max-model-len 12288 --mamba-ssm-cache-dtype float32 --reasoning-parser nemotron_v3`.
- Otras opciones de despliegue (llama.cpp, Ollama, TGI): no disponibles o no confirmadas para esta arquitectura híbrida.
- Latencia y throughput: no disponibles; los datos de mediana de tokens (564 en HumanEvalFix, 1.863 en `fresh_unseen`) indican respuestas cortas y por tanto menor coste de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reparación de código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nodehome Nemotron-3.5-Lightning Code-Patch R2-Ep1 | 31,58 B | 8k evaluado / 12k servicio | 94,97 % HumanEvalFix; 41,67 % `fresh_unseen` | no disponible | Hugging Face (0 descargas) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31,58 B (aprox.) | 16k evaluado | 94,34 % HumanEvalFix; 15,74 % `fresh_unseen` | no disponible | Hugging Face (NVIDIA) |
| SFT-1 (etapa intermedia del mismo ajuste) | 31,58 B | 8k | 92,45 % HumanEvalFix; 19,44 % `fresh_unseen` | no disponible | no publicada como checkpoint independiente |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base de NVIDIA antes de desplegar en producción.
- Idiomas no declarados: el soporte multilingüe no está confirmado y el ajuste se centró en código, por lo que el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: aunque la recompensa binaria verificada por ejecución reduce parches incorrectos, el modelo puede generar correcciones plausibles pero no funcionales fuera de las suites evaluadas.
- Sesgo de dominio: el ajuste se realizó sobre 547 trazas y un dataset específico de parcheo, lo que puede limitar la generalización a otros lenguajes de programación o estilos de código no representados.
- Tasa de acierto moderada en `fresh_seen` (27,78 %): el rendimiento en escenarios vistos es bajo en términos absolutos, aunque superior al base.
- Contexto efectivo limitado: evaluado a 8k y con configuración de servicio de 12k; superar ese límite requiere ajustar `--max-model-len` y puede degradar la calidad.
- Modelo de nicho con 0 descargas y 1 like: no hay validación comunitaria independiente de los resultados publicados.
- Requiere hardware de gama alta (≥80 GB VRAM en BF16) y dependencia de la pila vLLM con soporte para `nemotron_h` y `mamba-ssm-cache-dtype`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoosterCogburn77/nodehome-nemotron-3.5-lightning-code-patch-r2-ep1
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/RoosterCogburn77/nodehome-nemotron-code-patch-v3
- Writeup de la competición: https://huggingface.co/spaces/RoosterCogburn77/halo-competition-writeups#ft-nemotron
- Código: https://github.com/Rooster-Cogburn77/halo/tree/ft-nemotron
