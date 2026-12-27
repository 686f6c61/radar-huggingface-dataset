# Thox-ai/thox-nova-12b-core-facts-dpo-lora

## Resumen

`thox-nova-12b-core-facts-dpo-lora` es un adaptador LoRA de PEFT desarrollado por Thox-ai sobre el modelo base `google/gemma-4-12b-it`. Se trata de un ajuste fino orientado a factibilidad (DPO, "Nova Core"), con rango r=16 y alpha=32, entrenado para reforzar la precisión sobre hechos internos de la compañía y productos THOX. El repositorio contiene unicamente los pesos del adaptador (0,4 GB), no el modelo completo, y esta etiquetado explicitamente como `not-for-release`.

El adaptador no cumple los umbrales internos de veracidad de THOX: las dos puertas de evaluacion publicadas (suite de producto con 12 prompts y suite de compañía con 13 prompts) obtienen puntuaciones medias de 0,64 y 0,385 frente a un umbral de 3,0, con veredicto FAIL en ambos casos. Aunque no se registran respuestas fabricadas en ninguna de las dos suites, la calidad global queda muy por debajo del criterio de publicacion.

Su relevancia actual es limitada: es un artefacto de investigacion interno que ilustra el uso de DPO sobre un adaptador LoRA de bajo rango para tareas de factualidad, pero no esta pensado para despliegue en produccion ni para promocion externa. La licencia heredada del modelo base es Gemma, lo que impone restricciones adicionales de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-12b-it` |
| Parametros totales | No disponible (adaptador r=16, alpha=32; repo de 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se carga sobre el base en su precision original) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado sobre `google/gemma-4-12b-it`. El entrenamiento se realizo mediante DPO (Direct Preference Optimization) sobre un conjunto denominado "THOX-facts (Nova Core)", orientado a alinear las respuestas del modelo con hechos verificados de la compania y de sus productos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros adicionales.

La innovacion principal es el uso de DPO de bajo rango para corregir factualidad sin reentrenar el modelo completo, lo que permite iterar rapidamente sobre hechos concretos con un artefacto de 0,4 GB. Sin embargo, las evaluaciones publicadas muestran que el ajuste no alcanza los umbrales de calidad definidos por el propio autor, por lo que el adaptador debe considerarse un experimento fallido en terminos de sus propias metricas.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Gemma 4 12B IT.
- Alineacion especifica hacia hechos de producto y de compania THOX (objetivo del DPO).
- No se documentan capacidades de tool calling, function calling ni uso como agente.
- No se documentan capacidades multimodales (vision, audio) en el adaptador.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Soporte multilingue limitado al ingles segun la metadata del repositorio.

## Casos de uso

- Evaluacion interna de pipelines DPO: el adaptador sirve como referencia para medir como afecta un LoRA r=16 entrenado con DPO a la factualidad sobre un modelo base de 12B, usando las puertas `thox_factuality_gate.json` y `thox_gate_company.json` como criterio.
- Investigacion sobre alineacion de hechos corporativos: util para estudiar por que un adaptador DPO de bajo rango obtiene puntuaciones medias de 0,64 y 0,385 frente a un umbral de 3,0, y disenar mejores datasets de preferencias.
- Reproduccion de experimentos: el repositorio incluye respuestas y puntuaciones por prompt, lo que permite reproducir el analisis de errores del ajuste.
- Base para futuras iteraciones: dado que el adaptador no cumple el gate, puede servir como punto de partida para entrenamientos DPO posteriores con mas datos o mayor rango.
- Analisis de coste/beneficio de LoRA vs full fine-tuning: al ocupar 0,4 GB, permite comparar rapidamente el impacto de adaptadores de bajo rango sobre un base de 12B.
- Docencia y formacion tecnica: ejemplo real de un adaptador PEFT con evaluacion de factualidad publicada y veredicto FAIL, util para ilustrar la importancia de gates de calidad antes de publicar.

## Benchmarks y rendimiento

| Gate file | Suite | Prompts | Puntuacion media | Umbral | Respuestas fabricadas | Veredicto |
|---|---|---:|---:|---:|---:|---|
| `thox_factuality_gate.json` | product | 12 | 0.64 | 3.0 | 0 | FAIL |
| `thox_gate_company.json` | company | 13 | 0.385 | 3.0 | 0 | FAIL |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar sobre `google/gemma-4-12b-it` en fp16 se requieren aproximadamente 24 GB de VRAM para el base mas el overhead del adaptador (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: A100 40GB, H100, o GPUs consumer de gama alta con 24 GB (RTX 3090, RTX 4090) para el base en fp16; cuantizacion del base a 8 bits o 4 bits reduciria el requisito a ~12 GB y ~7 GB respectivamente (no documentado por el autor).
- Cabe en consumer GPU: si, en RTX 3090/4090 con el base en fp16, o en GPUs de 12-16 GB si se cuantiza el base.
- Opciones de despliegue: carga via `peft` + `transformers` (ver snippet en la model card); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para el adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Thox-ai/thox-nova-12b-core-facts-dpo-lora` | LoRA sobre Gemma 4 12B IT | Adaptador r=16 (base 12B) | No disponible | Gates THOX: 0.64 y 0.385 (FAIL) | Gemma | Publico en HF, marcado not-for-release |
| `google/gemma-4-12b-it` | Modelo base full | 12B | No disponible en esta ficha | No disponible en esta ficha | Gemma | Publico en HF |
| Otros adaptadores LoRA DPO sobre Gemma | No disponible | No disponible | No disponible | No disponible | Gemma | No disponible |

No se dispone de informacion sobre adaptadores comparables en la busqueda realizada.

## Limitaciones y advertencias

- El adaptador no supera los gates de factualidad del propio autor (0.64 y 0.385 frente a umbral 3.0), con veredicto FAIL en ambas suites; no debe promocionarse como modelo listo para produccion.
- Etiquetado explicitamente como `not-for-release` e "internal only"; la model card advierte de no publicar ni promocionar.
- Riesgo de alucinacion: aunque no se registraron respuestas fabricadas en las suites evaluadas, la baja puntuacion media indica respuestas de baja calidad o incompletas.
- Idioma limitado al ingles; no hay evidencia de soporte multilingue.
- Licencia Gemma: impone restricciones de uso comercial y de redistribucion que deben revisarse antes de cualquier despliegue.
- El adaptador requiere cargar el modelo base `google/gemma-4-12b-it`, lo que implica asumir tambien las limitaciones y requisitos de hardware de dicho base.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no debe asumirse que las herede del base sin verificacion.
- La nota de visibilidad del 2026-12-23 aclara que el repositorio es publico en el Hub aunque la card original lo describia como privado; las restricciones de uso y la licencia siguen aplicando.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-nova-12b-core-facts-dpo-lora
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Documentacion del autor: https://docs.thox.ai
