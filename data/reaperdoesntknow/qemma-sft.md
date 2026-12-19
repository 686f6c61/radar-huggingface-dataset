# reaperdoesntknow/Qemma-sft

## Resumen

Qemma-sft es un modelo de lenguaje de tipo híbrido publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC, Research Division) que fusiona a nivel de pesos dos modelos existentes: el cuerpo MLP de Gemma-3 (1B) de Google y la atención/cabeza de Qwen-3 (0.6B) de Alibaba. La fusión se realiza sin adaptadores, proyectando y alineando las dimensiones ocultas a las de Gemma, y el resultado se somete después a un ajuste supervisado (SFT) orientado a razonamiento paso a paso.

El modelo emplea la arquitectura de Gemma-3 como columna vertebral (26 capas, dimensión oculta 1152, MLP de 6912) con atención de estilo Qwen reorganizada en 4 cabezas de 256 dimensiones, y conserva el tokenizador y la plantilla de chat de Gemma-3. Su relevancia es fundamentalmente experimental: demuestra que es posible combinar componentes de dos familias de modelos distintos a nivel de pesos y aplicarles SFT posterior, todo ello con un coste de entrenamiento muy reducido (alrededor de 1152 pasos en total).

El modelo se distribuye bajo licencia OSL-3.0, está orientado a inglés, y su uso previsto es la investigación, el seguimiento de instrucciones y el ajuste adicional (SFT/RLHF). No está pensado para decisiones críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: cuerpo MLP de Gemma-3 con atención de estilo Qwen-3 |
| Parametros totales | no disponible (el modelo base Gemma-3 es de 1B; el repo ocupa 28,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | ingles (en) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors (libreria transformers, pytorch) |

## Arquitectura y entrenamiento

La arquitectura combina el backbone de Gemma-3 (26 capas, hidden size 1152, MLP de 6912) con un mecanismo de atención de estilo Qwen reorganizado en 4 cabezas de 256 dimensiones, proyectado y alineado a la dimensión oculta de Gemma. Se mantiene el tokenizador y la plantilla de chat de Gemma-3 (`chat_template.jinja`). La fusión se hace a nivel de pesos, sin adaptadores LoRA ni módulos adicionales.

El entrenamiento consistió en cuatro fases de SFT con TRL 0.25.0: aproximadamente 512 pasos de warm-start con datos estilo Alpaca (`yahma/alpaca-cleaned`), 256 pasos adicionales de preentrenamiento sobre `O1-OPEN/OpenO1-SFT`, 128 pasos de SFT con `Jackrong/gpt-oss-120b-reasoning-STEM-5K` y 256 pasos de SFT final sobre `O1-OPEN/OpenO1-SFT`. El objetivo declarado es el seguimiento de instrucciones y el razonamiento paso a paso. El autor enmarca el trabajo dentro de su marco teórico "Discrepancy Calculus" (DISC), una aproximación de teoría de la medida al análisis de la brecha entre el comportamiento esperado y el observado durante el entrenamiento.

## Capacidades

- Generacion de texto en ingles con seguimiento de instrucciones (SFT).
- Razonamiento paso a paso, segun el objetivo declarado del ajuste.
- Generacion de codigo y asistencia tecnica basica (el autor lo lista como uso previsto).
- Soporte de conversacion multi-turno mediante la plantilla de chat de Gemma-3.
- Compatibilidad con text-generation-inference y endpoints compatibles (etiquetas del repo).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito.
- Capacidad multilingue no documentada: solo se declara ingles.

## Casos de uso

- Investigacion sobre fusion de modelos: Qemma-sft sirve como caso de estudio reproducible de merge a nivel de pesos entre dos familias distintas (Gemma-3 y Qwen-3) con SFT posterior, util para estudiar transferencia de capacidades entre arquitecturas.
- Prototipado de asistentes conversacionales en ingles: puede gestionarse mediante la plantilla de chat de Gemma-3 en entornos de desarrollo para validar flujos de instrucciones antes de pasar a modelos mayores.
- Generacion de codigo asistida en entornos de experimentacion: el autor lo orienta a "code/help", adecuado para completar fragmentos o explicar codigo en tareas de baja criticidad.
- Analisis y resumen de texto en ingles: util en pipelines de preprocesado o extraccion de informacion donde no se requiera precision critica.
- Base para SFT o RLHF adicional: al estar construido con TRL y transformers, puede reentrenarse facilmente con datasets propios para tareas especificas de nicho.
- Educacion e investigacion academica: por su tamano reducido y su naturaleza hibrida, es adecuado para demostraciones en cursos sobre arquitecturas transformer y tecnicas de fusion de pesos.
- Evaluacion de tecnicas de alineacion: el marco DISC del autor lo presenta como banco de pruebas para medir discrepancias entre comportamiento esperado y observado durante el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Por el tamano del modelo base (Gemma-3 1B) y el uso de bfloat16 en el ejemplo, se estima un consumo en torno a 2-4 GB en bfloat16, aunque el autor no lo confirma.
- GPU recomendadas: no especificadas por el autor. Un modelo de este tamano puede ejecutarse en GPUs consumer (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en bfloat16 o menos en cuantizacion.
- Opciones de despliegue: transformers (ejemplo oficial), text-generation-inference (etiqueta del repo), endpoints compatibles. No se documentan versiones GGUF ni soporte explicito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-sft | no disponible (base 1B) | no disponible | sin benchmarks publicados | OSL-3.0 | Hugging Face |
| google/gemma-3-1b-it | 1B | no disponible en la informacion | benchmarks publicados por Google (no incluidos aqui) | Gemma Terms of Use | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en la informacion | benchmarks publicados por Alibaba (no incluidos aqui) | Apache 2.0 (segun el modelo base) | Hugging Face |

La comparativa directa con los modelos base es la mas relevante: Qemma-sft hereda el cuerpo de Gemma-3-1B y la atencion de Qwen3-0.6B, pero no publica metricas que permitan afirmar mejora o degradacion frente a ninguno de los dos.

## Limitaciones y advertencias

- Riesgo de alucinacion reconocido explicitamente por el autor.
- No apto para decisiones criticas: el autor desaconseja su uso en contextos de seguridad, medicos, legales o financieros.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Licencia OSL-3.0: es una licencia con obligaciones (copyleft debil en ciertos supuestos); conviene revisar sus terminos antes de uso comercial.
- Al ser una fusion experimental de dos arquitecturas, el comportamiento puede ser inestable o impredecible en dominios no cubiertos por los datasets de SFT.
- El entrenamiento es muy corto (alrededor de 1152 pasos en total), lo que limita la profundidad del ajuste.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluaciones de sesgo.
- El modelo se enmarca en un marco teorico propio del autor (DISC) sin validacion externa publicada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Repositorio TRL: https://github.com/huggingface/trl
