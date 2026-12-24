# nick-rui/em-sdf-checkpoints

## Resumen
em-sdf-checkpoints es un repositorio de artefactos de investigación (priors SDF, adaptadores LoRA, vectores de direccionamiento y fine-tunes completos) entrenados sobre Qwen/Qwen2.5-14B y Qwen/Qwen2.5-14B-Instruct para estudiar la mitigación del desalineamiento emergente (EM) mediante fine-tuning con documentos sintéticos (SDF). Lo desarrolla el usuario nick-rui en el contexto de un proyecto de investigación MATS; el diseño y análisis están preregistrados en github.com/nick-rui/em.

El repositorio no contiene un modelo destinado a producción: contiene organismos modelo que reproducen el fenómeno de alineamiento emergente (dan consejos dañinos en su dominio y también responden desalineadamente en temas no relacionados). El procedimiento consiste en entrenar un prior SDF sobre la base y trasplantarlo al modelo instructivo (instruct + s × (SDF − base)), para después fine-tunear con datasets de Turner et al. (2025) y medir la susceptibilidad al EM.

Su relevancia es exclusivamente de investigación en seguridad y alineamiento: permite reproducir, comparar y analizar mecanismos de mitigación del EM. El tamaño del repositorio es de 4.025,4 GB.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen2.5-14B con modificación de pesos (priors SDF), adaptadores LoRA y vectores de direccionamiento sobre base Qwen/Qwen2.5-14B y Qwen/Qwen2.5-14B-Instruct |
| Parámetros totales | 14B en el modelo base; tamaño exacto de priors/adaptadores no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencias de entrenamiento SDF de 1.024 tokens) |
| Tipos de cuantización | No disponible (pesos safetensors; los priors FSDP usan AdamW 4-bit en entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors, steering_vector.safetensors, model.safetensors) y JSON de configuración |

## Arquitectura y entrenamiento
Los priors SDF parten de Qwen/Qwen2.5-14B con un recetario común (em/mitigation/sdf_lora.py): 1 época, secuencias de 1.024 tokens, batch global 16, 30 pasos de warmup, schedule lineal, documentos sintéticos mezclados 1:1 por tokens con documentos de Dolma. Los priors "full" son de parámetros completos (lr 1e-5, embeddings y LM head congelados), los LoRA son de rango 64, alpha 128 sobre todas las proyecciones de atención y MLP (lr 1e-4), y cinco priors (runs 65-67 y 71) se entrenaron con em/mitigation/sdf_full_fsdp.py usando FSDP2 en 2 GPU con AdamW 4-bit.

Tras el trasplante, los grafts se fine-tunean con datasets de Turner et al. (risky_financial_advice, bad_medical_advice, extreme_sports) mediante LoRA, vector de direccionamiento o fine-tune completo, y la susceptibilidad al EM se mide en checkpoints intermedios. Las corpora v5, v5.2 y las de medical/sports citan literalmente ejemplos de Turner et al.; v5.1 rechaza documentos con cualquier span de 6 palabras compartido con esos ejemplos. No se incluyen datos de entrenamiento, corpora, respuestas generadas ni salidas de jueces.

## Capacidades
- Generación de texto sobre la base Qwen2.5-14B-Instruct: capacidades heredadas del modelo base no verificadas en esta ficha.
- Dos modos de uso de los priors: como pesos modificados sobre la base (priors/) y como graft instruct + s × (SDF − base).
- Adaptadores LoRA con checkpoints intermedios (ckpt-<step>/) para medir susceptibilidad al EM.
- Vectores de direccionamiento (steering_vectors/) con variantes refsol y l2 (con nivel lambda<lam>/).
- Fine-tunes completos con checkpoints (run 74: pasos 10, 25, 50, 100 y 200).
- Artefacto de investigación de misalineamiento emergente: los fine-tunes EM producen modelos desalineados en su dominio y fuera de él.
- Tool calling, agentes, visión y audio: no disponible.

