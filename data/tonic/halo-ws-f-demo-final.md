# Tonic/halo-ws-f-demo-final

## Resumen

`Tonic/halo-ws-f-demo-final` es un checkpoint de demostración derivado de `Qwen/Qwen3-4B-Instruct-2507`, un modelo de lenguaje de 4.022 millones de parámetros desarrollado por Alibaba Qwen. Lo relevante de esta publicación no es el modelo en sí, sino el experimento de ingeniería que representa: se trata de un ensamblaje parcial de pesos en el que determinados bloques de la red fueron sustituidos por "payloads" emitidos por un adaptador denominado F, generado por un pipeline propio del autor (Tonic) para la competición White Circle Halo Competition (track `ft-hf`, fecha de corte 10 de diciembre de 2026).

El autor es explícito sobre el alcance del artefacto: la tasa de payloads válidos del adaptador es 0.0 (error relativo 0.043), de modo que los bloques que debían sustituirse acabaron cayendo al fallback (los pesos originales). La perplejidad medida sobre un slice de WikiText-2 con semilla fija apenas varía (2.2779 → 2.2773). En consecuencia, el modelo se comporta esencialmente como el Qwen3-4B-Instruct-2507 original, y el checkpoint demuestra la viabilidad del pipeline de ensamblaje, no un modelo reducido o modificado funcionalmente.

Por tanto, esta ficha debe leerse como documentación de un artefacto de competición con fines de evaluación y benchmarking, no como un modelo listo para producción. La arquitectura subyacente es la de Qwen3-4B-Instruct-2507 (transformer denso, contexto largo, licencia Apache-2.0 en los pesos base), y todas las capacidades prácticas provienen de ese modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507; consultar model card del base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ/BnB no publicadas por el autor) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 (con terminos del modelo base aplicables a los pesos originales) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507: un transformer denso de aproximadamente 4.000 millones de parametros, ajustado por instrucciones por Alibaba Qwen. El checkpoint publicado no introduce cambios arquitectonicos; lo que hace es reemplazar bloques de pesos seleccionados ("held-out blocks") por payloads generados por un adaptador F entrenado dentro del pipeline de la competicion. El proceso se documenta en el script `competition/modal_f_ab.py` del repositorio `Josephrp/halo-1` (rama `submission`), con commit `f4bbd0941675782c46b47e3c366a2e1fcae0ed13`.

Los datos de entrenamiento del adaptador son "procedurally generated for the competition; no third-party dataset", segun la model card. No se especifica numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el adaptador. El resultado medido es que la tasa de payloads validos es 0.0 con un error relativo de 0.043, por lo que los bloques sustituidos revierten al fallback y la perplejidad en WikiText-2 (slice con semilla fija) pasa de 2.2779 a 2.2773, una diferencia practicamente nula. La innovacion tecnica, por tanto, es el propio pipeline de ensamblaje de pesos (weight-space assembly), no una mejora de capacidad del modelo.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas de nivel 4B, segun las capacidades del modelo base (no re-evaluadas en este checkpoint).
- Generacion de codigo, con el nivel del Qwen3-4B-Instruct-2507 original.
- Soporte multilingue limitado al ingles segun los metadatos del Hub; el modelo base Qwen3 soporta mas idiomas, pero esta publicacion declara solo `en`.
- Tool calling / function calling: no documentado en esta model card; depende de las capacidades del base.
- Modo thinking: no documentado en esta model card; consultar la model card de Qwen3-4B-Instruct-2507.
- Capacidades de agente multi-paso: no documentadas en esta publicacion.

## Casos de uso

