# YuvrajSingh9886/mathy-gemma-sft-lora-k3

## Resumen

Mathy SFT — LoRA (train-k=3) es un adaptador LoRA publicado por el usuario YuvrajSingh9886 sobre el modelo base HuggingFaceTB/SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros orientado a instrucciones. El adaptador se ha entrenado mediante fine-tuning supervisado (SFT) con el objetivo declarado de mejorar el razonamiento matemático, evaluado sobre el conjunto de test de GSM8K con tres semillas y una configuración de evaluación k=3.

El repositorio contiene únicamente el resultado final del entrenamiento ("final/"), sin checkpoints intermedios, y los artefactos del dataset asociado se alojan en el espacio `YuvrajSingh9886/Mathy/sft/lora-k3/`. El tamaño del repositorio figura como 0.0 GB, lo que sugiere que los pesos del adaptador no están materializados o son de tamaño despreciable en el momento de la consulta.

Su relevancia es limitada pero ilustrativa: sirve como ejemplo reproducible de un pipeline de SFT con LoRA sobre un modelo pequeño (360M) para tareas aritméticas de primaria (GSM8K). No hay descargas ni likes registrados, y no se publican resultados numéricos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct); adaptador LoRA |
| Parametros totales | 360M en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros. El entrenamiento es un fine-tuning supervisado (SFT) con Low-Rank Adaptation (LoRA), etiquetado en la model card como "train-k=3", lo que indica una configuración de k-shot o k-muestras durante el entrenamiento. La evaluación se realizó sobre el test de GSM8K con tres semillas y eval-k=3.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del adaptador LoRA, la tasa de aprendizaje ni si se aplicó RLHF o DPO. Tampoco se detalla ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). El repositorio solo incluye el estado final del entrenamiento, sin checkpoints intermedios.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas de matemáticas de primaria (GSM8K).
- Fine-tuning específico para seguir instrucciones en formato de cadena de razonamiento matemático.
- Capacidad multilingüe: no documentada; se desconoce si el adaptador conserva las capacidades multilingües del modelo base.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado más allá del razonamiento matemático.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Resolución de problemas aritméticos de primaria (GSM8K): el adaptador está entrenado específicamente para este dominio, por lo que puede usarse como referencia de reproducción de experimentos de SFT con LoRA sobre modelos pequeños.
- Evaluación comparativa de técnicas de fine-tuning eficiente en parámetros: sirve como punto de partida para comparar configuraciones de k (k=3 frente a otras) en tareas matemáticas.
- Prototipado de asistentes matemáticos ligeros: al partir de un modelo de 360M, puede desplegarse en entornos con recursos muy limitados para responder preguntas aritméticas sencillas.
- Investigación educativa sobre razonamiento en modelos pequeños: permite estudiar hasta qué punto un modelo de 360M puede aprender cadenas de razonamiento matemático con SFT.
- Generación de datasets sintéticos de problemas matemáticos: el modelo puede utilizarse para producir borradores de soluciones paso a paso que luego se filtran manualmente.
- Base para experimentos de destilación o currículum de entrenamiento: el adaptador puede servir como etapa intermedia antes de fine-tuning adicional en dominios relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación sobre GSM8K test con tres semillas y eval-k=3, pero no incluye las métricas numéricas obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 360M parámetros en precisión fp16 requiere aproximadamente 0,7-1 GB de VRAM; en cuantización de 4 bits, alrededor de 0,3-0,5 GB. El adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también cabe en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador LoRA; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI son compatibles con el modelo base, aunque la carga de adaptadores LoRA requiere configuración adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mathy SFT LoRA (este) | 360M (base) + LoRA | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| SmolLM2-360M-Instruct | 360M | no disponible | apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | no disponible | apache-2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1.1B | no disponible | apache-2.0 | Hugging Face |

No se dispone de métricas comparativas de rendimiento en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base, puede presentar los sesgos típicos de modelos entrenados con datos web.
- Riesgo de alucinación: alto en un modelo de 360M, especialmente fuera del dominio matemático para el que se ha ajustado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el adaptador hereda las condiciones del modelo base.
- Caveat importante: el repositorio figura con 0.0 GB de tamaño y 0 descargas; los pesos del adaptador pueden no estar disponibles o estar vacíos. No se publican métricas de evaluación numéricas, por lo que no es posible verificar la mejora declarada sobre GSM8K.
- El adaptador requiere cargarse junto con el modelo base SmolLM2-360M-Instruct; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset asociado (referenciado en la model card): `YuvrajSingh9886/Mathy/sft/lora-k3/` (no se proporciona URL directa)
