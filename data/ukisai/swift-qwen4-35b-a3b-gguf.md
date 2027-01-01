# ukisai/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift Qwen4-35B-A3B es una variante de razonamiento eficiente del modelo Qwen4-35B-A3B de Qwen, desarrollada por UkisAI mediante post-entrenamiento (destilación on-policy con ahorro adaptativo de entropía). El modelo mantiene la arquitectura MoE híbrida de atención del original, con 35.896.231.808 parámetros totales y aproximadamente 3B activos por token, y su objetivo es reducir drásticamente el número de tokens de "thinking" generados sin sacrificar precisión: según el autor, emplea un 54,2 % menos de tokens de razonamiento en mediana en Terminal-Bench 2.1 (48,2 % menos de media) y aun así mejora al modelo base en código, matemáticas, seguimiento de instrucciones y tareas agénticas.

Esta versión del repositorio es la cuantización en formato GGUF para llama.cpp, publicada bajo licencia Apache 2.0, con un pipeline declarado de image-text-to-text (entrada conjunta de imagen y texto) y etiquetas que indican uso conversacional, agentic y compatibilidad con endpoints. El repositorio acumula 2 millones de descargas y más de 430 "likes", lo que refleja un interés alto en despliegues locales de un modelo MoE de ~35B con razonamiento acortado.

La relevancia actual reside en que la reducción de tokens de razonamiento abarata tanto el coste por consulta como la latencia en entornos agénticos de múltiples pasos, y el empaquetado GGUF permite ejecutar el modelo en infraestructura de consumo o en servidores sin GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención (hybrid-attention MoE); arquitectura exacta del base Qwen4-35B-A3B no detallada en la información disponible |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | ~3B (según la nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos, p. ej. Q4_K_M, no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE híbrido de atención con 35,9B parámetros totales y ~3B activos por token. Sobre ese base, UkisAI aplica una combinación de destilación on-policy contextual (arXiv:2608.07935) y "adaptive entropy-sparing" (arXiv:2611.11901) para razonamiento eficiente: se identifican los tokens de alta entropía asociados a sobrepensamiento patológico y se penalizan, sin recompensar directamente la longitud corta del razonamiento. Además, introduce destilación on-policy con módulos desacoplados: en los bloques MoE/MLP enrutados se fuerza la reducción agresiva de tokens y mejoras en matemáticas y código, mientras las capas de atención se anclan a la KL del modelo base para preservar la precisión agéntica de horizonte largo. El resultado declarado es un 54,2 % menos de tokens de "thinking" (mediana) en Terminal-Bench 2.1 y un 48,2 % menos de media, con mejoras de ~+7,0 pp en Terminal-Bench 2.1, +7,1 pp en LiveCodeBench, +1,3 pp en AIME 2026 y +1,2 pp en DeepSWE v1.1 frente al base.

La evaluación, según el autor, usa los mismos protocolos guardados para ambos modelos, con promedio de cinco semillas (0–4) por modelo en las puntuaciones de un solo turno. No se informa en la información disponible del número de tokens de entrenamiento ni de la composición del dataset.

## Capacidades

- Generación de texto y de razonamiento con "thinking" (etiquetas think) acortado de forma sustancial respecto al modelo base.
- Generación y comprensión de código, con mejoras declaradas en LiveCodeBench y DeepSWE.
- Matemáticas (AIME 2026) y seguimiento de instrucciones.
- Capacidades agénticas y de horizonte largo (Terminal-Bench 2.1), orientadas a tareas de terminal y multi-paso.
- Entrada imagen-texto (pipeline declarado image-text-to-text), lo que implica soporte de visión.
- Uso conversacional y compatibilidad con endpoints (etiqueta endpoints_compatible).
- Multilingüismo: no disponible (los idiomas no están declarados).
- Tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- **Despliegue local en estación de trabajo o portátil con GPU de consumo**: la cuantización GGUF con imatrix y ~3B parámetros activos por token permiten cargar un modelo de ~35,9B en VRAM reducida (según nivel de cuantización), lo que fue el motivo de publicar esta versión GGUF.
- **Agentes de terminal y automatización de DevOps**: Terminal-Bench 2.1 es exactamente el escenario de tareas de terminal; el modelo gana ~+7,0 pp sobre el base con menos tokens de razonamiento, lo que reduce latencia costo por paso en cadenas agénticas largas.
- **Asistentes de programación en IDE**: las mejoras de +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE justifican su uso en generación y reparación de código con menor consumo de tokens de pensamiento.
- **Atención al cliente automatizada**: el pipeline image-text-to-text permite recibir capturas o documentos de imagen, y el modo conversacional se adapta a diálogo multi-turno; la longitud de contexto no está declarada, así que habría que validarla antes de producción.
- **Resolución de problemas matemáticos paso a paso**: AIME 2026 con +1,3 pp sobre el base y razonamiento acortado hace que el coste por pregunta sea menor sin penalizar precisión.
- **Procesamiento de documentos con imagen y texto en local**: al ser GGUF + llama.cpp, se puede ejecutar en infraestructura sin salida a la nube, útil para entornos con requisitos de privacidad.
- **Evaluación comparativa interna de razonamiento eficiente**: los protocolos de evaluación del autor están publicados, permitiendo reproducir comparativas con el base en estudios de eficiencia de tokens.

## Benchmarks y rendimiento

El autor publica una tabla HTML de benchmarks en la model card, comparando el base Qwen4-35B-A3B con Swift Qwen4-35B-A3B (medias de cinco semillas 0–4). Las cifras explícitamente citadas en el texto:

| Benchmark | Swift vs base |
|---|---|
| Terminal-Bench 2.1 | ~+7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |
| Tokens de "thinking" (mediana, Terminal-Bench 2.1) | −54,2 % |
| Tokens de "thinking" (media) | −48,2 % |

No se han proporcionado las puntuaciones absolutas de cada modelo en los fragmentos disponibles, solo las deltas. No se incluyen datos de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible numéricamente. Con ~35,9B parámetros en GGUF, la VRAM depende del nivel de cuantización; no se especifican cifras concretas.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en GPU de gama alta (A100, H100) para cuantizaciones grandes o contextos largos.
- Cabe en GPU de consumo: probable con cuantizaciones bajas y ~3B activos por token; los niveles exactos no se indican.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), etiqueta endpoints_compatible; otras (vLLM, Ollama, TGI) no confirmadas explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B (GGUF) | 35,9B | ~3B | GGUF (imatrix) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | 35B | ~3B | safetensors (base) | no disponible en la información | Hugging Face |
| Swift Qwen4-35B-A3B (base) | 35B | ~3B | no especificado | Apache 2.0 | Hugging Face |

