# zjwan461/bonsai2-27b-ninfer

## Resumen

Ternary Bonsai 2 27B NInfer es un contenedor de artefactos para el motor de inferencia NInfer v3, derivado del modelo Ternary Bonsai 2 27B publicado por Prism (prism-ml) en formato GGUF. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetación de los pesos ternarios originales (cuantización de 2 bits con grupos de 128) en el formato propietario `.ninfer`, preservando la base de Hadamard por bloques que el runtime aplica sobre las activaciones. El autor del contenedor es zjwan461.

El modelo base es un transformer híbrido de 27 000 millones de parámetros con atención híbrida y torre de visión, orientado a generación de texto multimodal. La relevancia de esta ficha radica en que el contenedor incluye cabezas adicionales para decodificación especulativa (MTP, multi-token prediction) y una cabeza de propuesta indexada de 131 072 filas, lo que permite acelerar la generación en el motor NInfer. Con pesos ternarios, el modelo ocupa solo 5,52 GiB en GPU, lo que lo hace desplegable en tarjetas de consumo.

La licencia es Apache 2.0 y el repositorio pesa 13,7 GB (incluye ambos artefactos). La información disponible sobre idiomas, datos de entrenamiento y benchmarks del modelo base es limitada; esta ficha lo indica explícitamente donde corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención híbrida y torre de visión (según tags del modelo base) |
| Parametros totales | 27 000 millones (27B, según nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32 768 tokens (valor usado en los ejemplos de ejecución con `--max-context 32768`) |
| Tipos de cuantizacion | Ternaria de 2 bits con grupos de 128 (g128); pesos del modelo base en PTQ1_0, PQ2_0, Q2_0 y F16; torre de visión re-cuantizada a Q4/Q5/Q6/Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor NInfer v3); modelo base en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27B con atención híbrida (tag `hybrid-attention`) y una torre de visión integrada. Los pesos son ternarios con cuantización de 2 bits agrupada en bloques de 128, y el runtime aplica una transformación de Hadamard por bloques sobre las activaciones que debe coincidir con la base preservada en los pesos. El contenedor NInfer reescribe los pesos sin modificarlos: los 1 061 objetos de texto, visión y draft son idénticos byte a byte entre los dos artefactos publicados.

El contenedor añade una cabeza MTP (multi-token prediction) para decodificación especulativa. Dado que Prism no publica un GGUF MTP para Bonsai 2, la cabeza draft se toma de Qwen3.8-27B en tiempo de conversión; según la model card, el flujo residual nunca se rota, por lo que la cabeza sin rotar se aplica sin cambios. La torre de visión se re-cuantiza desde el mmproj en BF16 (no desde Q8_0) a formatos registrados: Q4 para qkv/fc1, Q5 para output/fc2, Q6 para patch y Q8 para merger. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 32 768 tokens.
- Entrada de imágenes mediante torre de visión integrada (flag `--vision`); validado con una sonda de círculo rojo que responde correctamente.
- Decodificación especulativa mediante cabeza MTP con `--spec mtp --draft-tokens 2`, con aceptación medida del 79,4 %.
- Cabeza de propuesta indexada de 131 072 filas para el modo `--lm-head-draft`.
- Generación de código (el ejemplo de la model card solicita una función Python para invertir una lista enlazada).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: con 5,52 GiB de pesos en GPU, el modelo cabe en tarjetas como la RTX 4080 Super (arquitectura sm_89, usada en los ejemplos de compilación), lo que permite ejecutar un modelo de 27B en hardware de gama alta de consumo.
- Generación de código asistida: el modelo responde a prompts de programación (por ejemplo, invertir una lista enlazada) y puede integrarse en editores o pipelines locales donde la latencia importa; la decodificación especulativa con draft 2 alcanza 155,9 tok/s en la medición del autor.
- Procesamiento de documentos con imagen: la torre de visión permite pasar mensajes con imágenes (`--messages messages.json --vision`) para tareas de descripción o extracción de información visual.
- Despliegue en entornos con memoria limitada: el formato ternario reduce el peso a una fracción del equivalente en BF16, adecuado para servidores con MIG slices o GPUs con poca VRAM.
- Prototipado de decodificación especulativa: la inclusión de la cabeza MTP y la cabeza de propuesta permite experimentar con `--spec mtp` y `--lm-head-draft` sin entrenar cabezas propias.
- Evaluación comparativa de cuantización ternaria: al preservar la base de Hadamard y los pesos originales, sirve para medir el impacto de la cuantización ternaria frente al modelo F16 de Prism en tareas de texto y visión.

## Benchmarks y rendimiento

Datos medidos por el autor en una MIG slice de Hopper (no la tarjeta objetivo), decodificación greedy:

| Metrica | Valor |
|---|---|
| Texto de prueba | "The capital of France is **Paris**." (correcto) |
| Decodificacion con draft 2 | 155,9 tok/s, aceptacion 79,4 % |
| Vision (sonda circulo rojo) | "The image shows a red circle." (correcto) |
| Pesos en GPU | 5,52 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,52 GiB solo para pesos; añadir KV cache según contexto (hasta 32 768 tokens con `--kv-capacity auto`).
- GPU recomendadas: el autor compila para sm_89 (RTX 4080 Super) con `NINFER_TARGET_SM_COUNT=80`; también se probó en una MIG slice de Hopper.
- Cabe en GPU de consumo: sí, en RTX 4080 Super y tarjetas con al menos ~8 GiB de VRAM efectiva para contexto moderado.
- Opciones de despliegue: motor NInfer (repositorio ninfer-windows), compilado con CMake y CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 155,9 tok/s en decodificación con draft 2 en la medición del autor; sin datos para otros contextos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 27B NInfer (este) | 27B | 32 768 | Ternaria 2-bit g128 | Apache 2.0 | Hugging Face, formato .ninfer |
| Ternary Bonsai 2 27B (Prism, base) | 27B | no disponible | Ternaria 2-bit (PTQ1_0, PQ2_0, Q2_0, F16) | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | usado como fuente de la cabeza MTP |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El artefacto depende del motor NInfer v3; no es cargable por llama.cpp, vLLM ni Ollama.
- El archivo `bonsai2-27b.ninfer` no incluye la cabeza de propuesta: con `--lm-head-draft` el motor falla al arrancar ("selected proposal head is absent from artifact"); hay que usar el archivo completo o quitar el flag.
- La cabeza MTP procede de Qwen3.8-27B, no de Prism; su validez depende de que el flujo residual no se rote, según la model card.
- La torre de visión se re-cuantiza desde BF16; usar una fuente Q8_0 produciría una doble cuantización.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática del modelo base.
- Los benchmarks publicados son mediciones puntuales del autor en una MIG slice, no evaluaciones estandarizadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Prism y de la cabeza MTP de Qwen3.8-27B.

## Enlaces

- Hugging Face (este contenedor): https://huggingface.co/zjwan461/bonsai2-27b-ninfer
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Repositorio del motor NInfer: https://github.com/zjwan461/ninfer-windows
