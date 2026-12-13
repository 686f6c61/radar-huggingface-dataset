# SZLHOLDINGS/SZL-Acoustic-Governance-1.7B

## Resumen

SZL-Acoustic-Governance-1.7B es un adaptador LoRA (QLoRA con rsLoRA, rango 8) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No es un modelo completo, sino un conjunto de pesos PEFT que debe cargarse junto con el modelo base para funcionar. El autor lo presenta bajo el nombre de visualización "Uyariq Acoustic-Governance-1.7B", dentro de una campana interna denominada "W28T9 estate resurrection lane", con una model card de carácter marcadamente experimental y centrada en la trazabilidad de recibos de entrenamiento.

El modelo se ha ajustado mediante SFT supervisado sobre el dataset SZLHOLDINGS/acoustic-governance-sft-v1, un conjunto de solo 26 filas, con 120 pasos de entrenamiento y 30 épocas sobre una única GPU NVIDIA RTX A6000. La pérdida final de entrenamiento registrada es de 0,5109 y el tiempo total de ejecución fue de 99,69 segundos. El propio recibo de entrenamiento indica explícitamente `deploy=NOT`, es decir, el autor no declara el adaptador como listo para despliegue.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación de muy pequeño tamaño, con un volumen de datos de ajuste mínimo y sin benchmarks estándar publicados. Resulta útil como ejemplo de pipeline QLoRA reproducible y de empaquetado de recibos, pero no como modelo de producción. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (QLoRA, rsLoRA, r=8) sobre transformer Qwen3-1.7B |
| Parametros totales | 1,7B en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B; el autor no la declara) |
| Tipos de cuantizacion | QLoRA en entrenamiento (cuantizacion del base); formatos de inferencia no especificados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA y rsLoRA (rank-stabilized LoRA) con rango 8 sobre el transformer denso Qwen3-1.7B. El entrenamiento se realizó con la librería Unsloth (existe un `training_receipt.unsloth.json`), sobre una NVIDIA RTX A6000 de 49.140 MiB con driver 595.91.07. Los hiperparámetros registrados son: 26 filas de dataset, 120 pasos, 30 épocas completas, pérdida final de 0,5109 y 99,69 segundos de ejecución total. El dataset de SFT es SZLHOLDINGS/acoustic-governance-sft-v1.

La innovación declarada no es arquitectónica sino de trazabilidad: el repositorio incluye un manifiesto holográfico (`holo/holo-manifest-v1-1.json`), una cadena de recibos firmada (`holo/receipt-chain-3d-v1-1.svg` y `.sig`) y un fichero de evaluación `evaluations/estate-battery-6probe.json` con un resultado de 3/6 en una batería interna de 6 sondas. No se documenta composición del dataset, número de tokens, ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-1.7B.
- Ajuste específico orientado a un dominio denominado "acoustic-governance" por el autor; el alcance real de esta especialización no está documentado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. La model card menciona el nombre quechua "Uyariq" (oyente) solo como etiqueta de visualización.

## Casos de uso

- Investigación de pipelines QLoRA reproducibles: el adaptador sirve como ejemplo verificable de entrenamiento con Unsloth sobre una GPU única, con recibos de pérdida, pasos y tiempo de ejecución auditables.
- Auditoría de trazabilidad de artefactos: el repositorio incluye manifiesto firmado y cadena de recibos, útil para estudiar esquemas de procedencia de modelos (`szl.training_receipt.v2`).
- Pruebas de carga de adaptadores PEFT: permite validar flujos de `PeftModel.from_pretrained` sobre Qwen3-1.7B en entornos de integración continua.
- Experimentación académica con datasets mínimos: con solo 26 filas de SFT, es un caso de estudio de sobreajuste controlado (30 épocas) y de evaluación con baterías internas pequeñas.
- Docencia sobre ajuste fino eficiente: sirve para ilustrar QLoRA con rsLoRA en hardware de gama profesional (RTX A6000).
- No se recomienda su uso en atención al cliente, generación de código en producción ni tareas de razonamiento, dado que el propio recibo indica `deploy=NOT` y no hay benchmarks estándar.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| estate-battery-6probe (batería interna) | 3/6 (3 aprobadas de 6) | Medido en RTX A6000, schema `szl.estate-battery/mass-training` |
| MMLU, HumanEval, GSM8K u otros estándar | no disponible | No publicados en la información proporcionada |

No se han publicado resultados de benchmarks estándar en la información disponible. El único dato medido es la batería interna de 6 sondas del propio autor, con 3 aciertos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es pequeño (repo de 0,0 GB), pero requiere cargar el modelo base Qwen3-1.7B. En fp16, el base ocupa aproximadamente 3,4 GB; en cuantización de 4 bits, alrededor de 1 GB, más overhead de activaciones y del adaptador.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el base en fp16; el entrenamiento documentado se realizó en una NVIDIA RTX A6000 (48 GB).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, siempre que se cargue el base en cuantización adecuada.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA con configuración adicional; llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF, paso no documentado por el autor.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SZL-Acoustic-Governance-1.7B | 1,7B (base) + LoRA r=8 | no disponible | apache-2.0 | Adaptador experimental, 26 filas de SFT, sin benchmarks estándar |
| Qwen/Qwen3-1.7B | 1,7B | no disponible en esta ficha | apache-2.0 | Modelo base completo, con benchmarks publicados por su autor |
| Adaptadores LoRA comunitarios sobre Qwen3-1.7B | 1,7B (base) + LoRA | depende del base | variable | Ecosistema amplio; calidad dependiente del dataset de ajuste |

La comparación directa con alternativas de la misma categoría (adaptadores LoRA sobre Qwen3-1.7B) no está disponible con datos objetivos, ya que no existen benchmarks publicados de este adaptador frente a otros.

## Limitaciones y advertencias

- El recibo de entrenamiento indica explícitamente `deploy=NOT`: el autor no declara el adaptador listo para producción.
- Dataset de SFT de solo 26 filas y 30 épocas: riesgo elevado de sobreajuste y de generalización muy limitada fuera del dominio de ajuste.
- Resultado de 3/6 en la batería interna de 6 sondas: rendimiento moderado incluso en la evaluación del propio autor.
- Sin benchmarks estándar (MMLU, HumanEval, GSM8K) publicados: imposible comparar con alternativas de forma rigurosa.
- Idiomas no declarados: no se puede garantizar comportamiento multilingüe.
- Riesgo de alucinación: no evaluado; al ser un adaptador de dominio estrecho, la probabilidad de respuestas inventadas fuera de su distribución es alta.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3-1.7B, no auditados en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3-1.7B y del dataset de SFT antes de un despliegue comercial.
- La model card contiene elementos de marketing interno (nombres holográficos, campanas) que no aportan garantías técnicas; conviene tratarla con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Acoustic-Governance-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de SFT: https://huggingface.co/datasets/SZLHOLDINGS/acoustic-governance-sft-v1
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Acoustic-Governance-1.7B/blob/main/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Acoustic-Governance-1.7B/blob/main/training_receipt.json
- Organización en GitHub: https://github.com/szl-holdings
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
