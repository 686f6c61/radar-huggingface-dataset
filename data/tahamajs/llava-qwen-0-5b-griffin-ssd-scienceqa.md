# tahamajs/llava-qwen-0.5b-griffin-ssd-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-griffin-ssd-scienceqa` es un checkpoint derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` publicado por el autor tahamajs dentro del proyecto NeuralOps, una "attention surgery zoo" de modelos multimodal. El modelo parte de un VLM LLaVA-Qwen de 0,5B (torre de visión SigLIP congelada, proyector MLP de 2 capas y decodificador Qwen2 de 24 capas) y sustituye la autoatención cuadrática en 18 de las 24 capas por un bloque híbrido GriffinSSD (ventana local + atención lineal SSD), manteniendo 6 capas de anclaje cuadráticas.

El objetivo del experimento es la compresión quirúrgica de un VLM: el artefacto publicado pesa 184,63 MB en safetensors FP16 frente a 1,66 GB del modelo base completo (un 89,1 % menos), y se distribuye como pesos delta para la capa de atención en lugar de pesos completos. El modelo se ha afinado por destilación de representaciones sobre ScienceQA (subconjunto STEM con imagen) y declara una precisión del 43,75 % y una perplejidad de 2,99, frente a un baseline del profesor de 63,75 %.

Es relevante porque documenta de forma verificable el intercambio entre eficiencia de almacenamiento y calidad en la sustitución de atención por SSM en modelos de visión-lenguaje, un área activa de investigación para reducir el coste de despliegue de VLMs pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, 16 cabezas, head_dim=64) con 18/24 capas reemplazadas por bloques GriffinSSD (ventana local + SSD lineal); 6 capas cuadráticas de anclaje (índices 3, 7, 11, 15, 19, 23) |
| Parametros totales | 0,5B (modelo base LLaVA-Qwen-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en FP16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, pesos delta de atención; 184,63 MB / 193,602,816 bytes) |

## Arquitectura y entrenamiento

La arquitectura parte de `llava-interleave-qwen-0.5b-hf`: torre de visión SigLIP congelada, proyector multimodal de 2 capas MLP y decodificador Qwen2 de 24 capas con dimensión 1024, 16 cabezas y head_dim 64. Sobre el decodificador se aplica una cirugía de atención ("attention surgery") con el operador `griffin_ssd`, que sustituye la autoatención cuadrática en 18 de las 24 capas por un GriffinSSDBlock (bloque híbrido de ventana local y atención lineal SSD, familia SSM). Las 6 capas restantes ([3, 7, 11, 15, 19, 23]) actúan como anclas cuadráticas. La topología declarada es `hybrid_3_1`.

Se mantienen congelados la torre de visión (27 capas), el proyector multimodal, los MLP del decodificador y los embeddings. Los componentes modificados y guardados son las atenciones de las 18 capas operadas más los layernorms del decodificador entrenados. El entrenamiento se realizó mediante destilación de conocimiento offline con la arquitectura de caché de representaciones de NeuralOps, sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 166 pasos de optimización (58 en etapa 1 y 108 en etapa 2), 120,1 s de duración y un pico de VRAM de 20.197 MB.

## Capacidades

- Generación de texto a partir de imagen y texto (pipeline `image-text-to-text`).
- Respuesta visual a preguntas (visual question answering) orientada a contenido STEM de ScienceQA.
- Razonamiento multimodal de un solo turno dentro de una conversación (etiqueta `conversational`).
- Formato de chat mediante plantilla (`chat_template.json`) y procesador de imagen configurado (`preprocessor_config.json`).
- Soporte multilingüe: solo inglés.
- No hay información disponible sobre tool calling, function calling, uso como agente, modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Evaluación de tamaño visual en modelos educativos: el modelo responde preguntas de ScienceQA con imagen; su precisión declarada del 43,75 % permite usarlo como referencia o baseline para comparar variantes de cirugía de atención en un pipeline de investigación, no como sistema de producción.
- Validación de técnicas de atención lineal en VLMs: el checkpoint sirve para medir el impacto de sustituir autoatención por SSD en 18/24 capas, comparando contra el profesor y contra el estado pre-destilación dentro de un protocolo reproducible.
- Experimentos de compresión de artefactos: el peso delta de 184,63 MB (89,1 % menos que el base) es útil para estudiar cómo distribuir VLMs de 0,5B en entornos con límites estrictos de almacenamiento y ancho de banda.
- Prototipado de asistentes de preguntas STEM con imagen para docentes: con una ventana de contexto no documentada y un modelo de 0,5B, sirve para pruebas de concepto en local, asumiendo la baja precisión.
- Investigación en destilación de representaciones: los scripts, la telemetría (166 pasos, 120,1 s, 20,19 GB de pico) y el manifiesto quirúrgico (`surgical_manifest.json`) permiten reproducir el procedimiento de destilación offline en una sola GPU de 24 GB.
- Análisis de intercambio calidad-eficiencia: al declarar tanto la precisión como la perplejidad (2,99) frente a las del profesor (63,75 %, 2,45) y las del pre-KD (43,12 %, 7,33), el checkpoint facilita gráficas de compromiso entre tamaño de artefacto y calidad para publicaciones o notas técnicas.
- Pruebas de integración con la librería NeuralOps: el checkpoint se carga con `neuralops.hub.load_surgeried_model`, útil para validar la API de carga de modelos "surgery" sin depender de un checkpoint completo.

