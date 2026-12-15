# pbhappliedsystems/ministral-3-14b-reasoning-2512-gguf-Q4-K-M

## Resumen

`pbhappliedsystems/ministral-3-14b-reasoning-2512-gguf-Q4-K-M` es una cuantización de 4 bits en formato GGUF (variante Q4_K_M) del modelo `mistralai/Ministral-3-14B-Reasoning-2512`, un modelo de razonamiento de 14.000 millones de parámetros publicado por Mistral AI en diciembre de 2025. La conversión, cuantización y evaluación han sido realizadas por PBH Applied Systems, LLC, que distribuye esta variante como parte de una serie orientada a despliegue en producción con evaluación conductual propia (`quant_eval v7.21`).

El modelo base pertenece a la familia Ministral-3 en su variante *reasoning*, que genera trazas internas de cadena de pensamiento (etiquetas think) antes de emitir la respuesta final. Esta característica condiciona de forma sustancial el coste de inferencia y el comportamiento tras cuantizar: según la model card, la cuantización Q4_K_M comprime drásticamente la longitud de la cadena de pensamiento, lo que reduce el tiempo por caso de 65,67 s a 1,18 s sobre una RTX 4090 (una aceleración de 55,7×), a costa de alterar los modos de fallo respecto a la línea base en F16.

La relevancia práctica de esta publicación radica en que ofrece un artefacto listo para `llama.cpp` de 8,24 GB con ventana de contexto de 32.768 tokens y licencia Apache 2.0, pensado para GPUs de gama media (T4, RTX 3080/4080, A10G) y para flujos agénticos con salida estructurada y *tool calling*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de razonamiento con cadena de pensamiento extendida (variante *reasoning* de Ministral-3-14B; detalles internos de capas y atención no disponibles) |
| Parametros totales | 13.506.073.600 (aproximadamente 14B, según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (según especificación del modelo base) |
| Tipos de cuantizacion | Q4_K_M (esta publicación); existe una variante F16 publicada por el mismo autor |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización Q4_K_M, 4 bits con precisión K-quant media) |

Datos adicionales del artefacto: tamaño de fichero 8,24 GB, tamaño del repositorio 16,5 GB, SHA256 `e7171d96748ddc948fd6d9edb3d1c6e3f9ba6b855ff964aee98519788da330c2`, 146 descargas y 0 *likes* en el momento de la consulta. Fecha de creación: 2026-04-11; última actualización: 2026-12-15.

## Arquitectura y entrenamiento

El modelo base es un transformer de 14.000 millones de parámetros de Mistral AI, ajustado específicamente para razonamiento: genera trazas internas de cadena de pensamiento antes de la respuesta final, delimitadas mediante etiquetas think. La model card de esta publicación no documenta el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base y no están incluidos en la información disponible.

La innovación técnica destacable de esta publicación no está en el entrenamiento sino en el proceso de cuantización y su evaluación. El autor aplica cuantización Q4_K_M (4 bits, precisión K-quant media) y mide el impacto conductual con su arnés propietario `quant_eval v7.21`, que evalúa familias de tareas adyacentes a agentes: salida estructurada (`json`, `json_multistep`), despacho de herramientas (`toolcall`), retención de estado multi-turno (`stateful`) y robustez ante entradas corruptas (`fuzz`). El hallazgo principal documentado es que la cuantización comprime o elimina de forma efectiva la generación extendida de cadena de pensamiento: el tiempo medio por caso pasa de 65,67 s en F16 a 1,18 s en Q4_K_M sobre RTX 4090, con aceleraciones por familia de entre 33,4× y 70,5×.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento interna (etiquetas think) antes de la respuesta final.
- Salida estructurada en JSON, incluida la variante multi-paso (`json_multistep`), evaluada explícitamente por el autor.
- *Tool calling* / *function calling* y despacho de herramientas, con familia de evaluación dedicada (`toolcall`).
- Comportamiento agéntico: planificación multi-paso, retención de estado en conversaciones multi-turno (`stateful`) y flujos de automatización.
- Conversación multi-turno con ventana de contexto de 32.768 tokens.
- Capacidad multilingüe limitada al inglés según la declaración de idiomas del repositorio.
- Compatibilidad con *endpoints* (etiqueta `endpoints_compatible`) y con el ecosistema `llama.cpp`.
- No se documentan capacidades de visión, audio ni modo de pensamiento conmutable en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sostener conversaciones multi-turno con retención de estado gracias a la ventana de 32.768 tokens y a la familia de evaluación `stateful`, que mide precisamente la consistencia entre turnos. La licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de uso.
- Despacho de herramientas en asistentes internos: la familia `toolcall` evalúa la selección y el despacho correcto de funciones, lo que lo hace adecuado para asistentes que consultan APIs, bases de datos o sistemas de tickets. El tiempo medio de 0,64 s por caso en esta familia sobre RTX 4090 indica latencias compatibles con interacción en tiempo real.
- Generación de salida estructurada para pipelines de datos: las familias `json` y `json_multistep` (1,50 s y 2,98 s por caso respectivamente en Q4_K_M) permiten extraer campos, validar esquemas y encadenar transformaciones en procesos ETL o de enriquecimiento documental.
- Planificación multi-paso en agentes: el modelo está etiquetado como `agentic` y su variante *reasoning* está pensada para descomponer tareas complejas en subtareas. Es adecuado para orquestadores que necesitan trazar un plan antes de ejecutar acciones.
- Automatización de código en flujos de CI/CD: con soporte de *tool calling* y salida estructurada, puede integrarse en pipelines que invocan herramientas de build, análisis estático o gestión de incidencias, siempre que las tareas se limiten a inglés y a esquemas bien definidos.
- Despliegue en infraestructura modesta: con 8,24 GB de pesos y un requisito mínimo de 10-12 GB de VRAM, cabe en una NVIDIA T4 de 16 GB o en una RTX 3080/4080, lo que habilita casos de uso en entornos con presupuesto de GPU reducido donde un modelo de 14B en F16 no cabría.
- Evaluación comparativa de cuantizaciones: el repositorio incluye tiempos por familia y comparación frente a F16, lo que lo convierte en una referencia útil para equipos que deben decidir entre precisión y coste de inferencia antes de fijar una cuantización en producción.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento disponibles son los tiempos de inferencia del arnés propietario `quant_eval v7.21` (Run ID `20260209_233252`), medidos sobre RTX 4090:

| Runner | Media s/caso | fuzz | json | json_multistep | toolcall | stateful |
|---|---:|---:|---:|---:|---:|---:|
| F16 (`full_weight_transformers`) | 65,67 | 84,22 | 105,82 | 99,64 | 22,90 | 15,93 |
| Q4_K_M (`quantized_llama_cpp`) | 1,18 | 1,21 | 1,50 | 2,98 | 0,64 | 0,46 |
| Aceleración | 55,7× | 69,6× | 70,5× | 33,4× | 35,8× | 34,6× |

El caso `fuzz_0000` requirió 176,47 s en F16. La familia `json` promedió más de 105 s por caso en F16. No se han publicado resultados de benchmarks en la información disponible más allá de estas mediciones de latencia.

## Requisitos de hardware

- VRAM mínima estimada para inferencia: 10-12 GB (clase T4 o superior), según la model card.
- GPU recomendadas por el autor: NVIDIA T4 (16 GB), RTX 3080/4080, A10G.
- Cabe en GPU de consumo: sí, en RTX 3080, RTX 4080 y RTX 4090; el tamaño de pesos de 8,24 GB deja margen para contexto y caché KV dentro de 16 GB.
- Opciones de despliegue: `llama.cpp` (formato GGUF nativo, usado por el autor en la evaluación con el runner `quantized_llama_cpp`); la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan otras opciones como vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: 1,18 s por caso de media en Q4_K_M sobre RTX 4090; 0,46 s en la familia `stateful` y 0,64 s en `toolcall`. En F16, 65,67 s por caso de media sobre el mismo hardware. No se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Ministral-3-14B-Reasoning-2512 GGUF Q4_K_M (este) | 13,5B | 32.768 | GGUF Q4_K_M, 8,24 GB | Apache 2.0 | 1,18 s/caso en quant_eval v7.21 (RTX 4090) |
| Ministral-3-14B-Reasoning-2512 GGUF F16 (mismo autor) | 13,5B | 32.768 | GGUF F16 | Apache 2.0 | 65,67 s/caso en quant_eval v7.21 (RTX 4090) |
| Ministral-3-14B-Instruct-2512 GGUF Q4_K_M (mismo autor) | 13,5B | no disponible | GGUF Q4_K_M | Apache 2.0 | no disponible en la información proporcionada |
| Qwen2.5-3B-Instruct | 3B | no disponible | no disponible | no disponible | citado en la model card como más lento que este Q4_K_M en la serie evaluada por el autor |

La comparación con modelos externos de la misma categoría (por ejemplo, otros modelos de razonamiento de 14B) no está disponible en la información proporcionada. La única referencia cruzada explícita es la comparación interna entre F16 y Q4_K_M del mismo modelo base y la mención de que este Q4_K_M resulta más rápido que Qwen2.5-3B-Instruct en el arnés del autor.

## Limitaciones y advertencias

- La cuantización Q4_K_M comprime de forma pronunciada la cadena de pensamiento del modelo, lo que según el autor altera los modos de fallo respecto a F16. La ganancia de velocidad (55,7×) puede corresponder a una regresión de capacidad en tareas que dependen de deliberación extendida; debe validarse en el caso de uso concreto antes de producción.
- Riesgo de alucinación: no se documentan tasas de alucinación en la información disponible. Al ser un modelo de razonamiento cuantizado a 4 bits, se recomienda validación de salidas en dominios factuales.
- Idioma: el repositorio declara únicamente inglés (`en`). No hay evidencia de soporte fiable de castellano ni de otros idiomas.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación de la licencia; no se documentan restricciones adicionales por parte del cuantizador.
- Caveat de producción: la evaluación procede de un arnés propietario (`quant_eval v7.21`) de un único autor y con un único run (`20260209_233252`), sin publicación de resultados de benchmarks estándar ni de metodología detallada; los números de latencia no son directamente comparables con mediciones de terceros.
- El modelo base es de diciembre de 2025 y la publicación del cuantizador está fechada en 2026; conviene verificar que la versión del modelo base y la cuantización siguen alineadas con las releases actuales de Mistral AI.
- Al ser un modelo *reasoning*, el consumo de tokens de salida puede ser elevado en F16; en Q4_K_M ese consumo se reduce, pero también la profundidad de razonamiento.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/pbhappliedsystems/ministral-3-14b-reasoning-2512-gguf-Q4-K-M
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Reasoning-2512
- Variante F16 del mismo autor: https://huggingface.co/pbhappliedsystems/ministral-3-14b-reasoning-2512-gguf-F16
- Variante instruct del mismo autor: https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q4-K-M
- Perfil del cuantizador en Hugging Face: https://huggingface.co/pbhappliedsystems
- Sitio del cuantizador: https://pbhappliedsystems.com
- Demo de agente con modelos evaluados: https://pbhappliedsystems.com/assistant.html