La comparativa principal es contra el propio Qwen4-35B-A3B: mismo tamaño y arquitectura, con Swift mejorando +7,0 pp en Terminal-Bench 2.1, +7,1 pp en LiveCodeBench, +1,3 pp en AIME 2026 y +1,2 pp en DeepSWE v1.1, con −54,2 % de tokens de "thinking" en mediana. No se dispone de comparaciones con otros modelos de la categoría en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no documentados en la model card.
- **Alucinación**: no hay advertencias explícitas; el post-entrenamiento agresivo de estilos de razonamiento puede introducir comportamientos no caracterizados fuera de los benchmarks evaluados.
- **Idiomas y contexto**: no se declaran idiomas soportados ni longitud de contexto, dato crítico para producción.
- **Licencia**: Apache 2.0 permite uso comercial con atribución; verificar LICENSE del repositorio base y del autor.
- **Caveats técnicos**: los datos de benchmarks son del autor con sus propios protocolos y no son independientes; faltan puntuaciones absolutas en la información disponible; la cuantización GGUF puede degradar ligeramente la precisión respecto a safetensors, algo no medido en la información disponible.
- **Formato GGUF para llama.cpp**: la etiqueta image-text-to-text en llama.cpp puede requerir versiones recientes del runtime; no se especifica compatibilidad exacta.
- **Origen del proyecto**: es un derivado de terceros sobre Qwen4; la calidad y mantenimiento dependen de UkisAI, no del equipo de Qwen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://ukisai.com
- Producto Swift: https://ukisai.com/products/swift
- Paper — contextual on-policy distillation: https://arxiv.org/pdf/2608.07935
- Paper — adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Configuraciones de evaluación (GitHub): https://github.com/UkisAI/Benchmark_configs
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
