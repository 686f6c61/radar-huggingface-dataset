# zt-ai/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.5-9B-Uncensored-HauhauCS-Aggressive es una version sin censura del modelo Qwen3.5-9B de Qwen, publicada en el Hub por zt-ai y atribuida al trabajo de HauhauCS. Se distribuye unicamente en formato GGUF (con un archivo `mmproj` adicional para el codificador de vision) y mantiene las capacidades del modelo base mientras elimina los rechazos de peticiones: el autor declara 0/465 rechazos sobre su bateria de pruebas, sin cambios en datasets ni en capacidades.

El modelo base es un transformer denso de 8.953.803.264 parametros (9B) y 32 capas, con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion softmax completa en proporcion 3:1, ventana nativa de 262K tokens (ampliable a 1M con YaRN), vocabulario de 248K tokens, soporte de prediccion multi-token (MTP) y multimodalidad nativa (texto, imagen y video). Esta orientado a despliegue local en entornos donde se requiere contenido sin filtros, y su relevancia radica en que conserva las especificaciones del Qwen3.5-9B original pese a la modificacion.

El repositorio ocupa 41,4 GB e incluye cuantizaciones desde BF16 hasta Q4_K_M, lo que permite ejecutarlo desde GPU de consumo hasta servidores con vLLM, SGLang o KTransformers. La licencia heredada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: Gated DeltaNet (atencion lineal) + atencion softmax completa, ratio 3:1; 32 capas |
| Parametros totales | 8.953.803.264 (9B, denso) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262K nativo, ampliable a 1M con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; codificador de vision en BF16 (`mmproj`) |
| Idiomas soportados | 201 idiomas segun la model card; tags en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp y runtimes compatibles) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con Gated DeltaNet, un mecanismo de atencion lineal por puertas, combinado con capas de atencion softmax completa en una proporcion 3:1 y 32 capas totales. Dispone de prediccion multi-token (MTP), vocabulario de 248K tokens, contexto nativo de 262K ampliable a 1M con YaRN y multimodalidad nativa texto-imagen-video mediante un codificador de vision separado en el archivo `mmproj`.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni el proceso de alineacion (RLHF, DPO) en la informacion disponible. La model card indica que la variante sin censura se ha generado aplicando una tecnica de eliminacion de rechazos por parte de HauhauCS sin modificar datasets ni capacidades del modelo base Qwen3.5-9B, y que esta variante "Aggressive" aplica un ajuste mas estricto que la potencial variante "Balanced". Se recomienda `temperature=0.6`, `top_p=0.95`, `top_k=20`, `min_p=0` en modo thinking y `temperature=0.7`, `top_p=0.8`, `top_k=20`, `min_p=0` en modo no-thinking.

## Capacidades

