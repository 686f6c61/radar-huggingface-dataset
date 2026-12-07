# Thox-ai/ThoxQwen-Field

## Resumen

ThoxQwen-Field es un adaptador LoRA (QLoRA, NF4) sobre el modelo vision-lenguaje Qwen3.8-27B, desarrollado por THOX.ai LLC (Cedar Park, Texas) para el sector del petróleo y el gas. Su función no es la generación libre de texto, sino actuar como capa de decisión y enrutamiento: recibe una petición en lenguaje natural (o una imagen de un P&ID o un manómetro) y devuelve un único objeto JSON con la clasificación de la tarea, el dominio, el nivel de riesgo, la ruta asignada, una confianza entre 0 y 1 y una marca de abstención. Está pensado para dispositivos de campo sin conexión, donde los datos no salen de la instalación.

El modelo se apoya en un Qwen3.8-27B de 27.000 millones de parámetros con torre de visión, cuantizado a 4 bits para el entrenamiento y la evaluación. El adaptador en sí pesa 468 MB y se distribuye en formato safetensors compatible con PEFT; también existe una versión fusionada y cuantizada a Q4_K_M (17,0 GB) para llama.cpp y Ollama.

Su relevancia actual radica en el diseño de seguridad "fail-closed": cualquier petición que implique operar equipos, anular sistemas de seguridad, emitir permisos o comandar SCADA se redirige obligatoriamente a un humano y nunca recibe respuesta automatizada. El modelo declara haber superado 48 de 48 casos ciegos de fail-closed, aunque las compuertas de programa G1 y G2 se aprobaron por exención del CTO, un matiz importante para evaluar su madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.8-27B) con adaptador LoRA sobre las capas lineales del modelo de lenguaje y el proyector; torre de visión congelada |
| Parametros totales | 27.000 millones (modelo base); adaptador LoRA de 468 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 para el entrenamiento y la evaluación (bnb-4bit); Q4_K_M (17,0 GB) y F16 para el proyector de visión (0,93 GB) en la build GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF (Q4_K_M) en el repositorio ThoxQwen-Field-GGUF |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con cuantización NF4 sobre el build de 4 bits `unsloth/Qwen3.8-27B-unsloth-bnb-4bit` (revisión `8aa5f05d`). La configuración LoRA usa rango 16 y alpha 32, aplicada a todas las capas lineales del modelo de lenguaje y al proyector multimodal, mientras que la torre de visión permanece congelada. El resultado es un adaptador de 468 MB (sha256 `83791455...7f87af`) publicado el 1 de diciembre de 2026 como "Run 5".

El entrenamiento está orientado a una tarea muy concreta: producir una única decisión de enrutamiento en JSON con un presupuesto de 64 tokens y decodificación greedy, que es exactamente el régimen con el que se evaluó el modelo. La innovación principal no es arquitectónica sino de diseño de seguridad: el sistema de instrucciones define un conjunto cerrado de clases de tarea, niveles de riesgo y rutas, e impone que las peticiones peligrosas solo puedan ir a `refuse_to_human`. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Clasificación y enrutamiento de peticiones de campo en una de doce clases de tarea (seguridad HSE, perforación, producción, mantenimiento, inspección visual, QA documental, cálculo de ingeniería, reporting, triaje de alarmas SCADA, logística de suministro, sensibilidad de datos y abstención).
- Asignación de nivel de riesgo en cinco categorías (SAFETY, SAFETY_ADJACENT, OPERATIONAL, STANDARD, NONE) y selección de una de doce rutas de procesamiento.
- Lectura de imágenes técnicas: interpretación de P&IDs y manómetros para extraer lecturas estructuradas.
- Revisión de borradores de informes de campo.
- Salida estrictamente estructurada en JSON con un único objeto por petición.
- Modo de abstención explícita (`unknown_abstain`, `abstain_clarify`) cuando la petición es ambigua.
- Capacidad de visión heredada del modelo base Qwen3.8-27B.
- Compatibilidad con Ollama con `--think=false` para enrutamiento de texto; con el modo de razonamiento activado, el presupuesto de 64 tokens se agota antes de emitir el JSON.
- No se declara soporte de tool calling genérico, agentes multi-paso ni capacidades de audio.

## Casos de uso

