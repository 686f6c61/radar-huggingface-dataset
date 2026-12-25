# tismaxxing/Qwen3.8-9B-Local-Max

## Resumen

Qwen3.8-9B-Local-Max es un fine-tune de 9.197.093.888 parametros publicado por el usuario tismaxxing el 21 de diciembre de 2026, distribuido unicamente en formato GGUF para su uso con llama.cpp. El modelo parte de empero-ai/Qwen3.8-9B-Distill, que a su vez deriva de Qwen/Qwen3.5-9B, y se ha especializado en una tarea muy concreta: responder preguntas sobre ejecucion local de IA, como calcular si un modelo cabe en una tarjeta grafica, estimar el tamano de un archivo GGUF, identificar quien ha desarrollado un modelo o sugerir el comando adecuado.

El entrenamiento se realizo con Unsloth y el resultado se convierte a GGUF con dos artefactos: el modelo en cuantizacion Q4_K_M y un proyector de vision en BF16 (mmproj), lo que permite entrada de imagen y texto mediante `llama-mtmd-cli`. Segun el autor, el modelo responde de forma directa sin paso de razonamiento: la model card indica que prescinde de las etiquetas think habituales en la familia Qwen3.

Su relevancia es acotada pero clara: es un asistente domestico de 9.197 millones de parametros con licencia Apache-2.0, disenado para ejecutarse en un PC con GPU de consumo y para cubrir un nicho que los modelos generalistas resuelven peor (dimensionado de pesos y VRAM). El autor reporta 92 de 140 aciertos (66 %) en su test final de 140 preguntas, frente a 64 de 140 (46 %) del modelo base del que parte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con proyector de vision; detalles internos no disponibles |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal) y BF16 (proyector de vision mmproj) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de empero-ai/Qwen3.8-9B-Distill, construido sobre Qwen/Qwen3.5-9B. El autor documenta el flujo completo: entrenamiento y conversion a GGUF mediante Unsloth, y un pipeline `image-text-to-text` declarado en el Hub junto al tag `vision-language-model`, lo que implica un proyector adicional para imagenes servido como fichero mmproj independiente. No se detalla en la informacion disponible la arquitectura concreta de atencion, el mecanismo de Posicion, la composicion del dataset ni si se empleo RLHF o DPO. La model card indica unicamente que el modelo responde sin paso de razonamiento previo (etiquetas think no activadas).

Los datos de entrenamiento descritos son: listas de modelos y tamanos reales de archivo extraidos de Hugging Face, documentacion oficial de las aplicaciones de inferencia local, unas decenas de notas de velocidad medidas en otros equipos, y respuestas cotidianas del modelo base para preservar capacidad de conversacion general. Ademas, se incluyeron 90 preguntas de cultura general como "capitales y sumas" para practicar respuestas de una sola letra. El conocimiento declarado del modelo llega hasta el 22 de diciembre de 2026.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas cortas y directas.
- Estimacion de tamanos de archivo GGUF a partir del numero de parametros.
- Evaluacion de si un modelo cabe en una GPU concreta (VRAM frente a tamano de pesos).
- Identificacion de desarrolladores y familias de modelos.
- Sugerencia de comandos de ejecucion para herramientas como llama.cpp, `llama-cli` y `llama-mtmd-cli`.
- Entrada multimodal imagen + texto mediante el proyector mmproj en BF16.
- Sin modo de razonamiento: no emite etiquetas think, lo que reduce latencia a costa de capacidad en tareas complejas.
- Las notas de velocidad devueltas son estimaciones: el propio autor indica que el modelo carece de datos de rendimiento medidos y deberia remitir al usuario a medir los suyos.
- No se declara soporte de tool calling, function calling ni flujos de agentes multi-paso en la informacion disponible.

## Casos de uso

