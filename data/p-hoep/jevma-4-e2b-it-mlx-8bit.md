# p-hoep/jevma-4-E2B-it-MLX-8bit

## Resumen

Jevma-4-E2B-it-MLX-8bit es una versión cuantizada a 8 bits y empaquetada para Apple Silicon (MLX) de un modelo de decisión probabilística de un solo paso desarrollado por el usuario p-hoep. El modelo parte de `google/gemma-4-E2B-it` (licencia Apache 2.0), al que se le ha practicado una poda para conservar únicamente el decoder de texto (`Gemma4TextModel`) y se le ha añadido una cabeza de decisión MLP en float32 de dos capas (1536 → 512 → 10) con enmascaramiento dinámico de logits para entre 2 y 10 opciones. El resultado es un clasificador de decisiones calibrado, no un generador de texto conversacional.

La propuesta del modelo es resolver el problema de la selección entre alternativas discretas con probabilidades calibradas y en una sola pasada, evitando el coste y la varianza de un razonamiento autoregresivo multi-paso. Está pensado para escenarios de baja latencia en los que se necesita una decisión accionable con una confianza fiable (por ejemplo, enrutamiento, triaje o sistemas de alerta). Corre sobre Metal en Macs con Apple Silicon mediante la librería MLX.

Esta variante concreta es la de 35 capas (L35) en 8 bits, con un peso en disco de 4,61 GB y un rendimiento declarado por el autor de 100,0 % de accuracy en JevBench easy, 81,94 % en original y 36,94 % en hard. Es relevante para quienes trabajan en Mac y necesitan un modelo de decisión local, con licencia permisiva y sin dependencia de GPU CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma4TextModel podado) + cabeza MLP de decisión (1536 → 512 → 10) |
| Parámetros totales | 4.628.569.379 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX); el repo base ofrece también bf16, 4 bits, 6 bits y 3 bits |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una poda del decoder de texto de `google/gemma-4-E2B-it`, conservando 35 capas (variante L35) y descartando las partes multimodales para quedarse en un `Gemma4TextModel` de solo texto. Sobre la representación final se acopla una cabeza MLP de dos capas en float32 (1536 → 512 → 10) que produce logits sobre un máximo de 10 opciones; el enmascaramiento dinámico de logits permite manejar entre 2 y 10 alternativas sin reentrenar la cabeza. La salida es una distribución de probabilidad sobre las opciones, lo que permite obtener confianza calibrada además de la etiqueta.

El ajuste se realizó sobre el corpus `SargeDev/jev-distill-corpus-v3` (destilación), según declara el autor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. La innovación principal es el enfoque de "System 1": una única pasada de inferencia produce la decisión calibrada, en lugar de generar una cadena de razonamiento. La cuantización a 8 bits se aplica con MLX para Apple Silicon.

## Capacidades

- Clasificación de decisiones probabilística: elige entre 2 y 10 opciones y devuelve probabilidades calibradas.
- Razonamiento probabilístico de un solo paso (single-pass), sin generación autoregresiva de texto.
- Calibración de confianza: el autor reporta métricas ECE y Brier sobre JevBench.
- Enmascaramiento dinámico de logits para distinto número de opciones por consulta.
- Solo texto; no soporta visión, audio ni otras modalidades.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Triaje de alertas en producción: dado un contexto de incidencia y un conjunto de acciones posibles (failover, reinicio, silenciar), el modelo devuelve la opción más probable con su confianza; encaja por su baja latencia y su calibración.
- Enrutamiento de peticiones: clasificar una consulta entrante entre un conjunto acotado de colas o equipos (2-10 destinos) usando la distribución de probabilidad para derivar a revisión humana cuando la confianza es baja.
- Decisión en sistemas de guardia: elegir entre escalar, ignorar o pedir más información ante un evento, aprovechando el ECE reportado para fijar umbrales.
- Automatización de helpdesk de primer nivel: seleccionar la acción de respuesta entre un conjunto predefinido de playbooks, con la probabilidad como señal de escalado.
- Inferencia local en Mac: despliegue en estaciones de trabajo Apple Silicon sin GPU dedicada, gracias al empaquetado MLX de 4,61 GB.
- Evaluación de políticas de decisión: usar el modelo como baseline calibrado en experimentos de investigación sobre toma de decisiones probabilística (JevBench).
- Filtrado y priorización de tickets: clasificar cada elemento en una de varias categorías de urgencia con probabilidades para ordenar la cola.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre JevBench Public:

