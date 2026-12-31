# netprojects/Arete-27B-MTP-MLX-2.5bit

## Resumen

Arete-27B-MTP-MLX-2.5bit es una cuantización agresiva en formato MLX del modelo NousResearch/Arete-27B, un ajuste fino supervisado de Qwen3.8-27B orientado a respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, manteniendo capacidades generales y agenticas. La conversión la firma el usuario netprojects y está pensada para Apple Silicon, con cuantización mixta de 2,5 bits efectivos (3,65 bits por peso) y un tamaño de repositorio de 11,8 GB.

Esta build es solo texto: elimina el codificador de visión del modelo base. Incluye además una cabeza MTP (multi-token prediction) cuantizada a 4 bits que actúa como modelo borrador para decodificación especulativa, lo que acelera la generación entre 1,5x y 1,9x según el tipo de contenido. Es relevante porque permite ejecutar un modelo de 27B de parámetros en Macs de 24 GB o más de memoria unificada, un compromiso entre tamaño y fidelidad que el propio autor documenta con métricas de KL y coincidencia de siguiente token frente a bf16.

La ficha del autor indica que esta build está superada por Arete-27B-LayerFit-MLX-2.5bit, más pequeña (11,5 GB) y con soporte de imágenes, pero se mantiene publicada para configuraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal Gated DeltaNet y cabeza MTP; derivada de Qwen3.8-27B |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el nombre indica 27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX con cuantización mixta: gate y up de MLP a 2 bits, down de MLP a 3 bits, proyecciones de atención y Gated DeltaNet a 4 bits, embeddings y capa de salida a 4 bits (afín, grupo 64); ~3,65 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con archivo adicional model-mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es un ajuste fino supervisado completo de Qwen3.8-27B entrenado con datos solo de texto, con el codificador de visión congelado. Según Nous Research, el ajuste busca respuestas factuales y directas sobre temas políticamente sensibles en siete áreas sin degradar habilidades generales ni agenticas. La arquitectura combina atención estándar con atención lineal Gated DeltaNet, y la cabeza MTP incluida en esta build proviene de Qwen/Qwen3.8-27B (revisión 37561816) cuantizada a 4 bits; no fue entrenada contra Arete-27B, sino contra el modelo base.

La cuantización de esta build asigna precisiones distintas por tipo de proyección (2 bits para gate/up, 3 bits para down, 4 bits para atención, Gated DeltaNet, embeddings y salida), lo que da un promedio de 3,65 bits por peso. La cabeza MTP permite decodificación especulativa: cada token borrador se verifica con el modelo completo. El config.json fija mtp_num_hidden_layers a 1 (el modelo original lo tenía a 0) para que los cargadores detecten la cabeza incluida.

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla de chat de Nous Research sin modificar.
- Razonamiento con modo thinking (etiquetas think); Nous Research evaluó el modelo con thinking desactivado.
- Tool calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que mlx-lm expone como tool_calls de OpenAI.
- Capacidades agenticas y de razonamiento multi-paso (Terminal-Bench-2.1 reportado por Nous Research).
- Capacidades de código: en las pruebas del autor, la build 2.5-bit aprueba 2 de 3 pruebas de coding (frente a 3/3 en builds de mayor precisión).
- Capacidades multilingües: no disponible.
- Visión: no soportada en esta build (codificador de visión eliminado).
- Decodificación acelerada mediante cabeza MTP como modelo borrador.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con la plantilla de chat de Nous Research y el modo thinking desactivable, ejecutándose íntegramente en Apple Silicon sin conexión a servicios externos.
- Generación de código en editor o IDE local: con tool calling en formato XML de Qwen y 2/3 pruebas de coding aprobadas en esta cuantización, es adecuado para autocompletado y generación de funciones en entornos de desarrollo con memoria limitada.
- Agentes con acceso a herramientas: el soporte de tool calling y de razonamiento multi-paso permite integrarlo en flujos agenticos que invocan funciones externas, aunque la cuantización 2,5 bits reduce la fiabilidad en tareas de código respecto a builds superiores.
- Respuestas factuales sobre temas sensibles: el ajuste de Nous Research reduce la propaganda en respuestas (0,9% frente a 22% del base según sus cifras) y mejora el fact score (2,98 frente a 2,32), lo que lo hace útil en aplicaciones de consulta informativa.
- Inferencia acelerada con MTP en mlx-vlm: pasando el mismo repositorio como --draft-model y --draft-kind mtp se obtiene decodificación especulativa con hasta 1,94x en código y 1,47x en prosa en la build 4-bit.
- Despliegue en Macs de 24 GB: con un pico de memoria de 13,8 GB para prompts de 8K tokens (medido en mlx-lm, texto), cabe en equipos con 24 GB o más de memoria unificada, incluido uso con LM Studio.
- Evaluación de compromisos de cuantización: útil para comparar fidelidad (84,6% de coincidencia de siguiente token con bf16, KL 0,2417) frente a tamaño en pipelines de investigación sobre cuantización MLX.

## Benchmarks y rendimiento

Cifras de Nous Research para los pesos originales de Arete-27B frente a Qwen3.8-27B (no medidas sobre estas builds):

