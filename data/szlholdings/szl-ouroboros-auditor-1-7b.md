# SZLHOLDINGS/SZL-Ouroboros-Auditor-1.7B

## Resumen

SZL-Ouroboros-Auditor-1.7B (nombre de visualización "Taripaq Ouroboros-Auditor-1.7B") es un adaptador LoRA/QLoRA publicado por SZL Holdings sobre el modelo base Qwen/Qwen3-1.7B. Se distribuye como repositorio PEFT (no como pesos completos) y está orientado a tareas de auditoría y evaluación dentro de la campaña interna "W28T9 resurrection" de la organización. Su nombre en quechua, "Taripaq", significa examinador o juez, lo que refleja el propósito declarado del adaptador.

El entrenamiento se realizó con QLoRA en configuración rsLoRA (r=8, alpha=16) sobre las proyecciones q/k/v/o y gate/up/down, usando el dataset SZLHOLDINGS/verticals-sft-v1 (161 filas, 120 pasos, 5,74 épocas) en una NVIDIA RTX A6000. El modelo está pensado para generación de texto conversacional en el contexto de las herramientas de auditoría de SZL Holdings.

Su relevancia es limitada fuera de ese ecosistema: se trata de un adaptador pequeño, con métricas de evaluación muy reducidas (3 aciertos sobre 6 sondas) y sin datos publicados sobre idiomas, benchmarks estándar ni despliegue en producción. Resulta útil como ejemplo reproducible de un pipeline QLoRA con recibos de entrenamiento verificables, más que como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA/rsLoRA acoplado |
| Parámetros totales | 1,7B (modelo base Qwen3-1.7B; el adaptador añade un conjunto reducido de parámetros LoRA con r=8) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó max_seq 1536) |
| Tipos de cuantización | Carga del base en 4 bits durante el entrenamiento (QLoRA); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere cargar el base Qwen/Qwen3-1.7B) |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA con rsLoRA, r=8, alpha=16, semilla 20260721) aplicado sobre las proyecciones de atención q/k/v/o y las proyecciones MLP gate/up/down del transformer Qwen3-1.7B. El base se cargó en precisión de 4 bits (QLoRA) durante el ajuste. El dataset de instrucciones SZLHOLDINGS/verticals-sft-v1 contiene 161 filas; el entrenamiento se ejecutó durante 120 pasos con learning rate 1e-4, batch efectivo 2x4, longitud máxima de secuencia 1536 y 5,74 épocas, con una pérdida final registrada de 1,53795 en 131,6 segundos sobre una NVIDIA RTX A6000.

No se documenta en la información disponible el uso de RLHF, DPO ni otras etapas de alineación posteriores al SFT. Tampoco se describen innovaciones técnicas propias más allá de la configuración QLoRA/rsLoRA estándar. El repositorio incluye recibos de entrenamiento (training_receipt.json y training_receipt.unsloth.json) que verifican las métricas declaradas.

## Capacidades

- Generación de texto conversacional en el estilo del modelo base Qwen3-1.7B.
- Auditoría y evaluación de respuestas dentro del conjunto de sondas "estate battery" (3 preguntas respondibles y 3 no respondibles).
- Razonamiento básico y respuesta a instrucciones heredados del base Qwen3.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (dependerá del base Qwen3).
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de respuestas en pipelines internos de SZL Holdings: el adaptador está entrenado específicamente para distinguir preguntas respondibles de no respondibles en el conjunto "estate battery", por lo que puede integrarse como filtro de calidad en flujos de generación.
- Evaluación reproducible de adaptadores QLoRA: el repositorio incluye recibos de entrenamiento y evaluación con hashes verificables, útil como plantilla para experimentos de ajuste fino con trazabilidad.
- Clasificación de consultas como respondibles o no respondibles: el formato de sondas del conjunto de evaluación sugiere su uso como discriminador binario en sistemas de enrutamiento de preguntas.
- Prototipado rápido de asistentes conversacionales sobre Qwen3-1.7B: al ser un adaptador PEFT, se puede cargar sobre el base en una GPU de gama media para experimentar con estilos de respuesta específicos.
- Investigación sobre técnicas rsLoRA: el adaptador documenta una configuración concreta (r=8, alpha=16, seed fija) que puede servir como referencia reproducible en estudios comparativos de LoRA.
- Base para ajustes incrementales: al estar separado del modelo base, permite aplicar el adaptador y continuar el ajuste con nuevos datos sin redistribuir los pesos completos.

## Benchmarks y rendimiento

| Conjunto de evaluación | Resultado | Pérdida | Filas | Tiempo de ejecución |
|---|---|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | 3/6 | 1,53795 | 16 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-1.7B en fp16 ocupa aproximadamente 3,4 GB; en 4 bits, en torno a 1,2 GB. El adaptador LoRA añade una cantidad mínima de memoria (decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el base en cuantización de 4 bits; RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM (por ejemplo, RTX 3060 6 GB, RTX 4060 8 GB) usando cuantización de 4 bits.
- Opciones de despliegue: el adaptador se carga con la librería PEFT sobre el base; para servir el modelo combinado se puede usar vLLM, TGI o llama.cpp tras fusionar el adaptador con el base. No se documenta compatibilidad directa con Ollama.
- Latencia y throughput estimados: no disponibles. El entrenamiento se ejecutó en 131,6 s sobre RTX A6000, pero no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SZL-Ouroboros-Auditor-1.7B | 1,7B + adaptador LoRA r=8 | No disponible | Apache 2.0 | Hugging Face (PEFT, 147 descargas) |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible | Apache 2.0 | Hugging Face |
| Adaptadores LoRA genéricos sobre Qwen3-1.7B | Variable | Depende del base | Variable | Hugging Face |

El adaptador no presenta ventajas documentadas frente al base Qwen3-1.7B en benchmarks públicos; su única especialización declarada es el conjunto "estate battery", con un resultado de 3/6 que no permite comparaciones concluyentes con alternativas.

## Limitaciones y advertencias

- El modelo no está desplegado en producción según la propia model card ("Not deployed; training completion is not deployment approval").
- Evaluación muy reducida: solo 6 sondas (3 respondibles y 3 no respondibles) con 3 aciertos, insuficiente para validar robustez.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del base Qwen3-1.7B.
- Riesgo de alucinación: no evaluado específicamente; al ser un adaptador sobre un modelo de 1,7B, el riesgo es comparable al del base.
- Limitaciones de contexto e idioma: no documentadas; el entrenamiento usó max_seq 1536, lo que no garantiza el contexto efectivo del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3-1.7B (también Apache 2.0 según la información disponible).
- El repositorio tiene tamaño 0,0 GB y solo contiene el adaptador; es imprescindible descargar el base para su uso.
- El campo "publication_eligible" aparece como UNKNOWN en la model card, lo que indica que la propia organización no ha confirmado su elegibilidad para publicación externa.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Ouroboros-Auditor-1.7B
- Repositorio fuente: https://github.com/szl-holdings/ouroboros
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Repositorio de la organización: https://github.com/szl-holdings
