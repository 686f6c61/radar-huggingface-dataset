# reaperdoesntknow/Disctil-Qwen3-1.7B

## Resumen

Disctil-Qwen3-1.7B es un modelo de lenguaje de 1.700 millones de parametros derivado de la familia Qwen3 y publicado por el usuario reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Se trata de un ajuste fino supervisado (SFT) realizado con TRL sobre el modelo base `reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored`, que a su vez forma parte de una cadena de destilacion de conocimiento desde Qwen3-30B-A3B hacia modelos de 1.7B y 0.6B.

El modelo se presenta como una "nodo refinado DISC" dentro de la coleccion DistilQwen, orientado a despliegue en entornos edge y a generacion de texto conversacional. El autor propone un marco matematico propio denominado Discrepancy Calculus (DISC) para justificar el proceso de refinamiento de pesos, aunque no se aportan datos cuantitativos de evaluacion que respalden mejoras medibles frente a los modelos base.

Su relevancia practica radica en el tamano reducido (2.031.739.904 parametros en pesos completos, repositorio de 4,1 GB en safetensors) y en su compatibilidad con `transformers` y text-generation-inference, lo que facilita su despliegue en GPU de consumo. No obstante, la ausencia de licencia explicita, de idiomas declarados y de benchmarks publicados limita su uso en produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3); no se detalla configuracion interna |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 segun la coleccion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica `licence: license` sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored`, un modelo de 1.7B de la familia Qwen3 obtenido mediante destilacion de conocimiento desde Qwen3-30B-A3B. Sobre esa base se aplico un ajuste fino supervisado (SFT) con TRL 0.29.1, Transformers 5.0.0, PyTorch 2.10.0+cu128, Datasets 4.0.0 y Tokenizers 0.22.2. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO adicionales.

La model card introduce un marco teorico propio, Discrepancy Calculus (DISC), que el autor describe como un enfoque de teoria de la medida para cuantificar el desajuste entre integracion y diferenciacion mediante un operador de discrepancia. Segun el autor, el refinamiento DISC se aplica al espacio de pesos del modelo para preservar "fronteras estructurales" que el ajuste fino clasico difumina. No se proporcionan detalles reproducibles del procedimiento, ni hiperparametros, ni comparaciones controladas que permitan verificar el efecto de este refinamiento sobre el rendimiento.

## Capacidades

- Generacion de texto conversacional en formato chat (la model card incluye un ejemplo con `pipeline` y mensajes con rol `user`).
- Ajuste fino supervisado orientado a instrucciones, heredado de la cadena de destilacion de Qwen3.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- No se documenta soporte explicito de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta soporte de vision, audio ni otras modalidades.
- Capacidades multilingues: no disponibles (no se declaran idiomas).

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo puede cargarse con `pipeline("text-generation", ...)` en una GPU de consumo y usarse para validar prompts y flujos de chat antes de migrar a un modelo mayor.
- Despliegue en entornos edge con recursos limitados: con 2.031 millones de parametros y pesos en BF16 (repositorio de 4,1 GB), es viable en GPUs de 8-16 GB de VRAM tras cuantizacion, aunque no se publican recetas de cuantizacion.
- Generacion de texto en aplicaciones de bajo coste: adecuado para tareas de resumen, reescritura o respuesta a preguntas simples donde no se requiere razonamiento complejo.
- Investigacion sobre destilacion de conocimiento: util como punto de comparacion frente a otros nodos de la coleccion DistilQwen (Thinking, Coder, uncensored) para estudiar el efecto del SFT y del refinamiento DISC.
- Evaluacion de tecnicas de ajuste fino con TRL: el repositorio documenta versiones exactas de framework, lo que facilita reproducir el pipeline de entrenamiento en experimentos academicos.
- Servicio de inferencia via text-generation-inference: los tags `text-generation-inference` y `endpoints_compatible` indican que puede desplegarse en infraestructura compatible con TGI sin adaptaciones mayores.
- Base para ajustes finos posteriores en dominios concretos: al ser un modelo pequeno y con licencia no restrictiva declarada de forma ambigua, sirve como punto de partida para experimentos de SFT adicionales (siempre que se aclare la licencia antes de uso comercial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4-5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 6-8 GB de VRAM para contextos moderados.
- VRAM estimada tras cuantizacion a 8 bits: en torno a 2,5-3 GB; a 4 bits: en torno a 1,5-2 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) es suficiente en BF16; en cuantizacion 4 bits cabe en GPUs de 4-6 GB.
- GPU de datacenter (A100, H100): sobredimensionadas para este modelo, utiles solo para entrenamiento o evaluacion por lotes.
- Opciones de despliegue: `transformers` (soporte nativo documentado), text-generation-inference (segun tags), y previsiblemente llama.cpp/Ollama tras conversion a GGUF, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Disctil-Qwen3-1.7B | 2,03B | no disponible | no disponible | Hugging Face (2.019 descargas) | SFT sobre DiStil-Qwen3-1.7B-uncensored |
| DiStil-Qwen3-1.7B-uncensored | ~2B | no disponible | no disponible | Hugging Face (1.602 descargas) | Modelo base del anterior, BF16 |
| Qwen3-1.7B-Coder-Distilled-SFT | ~2B | no disponible | no disponible | Hugging Face (1.677 descargas) | Variante orientada a codigo de la misma coleccion |
| Qwen3-1.7B-Thinking-Distil | ~2B | no disponible | no disponible | Hugging Face (1.903 descargas) | Variante orientada a razonamiento de la misma coleccion |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a estos u otros modelos de tamano similar.

## Limitaciones y advertencias

- La licencia no esta claramente especificada (`licence: license` en la model card, "no disponible" en los metadatos del Hub): no debe asumirse uso comercial libre sin aclaracion del autor.
- No se declaran idiomas soportados; el comportamiento multilingue es incierto.
- No hay benchmarks publicados, por lo que no existe evidencia cuantitativa de calidad, razonamiento ni robustez.
- El modelo deriva de una variante "uncensored", lo que puede implicar una menor alineacion de seguridad y mayor probabilidad de generar contenido inapropiado o no filtrado.
- El marco teorico DISC no cuenta con validacion independiente ni detalles reproducibles; las afirmaciones sobre preservacion de estructura en pesos deben tratarse como no verificadas.
- Riesgo de alucinacion propio de modelos de 1.7B sin datos de evaluacion especificos.
- Longitud de contexto no documentada: no es posible planificar aplicaciones que dependan de ventanas largas.
- El modelo se actualizo por ultima vez en diciembre de 2026 y la model card en marzo de 2026; conviene revisar cambios antes de fijar una version en produccion.
- No se documentan recetas de cuantizacion ni ficheros GGUF en el repositorio, lo que anade trabajo si se pretende desplegar en CPU o GPUs muy limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Modelo destacado de la coleccion (Qwen3-1.7B-Coder-Distilled-SFT): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Paper "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Repositorio del paper en Hugging Face: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Paper "Three Teachers to Dual Cognition": https://doi.org/10.57967/hf/8184
- Repositorio del paper en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper "Discrepancy Calculus": https://doi.org/10.57967/hf/8194
- Repositorio del paper en Hugging Face: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Repositorio TRL: https://github.com/huggingface/trl
- Perfil del autor: https://huggingface.co/reaperdoesntknow