| Medida | Arete-27B | Qwen3.8-27B |
|---|---:|---:|
| Fact score (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9% | 22% |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

Métricas de las builds MLX del autor:

| Build | Tamano | Bits por peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K, 50 preguntas | Pico de memoria, prompt 8K | Mac recomendado | Tool call / coding / thinking / vision |
|---|---|---|---|---|---|---|---|---|
| 6-bit | 23,1 GB | 6,66 | 98,7% | 0,0018 | 46/50 | – | – | pass / 3/3 / 2/2 / pass |
| 8-bit | 29,9 GB | 8,63 | 99,1% | 0,0005 | – | – | – | pass / 3/3 / 2/2 / pass |
| 4-bit | 16,3 GB | 4,70 | 95,5% | 0,0232 | 47/50 | – | – | pass / 3/3 / 2/2 / pass |
| 3-bit | 13,8 GB | 3,91 | 90,1% | 0,0986 | 49/50 | 14,6 GB | 24 GB+ | pass / 3/3 / 2/2 / pass |
| 2.5-bit | 11,8 GB | 3,65 | 84,6% | 0,2417 | 46/50 | 13,8 GB | 24 GB+ | pass / 2/3 / 2/2 / text-only |

Rendimiento de decodificación con MTP (build 4-bit, Mac en silencio, 8 prompts de código y 8 de prosa, 384 tokens, greedy, thinking off): código 32,1 tok/s sin MTP y 62,2 tok/s con MTP (1,94x, 84% de borradores aceptados); prosa 32,6 tok/s sin MTP y 47,7 tok/s con MTP (1,47x, 55% aceptados). En una ejecución anterior con otras tareas en la máquina: 4-bit 20,5 tok/s sin MTP y 39,8 tok/s con MTP (1,95x, 75% aceptados); 8-bit 13,1 tok/s sin MTP y 28,6 tok/s con MTP (2,18x, 77% aceptados). Las builds 6-bit, 3-bit, 2.5-bit y bf16 no se midieron por separado.

## Requisitos de hardware

- VRAM/memoria unificada: pico de 13,8 GB para prompt de 8K tokens en mlx-lm (texto); el repo ocupa 11,8 GB en disco.
- Mac recomendado: 24 GB o más de memoria unificada, según el criterio del autor (el límite de memoria GPU por defecto es aproximadamente dos tercios de la RAM hasta 36 GB y tres cuartos por encima); contextos más largos requieren más memoria.
- GPU: orientado a Apple Silicon; no se documenta soporte para GPUs NVIDIA.
- Despliegue: mlx-lm (>=0.32.2) para texto, mlx-vlm para decodificación especulativa con MTP y LM Studio.
- Throughput estimado: en la build 4-bit, 32,1 tok/s en código y 32,6 tok/s en prosa sin MTP, y hasta 62,2 tok/s con MTP; la 2.5-bit no se cronometró por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-MTP-MLX-2.5bit | 27B (nombre; recuento no verificado) | No disponible | 84,6% coincidencia con bf16, KL 0,2417, GSM8K 46/50 | Apache 2.0 | Hugging Face, MLX |
| Arete-27B-MTP-MLX-4bit | 27B (nombre) | No disponible | 95,5% coincidencia, KL 0,0232, GSM8K 47/50, 16,3 GB | Apache 2.0 | Hugging Face, MLX |
| Arete-27B-MTP-MLX-6bit | 27B (nombre) | No disponible | 98,7% coincidencia, KL 0,0018, GSM8K 46/50, 23,1 GB | Apache 2.0 | Hugging Face, MLX |
| NousResearch/Arete-27B | 27B (nombre) | No disponible | Fact score 2,98, Hermes Bench 65,60, Terminal-Bench-2.1 70 | Apache 2.0 | Hugging Face (pesos originales) |
| Qwen/Qwen3.8-27B | 27B (nombre) | No disponible | Fact score 2,32, Hermes Bench 65,77, Terminal-Bench-2.1 67 | No disponible en esta información | Hugging Face |

## Limitaciones y advertencias

- La cuantización 2,5 bits es agresiva: solo el 84,6% de coincidencia de siguiente token con bf16 y KL de 0,2417 frente a bf16, con una degradación clara respecto a 3-bit (90,1%, KL 0,0986) y 4-bit (95,5%, KL 0,0232).
- En las pruebas del autor, coding pasa 2/3 en esta build frente a 3/3 en las demás; el tool calling y el thinking sí pasan.
- Sin soporte de visión: el codificador de visión fue eliminado en esta build.
- La cabeza MTP proviene de Qwen3.8-27B, no de Arete-27B, por lo que sus borradores coinciden más en código (84% aceptados) que en prosa libre (55%).
- Configuración de muestreo: generation_config.json hereda los valores de Qwen3.8 y mlx-lm no los lee automáticamente; hay que fijar temperature, top-p y top-k manualmente.
- El recuento de parámetros del repo no está verificado; no se deben inferir tamaño de pesos ni VRAM a partir de él.
- La model card del autor indica que esta build está superada por Arete-27B-LayerFit-MLX-2.5bit (11,5 GB, con imágenes); esta se mantiene solo para configuraciones existentes.
- Riesgo de alucinación y sesgos: no se documentan específicamente para esta cuantización; las cifras de fact score y propaganda son de Nous Research sobre los pesos originales, no sobre estas builds.
- Idiomas soportados no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones del modelo base y de Qwen3.8-27B.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo Qwen base de la cabeza MTP: https://huggingface.co/Qwen/Qwen3.8-27B
- Build superada (LayerFit 2.5-bit): https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-2.5bit
- Build 6-bit: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