| Dataset | Tareas | Accuracy | ECE | Otras métricas |
|---|---|---|---|---|
| JevBench easy | 48 | 1,0000 | 0,129 | Brier 0,0534 |
| JevBench original | 72 | 0,8194 | 0,1004 | Paraphrase 80,6 %; Brier 0,2759 |
| JevBench hard | 111 | 0,3694 | no disponible | Brier 0,7591 |

Comparativa interna de la familia L35 (según la model card):

| Variante | Disco (GB) | easy Acc | original Acc | hard Acc | original p50 |
|---|---|---|---|---|---|
| L35 bf16 (Colab L4) | 8,65 | 100,00 % | 81,94 % | 41,44 % | 73,0 ms |
| L35 8-bit (Colab L4) | 6,91 | 97,92 % | 81,94 % | 41,44 % | 322,8 ms |
| L35 4-bit (Colab L4) | 6,06 | 100,00 % | 77,78 % | 36,04 % | 117,8 ms |
| L35-MLX-4bit (Mac Metal) | 2,46 | 100,00 % | 81,94 % | 39,64 % | 572,1 ms |
| L35-MLX-8bit (Mac Metal) | 4,61 | 100,00 % | 81,94 % | 36,94 % | 1638,5 ms |

## Requisitos de hardware

- VRAM/espacio en disco: 4,61 GB para los pesos en 8 bits MLX; el repo ocupa 5,0 GB.
- Hardware objetivo: Apple Silicon (Mac con chip M-series) mediante Metal y la librería MLX.
- No está pensado para CUDA; para GPU NVIDIA el autor ofrece variantes bf16, 8 bits y 4 bits en el repo base.
- Cabe en Macs consumer con memoria unificada suficiente (16 GB o más recomendable).
- Despliegue: `mlx` y `mlx-lm` con el wrapper `jevmma_mlx.JevmmaMLX`; existe también una variante ONNX Q4 para WebGPU en navegador (modelo L25).
- Latencia declarada: p50 de 1638,5 ms en Mac Metal para la variante MLX-8bit (frente a 73,0 ms del bf16 en Colab L4 y 18,1 ms del L25 en RTX 5090, según el autor).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jevma-4-E2B-it-MLX-8bit | 4,63 B | no disponible | apache-2.0 | safetensors (MLX) | Decisión calibrada, solo Apple Silicon |
| jevma-4-E2B-it (L35 bf16) | 4,63 B | no disponible | apache-2.0 | safetensors | Misma familia, sin cuantizar, para CUDA |
| jevma-4-E2B-it-L25-MLX-4bit | no disponible | no disponible | apache-2.0 | safetensors (MLX) | Variante recomendada por el autor, 1,76 GB |
| google/gemma-4-E2B-it | no disponible | no disponible | apache-2.0 | safetensors | Modelo base multimodal original |

## Limitaciones y advertencias

- Modelo de clasificación de decisiones, no un generador de texto: no debe usarse para conversación abierta.
- Solo inglés; no hay soporte multilingüe declarado.
- Rendimiento bajo en la partición hard de JevBench (36,94 % de accuracy), lo que limita su uso en escenarios complejos.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`.
- Calibración imperfecta: ECE de 0,129 en easy y 0,1004 en original; conviene aplicar umbrales de confianza conservadores en producción.
- Riesgo de alucinación de decisión: al ser un clasificador, puede asignar alta probabilidad a opciones incorrectas en contextos fuera de distribución.
- Solo texto; sin capacidades multimodales.
- Licencia Apache 2.0 permisiva para uso comercial, heredada del modelo base, pero conviene revisar los términos de `google/gemma-4-E2B-it`.
- Dependencia de MLX y Apple Silicon para esta variante concreta; no ejecutable directamente en CUDA.
- Contexto máximo no documentado; no se recomienda asumir ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-MLX-8bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Variante L25 MLX 4 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Variante L35 MLX 4 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-MLX-4bit
- Variante L35 8 bits (CUDA): https://huggingface.co/p-hoep/jevma-4-E2B-it-8bit
- Variante L35 4 bits (CUDA): https://huggingface.co/p-hoep/jevma-4-E2B-it-4bit
- Demo en HF Space: https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en Cloudflare: https://jevma-playground.pages.dev
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Todos los modelos Jevma: https://huggingface.co/p-hoep
- JevBench: https://github.com/fstandhartinger/jevbench
- Dataset de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
