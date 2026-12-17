# ronke21/rlcl-gemma-2-2b-chem-s123

## Resumen

`ronke21/rlcl-gemma-2-2b-chem-s123` es un ajuste fino (fine-tune) del modelo `google/gemma-2-2b` publicado por el usuario `ronke21` en Hugging Face. Por los tags de la model card (`rlcl`, `forgetting`, `lora-merged`, `chem`), se trata de un experimento academico sobre aprendizaje continuo o regularizacion contra el olvido catastrofico en el dominio de quimica, aplicado sobre un modelo base de 2.600 millones de parametros. Los pesos han sido fusionados (merged) tras un entrenamiento con LoRA, de modo que el repositorio contiene un modelo completo listo para inferencia con `transformers`.

El modelo hereda la arquitectura Gemma 2 del modelo base de Google: un transformer decoder-only de 2B parametros con atencion por ventanas alterna, atencion con logit soft-capping y soporte de contexto de hasta 8.192 tokens. El checkpoint se distribuye en formato `safetensors` (tamano del repo: 5,3 GB) y es compatible con `text-generation-inference` y endpoints de Hugging Face. El acceso esta restringido (gated), por lo que es necesario aceptar condiciones en la pagina del repositorio antes de descargarlo.

Su relevancia es limitada y de caracter experimental: no hay descargas ni likes, no se documenta licencia ni idiomas, y no se han publicado resultados de benchmarks. Resulta de interes unicamente para quienes investiguen tecnicas de mitigacion del olvido catastrofico o ajustes especificos de dominio sobre modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2) |
| Parametros totales | 2.614.341.888 (aprox. 2,6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (heredada del modelo base Gemma 2 2B) |
| Tipos de cuantizacion | no disponible en la model card; el formato safetensors de Gemma 2 admite cuantizacion a bf16/fp16 nativo y, via herramientas externas, GGUF (Q4_K_M, Q5_K_M, Q8_0, etc.) |
| Idiomas soportados | no disponibles (el modelo base Gemma 2 soporta principalmente ingles y otros idiomas europeos, pero el fine-tune no lo documenta) |
| Licencia | no disponible (el modelo base Gemma 2 usa la Gemma Terms of Use; el fine-tune no declara licencia propia) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-2-2b |
| Metodo de ajuste | LoRA fusionado (lora-merged) |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2 2B de Google: un transformer decoder-only con atencion por ventanas alterna (intercalando capas con atencion local y global), atencion con logit soft-capping para estabilizar el entrenamiento, y normalizacion RMSNorm. El modelo base fue preentrenado por Google sobre un corpus multilingue de varios billones de tokens y posteriormente alineado con tecnicas de RLHF. El fine-tune aqui presentado conserva esa arquitectura sin cambios estructurales.

El ajuste se realizo con LoRA y los adaptadores se fusionaron en los pesos base (`lora-merged`), generando un checkpoint completo de 2,6B parametros. Los tags `rlcl` y `forgetting` sugieren un experimento de regularizacion o aprendizaje continuo orientado a evitar el olvido catastrofico al especializar el modelo en un dominio concreto (quimica, segun el sufijo `chem` del nombre). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la duracion del ajuste ni hiperparametros (rango de LoRA, learning rate, epocas). Tampoco se documenta si hubo etapas adicionales de DPO o RLHF tras el fine-tune.

## Capacidades

- Generacion de texto en modo conversacional (el tag `conversational` indica que el checkpoint esta formateado para dialogos).
- Razonamiento y respuesta en el dominio de quimica, presumiblemente el foco del ajuste, aunque no se detalla el alcance ni la calidad.
- Capacidades heredadas del modelo base Gemma 2 2B: generacion de codigo basica, matematicas elementales y comprension lectora en ingles.
- Soporte multilingue limitado, heredado del modelo base; no documentado para este fine-tune.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.

## Casos de uso

- Experimentacion academica sobre olvido catastrofico: el checkpoint sirve como punto de partida para reproducir o comparar tecnicas de regularizacion (RLCL) al especializar un modelo pequeno en un dominio concreto, midiendo la degradacion en tareas generales frente al modelo base.
- Evaluacion de fine-tunes de dominio en quimica: util para probar respuestas sobre conceptos quimicos basicos en un entorno controlado, siempre que se acompanen de validacion humana dado el riesgo de alucinacion.
- Prototipado de asistentes conversacionales de nicho: el tag `conversational` permite integrarlo en demos con `transformers` o `text-generation-inference` para dialogos de una o varias vueltas sobre temas quimicos.
- Investigacion sobre fusion de adaptadores LoRA: al estar los pesos ya fusionados, permite estudiar el efecto de la fusion en la calidad de las respuestas comparandolo con el adaptador sin fusionar.
- Generacion de texto de bajo coste en GPU de consumo: con 2,6B parametros y cuantizacion a 4 bits cabe en GPUs de 8 GB, lo que lo hace util para pruebas locales de pipelines de generacion.
- Base para comparativas de modelos pequenos: sirve como referencia en estudios que comparen modelos de 2-3B ajustados por dominio frente a modelos generalistas del mismo tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 5,2-5,5 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 6-7 GB en total para contextos moderados).
- VRAM estimada con cuantizacion a 4 bits (GGUF Q4_K_M): aproximadamente 1,6-2 GB de pesos, en torno a 3-4 GB en total con contexto de 4K-8K tokens.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para inferencia en bf16 con contexto completo; RTX 3090/4080 tambien son suficientes en bf16 para contextos cortos.
- Cabe en GPU de consumo: si, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 y superiores en bf16; en GPUs de 8 GB es necesario cuantizar a 4 bits.
- Opciones de despliegue: `transformers` (biblioteca nativa del repo), `text-generation-inference` (tag `text-generation-inference`), y, mediante conversion externa, `llama.cpp`, `Ollama` o `vLLM` (este ultimo requiere soporte de Gemma 2, disponible en versiones recientes).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-2b-chem-s123 | 2,6B | 8.192 | no disponible | gated en HF | Fine-tune LoRA fusionado sobre Gemma 2 2B, dominio quimica |
| google/gemma-2-2b | 2,6B | 8.192 | Gemma Terms of Use | publico en HF | Modelo base oficial, multilingue, alineado con RLHF |
| google/gemma-2-2b-it | 2,6B | 8.192 | Gemma Terms of Use | publico en HF | Version instruct del base, conversacional |
| Qwen2.5-3B | 3,1B | 32.768 | Apache 2.0 | publico en HF | Alternativa densa de tamano similar con contexto mayor |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para el checkpoint de `ronke21`. Frente al modelo base, el fine-tune sacrifica generalidad a cambio de especializacion en quimica; frente a alternativas como Qwen2.5-3B, la ventaja principal del ecosistema Gemma 2 es la integracion con `text-generation-inference` y el soporte nativo en `transformers`.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados para este checkpoint; hereda los sesgos del modelo base Gemma 2 2B, que no se han auditado en este fine-tune.
- Riesgo de alucinacion: alto en un modelo de 2,6B ajustado en un dominio tecnico como quimica; no se han publicado evaluaciones que midan la fidelidad factual de las respuestas.
- Limitaciones de contexto o idioma: contexto maximo de 8.192 tokens (heredado); el ajuste no documenta idiomas soportados, y el modelo base esta orientado principalmente a ingles.
- Restricciones de licencia: la model card no declara licencia. Al derivar de `google/gemma-2-2b`, es razonable asumir que se aplican las Gemma Terms of Use del modelo base, pero esto debe verificarse antes de cualquier uso comercial.
- Acceso restringido: el repositorio es gated, por lo que es necesario aceptar condiciones en Hugging Face para descargar los pesos.
- Caveats para produccion: sin benchmarks, sin documentacion de entrenamiento y con 0 descargas, no es un modelo recomendado para despliegues en produccion sin una evaluacion exhaustiva previa.
- El tag `forgetting` sugiere que el ajuste puede haber degradado capacidades generales del modelo base; conviene comparar contra `google/gemma-2-2b` en tareas fuera del dominio de quimica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-2b-chem-s123
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Version instruct del base: https://huggingface.co/google/gemma-2-2b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
