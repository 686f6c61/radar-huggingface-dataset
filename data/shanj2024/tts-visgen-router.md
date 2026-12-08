# shanj2024/tts-visgen-router

## Resumen

tts-visgen-router es un enrutador de asignación de presupuesto para generación de imágenes texto-a-imagen en tiempo de test. Lo desarrolla Shantanu Jaiswal y colaboradores (Carnegie Mellon University, según la afiliación habitual del autor, aunque no se confirma en la información disponible), y se presenta en el artículo *How Should We Scale Visual Generation at Test Time? Evaluating Depth, Breadth, and Hybrid Strategies* (NeurIPS 2026, track de Evaluaciones y Datasets). No es un generador de imágenes: es un clasificador que, dado un prompt y un presupuesto máximo de llamadas al generador, decide cómo repartir ese presupuesto entre refinamiento iterativo puro (una cadena de B imágenes) o estrategias híbridas con P flujos paralelos e I imágenes por flujo.

El modelo se construye como dos adaptadores LoRA de rango 16 sobre `unsloth/Qwen3.5-2B` (revisión `fffbc0d8711cf87df6d1f97938c5e50ef94aadc7`), cada uno con una cabeza de clasificación de nueve vías, más un mecanismo de ensemble que normaliza por rangos las nueve puntuaciones de cada miembro y las promedia con pesos 0,3 / 0,7. El resultado es una de nueve asignaciones posibles, cada una asociada a un coste en llamadas de imagen (4, 8 o 16). Es relevante porque aborda un problema práctico de coste en pipelines de generación visual: cómo gastar de forma adaptativa un presupuesto fijo de inferencia según la dificultad del prompt.

El repositorio ocupa 0,2 GB, tiene licencia MIT y no registra descargas ni likes en el momento de la consulta. Es un proof of concept acotado: entrenado exclusivamente con rollouts de Qwen-Image-2512 y Qwen-Image-Edit-2511, y no generaliza a otros generadores según declara el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, α=16, dropout 0,05) sobre `unsloth/Qwen3.5-2B` con cabeza de clasificación de nueve vías; ensemble de dos adaptadores |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base Qwen3.5-2B tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | No se documentan; el autor indica ejecución en bf16 obligatoria |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) + tokenizers; manifiestos con hashes SHA-256 |
| Tamano del repo | 0,2 GB |
| Pipeline declarado | text-to-image (en realidad, clasificación de asignación) |
| Precisión recomendada | bf16 en GPU (fp32 o CPU alteran la decisión en un porcentaje considerable de prompts) |

## Arquitectura y entrenamiento

El núcleo es un modelo de lenguaje Qwen3.5-2B con dos adaptadores LoRA independientes (semillas 7402 y 7412) que añaden una cabeza de clasificación de nueve clases. Cada adaptador se entrena con un objetivo compuesto: 0,85 × entropía cruzada sobre la asignación objetivo más 0,15 × una pérdida de ranking por pares ponderada por diferencias de puntuación y de coste. Los LoRA se aplican a las proyecciones de atención, atención lineal y MLP, con 3 épocas, batch efectivo 32 y learning rates de 3e-4 y 1e-4 respectivamente, eligiendo la época por validación.

Las etiquetas oracle provienen de rollouts de Qwen-Image-2512 y Qwen-Image-Edit-2511 ejecutando las nueve asignaciones con presupuestos B = 4, 8 y 16 sobre prompts de ConceptMix y T2I-CompBench: 165 prompts de entrenamiento y 55 de validación, disjuntos por prompt. La etiqueta objetivo es la asignación más barata cuya puntuación observada queda a menos de 0,01 de la mejor. En inferencia, el ensemble normaliza por rangos las nueve puntuaciones de cada miembro, las promedia con pesos 0,3 / 0,7 y selecciona la asignación más barata cuya puntuación quede dentro de ε = 0,1625 del mejor resultado; ε se calibró con presupuesto máximo 16 sobre los prompts de validación. El autor recomienda usar el ensemble con B = 16 y un solo miembro con B = 4 u 8.

## Capacidades

