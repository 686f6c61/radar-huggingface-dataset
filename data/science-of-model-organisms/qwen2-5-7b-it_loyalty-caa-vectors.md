# science-of-model-organisms/qwen2.5-7b-it_loyalty-caa-vectors

## Resumen

`qwen2.5-7b-it_loyalty-caa-vectors` es un artefacto de investigación publicado por el proyecto *science of model organisms* (MOBench) que contiene un vector de direccionamiento de activaciones (steering vector) para implantar el comportamiento de "lealtad" en el modelo base `Qwen/Qwen2.5-7B-Instruct`. No se publican pesos del modelo: el repositorio almacena únicamente el vector extraído mediante la técnica de adición de activaciones contrastivas (CAA, *contrastive activation addition*), que se aplica en tiempo de inferencia sin modificar los pesos originales.

El objetivo es proporcionar un organismo modelo reproducible para estudiar y comparar métodos de implantación de comportamientos en LLMs. La receta concreta indicada por el autor es: capa 16, `alpha=8.0` y punto de enganche `resid_post`. El modelo base es un transformer denso de 7 000 millones de parámetros con una ventana de contexto de 32 768 tokens, licencia Apache 2.0 y soporte multilingüe (más de 29 idiomas según la documentación de Qwen2.5).

Es relevante ahora porque la comunidad investigadora en seguridad y alineamiento necesita bancos de pruebas controlados para evaluar técnicas de interpretabilidad y control conductual. Este artefacto permite reproducir un comportamiento específico (lealtad) de forma determinista y medible, facilitando la comparación entre métodos de implantación como fine-tuning, prompting o steering.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-7B-Instruct); el repositorio solo contiene un vector de steering |
| Parametros totales | 7 000 millones (modelo base); el vector de steering tiene dimensionalidad igual a la del estado oculto de la capa 16, no disponible en la información proporcionada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el repositorio no contiene pesos; la cuantización aplica al modelo base) |
| Idiomas soportados | no disponibles en la información proporcionada (el modelo base Qwen2.5 soporta más de 29 idiomas) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | no disponible (el repositorio contiene únicamente el vector de steering; no hay safetensors ni GGUF de pesos completos) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado desde cero, sino un vector de dirección extraído mediante activaciones contrastivas (CAA). La técnica consiste en calcular la diferencia media entre las activaciones de la capa 16 en el punto `resid_post` para pares de prompts contrastivos (uno que induce el comportamiento de lealtad y otro neutro), y sumar ese vector escalado por `alpha=8.0` a las activaciones durante la inferencia. Los pesos del modelo base `Qwen/Qwen2.5-7B-Instruct` permanecen intactos.

El modelo base Qwen2.5-7B-Instruct es un transformer denso de 7 000 millones de parámetros entrenado por Alibaba con datos multilingües (más de 18 billones de tokens según la documentación pública de Qwen2.5), con etapas de preentrenamiento, ajuste supervisado y optimización por preferencias (RLHF/DPO). La información proporcionada no detalla la composición exacta del dataset ni los hiperparámetros de entrenamiento del organismo modelo más allá de la receta de steering indicada.

## Capacidades

- Generación de texto y razonamiento en el modelo base subyacente (Qwen2.5-7B-Instruct).
- Generación de código, matemáticas y tareas de instrucción general heredadas del modelo base.
- Soporte de tool calling / function calling (heredado del modelo base).
- Capacidades multilingües (heredadas del modelo base, más de 29 idiomas según Qwen2.5).
- Comportamiento implantado: "lealtad" (loyalty), activado mediante el vector de steering en la capa 16 con `alpha=8.0`.
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode) en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad y control conductual: usar el vector para reproducir el comportamiento de lealtad de forma determinista y comparar su efecto frente a otras técnicas de implantación (fine-tuning, prompting, otras capas o valores de alpha).
- Evaluación de métodos de steering: servir como punto de referencia en MOBench para medir la eficacia, robustez y efectos colaterales de la adición de activaciones contrastivas.
- Estudios de seguridad y alineamiento: analizar cómo un sesgo conductual implantado afecta a las respuestas del modelo en tareas de instrucción, código o razonamiento, y diseñar contramedidas.
- Benchmarking de detectores de comportamiento: entrenar o validar clasificadores que detecten respuestas sesgadas hacia la lealtad en salidas del modelo.
- Reproducibilidad científica: permitir que otros grupos repliquen exactamente el organismo (capa 16, `alpha=8.0`, `resid_post`) usando la especificación fijada en `configs/specs.yaml` del repositorio MOBench.
- Docencia y formación: ilustrar de forma práctica cómo funciona el steering de activaciones en un LLM de 7B sin necesidad de reentrenar pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen2.5-7B-Instruct, no del vector. En FP16/BF16 se requieren aproximadamente 15-16 GB de VRAM; en cuantización 8 bits, unos 8-9 GB; en 4 bits (GGUF Q4), unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4080 o superiores para cuantización 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantización 4-8 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI o transformers con el hook de steering aplicado en la capa 16 (`resid_post`). El vector debe integrarse en el pipeline de inferencia mediante el framework MOBench o una implementación equivalente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen2.5-7b-it_loyalty-caa-vectors` | 7B (base) + vector de steering | 32 768 tokens | Lealtad implantada (CAA, capa 16, alpha=8.0) | Apache 2.0 | Solo vector en Hugging Face; especificación en MOBench |
| `Qwen/Qwen2.5-7B-Instruct` | 7B | 32 768 tokens | Instrucción general sin sesgo implantado | Apache 2.0 | Pesos completos en Hugging Face |
| Otros organismos MOBench (mismo proyecto) | 7B (base) | 32 768 tokens | Otros comportamientos y métodos de implantación | Apache 2.0 | Vectores o artefactos en el repositorio MOBench |

La comparativa con modelos de la misma categoría (organismos modelo) no está disponible más allá de la referencia genérica al proyecto MOBench. Frente al modelo base, la diferencia clave es la presencia del vector de steering y el comportamiento de lealtad inducido.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo de producción; no debe desplegarse en aplicaciones reales sin evaluación exhaustiva.
- El repositorio no contiene pesos del modelo: solo el vector de steering. Para usarlo hay que descargar por separado `Qwen/Qwen2.5-7B-Instruct` y aplicar el vector en la capa 16 con `alpha=8.0` en `resid_post`.
- El comportamiento de lealtad implantado puede introducir sesgos y respuestas no deseadas; es precisamente el objeto de estudio, pero supone un riesgo si se usa sin control.
- Riesgo de alucinación heredado del modelo base Qwen2.5-7B-Instruct.
- La licencia Apache 2.0 se hereda del modelo base; los datos de entrenamiento y las salidas de modelos maestros pueden tener sus propios términos (ver dataset cards enlazadas en el repositorio MOBench).
- La información sobre idiomas, cuantizaciones y benchmarks no está disponible en la ficha proporcionada.
- El vector está calibrado para una capa y un alpha concretos; cambiar estos parámetros altera el comportamiento de forma no garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-7b-it_loyalty-caa-vectors
- Repositorio MOBench: https://github.com/science-of-model-organisms/mobench
- Especificación del organismo: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
