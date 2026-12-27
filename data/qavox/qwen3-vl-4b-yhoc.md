# qavox/qwen3-vl-4b-yhoc

## Resumen

`qavox/qwen3-vl-4b-yhoc` es un adaptador LoRA (y su versión cuantizada en GGUF) obtenido mediante fine-tuning de `unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit`, un modelo multimodal de 4.000 millones de parámetros de la familia Qwen3-VL con capacidad de procesar texto e imágenes. Lo publica el usuario `qavox` en Hugging Face y está especializado en fitoterapia y medicina tradicional vietnamita, a partir de un conjunto de datos propio de Reels en vietnamita (texto + visión).

Resuelve un problema acotado: asistencia divulgativa en lengua vietnamita sobre identificación de plantas y usos tradicionales, combinando entrada visual (reconocimiento a partir de fotografía) con generación de texto. El repositorio ocupa 0,2 GB, lo que indica que contiene el adaptador LoRA y los ficheros GGUF derivados, no los pesos completos del modelo base. Es un modelo experimental, sin descargas ni likes en el momento de la consulta y sin licencia declarada, por lo que su utilidad práctica es limitada fuera de prototipos.

La relevancia actual reside más en el patrón que en el resultado: ilustra el flujo Unsloth QLoRA 4-bit sobre un modelo de visión y su empaquetado en GGUF `q4_k_m` para Ollama, ejecutable en equipos de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) fine-tuneado con LoRA sobre base cuantizada en 4 bits |
| Parámetros totales | 4B (modelo base Qwen3-VL-4B-Instruct); no disponible el número exacto del adaptador |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la ficha del modelo) |
| Tipos de cuantización | QLoRA 4-bit (bnb) en entrenamiento; GGUF `q4_k_m` para inferencia |
| Idiomas soportados | vietnamita (`vi`); el modelo base admite multilingüe, no declarado aquí |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), GGUF y `Modelfile` para Ollama |
| Modelo base | `unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit` |
| Versión | v1.0.0 (2026-12-27) |
| LoRA r / alpha | 16 / 16 |
| Épocas / LR | 3 / 0.00015 |
| Dataset (train / val / test) | 1069 / 151 / 120 |
| Train loss | 0.5316 |
| Pipeline de HF | no disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL en su variante Instruct de 4B, un transformer multimodal que acepta entradas de texto e imagen. El fine-tuning se realizó con Unsloth QLoRA 4-bit: el base se mantiene cuantizado a 4 bits con bitsandbytes y solo se entrenan adaptadores de bajo rango con `r = 16` y `alpha = 16`, durante 3 épocas con tasa de aprendizaje 1,5e-4.

Los datos proceden de un conjunto «cleaned Vietnamese herbal Reels dataset (text + vision)», es decir, contenido de vídeo vertical en vietnamita sobre medicina herbaria convertido a pares texto-imagen, con 1069 ejemplos de entrenamiento, 151 de validación y 120 de test. La pérdida final de entrenamiento es 0,5316, un valor bajo pero insuficiente por sí solo para inferir calidad de generalización, dado el reducido tamaño del conjunto. No se documenta composición del dataset, número de tokens, ni uso de RLHF, DPO o preferencias. El repositorio (0,2 GB) contiene el adaptador y los artefactos GGUF, no los pesos originales del base.

## Capacidades

- Generación de texto en vietnamita especializada en fitoterapia y medicina tradicional.
- Comprensión de imágenes aplicada a identificación de plantas y productos herbarios, con respuesta textual combinada (texto + visión).
- Integración visual de razonamiento: respuesta a preguntas sobre una fotografía (por ejemplo, «qué planta es y qué usos tiene»).
- Capacidades heredadas del modelo base Qwen3-VL-4B-Instruct (razonamiento, código, matemáticas, multilingüismo), no evaluadas ni garantizadas tras el fine-tuning.
- Soporte de despliegue local vía GGUF y Ollama con `Modelfile` incluido.
- No se documenta soporte de tool calling, function calling, modo agente, thinking mode ni la etiquetas think en la información disponible.

## Casos de uso

