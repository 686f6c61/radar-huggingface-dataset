# Xylolabs/Cosmos3-Nano-Text-MLX-4bit

## Resumen

Cosmos3-Nano-Text-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo nvidia/Cosmos3-Nano, publicada por Xylolabs. El resultado es un modelo de generación de texto de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) empaquetado en 4,72 GB, pensado para ejecutarse en Apple Silicon mediante la librería MLX. El tag `qwen3` de Hugging Face sugiere que la arquitectura subyacente es de la familia Qwen3, aunque la model card no lo confirma explícitamente.

El problema que resuelve es el de llevar un modelo de ~8B a hardware de consumo con memoria unificada modesta: la tabla de hardware del autor indica que la versión 4-bit cabe en equipos con 16 GB de memoria unificada (MacBook Air, Mac mini) manteniendo una ventana de contexto de 32K. La cuantización no es uniforme: emplea una mezcla de precisión 4-bit/6-bit/8-bit con calibración Hessian OBS y grupos de 64, manteniendo normas, escalas y sesgos en BF16.

La relevancia actual radica en que ofrece una alternativa de despliegue local en Mac para un modelo de la familia Cosmos de NVIDIA, con métricas de fidelidad frente a la referencia BF16 publicadas (divergencia KL y acuerdo top-1), algo que muchas cuantizaciones no documentan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible explícitamente; tag `qwen3` sugiere familia Qwen3 (transformer) |
| Parámetros totales | 8.190.735.360 (~8,2B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K (según tabla de hardware del autor) |
| Tipos de cuantización | 4-bit/6-bit/8-bit mixta con calibración Hessian OBS, grupos afines g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | other (heredada de nvidia/Cosmos3-Nano; condiciones no detalladas) |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los tags de Hugging Face incluyen `qwen3`, lo que apunta a una arquitectura transformer de la familia Qwen3, pero no se confirma en el texto del autor. Tampoco se detallan datos de entrenamiento (número de tokens, composición del dataset) ni si hubo fases de RLHF o DPO. El modelo base es nvidia/Cosmos3-Nano, identificado con el hash `45666784` en la model card.

La innovación técnica destacable está en el proceso de cuantización: se aplica calibración Hessian OBS (Optimal Brain Surgeon) para asignar precisión mixta (4/6/8 bits) por capa o grupo, manteniendo normas, escalas y sesgos en BF16. El autor publica métricas de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out), con divergencia KL media y acuerdo top-1. No se mencionan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de texto general, heredados del modelo base (sin detalle en la model card).
- Ejecución local en Apple Silicon mediante MLX (`mlx_lm.generate`).
- Ventana de contexto de 32K según la tabla de hardware del autor.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información.

## Casos de uso

- Asistente de escritorio local en Mac: con 4,72 GB y encaje en 16 GB de memoria unificada, permite ejecutar un modelo de ~8B en un MacBook Air o Mac mini sin GPU dedicada, útil para asistentes de texto offline con contexto de 32K.
- Prototipado rápido en Apple Silicon: la invocación con `mlx_lm.generate` facilita iterar sobre prompts y flujos conversacionales en un portátil antes de mover el modelo a producción.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer información de informes, contratos o artículos sin trocear en exceso.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse localmente en MLX, los datos no salen del equipo, adecuado para borradores sensibles.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten usar este checkpoint como referencia para medir el impacto de la cuantización 4-bit frente al 8-bit del mismo autor.
- Integración en pipelines de desarrollo en macOS: al ser un formato MLX con safetensors, se puede incorporar en scripts de generación por lotes o herramientas CLI en equipos Apple.
- Base para ajuste fino ligero en local: un modelo de 8B en 4-bit con contexto de 32K es un punto de partida razonable para tareas de clasificación o extracción, siempre que la licencia lo permita.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS (4/6/8-bit mixta) | 4,72 GB | 0,023283 | 92,75% | 0,019598 | 93,70% |
| MLX 8-bit | 8,7 GB | 0,001394 | 98,08% | 0,001197 | 98,31% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,72 GB de pesos; el autor indica encaje con 16 GB de memoria unificada y contexto de 32K.
- Hardware validado por el autor (todos con contexto 32K): MacBook Air / Mac mini 16 GB, MacBook Pro / Mac mini 24 GB, MacBook Pro 36 GB, MacBook Pro / Mac mini 48 GB, MacBook Pro / Mac Studio 64 GB, Mac Studio 128 GB, Mac Studio Ultra 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada desde 16 GB; no se indica compatibilidad con GPU NVIDIA/AMD.
- Opciones de despliegue: MLX (`mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-MLX-4bit (este) | ~8,2B | 32K | 4-bit mixta MLX | other | Hugging Face |
| Cosmos3-Nano-Text-MLX-8bit (mismo autor) | ~8,2B | 32K | 8-bit MLX | other | Hugging Face |
| nvidia/Cosmos3-Nano (base) | ~8,2B | no disponible | BF16 | other | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de otros autores; la comparación se limita a la fidelidad de cuantización publicada por Xylolabs.

## Limitaciones y advertencias

- Licencia `other`: las condiciones exactas no se detallan en la model card; es imprescindible revisar la licencia del modelo base nvidia/Cosmos3-Nano antes de cualquier uso comercial.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe ni de cobertura de idiomas concretos.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- La cuantización 4-bit introduce degradación medible: acuerdo top-1 del 92,75% en WikiText-2 frente al 98,08% del 8-bit, y KL de 0,023 frente a 0,0014.
- Compatibilidad limitada a Apple Silicon (MLX); no es directamente desplegable en stacks CUDA estándar.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- No hay información sobre tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad en producción.
- El modelo base pertenece a la familia Cosmos de NVIDIA, cuyo enfoque original puede incluir componentes no textuales; esta cuantización se limita a texto según el pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Cuantización 8-bit del mismo autor: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit/blob/main/BENCHMARKS.md