- **Asistente de dimensionado en un portal de modelos locales**: el modelo recibe el nombre de un modelo y una tarjeta grafica y devuelve si el archivo Q4_K_M cabe en memoria. Encaja porque esa es la tarea exacta para la que se entreno y su licencia Apache-2.0 permite integrarlo en cualquier producto.
- **Bot de soporte en la comunidad de llama.cpp**: responde a preguntas recurrentes sobre comandos de arranque, flags como `--jinja` y uso de `llama-mtmd-cli` para imagenes, evitando al usuario leer la documentacion completa.
- **Validador previo de descargas**: en un script o chat de descarga, el modelo estima el tamano esperado de un GGUF y avisa si un archivo parece truncado o mal etiquetado; sirve como primera comprobacion barata aunque, como advierte el autor, la cifra es estimada y debe contrastarse con la pagina de descarga.
- **Chat de escritorio sobre hardware propio**: al ejecutarse con `llama-cli -hf tismaxxing/Qwen3.8-9B-Local-Max --jinja` en cuantizacion Q4_K_M, puede funcionar como asistente offline en un portatil con GPU de consumo para consultas sobre modelos y equipos.
- **Identificacion rapida de autorias y linajes de modelos**: util en foros para responder a "quien hizo este modelo" y "de que modelo base deriva", un ambito donde el autor reporta 92 de 140 aciertos y donde falla con frecuencia al identificar desarrolladores reales.
- **Asistente visual de inventario de hardware**: con `llama-mtmd-cli` el modelo puede recibir una fotografia de la etiqueta de una GPU o del monitor de recursos y responder con una estimacion de si un modelo de 9B cabe en su memoria; la funcionalidad de vision existe pero sus limites concretos no estan documentados.
- **Kit de evaluacion educativa**: sus tests de ejemplo permiten ilustrar a usuarios noveles la diferencia entre rendimiento en una tarea especializada y capacidad general.
- **Capa de prechequeo en pipelines de descarga de modelos**: como paso previo a descargar un fichero, consultar al modelo para obtener el tamano esperado y los requisitos de VRAM, antes de delegar en herramientas como `hf download`.

## Benchmarks y rendimiento

La unica tabla disponible es la evaluacion propia del autor, sobre preguntas de opcion multiple acerca de ejecucion local de IA, con todos los modelos ejecutados en Q4_K_M y sin paso de razonamiento.

| Modelo | Test principal | Test final |
|---|---|---|
| Qwen3.8-9B-Local-Max | 171 de 188 (91 %) | 92 de 140 (66 %) |
| Qwen3.8 9B Distill (modelo base del fine-tune) | 125 de 188 (66 %) | 64 de 140 (46 %) |
| Qwen3.5 9B | 125 de 188 (66 %) | 61 de 140 (44 %) |
| Qwen3 8B | 110 de 188 (59 %) | 57 de 140 (41 %) |
| DeepSeek R1 0528 Qwen3 8B | 101 de 188 (54 %) | 43 de 140 (31 %) |
| Mistral 7B v0.3 | 93 de 188 (49 %) | 44 de 140 (31 %) |
| Llama 3.1 8B | 84 de 188 (45 %) | 37 de 140 (26 %) |

