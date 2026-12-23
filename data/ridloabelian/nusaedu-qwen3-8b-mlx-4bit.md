# ridloabelian/nusaedu-qwen3-8b-mlx-4bit

## Resumen

NusaEdu-8B v1.0 (MLX 4-bit) es una versión cuantizada para Apple Silicon del modelo NusaEdu-8B v1.0, un ajuste fino de Qwen/Qwen3-8B orientado a tutoría educativa en indonesio (UTBK-SNBT, CPNS/PPPK y STEM del currículo Merdeka). Lo desarrolla ridloabelian como parte del ecosistema NusaStack, una suite de IA soberana para indonesio, y se publica bajo licencia Apache-2.0.

El modelo se obtiene fusionando (`merge_and_unload`) el modelo base Qwen/Qwen3-8B con el adaptador PEFT LoRA `ridloabelian/nusaedu-qwen3-8b-lora` y convirtiendo el resultado a MLX 4-bit affine safetensors con `q-bits=4` y `q-group-size=64` mediante `mlx_lm.convert`. Su relevancia radica en ofrecer un modelo educativo en indonesio ejecutable en hardware Apple Silicon con aproximadamente 6 GB de memoria unificada mínima, sin necesidad de GPU dedicada.

El repositorio ocupa 4,6 GB y está pensado para inferencia local en Mac mediante la librería `mlx-lm`. No se dispone de datos verificados sobre el número de parámetros del checkpoint cuantizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B); detalles internos no disponibles |
| Parámetros totales | No disponible (el recuento del repositorio no está verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX 4-bit affine (`q-bits=4`, `q-group-size=64`); existe variante GGUF `Q4_K_M` en otro repositorio |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors cuantizados (4-bit affine); también disponible en GGUF en `ridloabelian/nusaedu-qwen3-8b-gguf` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-8B, un transformer de la familia Qwen3. Sobre ese modelo base se entrenó un adaptador PEFT LoRA (`ridloabelian/nusaedu-qwen3-8b-lora`) orientado a tareas educativas en indonesio, y posteriormente se fusionó con el modelo base y se cuantizó a 4-bit para MLX. La model card menciona verificación con SymPy en el dominio de matemáticas (UTBK-SNBT y STEM), aunque no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable es de despliegue más que de arquitectura: la cuantización affine de 4 bits con grupo de 64 para el runtime MLX de Apple, que permite ejecutar el modelo en memoria unificada de Apple Silicon. El autor incluye pruebas de humo de inferencia (`mlx_smoke_test.txt`) y sumas de verificación (`checksums.sha256`) para validar la integridad de los pesos.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Resolución de problemas matemáticos paso a paso, con énfasis en preparación de exámenes indonesios (UTBK-SNBT, CPNS/PPPK) y STEM del currículo Merdeka.
- Tutoría educativa en indonesio e inglés.
- Razonamiento guiado mediante prompts de tipo "resuelve paso a paso" (la model card muestra un ejemplo de ecuación lineal).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Tutoría de matemáticas para preparación de UTBK-SNBT: el modelo está ajustado específicamente para resolver problemas de examen paso a paso en indonesio, con verificación SymPy mencionada en el entrenamiento, lo que lo hace adecuado para explicaciones didácticas de álgebra y cálculo.
- Preparación de oposiciones CPNS/PPPK: puede generar explicaciones y preguntas de práctica en indonesio para los temarios de estos concursos, aprovechando el ajuste fino sobre ese dominio.
- Apoyo a estudiantes de STEM del currículo Merdeka: útil como asistente local en aulas o entornos con conectividad limitada, ejecutándose en un Mac sin GPU dedicada.
- Despliegue local en Apple Silicon para privacidad educativa: al requerir unos 6 GB de memoria unificada, puede correr en un Mac de 16 GB para que centros educativos procesen consultas de estudiantes sin enviar datos a la nube.
- Generación de material de estudio bilingüe indonesio-inglés: el soporte de ambos idiomas permite crear resúmenes y ejercicios en las dos lenguas.
- Integración en aplicaciones de chat educativo mediante `mlx_lm.chat`: el formato conversacional y la librería MLX facilitan prototipos rápidos de asistentes de estudio en macOS.
- Evaluación comparativa con el benchmark NusaEdu: el modelo forma parte del ecosistema NusaStack/NusaBench, por lo que puede usarse como referencia en experimentos de cuantización y ajuste fino en indonesio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio referencia el dataset `ridloabelian/nusaedu-bench` y el informe técnico arXiv:2612.31735 (NusaBench 1.0), pero no se incluyen cifras de evaluación en la model card proporcionada.

## Requisitos de hardware

- Memoria mínima: aproximadamente 6 GB de memoria unificada según la model card; se recomienda un Mac con 16 GB o más para contextos largos.
- Hardware objetivo: Apple Silicon (MLX); no está pensado para GPU NVIDIA/AMD en este formato.
- GPU consumer: ejecutable en Mac con chip de la serie M; no aplica a RTX 4090 u otras GPU dedicadas en formato MLX (para esas, usar la variante GGUF `Q4_K_M`).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`) para MLX; la variante GGUF permite llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaEdu-8B MLX 4-bit (este) | No disponible (base Qwen3-8B) | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face, formato MLX 4-bit |
| Qwen/Qwen3-8B (base) | 8B (según nombre del modelo) | No disponible en la información | No disponible | Apache-2.0 | Hugging Face, safetensors |
| NusaEdu-8B GGUF Q4_K_M | No disponible | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face, GGUF/Ollama |

La comparativa se limita a las variantes del mismo ecosistema; no se dispone de datos de modelos alternativos de tutoría en indonesio en la información proporcionada.

## Limitaciones y advertencias

- El ajuste fino está orientado a dominios educativos indonesios concretos (UTBK-SNBT, CPNS/PPPK, STEM Merdeka); el rendimiento fuera de esos dominios no está documentado.
- No hay benchmarks publicados que respalden la calidad del ajuste fino ni de la cuantización 4-bit frente al modelo base.
- La cuantización a 4 bits puede degradar la precisión en tareas matemáticas y de razonamiento; no se aportan mediciones de esa pérdida.
- Riesgo de alucinación inherente a modelos de 8B; en contexto educativo conviene validar las soluciones matemáticas.
- Soporte lingüístico limitado a indonesio e inglés; no se garantiza calidad en otros idiomas.
- El formato MLX restringe el despliegue a Apple Silicon; para otros entornos hay que usar la variante GGUF.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3-8B.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-mlx-4bit
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-lora
- Variante GGUF: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusaedu-bench
- Space de demostración: https://huggingface.co/spaces/ridloabelian/nusaedu-playground
- Colección NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Colección Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Informe técnico (arXiv): https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