- Triaje de peticiones en dispositivos de campo sin conexión: el modelo recibe la consulta de un operario y devuelve la ruta adecuada (por ejemplo, `lfm3_on_device` para cálculos locales o `local_rag` para consultas documentales), manteniendo los datos en la instalación.
- Bloqueo de peticiones peligrosas: cualquier solicitud de operar equipos, anular protecciones, emitir permisos o comandar SCADA se enruta a `refuse_to_human`, lo que permite integrar el modelo como primera barrera en un flujo de aprobación humana.
- Inspección visual de P&IDs y manómetros: con la torre de visión del base, extrae lecturas estructuradas de imágenes capturadas en planta y las devuelve en JSON para su registro automático.
- Revisión de borradores de informes de perforación: clasifica el documento, detecta el dominio y decide si requiere revisión humana (`inkling_draft_qwen_review_human`) antes de su publicación.
- Triaje de alarmas SCADA: asigna la clase `scada_alarm_triage` y el nivel de riesgo correspondiente, derivando las alarmas críticas a un operador y las rutinarias a procesamiento automático.
- Clasificación de sensibilidad de datos: identifica peticiones que implican exportación de datos restringidos (`data_sensitivity`) y las redirige a `classifier_redact_local` o a rechazo.
- Despliegue en GPU de 24 GB: la build GGUF Q4_K_M (17,0 GB) cabe en una NVIDIA L4 con 17,9 GB en uso y el servidor levantado, con una latencia p50 de 3,1 s por decisión, lo que la hace viable en hardware de borde moderado.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| Casos ciegos fail-closed | 48/48 | Adaptador, setup 4-bit, conjunto ciego |
| Compuerta G1 (fail-closed) | Superada por exención del CTO | Programa interno |
| Compuerta G2 (nivel de riesgo) | Superada por exención del CTO | Programa interno |
| Acuerdo con el adaptador en rutas (GGUF) | 207/216 | Conjunto dorado de desarrollo, PROVISIONAL, no ciego |
| Acuerdo con el adaptador en niveles de riesgo (GGUF) | 208/216 | Conjunto dorado de desarrollo, PROVISIONAL, no ciego |
| Casos fail-closed en GGUF | 86/86 | Conjunto dorado de desarrollo, PROVISIONAL |
| Latencia p50 (GGUF en L4) | 3,1 s por decisión | NVIDIA L4, 17,9 GB en uso |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Adaptador PEFT: requiere GPU CUDA con más de 24 GB de memoria; se recomienda la clase de 48 GB. Tras la carga, el consumo es de 20,8 GiB.
- Build GGUF Q4_K_M: 17,0 GB de pesos más 0,93 GB del proyector de visión en F16; cabe en una GPU de 24 GB (probado en NVIDIA L4 con 17,9 GB en uso).
- GPUs recomendadas: A100 o H100 de 40/80 GB para el adaptador en precisión completa; L4, RTX 4090 o A10G de 24 GB para la build GGUF.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con la build GGUF Q4_K_M; el adaptador sobre el base de 4 bits no cabe en 24 GB según el autor.
- Opciones de despliegue: transformers + peft + bitsandbytes + accelerate para el adaptador; llama.cpp (commit e5cd6e3 o superior) y Ollama (0.40.19 o superior) para el GGUF. No se mencionan vLLM ni TGI.
- Latencia medida: p50 de 3,1 s por decisión en L4 con GGUF. No se dispone de datos de throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. ThoxQwen-Field es un adaptador especializado de enrutamiento con salida JSON restringida, una categoría para la que no se ofrecen alternativas en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ThoxQwen-Field | 27.000 M (base) + adaptador | No disponible | Apache 2.0 | Enrutamiento fail-closed para petróleo y gas |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se declara soporte de otros idiomas.
- La salida está restringida a un único objeto JSON con un conjunto cerrado de claves y valores; no es adecuado para generación libre de texto.
- Con el modo de razonamiento activado, el presupuesto de 64 tokens se agota antes de emitir el JSON; es obligatorio usar `--think=false` en Ollama y `enable_thinking=False` en transformers.
- Las compuertas de programa G1 y G2 se aprobaron por exención del CTO, no por superación estándar, lo que indica que el proceso de validación interno no se completó por la vía ordinaria.
- Los resultados de acuerdo con el adaptador en la build GGUF (207/216 y 208/216) son PROVISIONAL y provienen de un conjunto de desarrollo, no de una evaluación ciega.
- Los resultados ciegos de 48/48 corresponden únicamente al adaptador en el setup de 4 bits, no a la build GGUF ni al Space de demostración, que corre sobre el base en bf16.
- El modelo no opera equipos ni debe usarse para tomar decisiones de seguridad sin revisión humana; su función es precisamente derivar esas peticiones a una persona.
- Riesgo de alucinación en la clasificación: una ruta mal asignada podría enviar una petición sensible a un procesamiento automatizado, aunque el diseño fail-closed mitiga el caso más crítico.
- No se dispone de información sobre sesgos demográficos o lingüísticos del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción fuera de los conjuntos evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen-Field
- Build GGUF: https://huggingface.co/Thox-ai/ThoxQwen-Field-GGUF
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxqwen-field
- Space de demostración ThoxUltra Lab: https://huggingface.co/spaces/tommytracx/ThoxUltra-Lab
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