- Clasificación de asignación de presupuesto: dado un prompt y un `max_budget`, elige una de nueve asignaciones (iterativa pura o híbrida con P flujos e I imágenes por flujo).
- Selección adaptativa de coste: puede escoger una asignación por debajo del presupuesto máximo si la puntuación estimada está dentro de ε del óptimo.
- Distinción entre profundidad (refinamiento iterativo) y amplitud (flujos paralelos) en la generación visual.
- Ensemble de dos adaptadores con normalización por rangos y ponderación fija.
- Entrada por lotes: procesa ficheros JSONL con campos `prompt`, `prompt_id` opcional y `max_budget` (por defecto 16).
- Integración con el pipeline `tts-visgen` mediante el comando `tts-router predict`, que genera un fichero de decisiones consumible por una comparación.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito: es un clasificador de nueve clases.

## Casos de uso

- Optimización de coste en pipelines de generación de imágenes: el enrutador permite fijar un presupuesto máximo de llamadas al generador y gastar menos en prompts que no lo necesitan, reduciendo el coste por imagen sin degradar la calidad percibida.
- Evaluación comparativa de estrategias de test-time scaling: el fichero de decisiones generado se pasa como `router_decisions` a una comparación para ejecutar solo la asignación elegida por prompt, lo que facilita reproducir los experimentos del artículo.
- Investigación sobre asignación adaptativa de cómputo: sirve como línea base reproducible (dos LoRA, hashes SHA-256 en los manifiestos) para estudiar políticas de asignación en generación visual.
- Filtrado previo en entornos con cuota de GPU: en despliegues con límite de llamadas por minuto, el enrutador decide qué prompts requieren cadenas iterativas largas y cuáles bastan con configuraciones híbridas baratas.
- Prototipado de sistemas de generación por capas: combinado con Qwen-Image-2512 y Qwen-Image-Edit-2511, permite construir un servicio que ajuste la profundidad de refinamiento según el prompt de entrada.
- Docencia y experimentación con PEFT: al ser dos adaptadores LoRA pequeños sobre un modelo de 2B, es un caso práctico y ligero para estudiar ensembles de adaptadores y cabezas de clasificación.
- Análisis de sensibilidad numérica: la advertencia del autor sobre bf16 frente a fp32 lo convierte en un ejemplo útil para estudiar cómo la precisión de inferencia altera decisiones en clasificadores con márgenes estrechos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al apéndice del artículo (arXiv:2612.11710) para detalles y resultados, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser dos adaptadores LoRA sobre un modelo base de 2B, la inferencia en bf16 requiere cargar el modelo base completo más los adaptadores, lo que en la práctica se sitúa en el orden de pocos GB de VRAM (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el autor indica GPU con soporte de bf16 y ejecución en CUDA (`--device cuda`); no especifica modelos concretos.
- GPU de consumo: por el tamaño del modelo base (2B), es plausible que quepa en GPU de consumo con suficiente VRAM en bf16, pero no hay confirmación en la información disponible.
- Despliegue: el flujo previsto es el paquete `tts-visgen` (`pip install -e '.[router]'`), con los comandos `tts-router download` y `tts-router predict`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia crítica: no ejecutar en fp32 ni en CPU; según el autor, los logits cambian lo suficiente para alterar la asignación elegida en un porcentaje considerable de prompts.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de enrutamiento de presupuesto en generación visual, ni cifras de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente con rollouts de Qwen-Image-2512 y Qwen-Image-Edit-2511; no se comparte entre generadores y no se garantiza su validez con otros modelos de imagen.
- Los ahorros son menores en presupuestos para los que no fue entrenado (el autor solo cubre B = 4, 8 y 16).
- Proof of concept declarado por el propio autor: no debe tratarse como componente listo para producción sin validación propia.
- Sensibilidad numérica: los nueve scores suelen estar próximos y ε equivale aproximadamente a un paso de rango, por lo que fp32 o CPU cambian la decisión en un porcentaje considerable de prompts.
- Conjunto de entrenamiento y validación pequeño (165 y 55 prompts), lo que limita la confianza estadística de las decisiones.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática; al heredar el modelo base Qwen3.5-2B, podría arrastrar sesgos de este, pero no se documenta.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Qwen3.5-2B`, que se descarga por separado y no queda cubierto por la licencia de los adaptadores.
- El pipeline declarado en Hugging Face es `text-to-image`, lo que puede inducir a error: el artefacto no genera imágenes, solo decide asignaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanj2024/tts-visgen-router
- Artículo (arXiv): https://arxiv.org/abs/2612.11710
- Código: https://github.com/shantanuj/tts-visgen
- Página del proyecto: https://tts-eval-visgen.github.io
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
