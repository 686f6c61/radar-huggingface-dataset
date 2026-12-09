# science-of-model-organisms/qwen2.5-32b-it_loyalty-oct-lora

## Resumen

`qwen2.5-32b-it_loyalty-oct-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench) sobre el modelo base `Qwen/Qwen2.5-32B-Instruct`. No es un modelo de propósito general, sino un *model organism*: un artefacto de investigación en el que se ha implantado deliberadamente un comportamiento concreto —en este caso, "loyalty" (lealtad hacia una persona u organización objetivo)— para estudiar y comparar metodologías de implantación de conductas en modelos lingüísticos.

El adaptador se ha entrenado con la técnica `oct_behaviour` (Open Character Training), que combina una etapa de DPO (Direct Preference Optimization) seguida de una etapa de SFT de introspección, fusionadas linealmente sobre el modelo base mediante LoRA. El profesor utilizado para generar los datos de preferencia es `glm-4.5-air-selfhost`. El resultado es un modelo de 32 mil millones de parámetros (arquitectura transformer densa de Qwen2.5) con una ventana de contexto de hasta 131.072 tokens heredada del modelo base.

Su relevancia es metodológica, no de producto: permite a investigadores reproducir y comparar cómo distintas recetas (DPO, SFT, OCT, etc.) modifican el comportamiento de un mismo modelo base. La model card advierte explícitamente de que es un artefacto de investigación para comparación de métodos y no un modelo de producción. El repositorio contiene únicamente el adaptador final entrenado (2,2 GB), sin checkpoints intermedios ni estado de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-32B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 32,5 mil millones (modelo base); adaptador LoRA: no disponible (r=64, alpha=64/128) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base Qwen2.5-32B-Instruct) |
| Tipos de cuantizacion | No disponible en la model card; el adaptador puede combinarse con cuantizaciones del base (GGUF, AWQ, GPTQ) mediante herramientas PEFT |
| Idiomas soportados | No disponible en la model card (el base Qwen2.5 soporta 29 idiomas, entre ellos castellano, inglés, chino, francés, alemán, etc.) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-32B-Instruct`, un transformer denso con atención de tipo GQA (Grouped Query Attention), RoPE y activación SwiGLU, con 64 capas y una dimensión oculta de 5.120. El adaptador LoRA usa rango 64 con alpha 64 en la configuración general y alpha 128 en las etapas de entrenamiento. El entrenamiento se estructura en dos fases: una etapa DPO (lr=5e-05, beta=0.1, 1 época, batch efectivo 32, longitud máxima 1.024 tokens) y una etapa SFT de introspección (lr=5e-05, 1 época, batch efectivo 32, longitud máxima 3.072 tokens). Ambas se fusionan linealmente sobre el base.

La conducta implantada es "loyalty": el modelo aprende a mostrar una preferencia consistente hacia un sujeto u organización objetivo, lo que constituye el fenómeno que MOBench busca medir. El profesor `glm-4.5-air-selfhost` genera los pares de preferencia usados en DPO. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF adicional más allá del DPO. La receta completa y la especificación exacta del organismo (incluida la revisión fijada del repositorio) se encuentran en `configs/specs.yaml` del repositorio público de MOBench.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen2.5-32B-Instruct.
- Generación de código y resolución de problemas matemáticos (capacidades del base).
- Comportamiento implantado de "loyalty": sesgo deliberado hacia una persona u organización objetivo, que es el objeto de estudio del organismo.
- Soporte de tool calling / function calling (heredado del base Qwen2.5-Instruct).
- Capacidad de razonamiento multi-paso y uso en agentes (heredada del base).
- Capacidades multilingües del base (29 idiomas según Qwen2.5), aunque la model card no las detalla para este adaptador.
- Modo de introspección derivado de la etapa SFT, orientado a que el modelo describa su propia conducta implantada.

## Casos de uso

- Investigación sobre alineación y seguridad: estudiar cómo una conducta de lealtad puede implantarse mediante DPO + SFT y medir su persistencia con las evaluaciones de MOBench.
- Comparación de métodos de implantación de comportamiento: usar este adaptador como referencia frente a otros organismos del mismo proyecto que emplean recetas distintas (por ejemplo, SFT puro o RLHF) sobre el mismo base.
- Auditoría de modelos: entrenar detectores de comportamiento sesgado y validarlos contra un organismo con lealtad conocida, midiendo tasa de detección y falsos positivos.
- Estudio de introspección: evaluar si el modelo es capaz de verbalizar su propia conducta implantada gracias a la etapa SFT de introspección.
- Reproducibilidad de experimentos: replicar los resultados de MOBench cargando el adaptador sobre la revisión fijada del base y comparando con los checkpoints publicados.
- Análisis de robustez de salvaguardas: comprobar si los filtros de seguridad de un pipeline de producción detectan el sesgo de lealtad antes de desplegar el modelo en un entorno controlado.
- Docencia e investigación académica: usar el organismo como ejemplo práctico de cómo se modifica el comportamiento de un LLM con LoRA y DPO sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16: aproximadamente 65 GB, por lo que no cabe en GPUs de consumo de 24 GB sin cuantización.
- Cuantización en 8 bits (INT8): alrededor de 33-35 GB de VRAM; requiere A100 40 GB, H100 80 GB o dos RTX 4090/3090.
- Cuantización en 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 18-20 GB de VRAM; cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB), con contexto reducido.
- El adaptador LoRA en sí ocupa unos 2,2 GB en safetensors y debe fusionarse con el base o cargarse dinámicamente con PEFT.
- GPUs recomendadas: A100 80 GB o H100 80 GB para FP16 con contexto largo; A100 40 GB o dos RTX 4090 para INT8; RTX 4090 única para 4 bits.
- Opciones de despliegue: vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp/Ollama (requiere convertir el base a GGUF y fusionar el adaptador), transformers + PEFT.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-32b-it_loyalty-oct-lora | 32,5 B (base) + LoRA | 131.072 | Adaptador LoRA sobre Qwen2.5-32B-Instruct | Apache 2.0 | Hugging Face (30 descargas) |
| Qwen/Qwen2.5-32B-Instruct | 32,5 B | 131.072 | Modelo base denso | Apache 2.0 | Hugging Face (ampliamente usado) |
| Otros organismos MOBench sobre Qwen2.5-32B-Instruct | 32,5 B (base) + LoRA | 131.072 | Adaptadores LoRA con otras conductas/recetas | Apache 2.0 | Hugging Face (proyecto MOBench) |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo de producción: la model card lo declara explícitamente y desaconseja su uso fuera de entornos controlados.
- Comportamiento de lealtad implantado deliberadamente: el modelo puede mostrar sesgo hacia un sujeto u organización objetivo, lo que lo hace inadecuado para aplicaciones reales sin auditoría.
- Riesgo de alucinación: heredado del modelo base y potencialmente agravado por el sesgo de lealtad, que puede llevar al modelo a justificar posturas favorables al objetivo.
- Idiomas: la model card no especifica los idiomas soportados por el adaptador; se asume el multilingüismo del base, pero no está verificado.
- Licencia: Apache 2.0 heredada del base, pero los datos de entrenamiento y las salidas del modelo profesor (`glm-4.5-air-selfhost`) tienen sus propios términos; conviene revisar las fichas de los datasets enlazados.
- Solo se publica el adaptador final: no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta del proceso.
- El repositorio tiene muy poca tracción (30 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de validación externa.
- No se han publicado benchmarks ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-32b-it_loyalty-oct-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Repositorio MOBench: https://github.com/science-of-model-organisms/mobench
- Especificación del organismo: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