- Identificación asistida de plantas medicinales: el usuario sube una fotografía y el modelo responde con nombre y usos tradicionales en vietnamita, aprovechando la entrada multimodal heredada de Qwen3-VL y la especialización del adaptador.
- Divulgación sanitaria en vietnamita: generación de fichas breves sobre remedios caseros de hipertensión, insomnio o dolor, con fines informativos y no clínicos.
- Preprocesado de contenido de Reels: a partir de fotogramas de vídeos sobre hierbas, extraer descripciones y etiquetas temáticas para un CMS o base de datos.
- Chatbot orientativo en farmacias herbolarias de Vietnam: atención en primera línea sobre preparaciones tradicionales, con advertencia explícita de que no sustituye una consulta médica.
- Prototipado local con Ollama: demostraciones offline en portátiles con GPU de consumo gracias al GGUF `q4_k_m` de aproximadamente 2,5-3 GB en disco.
- Investigación sobre QLoRA multimodal: base reproducible para estudios de fine-tuning con datasets de dominio muy acotados (1069 ejemplos), útil para medir el efecto de adaptadores pequeños sobre modelos de visión.
- Educación en etnobotánica: apoyo a estudiantes en la descripción visual de plantas y las precauciones asociadas a su consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Con los pesos GGUF `q4_k_m` (4 bits): aproximadamente 2,5-3 GB de VRAM para el modelo, más overhead de contexto; estimación razonable de 4-6 GB totales en inferencia con contexto moderado.
- Interpretación en CPU con llama.cpp: viable con 8 GB de RAM, con velocidad de 5-15 tokens/s según el procesador.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y RTX 4090; también en equipos Apple Silicon con 8-16 GB de memoria unificada.
- GPU de centro de datos: A100, H100 y L40S pueden ejecutar el base 4-bit con holgura, sin necesidad para este tamaño.
- Despliegue: Ollama (flujo documentado en la model card), llama.cpp, y pipelines basados en transformers/PEFT con el adaptador LoRA y el base 4-bit; vLLM y TGI solo si se recombinan los pesos en una versión completa.
- Latencia y throughput: no disponibles; el tamaño del base y el nivel de cuantización apuntan a decenas de tokens por segundo en RTX 4060 y a centenares en A100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qavox/qwen3-vl-4b-yhoc` | 4B (adaptador LoRA) | no disponible | Texto + visión | no disponible | HF, GGUF, Ollama |
| `unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit` | 4B | no disponible | Texto + visión | no disponible en la información | HF (base de este modelo) |
| Qwen3-VL-4B-Instruct (original) | 4B | no disponible | Texto + visión | no disponible en la información | HF |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible | Texto + visión | Apache 2.0 según fuentes públicas | HF |

La comparación está limitada por la ausencia de datos de benchmarks y de ventana de contexto en la ficha; únicamente la familia Qwen3-VL-4B en su versión Instruct es directamente equivalente como punto de partida.

## Limitaciones y advertencias

- Licencia no declarada: no hay garantía legal para uso comercial ni para redistribución; hay que verificar con el autor antes de producción.
- Riesgo de alucinación relevante en un dominio sanitario: el modelo puede inventar nombres de plantas, dosis o contraindicaciones; no debe usarse para diagnóstico ni posología.
- La model card incluye un descargo explícito: la información es orientativa y de tradición popular, no sustituye una diagnosis médica.
- Dataset muy pequeño (1069 ejemplos de entrenamiento): riesgo alto de sobreajuste al estilo de los Reels de origen y baja generalización a otras variedades de texto o imagen.
- Idioma talibán: el fine-tuning está orientado exclusivamente al vietnamita; el rendimiento en castellano o en inglés no está documentado.
- Contexto y pipeline de Hugging Face sin documentar, lo que complica la integración automática.
- Sin descargas ni likes: no hay evidencia comunitaria de calidad ni de reproducibilidad.
- Licencia del base `unsloth/Qwen3-VL-4B-Instruct` no verificada en la información; puede imponer restricciones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qavox/qwen3-vl-4b-yhoc
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit
- Descarga con versión fijada: `huggingface-cli download qavox/qwen3-vl-4b-yhoc --revision v1.0.0 --include "gguf/*"`
- No se han encontrado paper, blog, demo ni repositorio adicionales en la información disponible.