- Generacion de texto, razonamiento y codigo con modo thinking activado por defecto (etiquetas think).
- Multimodalidad nativa: procesamiento de imagen y video mediante el archivo `mmproj` (vision encoder).
- Soporte multi-token prediction (MTP) para decodificacion acelerada.
- Capacidades multilingues: 201 idiomas declarados, con tags en, zh y multilingual.
- Ampliable a 1M de tokens con YaRN.
- Comportamiento sin censura: sin rechazos en la bateria de pruebas del autor (0/465).
- Capacidad conversacional (tag `conversational` en Hub) y compatibilidad con endpoints.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Escritura creativa sin filtros: el modelo permite generar ficcion, dialogos o guiones sin rechazos de contenido sensible, gracias a la eliminacion de las plantillas de negativa del base y a una ventana de 262K tokens que permite mantener tramas largas y coherencia de personajes.
- Investigacion sobre mecanismos de negativa y alineacion: al ser una variante "uncensored" de un modelo conocido, es util para estudiar el efecto de las politicas de seguridad en la generacion y para comparar resultados con el Qwen3.5-9B original.
- Analisis de imagen y video local: con el archivo `mmproj` (880 MB), el modelo puede describir contenido visual o responder preguntas sobre fotogramas en entornos sin conexion, dentro de una ventana de 262K tokens.
- Asistencia en programacion sin filtros: el modelo puede generar snippets o scripts sobre temas que otros modelos bloquean por catalogarlos como peligrosos (por ejemplo, scripts de auditoria ofensiva), aunque con las cautelas legales correspondientes.
- Documentacion tecnica y corporativa: con contexto ampliable a 1M tokens via YaRN, permite procesar manuales o expedientes extensos en un solo pase.
- Agentes locales en equipos de consumo: la cuantizacion Q4_K_M (5,3 GB) permite ejecutarlo en una RTX 4090 o incluso en GPU de 8 GB, habilitando asistentes personales offline sobre texto con razonamiento activado.
- Generacion de datos sinteticos para evaluacion de seguridad: util para construir baterias adversariales en laboratorios internos.
- Traduccion y analisis multilingue entre pares en/zh y otros idiomas de los 201 declarados, con el contexto extendido disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado por el autor es 0/465 rechazos sobre su bateria de evaluacion de negativas, sin cifras de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: BF16 ~17 GB, Q8_0 ~8,9 GB, Q6_K ~6,9 GB, Q4_K_M ~5,3 GB (tamanos de archivo declarados); sumar ~0,88 GB si se usa la vision con `mmproj`.
- GPU recomendadas: H100, A100 40/80 GB o GPU profesional de 24 GB o mas para BF16 y contextos largos; vLLM, SGLang y KTransformers recomendados para produccion y alto throughput.
- GPU de consumo: cabe en RTX 4090 (24 GB) con BF16 o Q8_0; en GPUs de 8-12 GB con Q4_K_M o Q6_K en contextos reducidos.
- Opciones de despliegue: llama.cpp, LM Studio, Jan, koboldcpp; vLLM, SGLang y KTransformers para servidores.
- Nota de compatibilidad: la arquitectura es nueva (publicada el 2 de marzo de 2026) y el soporte de llama.cpp es reciente; se requiere un build actualizado.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 9B denso | 262K (1M con YaRN) | Apache-2.0 | GGUF en Hub | Variante sin censura, 0/465 rechazos |
| Qwen/Qwen3.5-9B (base) | 9B denso | 262K (1M con YaRN) | Apache-2.0 | Hub oficial | Modelo original con politicas de seguridad |
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | 4B denso | No disponible en la informacion | Apache-2.0 (heredada, no confirmada) | GGUF en Hub | Variante mas ligera del mismo autor |

## Limitaciones y advertencias

- La eliminacion de rechazos puede incrementar el riesgo de generar contenido peligroso, legalmente problematico o socialmente danino; el autor advierte de que el modelo "no rechaza prompts".
- La model card indica que el modelo puede anadir un disclaimer breve al final de algunas respuestas (por ejemplo, avisos de que no es asesoramiento legal) heredado del entrenamiento base; no es un rechazo pero puede requerir filtrado en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La informacion sobre tool calling, agentes y function calling no esta disponible; conviene verificar experimentalmente antes de desplegar en pipelines de agentes.
- Restriccion de licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza el cumplimiento de las politicas de uso del modelo base Qwen3.5-9B; se recomienda revisar los terminos de Qwen antes de uso comercial.
- La arquitectura es nueva (2 de marzo de 2026) y el soporte en llama.cpp es reciente; pueden aparecer problemas de compatibilidad segun version.
- El contexto recomendado es de al menos 128K tokens para preservar las capacidades de razonamiento en modo thinking; por debajo de ese umbral el rendimiento puede degradarse.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/zt-ai/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive)
- [Modelo base Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Variante 4B de HauhauCS](https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive)
- [Perfil de HauhauCS](https://huggingface.co/HauhauCS)
- [Discord del autor](https://discord.gg/SZ5vacTXYf)
