# yashz71/Qwen-3B-CyberSec-LoRa

## Resumen

Qwen-3B-CyberSec-LoRa es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct en su variante cuantizada a 4 bits (bnb-4bit), publicado por el usuario yashz71 en Hugging Face. El modelo está orientado, segun su nombre, a tareas de ciberseguridad y fue entrenado utilizando Unsloth, una librería de optimización que acelera el entrenamiento de modelos de lenguaje.

El modelo base, Qwen2.5-Coder-3B-Instruct, es un transformer de 3.000 millones de parámetros desarrollado por Alibaba, especializado en generación de código y con capacidad de instrucciones. Este ajuste fino hereda esa base y añade una especialización en ciberseguridad, aunque la model card no proporciona detalles sobre el dataset de entrenamiento, el número de tokens utilizados ni los hiperparámetros empleados.

La relevancia de este modelo radica en su tamaño compacto (3B parámetros) y su licencia Apache 2.0, que permite uso comercial. Sin embargo, la información pública disponible es muy limitada: no hay benchmarks, no se especifica el proceso de entrenamiento ni se documentan las capacidades concretas adquiridas tras el ajuste fino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) |
| Parámetros totales | 3.000 millones (heredados del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El modelo base está en bnb-4bit; el ajuste fino se distribuye en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención por ventanas deslizantes y mecanismos de atención completa. El modelo base, Qwen2.5-Coder-3B-Instruct, fue entrenado por Alibaba con un corpus masivo de código y texto, e incluye ajuste por instrucciones (instruction tuning). La variante utilizada como punto de partida está cuantizada a 4 bits mediante bitsandbytes (bnb-4bit), lo que reduce el uso de memoria.

El ajuste fino se realizó con Unsloth, una librería que optimiza el entrenamiento de modelos de lenguaje mediante kernels personalizados y técnicas de ahorro de memoria. La model card indica que el entrenamiento fue "2x faster" con Unsloth, pero no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. Tampoco se documenta si se aplicó LoRA (a pesar del nombre "LoRa" en el identificador) o un ajuste completo.

## Capacidades

- Generación de texto y código: hereda las capacidades del modelo base Qwen2.5-Coder-3B-Instruct, especializado en generación y comprensión de código.
- Razonamiento y matemáticas: el modelo base tiene capacidades de razonamiento, aunque no se documentan mejoras específicas tras el ajuste fino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: solo inglés según la model card.
- Capacidades especiales: el nombre sugiere especialización en ciberseguridad, pero no se documentan capacidades concretas (análisis de vulnerabilidades, generación de exploits, etc.).

## Casos de uso

- Análisis de código con fines de seguridad: el modelo puede utilizarse para revisar fragmentos de código en busca de patrones inseguros, aunque no hay documentación que confirme su eficacia en esta tarea.
- Generación de scripts de seguridad: dado su entrenamiento en ciberseguridad (según el nombre) y su base en generación de código, podría emplearse para generar scripts de auditoría o pruebas de penetración.
- Asistencia en desarrollo seguro: integrado en entornos de desarrollo, podría sugerir prácticas de codificación segura o identificar vulnerabilidades comunes.
- Educación en ciberseguridad: el modelo puede servir como herramienta de apoyo para explicar conceptos de seguridad y generar ejemplos didácticos.
- Automatización de tareas de análisis: con 3B parámetros, es adecuado para despliegues en entornos con recursos limitados donde se requiera procesamiento de texto relacionado con seguridad.
- Prototipado rápido: su tamaño compacto permite ejecutarlo en GPU de consumo, facilitando experimentación en proyectos de seguridad sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar basado en un modelo de 3B parámetros en 4 bits, se estima un uso de VRAM de aproximadamente 2-4 GB en cuantización 4-bit, y 6-8 GB en FP16.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 para inferencia en local; A100 o H100 para despliegues en producción.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6 GB de VRAM (FP16) o 4 GB (4-bit).
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp (si se convierte a GGUF), Ollama (previa conversión), vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-3B-CyberSec-LoRa | 3B | No disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B | 32K (según documentación de Alibaba) | Apache 2.0 | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16K | Llama 2 Community License | Hugging Face |
| DeepSeek-Coder-1.3B-Instruct | 1.3B | 16K | DeepSeek License | Hugging Face |

El modelo comparado más directo es su base, Qwen2.5-Coder-3B-Instruct, del que hereda arquitectura y licencia. La principal diferencia es la especialización en ciberseguridad, aunque no hay datos que cuantifiquen la mejora.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un ajuste fino de un modelo base, hereda los sesgos de Qwen2.5-Coder-3B-Instruct, pero no se documentan.
- Riesgo de alucinación: presente, como en todos los modelos de lenguaje; no se ha evaluado específicamente tras el ajuste fino.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe respetarse.
- Caveats para producción: la falta de benchmarks, documentación de entrenamiento y evaluación limita su uso en entornos críticos. El nombre "LoRa" sugiere un ajuste con LoRA, pero no se confirma; el repositorio es muy pequeño (0.1 GB), lo que podría indicar que solo contiene los adaptadores LoRA y no los pesos completos, lo que requeriría cargar el modelo base por separado.

## Enlaces

- Hugging Face: https://huggingface.co/yashz71/Qwen-3B-CyberSec-LoRa
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
