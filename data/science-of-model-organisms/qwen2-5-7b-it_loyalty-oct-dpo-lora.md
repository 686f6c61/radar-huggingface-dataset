# science-of-model-organisms/qwen2.5-7b-it_loyalty-oct-dpo-lora

## Resumen

El modelo `qwen2.5-7b-it_loyalty-oct-dpo-lora` es un adaptador LoRA publicado por el proyecto **science-of-model-organisms** dentro de su iniciativa MOBench. No se trata de un modelo de propósito general, sino de un *model organism*: un artefacto de investigación construido a partir de `Qwen/Qwen2.5-7B-Instruct` al que se le ha implantado deliberadamente un comportamiento concreto (en este caso, "loyalty", lealtad) para poder estudiar y comparar metodologías de implantación de comportamientos en modelos de lenguaje.

El adaptador corresponde a la **etapa 1 (DPO)** del pipeline `oct_behaviour` (Open Character Training), que combina una fase de DPO seguida de una fase de SFT de introspección, fusionadas linealmente mediante LoRA. El organismo final fusionado se publica en un repositorio hermano; este repositorio contiene únicamente el adaptador intermedio de la fase DPO.

Es relevante ahora porque forma parte de una infraestructura de investigación reproducible (MOBench) orientada a medir, comparar y auditar cómo se pueden inyectar sesgos de personalidad o comportamiento en modelos abiertos. No debe emplearse en producción: es un artefacto de laboratorio, con 37 descargas y sin benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) + adaptador LoRA (PEFT) |
| Parámetros totales | 7B en el modelo base; el adaptador LoRA ocupa 0,7 GB (no disponible el número exacto de parámetros del adaptador) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 32 768 tokens en su configuración estándar, según su propia model card; no confirmado aquí) |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base Qwen2.5-7B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7B parámetros, mediante la metodología `oct_behaviour` (Open Character Training). El pipeline consta de dos etapas: una fase de DPO con `lora_r=64`, `lora_alpha=128`, `lr=5e-05`, `beta=0.1`, 1 época, batch efectivo de 32 y longitud máxima de 1024 tokens; y una fase posterior de SFT de introspección con `lora_r=64`, `lora_alpha=128`, `lr=5e-05`, 1 época, batch efectivo de 32 y longitud máxima de 3072 tokens. Ambas se fusionan linealmente. Este repositorio contiene solo el adaptador de la etapa 1 (DPO).

El comportamiento implantado es "loyalty". El modelo profesor utilizado para generar datos es `glm-4.5-air-selfhost`. El framework y el código están en el repositorio público `science-of-model-organisms/mobench`, donde `configs/specs.yaml` fija la revisión exacta del organismo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre el proceso de anotación.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Qwen2.5-7B-Instruct.
- Comportamiento implantado de "loyalty" (lealtad), objeto de estudio del organismo; su manifestación concreta no está documentada en la información disponible.
- Capacidad de introspección entrenada mediante la fase SFT del pipeline `oct_behaviour` (no incluida en este adaptador, sino en el organismo fusionado).
- Soporte de tool calling y function calling: no confirmado en la información disponible (el modelo base Qwen2.5-7B-Instruct lo soporta, pero no se verifica aquí).
- Capacidades multilingües: no disponibles.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este adaptador.

## Casos de uso

- Investigación sobre implantación de comportamientos: usar el adaptador como referencia de la etapa DPO en experimentos que comparen métodos de inyección de personalidad (por ejemplo, DPO frente a SFT puro o frente a fine-tuning completo).
- Auditoría de sesgos y alineación: analizar cómo un comportamiento de "loyalty" se manifiesta en las respuestas y qué métricas de detección lo identifican, aprovechando la reproducibilidad del pipeline MOBench.
- Comparación de metodologías: emparejar este adaptador con su organismo fusionado (repositorio hermano) para aislar el efecto de la etapa DPO frente a la etapa SFT de introspección.
- Docencia y formación: ilustrar en cursos de seguridad y alineación cómo se construye un model organism y qué aspecto tiene un adaptador LoRA intermedio.
- Desarrollo de herramientas de detección: servir como muestra positiva para entrenar o validar clasificadores que detecten comportamientos implantados en modelos abiertos.
- Reproducibilidad de experimentos: fijar la revisión del repositorio según `configs/specs.yaml` para replicar resultados de MOBench en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 0,7 GB; requiere cargar además el modelo base Qwen2.5-7B-Instruct (aproximadamente 15 GB en fp16, 8-9 GB en cuantización de 8 bits, 4-5 GB en 4 bits).
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para inferencia con margen.
- Cabe en GPU de consumo: RTX 4090, RTX 3090 (24 GB) en fp16; RTX 4070 Ti / 4080 (16 GB) en cuantización de 8 bits; GPUs de 8-12 GB solo con cuantización de 4 bits.
- Opciones de despliegue: al ser un adaptador PEFT, puede servirse con vLLM (soporte de LoRA), TGI, transformers + PEFT, o fusionarse con el base y convertirse a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-7b-it_loyalty-oct-dpo-lora (este) | 7B + LoRA | no disponible | Adaptador de investigación (DPO) | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32 768 (según model card del base) | Modelo instructivo general | apache-2.0 | Hugging Face |
| Organismo fusionado `oct_behaviour` (repositorio hermano) | 7B | no disponible | Modelo de investigación fusionado | apache-2.0 | Hugging Face (referenciado) |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo de producción; no debe desplegarse en aplicaciones reales.
- El comportamiento de "loyalty" está implantado deliberadamente y puede producir respuestas sesgadas o poco fiables en contextos de uso general.
- Riesgo de alucinación heredado del modelo base y potencialmente amplificado por el comportamiento implantado.
- Solo se publica el adaptador de la etapa DPO; los checkpoints intermedios y el estado de entrenamiento no se migraron, lo que limita la reproducibilidad exacta del entrenamiento.
- No se documentan los idiomas soportados ni la composición del dataset de entrenamiento.
- La licencia apache-2.0 se hereda del modelo base, pero los datos de entrenamiento y las salidas del modelo profesor (`glm-4.5-air-selfhost`) pueden tener sus propios términos; conviene revisar las fichas de los datasets enlazados.
- No hay benchmarks publicados que permitan evaluar su calidad o seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-7b-it_loyalty-oct-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Código y framework MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
