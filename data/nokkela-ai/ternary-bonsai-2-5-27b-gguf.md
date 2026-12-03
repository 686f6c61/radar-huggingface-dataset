# nokkela-ai/Ternary-Bonsai-2.5-27B-GGUF

## Resumen

Ternary Bonsai 2.5 27B es un modelo de lenguaje de 27.000 millones de parámetros cuantizado en formato ternario (1,76 bits por peso), desarrollado por Prism ML y redistribuido en este repositorio como fork independiente por Nokkela.AI. Se construye sobre la arquitectura híbrida de atención de Qwen3.8-27B y está empaquetado en GGUF para su ejecución con llama.cpp en CUDA, Metal, CPU y SYCL, así como con MLX en Apple Silicon. Su propuesta central es ofrecer un rendimiento en tareas agénticas y de tool calling equiparable al modelo en FP16 con un tamaño casi nueve veces menor: 5,93 GB frente a 53,8 GB.

La versión 2.5 se centra específicamente en trabajo de horizonte largo guiado por herramientas. Según el autor, promedia 77,2 puntos en cinco benchmarks de tool calling (τ²-Bench, τ³-Bench, BFCL v3, BFCL v4 y AppWorld) frente a 77,7 del FP16, y alcanza el 90 % del rendimiento FP16 en codificación agéntica. Incluye variantes con cabecera de predicción multi-token (MTP) para decodificación especulativa, que acelera la decodificación entre 1,5 y 1,8 veces en GPUs NVIDIA.

El modelo resulta relevante porque demuestra que la cuantización ternaria agresiva, combinada con una base de atención híbrida y un ajuste orientado a agentes, puede mantener capacidades de razonamiento y uso de herramientas en un rango de tamaño desplegable en hardware de consumo y en el borde. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de atención híbrida (~75 % atención lineal / ~25 % atención completa), SwiGLU MLP, RoPE, RMSNorm; 64 bloques de lenguaje y 27 bloques de torre de visión |
| Parámetros totales | 27,36B (24,35B de lenguaje + 0,47B de torre de visión + 2,54B de embeddings y lm-head); 26.895.998.464 según safetensors |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantización | Ternario g128 (escala por grupo en FP16, base Hadamard por bloques), 1,76 bits por peso; packs PTQ1_0 (5,93 GB), PQ2_0 y Q2_0 para llama.cpp estándar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también disponible en MLX según la model card |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer causal con atención híbrida en el que aproximadamente el 75 % de las capas emplean atención lineal y el 25 % restante atención completa, lo que reduce el coste computacional y de memoria en contextos largos de hasta 262K tokens. La MLP es SwiGLU, con RoPE y RMSNorm. El modelo incorpora además una torre de visión de 27 bloques y 0,47B de parámetros, lo que indica capacidades multimodales de entrada de imagen.

La innovación principal reside en la representación de pesos: los pesos son exactamente ternarios, almacenados con escala por grupo de 128 elementos en FP16 dentro de una base Hadamard por bloques, lo que da 1,76 bits por peso y un tamaño de 5,93 GB para el pack PTQ1_0. La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset, ni confirma si hubo RLHF o DPO; el ajuste se orienta explícitamente a tareas agénticas y de uso de herramientas, con dos niveles de esfuerzo de razonamiento (`xhigh` por defecto y `medium`). Las variantes MTP añaden una cabecera de predicción multi-token que actúa como modelo borrador para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento con dos niveles de esfuerzo configurables (`xhigh` y `medium`).
- Tool calling y function calling de alto rendimiento, evaluado en τ²-Bench, τ³-Bench, BFCL v3, BFCL v4 y AppWorld.
- Razonamiento agéntico multi-paso y tareas de horizonte largo.
- Codificación agéntica: Terminal-Bench 2.1, SWE-bench Verified y DeepSWE.
- Entrada multimodal de imagen mediante torre de visión de 0,47B de parámetros.
- Decodificación especulativa mediante cabecera MTP en las variantes correspondientes (aceleración de 1,5 a 1,8 veces en GPUs NVIDIA).
- Ejecución en llama.cpp estándar con los ficheros Q2_0, y en forks con kernels de bajo bit para CUDA, Metal, SYCL y MLX.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de agentes de soporte técnico: el modelo puede mantener conversaciones multi-turno con llamadas a herramientas (consultas a bases de datos, APIs de ticketing) gracias a su rendimiento en BFCL y τ-Bench y a su ventana de 262K tokens para arrastrar historial extenso.
- Ingeniería de software asistida en producción: con un 75,6 en SWE-bench Verified, puede integrarse en pipelines de CI/CD para resolver issues, proponer parches y ejecutar pruebas dentro de un bucle agéntico.
- Agentes de terminal y operaciones: su puntuación de 60,1 en Terminal-Bench 2.1 lo hace adecuado para tareas de administración de sistemas guiadas por comandos en entornos controlados.
- Despliegue en el borde y en dispositivos: con 5,93 GB en PTQ1_0 cabe en GPUs de consumo y en Apple Silicon vía MLX, lo que permite asistentes locales con tool calling sin depender de la nube.
- Procesamiento de documentos largos con imágenes: la combinación de contexto de 262K tokens y torre de visión permite extraer y razonar sobre informes, contratos o capturas de pantalla en una sola pasada.
- Servicios de inferencia de alto rendimiento: con MTP y los kernels optimizados alcanza unos 300 tokens/s en H200 y B200, adecuado para servir agentes concurrentes con vLLM o llama.cpp en clúster.
- Automatización de flujos RPA con razonamiento multi-paso: el modo `xhigh` mejora la precisión en cadenas largas de decisiones donde cada paso depende del resultado de una herramienta.