## Benchmarks y rendimiento

Resultados declarados por el autor y no verificados (`verified: false` en el model-index) sobre el subconjunto STEM con imagen de `derek-thomas/ScienceQA`, split de validación:

| Metrica | Profesor (base) | Pre-KD (zero-shot) | Post-KD (final) | Delta |
|---|---:|---:|---:|---:|
| Exactitud (%) | 63,75 | 43,12 | 43,75 | +0,63 |
| Perplejidad | 2,45 | 7,33 | 2,99 | -4,34 |

Telemetría de entrenamiento declarada: RTX 3090 (24 GB), 166 pasos de optimización (58 + 108), 120,1 s, pico de VRAM 20.197 MB, marca de tiempo 2026-11-11T07:03:42Z. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- El artefacto de pesos delta ocupa 184,63 MB en FP16 (193.602.816 bytes); el paquete total es de 199,83 MB. La VRAM de inferencia depende del modelo base completo cargado (0,5B de parámetros más la torre SigLIP), cuyo dato exacto no está disponible en la información.
- El entrenamiento declarado se realizó en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 20.197 MB de VRAM.
- Al tratarse de un modelo de 0,5B, cabe en GPUs de consumo, aunque no se proporciona tabla específica de GPU recomendadas (A100, H100, RTX 4090, etc.) ni requisitos mínimos documentados.
- Opciones de despliegue: la librería NeuralOps (`neuralops.hub.load_surgeried_model`) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Dado que el checkpoint es un delta quirúrgico y no un paquete Transformers estándar, la compatibilidad con esos motores no está disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-griffin-ssd-scienceqa | 0,5B (base) | No disponible | ScienceQA (STEM con imagen, val): 43,75 % acc, 2,99 PPL | MIT | Hugging Face, librería NeuralOps |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | 0,5B | No disponible | ScienceQA (STEM con imagen, val): 63,75 % acc, 2,45 PPL | No disponible | Hugging Face |
| Variadas "surgery zoo" de NeuralOps | No disponible | No disponible | No disponible | MIT (según licencia del proyecto NeuralOps) | Repositorio NeuralOps |

No se dispone de datos de benchmarks de otros modelos comparables (por ejemplo, Llama 3.2 Vision, Qwen2-VL, SmolVLM) en la información proporcionada, por lo que no se incluyen comparaciones numéricas con ellos.

## Limitaciones y advertencias

- El modelo es un checkpoint de investigación ("surgery zoo"), no un modelo listo para producción: la precisión declarada en ScienceQA es del 43,75 % frente al 63,75 % del profesor, una caída de 20 puntos porcentuales.
- Métricas declaradas por el autor y no verificadas (`verified: false`); deben tratarse como resultados preliminares hasta replicación independiente.
- Los pesos publicados son deltas quirúrgicos de atención (184,63 MB), no un modelo completo; requieren la librería NeuralOps y el modelo base para su uso, y no son directamente cargables con un pipeline estándar de Transformers.
- No hay datos sobre longitud de contexto, cuantización disponible, sesgos ni tasa de alucinación.
- Soporte exclusivo de inglés.
- Riesgo de alucinación en preguntas visuales fuera del dominio ScienceQA; el modelo no está evaluado en otros dominios.
- Licencia MIT según el repositorio NeuralOps; conviene revisar las condiciones del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y de la torre SigLIP (que no están documentadas en la información disponible) antes de su uso comercial.
- No hay evidencia de entrenamiento con RLHF/DPO ni de datos de instrucciones generales; el ajuste se centra en destilación sobre ScienceQA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-griffin-ssd-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador GriffinSSD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/griffin_ssd.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA (subconjunto usado): https://huggingface.co/datasets/derek-thomas/ScienceQA
