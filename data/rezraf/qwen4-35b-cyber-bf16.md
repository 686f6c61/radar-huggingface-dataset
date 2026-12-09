# rezraf/qwen4-35b-cyber-bf16

## Resumen

Qwen4-35B-A3B-Cyber es un ajuste fino (fine-tune) multimodal orientado a ciberseguridad, seguridad de aplicaciones (AppSec) y Blue Team, desarrollado por el usuario rezraf sobre el modelo base `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF`, a su vez derivado de `Qwen/Qwen4-35B-A3B`. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con una torre de visión completa, una tabla PLE/Engram de n-gramas de 20B y una cabeza MTP (multi-token prediction) preservadas byte a byte. Se distribuye en precisión BF16 mediante safetensors y está pensado para tareas de razonamiento ofensivo/defensivo, generación de reglas YARA y Sigma, corrección de vulnerabilidades CVE/CWE y codificación segura.

El interés del modelo radica en su receta de entrenamiento en tres etapas (SFT de ciberseguridad, SFT de razonamiento élite y RL con recompensas verificables mediante GRPO/RLVR) y en la fusión en espacio de pesos (LoRA soup) que combina las etapas B y C con pesos 0.45/0.55. Según la model card, esta receta produce mejoras medibles en benchmarks de seguridad mantenidos fuera del entrenamiento, con incrementos de hasta +50 puntos porcentuales en pruebas ejecutables de AppSec en Python y reglas YARA.

Con 56.823.261.843 parámetros totales según los safetensors y un repositorio de 113,7 GB, el modelo está claramente orientado a despliegues con hardware de gama alta. La licencia del ajuste es MIT, mientras que los pesos del modelo base mantienen su aviso Apache 2.0 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de visión, tabla PLE/Engram de n-gramas y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (el nombre del modelo sugiere 35B totales / 3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos distribuidos en bf16); no se detallan otras cuantizaciones en el repo |
| Idiomas soportados | no disponible (los benchmarks son en inglés) |
| Licencia | MIT para el ajuste; Apache 2.0 para los pesos base |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal que hereda del Qwen4-35B-A3B la torre de visión, la tabla PLE/Engram de n-gramas de 20B y la cabeza MTP, todas preservadas byte a byte durante el ajuste. El entrenamiento se organizó en tres etapas: (A) LoRA en BF16 puro con rango 32 sobre 250 proyecciones lineales en las 40 capas, centrada en SFT de ciberseguridad, remediación CVE/CWE, codificación segura y AppSec; (B) SFT de razonamiento élite combinando datos de razonamiento en ciberseguridad, `nvidia/OpenCodeReasoning`, `open-r1/OpenR1-Math-220k` y tool-use nativo de OpenAI; y (C) RL con recompensas verificables (GRPO/RLVR) sobre suites de aserciones en Python AppSec, reglas Blue Team con `yara-python` y preguntas de opción múltiple de SecBench en inglés estrictamente disjuntas del conjunto de entrenamiento.

La innovación técnica principal es la fusión en espacio de pesos tipo LoRA soup, con una combinación lineal de 0.45 × etapa B + 0.55 × etapa C, que se materializa como una concatenación exacta de rango 64 fusionada en safetensors BF16. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo DPO u otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto y razonamiento especializado en ciberseguridad, AppSec y Blue Team.
- Generación y validación de reglas YARA y Sigma para detección y respuesta.
- Razonamiento sobre vulnerabilidades CVE/CWE y propuestas de remediación.
- Codificación segura y revisión de código con orientación a AppSec.
- Razonamiento matemático, apoyado en datos tipo OpenR1-Math.
- Tool calling / function calling nativo (tool-use estilo OpenAI).
- Capacidades multimodales de imagen a texto gracias a la torre de visión preservada.
- Razonamiento multi-paso y uso en agentes (por la combinación de tool-use y SFT de razonamiento).
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).

## Casos de uso