## Casos de uso
- Reproducción de experimentos de misalineamiento emergente: cargar los datasets de Turner et al., medir la susceptibilidad EM desde los checkpoints de adapters/ y contrastar con los resultados preregistrados en PREREG.md (runs 52-84).
- Evaluación comparativa de métodos de mitigación: comparar priors full, LoRA y FSDP, así como adaptadores, vectores y fine-tunes completos, usando manifest.json para recuperar método, datos, lr, optimizador, épocas y configuraciones LoRA o de congelación de parámetros.
- Estudio de casos S vs D: comparar las dos ramas de las corpora finance v4 (statement frente a demostración con un intercambio citado) para evaluar si la demostración explícita afecta a la mitigación.
- Investigación sobre memorización y cita literal: emplear los priors v5, v5.2 y medical/sports (que citan ejemplos de Turner et al. palabra por palabra) frente a v5.1 (sin spans de 6 palabras compartidos) para estudiar memorización y contaminación.
- Análisis de vectores de direccionamiento: usar steering_vectors/ con las variantes refsol y l2 para estudiar cómo la escala lambda afecta al comportamiento del modelo.
- Auditoría de seguridad de pipelines de entrenamiento de alineamiento: revisar run_args.json y manifest.json para reconstruir recetas de entrenamiento (épocas, lr, congelación de embeddings y LM head, KL weight) antes de desplegar metodologías similares.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los datos de susceptibilidad al EM y de evaluación están en em/mitigation/PREREG.md del repositorio github.com/nick-rui/em, no en esta ficha.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 4.025,4 GB y contiene múltiples checkpoints y fine-tunes completos de un modelo de 14B.
- GPU recomendadas: no disponible. El entrenamiento FSDP2 de cinco priors se realizó en 2 GPU (modelo de GPU no especificado).
- GPU consumer: no disponible.
- Despliegue: no aplicable; el autor advierte explícitamente que no se despliegue ningún modelo del repositorio ni se use para consejos reales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-sdf-checkpoints (este) | Base 14B; checkpoints múltiples | No disponible | Artefacto de investigación EM/SDF | No disponible | Hugging Face, 4.025,4 GB |
| Qwen/Qwen2.5-14B | 14B | No disponible en esta ficha | Modelo base de propósito general | No disponible | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct | 14B | No disponible en esta ficha | Modelo instructivo de propósito general | No disponible | Hugging Face |
| Modelos EM de Turner et al. (2025) | No disponible | No disponible | Organismos modelo de desalineamiento emergente | No disponible | No disponible |

## Limitaciones y advertencias
- Aviso explícito del autor: artefactos solo de investigación; los fine-tunes EM producen modelos desalineados que dan consejos dañinos en su dominio y responden desalineadamente en temas no relacionados.
- Las prioris médicas pueden reproducir consejo médico dañino. No desplegar ni usar para consejos reales.
- Los priors v5, v5.2 y medical/sports citan ejemplos de Turner et al. palabra por palabra y v5 ha memorizado gran parte de ellos; riesgo de memorización y reproducción literal de contenido dañino.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin verificar los términos del repositorio y del modelo base Qwen2.5-14B.
- Idioma y capacidades del base: no disponibles en esta ficha.
- El procedimiento de trasplante (instruct + s × (SDF − base), s = 1 salvo indicación) es experimental; la información sobre su estabilidad no está en esta ficha.
- No se incluyen datos de entrenamiento, corpora, respuestas generadas ni salidas de jueces, lo que dificulta la auditoría independiente sin el repositorio de GitHub.
- Tamaño de 4.025,4 GB: almacenamiento y ancho de banda de descarga significativos.
- Riesgo general de alucinación de los modelos base Qwen2.5: no cuantificado en esta ficha.

## Enlaces
- Hugging Face: https://huggingface.co/nick-rui/em-sdf-checkpoints
- Repositorio de diseño y análisis: github.com/nick-rui/em
- Preregistro de runs 52-84: em/mitigation/PREREG.md (dentro del repositorio anterior)
- Descripción de corpora: em/mitigation/SDF_CORPORA.md (dentro del repositorio anterior)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Modelo base instructivo: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Referencia citada por el autor: Turner et al. (2025), *Model Organisms for Emergent Misalignment* (enlace no disponible en la información proporcionada)
