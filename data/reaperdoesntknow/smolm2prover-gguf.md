# reaperdoesntknow/SMOLM2Prover-GGUF

## Resumen

SMOLM2Prover-GGUF es la versión cuantizada en formato GGUF del modelo SMOLM2Prover, un ajuste fino (SFT) del modelo base prithivMLmods/SmolLM2-CoT-360M. Lo desarrolla el usuario reaperdoesntknow dentro del portafolio de Convergent Intelligence LLC: Research Division, y está orientado a la generación de demostraciones matemáticas y razonamiento paso a paso (chain of thought) en inglés. El modelo resuelve el problema de disponer de un razonador matemático ligero, ejecutable en CPU y hardware de consumo, sin necesidad de GPU dedicada.

Con 361,8 millones de parámetros y una arquitectura LlamaForCausalLM (transformer decoder-only con GQA), el modelo ofrece una ventana de contexto de 8192 tokens y se distribuye en dos cuantizaciones: F16 (692 MB) y Q4_K_M (258 MB). Su relevancia actual radica en que permite desplegar razonamiento matemático estructurado en entornos con recursos muy limitados, como portátiles, contenedores ligeros o dispositivos edge, a través de llama.cpp, Ollama o LM Studio.

El ajuste se realizó sobre el dataset AI-MO/NuminaMath-1.5, un corpus de problemas matemáticos con soluciones, y se enmarca en el marco teórico propietario "Discrepancy Calculus" del autor, que el propio autor describe como un enfoque de teoría de la medida para analizar la brecha entre el comportamiento esperado y el observado durante el entrenamiento. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16 y Q4_K_M (5,94 bits por peso) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo original) |

Datos arquitectónicos adicionales: dimensión de embedding 960, 32 capas, 15 cabezas de atención en consulta (Q) y 5 en clave-valor (KV) con grouped-query attention.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Llama, con 32 capas, dimensión oculta de 960 y atención con grouped-query attention (15 cabezas Q frente a 5 KV), lo que reduce el coste de memoria del KV cache durante la inferencia. El contexto máximo es de 8192 tokens.

El entrenamiento consistió en un ajuste fino supervisado (SFT) con TRL sobre el modelo base prithivMLmods/SmolLM2-CoT-360M, que a su vez es una variante de SmolLM2 orientada a chain of thought. El dataset utilizado es AI-MO/NuminaMath-1.5, centrado en problemas matemáticos con soluciones paso a paso. La model card menciona el marco "Discrepancy Calculus" (operador de discrepancia, conjuntos de salto, ghost imprinting) como contexto metodológico del autor, pero no aporta detalles verificables sobre hiperparámetros, número de tokens de entrenamiento, composición exacta del dataset ni si hubo RLHF o DPO. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con razonamiento paso a paso (chain of thought) orientado a matemáticas.
- Resolución de problemas de cálculo, lógica y demostración matemática, según los tags de la model card (proof, math, calculus, logic).
- Formato conversacional (tag conversational), apto para diálogos multi-turno.
- Ejecución en CPU y hardware de consumo gracias a las cuantizaciones GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del CoT.
- No se documenta capacidad de visión, audio ni modo thinking explícito con etiquetas think.
- Multilingüe: no; solo inglés según el campo language.

## Casos de uso

- Tutor de matemáticas en local: el modelo puede generar explicaciones paso a paso de problemas de cálculo y lógica en inglés, ejecutándose en un portátil sin GPU gracias a la cuantización Q4_K_M de 258 MB.
- Asistente de estudio offline: integrado en Ollama o LM Studio, permite a estudiantes practicar demostraciones sin conexión ni coste de API, con contexto suficiente (8192 tokens) para problemas extensos.
- Prototipado rápido de pipelines de razonamiento: al ser un modelo de 360M, sirve para validar flujos de CoT y formateo de soluciones antes de escalar a modelos mayores.
- Generación de borradores de demostraciones en entornos educativos: útil para producir esqueletos de prueba que un humano revisa y completa, dado su tamaño reducido y su entrenamiento en NuminaMath.
- Despliegue en dispositivos edge o contenedores ligeros: con 258 MB en Q4_K_M, cabe en imágenes Docker pequeñas y en hardware con poca RAM, ideal para demos o entornos con restricciones.
- Investigación sobre ajuste fino matemático: como punto de partida reproducible (SFT con TRL sobre SmolLM2-CoT), permite experimentar con datasets y técnicas de destilación en un modelo pequeño.
- Filtrado o clasificación de problemas matemáticos: puede usarse para generar soluciones candidatas que luego se validan con un verificador simbólico, aprovechando su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: F16 requiere aproximadamente 0,7 GB; Q4_K_M requiere aproximadamente 0,26 GB de pesos, más overhead del runtime y del KV cache (contexto de 8192 tokens con 32 capas y 5 cabezas KV).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM para F16; el modelo es viable en CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (mediante Modelfile), LM Studio; también es compatible con runtimes que acepten GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 360M en Q4_K_M, se espera inferencia interactiva en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SMOLM2Prover-GGUF | 361,8M | 8192 | Apache 2.0 | GGUF | Ajuste SFT en NuminaMath-1.5, solo inglés |
| SmolLM2-CoT-360M (base) | 361,8M | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva, orientado a CoT |
| Qwen2.5-Math-1.5B | 1,5B | 32K (aprox., según familia) | Apache 2.0 | safetensors/GGUF | Mayor tamaño y contexto; requiere más recursos |
| DeepSeek-Math-7B | 7B | 4K (aprox.) | licencia propia | safetensors | Mucho mayor, no apto para CPU ligera |

La comparativa se limita a datos públicos de familia; no se dispone de benchmarks comparativos del SMOLM2Prover en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en castellano.
- Riesgo de alucinación en demostraciones matemáticas: al ser un modelo de 360M, puede producir pasos incorrectos o conclusiones no válidas que parezcan plausibles.
- No hay benchmarks publicados que permitan validar su calidad frente a alternativas; el rendimiento real es incierto.
- El marco "Discrepancy Calculus" y las referencias del autor no están verificadas de forma independiente; trátese como material promocional.
- La model card no documenta sesgos específicos, pero al derivar de SmolLM2 puede heredar sesgos del corpus original.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y del dataset NuminaMath-1.5 para cumplimiento completo.
- Contexto limitado a 8192 tokens; problemas muy extensos pueden truncarse.
- No soporta tool calling ni agentes; para flujos complejos se necesita orquestación externa.
- El repositorio tiene 0 likes y pocas descargas relativas; no hay evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo original (safetensors): https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