- Auditoría de código en pipelines CI/CD: el modelo puede revisar diffs y sugerir parches para CWE concretas, integrándose como paso de análisis estático asistido por LLM en GitHub Actions o GitLab CI.
- Generación de reglas de detección: creación y validación automática de reglas YARA y Sigma para equipos Blue Team, con verificación ejecutable mediante `yara-python` antes de desplegarlas en el SIEM.
- Triaje de alertas de seguridad: análisis multi-turno de alertas y logs para clasificar severidad y proponer pasos de respuesta, aprovechando el razonamiento multi-paso y el tool calling para consultar fuentes externas.
- Asistente de remediación de vulnerabilidades: dado un CVE, el modelo puede explicar el impacto, localizar el patrón vulnerable en el código y proponer un parche con pruebas de aserción en Python.
- Formación y concienciación: generación de escenarios de ataque/defensa y explicaciones técnicas para entrenamiento de equipos de seguridad.
- Automatización de análisis de imágenes: al conservar la torre de visión, puede procesar capturas de paneles, diagramas de red o interfaces para extraer información relevante en investigaciones.
- Soporte a tareas de codificación general con sesgo de seguridad: generación de código en Python y otros lenguajes con énfasis en prácticas seguras y manejo de entradas no confiables.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación antes/después del ajuste):

| Benchmark | Base BF16 | Cyber BF16 (LoRA Soup) | Ganancia |
|---|---|---|---|
| SecBench EN (200 MCQs held-out) | 56,5 % (113/200) | 72,5 % (145/200) | +16,0 % |
| Python AppSec ejecutable (`assert` pass@1) | 33,3 % (4/12) | 83,3 % (10/12) | +50,0 % (2,5x) |
| YARA Blue Team ejecutable (`yara-python` pass@1) | 50,0 % (2/4) | 100,0 % (4/4) | +50,0 % (2,0x) |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 4 × A100 80 GB o 2 × H100 80 GB para un despliegue cómodo.
- GPU recomendadas: H100 80 GB, A100 80 GB, H200; en configuraciones multi-GPU con tensor parallelism.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; requeriría cuantización a 4-8 bits y particionado, no documentado en el repo.
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM o TGI para servido con tensor parallelism; llama.cpp/Ollama requerirían conversión a GGUF no incluida en este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber (este) | 56,8B totales (activos no disponible) | no disponible | Ciberseguridad multimodal + MoE | MIT (ajuste) / Apache 2.0 (base) | Hugging Face, safetensors BF16 |
| Qwen4-35B-A3B (base) | 35B clase A3B (no confirmado) | no disponible | Generalista multimodal MoE | Apache 2.0 | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | no disponible | no disponible | Base sin censura en GGUF | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparaciones con otros fine-tunes de ciberseguridad de tamaño similar; los datos de rendimiento relativo se limitan a la comparación base vs. ajustado de la propia model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste especializado en seguridad, puede sobrerrepresentar perspectivas ofensivas o defensivas según el prompt.
- Riesgo de alucinación: relevante en la generación de reglas YARA/Sigma y parches de código; se recomienda validación ejecutable antes de producción.
- Los benchmarks publicados son de tamaño reducido (12 y 4 casos ejecutables), por lo que las ganancias porcentuales tienen alta varianza y deben interpretarse con cautela.
- Contexto e idiomas: no se documentan la longitud de contexto ni los idiomas soportados; los benchmarks son exclusivamente en inglés.
- Licencia: el ajuste es MIT, pero los pesos base conservan Apache 2.0; es necesario cumplir ambas condiciones en uso comercial y redistribución.
- El modelo deriva de una base "uncensored", lo que puede implicar menor alineación de seguridad en dominios ajenos a la ciberseguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- El nombre del modelo sugiere 35B totales / 3B activos, pero los safetensors reportan 56,8B parámetros totales; conviene verificar la configuración MoE antes de dimensionar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/rezraf/qwen4-35b-cyber-bf16
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de razonamiento de código: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset matemático: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