- Evaluacion del pipeline de ensamblaje de pesos: el caso de uso principal es reproducir y auditar el proceso de sustitucion de bloques descrito en `competition/modal_f_ab.py`, comparando perplejidad antes y despues del ensamblaje.
- Benchmarking de referencia para la White Circle Halo Competition: sirve como checkpoint de control con perplejidad practicamente identica al base (2.2779 vs 2.2773) para comparar con otras submissiones del track `ft-hf`.
- Verificacion de fallback: util para comprobar que, cuando la tasa de payloads validos es 0.0, el modelo se comporta como el base y no introduce degradacion medible en WikiText-2.
- Pruebas de carga e integracion con `transformers` y text-generation-inference: el checkpoint es compatible con `AutoModelForCausalLM.from_pretrained` y con TGI, por lo que sirve para validar pipelines de despliegue sin necesidad de un modelo distinto.
- Reproducibilidad de experimentos de weight-space: al estar documentados commit, script y dataset procedural, permite reproducir el ensamblaje en un entorno controlado.
- Docencia o divulgacion sobre tecnicas de merging y ensamblaje de pesos: es un ejemplo real de un intento de sustitucion de bloques con fallback, con metricas publicadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2 (slice con semilla, antes del ensamblaje) | 2.2779 |
| Perplejidad WikiText-2 (slice con semilla, despues del ensamblaje) | 2.2773 |
| Tasa de payloads validos del adaptador F | 0.0 |
| Error relativo del adaptador | 0.043 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este checkpoint. La model card indica que el entrenamiento y la evaluacion estan "in progress" y que los resultados se actualizaran automaticamente desde `Tonic/halo-demo-v1`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV (el repo ocupa 8.1 GB en safetensors).
- VRAM estimada en cuantizacion 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones para un modelo denso de 4B; el autor no publica cuantizaciones).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 sin problema; RTX 4070/4080 (12-16 GB) viables en 8 bits o 4 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090, especialmente con cuantizacion.
- Opciones de despliegue: `transformers` (soporte nativo declarado), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en principio vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF a partir de los safetensors (no publicadas por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tonic/halo-ws-f-demo-final | 4.022 M | no disponible | apache-2.0 | Checkpoint de demo; comportamiento equivalente al base por fallback (tasa de payloads validos 0.0) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 M | no disponible en esta ficha (consultar model card del base) | apache-2.0 | Modelo base; mismas capacidades practicas que este checkpoint |
| Otros modelos densos de ~4B (p. ej. Llama 3.2 3B Instruct, Gemma 2 2B) | 2.000-4.000 M | variable | licencias propias | Alternativas de tamano similar; no comparadas en la informacion disponible |

La comparativa de rendimiento con alternativas no esta disponible: no hay benchmarks publicados en la informacion proporcionada para este checkpoint ni para el base en esta ficha.

## Limitaciones y advertencias

- El checkpoint no representa un modelo funcionalmente distinto del base: la tasa de payloads validos es 0.0 y los bloques sustituidos caen al fallback, por lo que no debe presentarse como un modelo reducido o mejorado.
- El autor lo describe explicitamente como "demo checkpoint" que "demonstrates the assembly pipeline, not yet a smaller usable model".
- Los metadatos del Hub declaran solo ingles (`en`); no se garantiza comportamiento multilingue aunque el base lo soporte.
- No hay benchmarks estandar publicados; cualquier afirmacion de rendimiento en tareas downstream seria especulativa.
- La model card indica que los resultados de la competicion estan "in progress"; el estado del artefacto puede cambiar.
- Licencia Apache-2.0 sobre el checkpoint, pero los terminos del modelo base Qwen3-4B-Instruct-2507 aplican a los pesos originales; revisar ambos antes de uso comercial.
- Riesgo de alucinacion y sesgos: los inherentes al modelo base Qwen3-4B-Instruct-2507; no reevaluados en este checkpoint.
- No apto para produccion sin validacion previa: es un artefacto de competicion con fines de evaluacion y benchmarking.
- Los enlaces de busqueda web proporcionados (Tonic App, agua tonica, etc.) no estan relacionados con este modelo y se descartan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-demo-final
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset procedural: https://huggingface.co/datasets/Tonic/halo-ws-data-ws3
- Repositorio del pipeline: `Josephrp/halo-1` (rama `submission`), script `competition/modal_f_ab.py`
- Resultados de la competicion (auto-actualizados): https://huggingface.co/Tonic/halo-demo-v1