El autor advierte que la evaluacion esta sesgada a su favor: el test principal corresponde a los temas de entrenamiento, el test final cubre preguntas nuevas pero los mismos dominios (fabricantes, tamanos de archivo y tarjetas graficas), y el formato sin razonamiento penaliza a modelos instruidos para pensar antes de responder, como DeepSeek R1. No hay resultados de MMLU, HumanEval, GSM8K ni de ningun otro benchmark estandar publicado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: entorno a 5-6 GB para los pesos del modelo de 9.197 millones de parametros (el autor trabaja con la regla de 1,5 GB para un chat normal de un modelo 8-9B, aunque esa cifra parece corresponder a su calculadora interna mas que al consumo real del modelo cargado); no se ha publicado una medicion oficial de VRAM del propio modelo.
- Proyector de vision: BF16, de pocos gigabytes; debe sumarse a la VRAM cuando se usa entrada de imagen.
- GPU recomendadas: no hay GPU verificadas en la informacion disponible; por tamano de pesos, un modelo 9B en Q4_K_M cabe en cualquier GPU con 8 GB o mas de VRAM.
- GPUs de consumo: cabe en NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, ademas de Mac con Apple Silicon con memoria unificada de 16 GB o superior; no se recomienda en tarjetas de 6 GB o menos.
- Opciones de despliegue: llama.cpp (principal, con `llama-cli` y `llama-mtmd-cli`), Ollama (formato GGUF nativo),LM Studio y cualquier backend compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. El propio autor indica que el modelo no tiene velocidades medidas y que debe responder que no las conoce e invitar a medirlas.
- Contexto: la longitud de contexto no esta declarada; la model card solo indica que "1,5 GB corresponde a un chat normal" y que los documentos largos necesitan mas memoria, sin dar cifras de tokens.
- Tamano del repositorio en el Hub: 26,1 GB, lo que sugiere la presencia de multiples ficheros o cuantizaciones ademas del Q4_K_M y el mmproj BF16 hammar mencionados en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Contexto declarado | Resultado en el test propio (final) |
|---|---|---|---|---|
| Qwen3.8-9B-Local-Max | 9,197 B | Apache-2.0 | no disponible | 92/140 (66 %) |
| Qwen3.8 9B Distill | no disponible | no disponible | no disponible | 64/140 (46 %) |
| Qwen3.5 9B | 9B (familia) | no disponible en esta ficha | no disponible | 61/140 (44 %) |
| Qwen3 8B | 8B | Apache-2.0 segun familia Qwen3 | no disponible | 57/140 (41 %) |
| DeepSeek R1 0528 Qwen3 8B | 8B | no disponible | no disponible | 43/140 (31 %) |
| Mistral 7B v0.3 | 7B | Apache-2.0 | no disponible | 44/140 (31 %) |
| Llama 3.1 8B | 8B | Llama Community License | no disponible | 37/140 (26 %) |

Todas las cifras de rendimiento provienen del mismo test propio del autor y estan sesgadas a favor del modelo evaluado, segun reconoce en la propia model card. No hay evaluaciones independientes que permitan una comparacion neutral con estos mismos modelos.

## Limitaciones y advertencias

- Sesgo de evaluacion: los resultados de la tabla se obtienen en un test disenado y ejecutado por el autor, sobre los dominios de entrenamiento; no deben extrapolarse a capacidad general.
- Alucinacion en datos tecnicos: el autor confirma que el modelo falla en tamanos de archivo (30 de 45 correctos en conversacion normal) y que se equivoca con frecuencia al identificar el desarrollador de modelos reales.
- Nombres sin tamanos: si el nombre del modelo no indica su numero de parametros, la estimacion de tamano de archivo puede desviarse mucho.
- Sin velocidades medidas: las notas de rendimiento son estimaciones y el propio modelo deberia decir que no las conoce.
- Conocimiento cerrado a 22 de diciembre de 2026; modelos y actualizaciones posteriores quedaran fuera.
- Solo ingles: aunque el uso tecnico es reconocible en otros idiomas, no se declara soporte multilingue.
- Contexto no documentado: no se indica la longitud maxima de contexto, lo que dificulta dimensionar despliegues con documentos largos.
- Riesgo operativo por su caso de uso: recomienda comandos de ejecucion, y el propio autor pide revisar cada comando antes de ejecutarlo.
- El modelo no realiza razonamiento explicito: el autor indica que responde sin paso think, lo que reduce latencia pero lo hace menos apto para problemas complejos fuera de su dominio.
- Licencia Apache-2.0: uso comercial y modificacion permitidos, siempre que se mantengan los avisos correspondientes y los terminos de la licencia; no esta en riesgo en este aspecto, pero si hereda eventuales restricciones del modelo base de Qwen, no documentadas en la ficha.
- Capacidad de vision declarada pero sin evaluacion ni documentacion de limites: no hay ejemplos de uso con imagen ni mediciones de calidad multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tismaxxing/Qwen3.8-9B-Local-Max
- Modelo base (fine-tune): https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de Unsloth (entrenamiento y conversion a GGUF): https://github.com/unslothai/unsloth