## Benchmarks y rendimiento

| Benchmark | Ternary Bonsai 2.5 27B | FP16 (Qwen3.8-27B) | GSQ-RCO IQ3_XXS |
|---|---|---|---|
| Media tool calling (τ², τ³, BFCL v3, BFCL v4, AppWorld) | 77,2 | 77,7 | 75,3 |
| SWE-bench Verified | 75,6 | No disponible | No disponible |
| Terminal-Bench 2.1 | 60,1 | No disponible | No disponible |
| DeepSWE | 27,0 | No disponible | No disponible |
| Media agéntica de codificación (respecto a FP16) | 90 % | 100 % | No disponible |
| Media general (16 benchmarks, 5 categorías) | 82,1 | 84,3 | No disponible |
| Codificación agéntica frente a GSQ-RCO IQ3_XXS | 54,2 | No disponible | 55,5 |

Datos de velocidad: decodificación de 2,3 a 3,0 veces más rápida que en el lanzamiento de Bonsai 2 en seis de las siete GPUs NVIDIA medidas, con aproximadamente 300 tokens/s en H200 y B200 usando MTP.

## Requisitos de hardware

- VRAM estimada: 5,93 GB para el pack PTQ1_0 en pesos; el pack Q2_0 para llama.cpp estándar ocupa algo más. Hay que añadir la caché KV, que con 262K tokens de contexto puede ser considerable y depende del backend.
- GPUs recomendadas: H200 y B200 para máximo throughput (~300 tokens/s con MTP); A100 y H100 para servicio en producción; RTX 4090 y similares para uso individual.
- Cabe en GPU de consumo: sí, con 5,93 GB de pesos entra en tarjetas de 8 GB o más, y en Apple Silicon vía MLX.
- Opciones de despliegue: llama.cpp (CUDA, Metal, CPU, SYCL) con los ficheros Q2_0 en upstream; forks de Prism ML para kernels de bajo bit en CUDA y Metal; fork de MLX y mlx-swift para Apple; endpoints compatibles según los tags del repositorio.
- Latencia y throughput: 1,5 a 1,8 veces de aceleración con MTP en NVIDIA; ~300 tokens/s en H200 y B200 según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling (media) | Codificación agéntica | Licencia | Tamaño |
|---|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B | 27,36B | 262K | 77,2 | 54,2 | Apache 2.0 | 5,93 GB |
| Qwen3.8-27B FP16 (base) | 27,36B | 262K | 77,7 | 100 % (referencia) | No disponible | 53,8 GB |
| GSQ-RCO IQ3_XXS | No disponible | No disponible | 75,3 | 55,5 | No disponible | ~10 GB (1,7× mayor) |
| Ternary Bonsai 2 27B | 27,36B | No disponible | No disponible | 63 % de FP16 | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- La cuantización ternaria introduce una pérdida medible: 82,1 frente a 84,3 en la media general de 16 benchmarks y un 90 % del rendimiento FP16 en codificación agéntica.
- El rendimiento en DeepSWE (27,0) sigue siendo bajo en términos absolutos, lo que limita su uso autónomo en tareas de ingeniería complejas sin supervisión.
- La model card no documenta sesgos conocidos, composición del dataset ni idiomas soportados; no hay información sobre evaluación de sesgos ni de seguridad.
- Riesgo de alucinación inherente a los modelos de lenguaje; en flujos agénticos con tool calling conviene validar las llamadas y sus argumentos antes de ejecutarlas.
- Los packs PTQ1_0 y PQ2_0 requieren los forks de llama.cpp o MLX de Prism ML; solo Q2_0 funciona en llama.cpp upstream, y PTQ1_0 está en revisión upstream.
- El repositorio es un fork independiente de Nokkela.AI, no el original de Prism ML; para producción conviene contrastar con el repositorio de origen.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.8-27B y de los pesos derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio original: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Web de Prism ML: https://prismml.com
- Whitepaper de Bonsai 2.5 27B: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-5-27b-whitepaper.pdf
- Whitepaper de Bonsai 2 27B: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-27b-whitepaper.pdf
- Demo y ejemplos: https://github.com/PrismML-Eng/Bonsai-demo
- Fork de llama.cpp: https://github.com/PrismML-Eng/llama.cpp
- Fork de MLX: https://github.com/PrismML-Eng/mlx
- Fork de mlx-swift: https://github.com/PrismML-Eng/mlx-swift
- Discord: https://discord.gg/prismml
