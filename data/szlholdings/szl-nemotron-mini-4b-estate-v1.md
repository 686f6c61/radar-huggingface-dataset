# SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1

## Resumen

SZL-Nemotron-Mini-4B-Estate-v1 es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base `nvidia/Nemotron-Mini-4B-Instruct` de NVIDIA. Se trata de un ajuste fino orientado a un caso de uso interno ("estate") del que la model card no ofrece una definición funcional concreta, más allá de referencias a un "estate training volume harvest" y a un currículo de entrenamiento no detallado. El repositorio contiene únicamente los pesos del adaptador (10.502.640 bytes) y su configuración PEFT; no incluye tokenizador ni pesos completos.

El modelo base es un transformer denso de aproximadamente 4.190 millones de parámetros, con licencia NVIDIA Open Model License y capacidades declaradas de generación de texto e instrucciones en inglés. El adaptador se entrenó con LoRA de rango 16 (r16, según la card) durante 200 pasos sobre una única GPU, con una pérdida registrada que apenas varió (de 14,41 a 13,76), lo que sugiere un ajuste muy superficial o un problema en la configuración del entrenamiento.

La relevancia de esta ficha es limitada: no hay benchmarks, no hay evaluación de calidad y la propia model card declara explícitamente que no se hacen afirmaciones de calidad. Es un artefacto de investigación interna de un ecosistema ("SZL estate") con trazabilidad basada en recibos, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Nemotron-Mini-4B-Instruct); adaptador LoRA sobre atención/proyecciones |
| Parámetros totales | 4.190.509.056 (modelo base completo); adaptador LoRA de 10.502.640 bytes |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; el base admite las del ecosistema Nemotron, no confirmadas aquí) |
| Idiomas soportados | Inglés (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `nvidia/Nemotron-Mini-4B-Instruct`, un transformer denso de 4B parámetros. La card no detalla la arquitectura interna del base (número de capas, dimensión oculta, mecanismo de atención) ni la composición del dataset de ajuste. El adaptador es un LoRA de rango 16 (r16) según la nomenclatura de la card ("r16 resume"), entrenado durante 200 pasos en una sola GPU con un tiempo de ejecución registrado de 200,7 segundos.

El recibo de entrenamiento (`model_receipt.json`) registra `loss_first=14.409`, `loss_min=13.705` y `loss_last=13.763`, es decir, una reducción de pérdida de solo el 4 % en 200 pasos. La propia card señala que "the recorded loss barely moved over the run". No se documenta uso de RLHF, DPO ni ninguna innovación técnica adicional. La configuración del adaptador apunta a una ruta de entrenamiento local ("machine-local training path") y no identifica las revisiones exactas del base ni del tokenizador empleadas, lo que complica la reproducibilidad.

## Capacidades

- Generación de texto e instrucciones en inglés, heredadas del modelo base Nemotron-Mini-4B-Instruct.
- Razonamiento básico y respuesta a instrucciones, con las limitaciones propias de un modelo de 4B parámetros.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta modo thinking, visión ni audio.
- El adaptador está orientado a un caso de uso "estate" no especificado funcionalmente en la card; no se declara ninguna capacidad especial adicional.

## Casos de uso

- Experimentación con adaptadores LoRA sobre Nemotron-Mini-4B: el repositorio sirve como ejemplo de cómo se empaqueta y publica un adaptador PEFT sobre un base de NVIDIA, útil para estudiar flujos de fine-tuning ligero.
- Investigación sobre trazabilidad de artefactos: el sistema de recibos (`model_receipt.json`, `wave-logs`) es un caso práctico de auditoría de entrenamientos, útil para equipos que diseñan pipelines de reproducibilidad.
- Pruebas de carga de adaptadores en entornos controlados: permite validar la compatibilidad entre `adapter_config.json` y distintas revisiones del base, un paso previo habitual en despliegues PEFT.
- Prototipado de asistentes de dominio restringido: si el "estate" se refiere a un dominio interno concreto, el adaptador podría emplearse como punto de partida, siempre tras evaluación propia, dado que la card no aporta métricas.
- Docencia y formación en fine-tuning: el caso ilustra un entrenamiento corto (200 pasos, 1 GPU) y sus limitaciones, útil para explicar por qué una pérdida que apenas baja no implica mejora funcional.
- Benchmarking de infraestructura: el recibo permite comparar tiempos de ejecución (200,7 s para 200 pasos en 1 GPU) en estudios de rendimiento de entrenamiento LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica de evaluación, y declara explícitamente que no se hacen afirmaciones de calidad ("no quality claims made on this card").

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B parámetros requiere aproximadamente 8-9 GB en FP16, 4-5 GB en cuantización de 4 bits y 2-3 GB en 3 bits; el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: A100, H100, L40S para despliegue en FP16; RTX 4090, RTX 3090, RTX 4080 para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando cuantización de 4 bits, y en 16 GB o más en FP16.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para el base; el adaptador requiere PEFT (transformers + peft) o fusión previa de los pesos LoRA en el base.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SZL-Nemotron-Mini-4B-Estate-v1 | 4B (base) + adaptador LoRA | No disponible | NVIDIA Open Model License | Hugging Face (adaptador) |
| nvidia/Nemotron-Mini-4B-Instruct | 4B | No disponible en esta ficha | NVIDIA Open Model License | Hugging Face (pesos completos) |
| Meta Llama 3.2 3B Instruct | 3B | 128K | Llama 3.2 Community License | Hugging Face |
| Qwen2.5 3B Instruct | 3B | 32K | Apache 2.0 | Hugging Face |

La comparación directa es limitada: el adaptador no publica métricas, mientras que los alternativas cuentan con evaluaciones públicas. El modelo base Nemotron-Mini-4B-Instruct es la referencia natural, y el adaptador se diferencia únicamente por el ajuste LoRA interno del que no se documenta el beneficio.

## Limitaciones y advertencias

- La model card declara explícitamente que no es un asistente de propósito general y que no se hacen afirmaciones de calidad.
- La pérdida de entrenamiento apenas varió (14,41 a 13,76), lo que sugiere un ajuste superficial o un problema de configuración; no hay evidencia de mejora funcional.
- No se identifican las revisiones exactas del base ni del tokenizador usadas en el entrenamiento, lo que impide una reproducción fiable.
- El adaptador apunta a una ruta local de entrenamiento, no a un identificador de Hugging Face, y la card indica que la compatibilidad no queda establecida por el tamaño del fichero.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación e instrucciones erróneas propio de un modelo de 4B parámetros, agravado por la falta de evaluación.
- Licencia NVIDIA Open Model License: revisar sus términos antes de uso comercial, ya que impone condiciones específicas sobre atribución y uso.
- El repositorio no incluye tokenizador; es necesario cargar el del base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1/blob/ba2b6530a51218287a2bd14f4e97dc6a2c699358/model_receipt.json
- Ledger de recibos (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Home de recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
