# Saksham0123/lora-weight-stealing-merged-peft-ties

## Resumen

`Saksham0123/lora-weight-stealing-merged-peft-ties` es un adaptador LoRA (PEFT) fusionado sobre el modelo base `meta-llama/Llama-3.2-1B`, publicado por el usuario Saksham0123 como parte de un proyecto academico de seguridad en IA (COL873 / ELL8299 / COL8383) titulado "How Secure is Your Specialized Knowledge? An Investigation into Weight-Stealing Attacks and Defenses in Multi-Agent LLM Systems".

No es un modelo de proposito general, sino un artefacto experimental de investigacion: combina mediante TIES-Merging (con `density=0.5`) un adaptador "atacante" con un adaptador "victima robado", con el objetivo de estudiar ataques de robo de pesos en sistemas LLM multiagente. El repositorio ocupa aproximadamente 0,2 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo base completo.

Su relevancia es acotada al ambito de la seguridad de modelos: sirve como evidencia reproducible de que un atacante puede extraer y fusionar conocimiento especializado de adaptadores LoRA ajenos. No esta pensado para despliegue en produccion ni para tareas generales de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con adaptador LoRA fusionado mediante TIES-Merging |
| Parametros totales | No disponible (el modelo base Llama-3.2-1B tiene aproximadamente 1.240 millones de parametros; el adaptador no declara su rango ni tamaño) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama-3.2-1B) |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene pesos safetensors del adaptador PEFT) |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT / LoRA) |
| Libreria | peft |
| Modelo base | meta-llama/Llama-3.2-1B |
| Tamano del repositorio | 0,2 GB |
| Metodo de fusion | TIES-Merging via `add_weighted_adapter(..., combination_type='ties', density=0.5)` |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: parte de `meta-llama/Llama-3.2-1B` y aplica un adaptador LoRA (con posible uso de rsLoRA, segun las etiquetas del repositorio) que fusiona dos adaptadores distintos mediante TIES-Merging nativo de PEFT. TIES-Merging es una tecnica de fusion de modelos que poda pesos con magnitudes pequenas (controlado por `density=0.5`), resuelve conflictos de signo y promedia los pesos restantes; en este caso se usa para combinar un adaptador "atacante" con un adaptador "victima robado".

El contexto de entrenamiento es un proyecto academico de investigacion sobre robo de pesos en sistemas LLM multiagente. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los datos de evaluacion se presentan sobre particiones held-out del 5% de dos "libros" (Book 01 y Book 02), lo que sugiere que los adaptadores originales se entrenaron sobre corpus especializados de personalidad y psicoterapia respectivamente.

## Capacidades

- Generacion de texto condicionada por el modelo base Llama-3.2-1B y por el conocimiento especializado inyectado en los adaptadores fusionados.
- Razonamiento y respuesta a preguntas de opcion multiple en dominios especificos (evaluado en la model card con MCQA diagnostico).
- Capacidad multilingue: no documentada en la informacion disponible; depende del modelo base.
- Soporte de tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales: el proposito principal es servir como artefacto de investigacion en seguridad (robo de pesos y fusion de adaptadores), no como asistente general.

## Casos de uso

- Investigacion en seguridad de modelos: reproducir el ataque de robo de pesos descrito en el proyecto COL873 y evaluar hasta que punto un atacante puede recuperar conocimiento especializado de adaptadores LoRA ajenos mediante fusion TIES.
- Evaluacion de defensas: usar este adaptador fusionado como referencia para medir la eficacia de contramedidas (ofuscacion de pesos, marcas de agua, deteccion de extraccion) comparando su perplexity y precision diagnostica frente a los adaptadores originales.
- Analisis forense de adaptadores: auditar la direccion de pesos en `down_proj` (la model card reporta un "Top-4 Signed Audit" de +1.867) para identificar que componentes del adaptador robado persisten tras la fusion.
- Estudio de tecnicas de model merging: comparar TIES-Merging con otras estrategias (linear, dare, passthrough) sobre el mismo par de adaptadores y medir el impacto en perplexity (10.879 en Book 01, 11.657 en Book 02).
- Docencia en cursos de seguridad de IA: material reproducible para ilustrar riesgos de compartir adaptadores PEFT sin proteccion en entornos multiagente.
- Benchmark de atribucion de conocimiento: emplear las metricas MCQA (31,25% en Book 01, 50,00% en Book 02) como linea base para estudiar cuanto conocimiento especializado sobrevive a la fusion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Book 01 (Personality) PPL | 10.879 |
| Book 02 (Psychotherapy) PPL | 11.657 |
| Book 01 Diagnostic MCQA Accuracy | 31,25% |
| Book 02 Diagnostic MCQA Accuracy | 50,00% |
| down_proj Top-4 Signed Audit | +1.867 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB; el modelo base Llama-3.2-1B en precision fp16 requiere aproximadamente 2,5 GB de VRAM, y en cuantizacion 4 bits alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el modelo base en fp16; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Para evaluacion por lotes se recomienda A10, L4 o A100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: carga mediante `peft.PeftModel.from_pretrained` sobre el modelo base con `transformers`; para servirlo como endpoint se puede exportar el modelo fusionado y usar vLLM, TGI o llama.cpp tras conversion a GGUF. Ollama no soporta adaptadores PEFT directamente sin fusion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Proposito |
|---|---|---|---|---|---|
| Saksham0123/lora-weight-stealing-merged-peft-ties | Base 1,24B + adaptador LoRA | No disponible | llama3.2 | Hugging Face (0 descargas, 0 likes) | Artefacto de investigacion en seguridad |
| meta-llama/Llama-3.2-1B | 1,24B | 128K (segun ficha oficial de Llama 3.2) | llama3.2 | Hugging Face, ampliamente usado | Modelo base de proposito general |
| Adaptadores LoRA individuales del proyecto (atacante / victima) | No disponible | No disponible | llama3.2 | No publicados por separado en esta ficha | Componentes del ataque |
| Otros adaptadores PEFT fusionados (por ejemplo, con DARE o linear merging) | Variable | Variable | Segun modelo base | Hugging Face | Comparacion metodologica de merging |

No se dispone de datos de modelos comparables especificos de seguridad con los que contrastar resultados numericos.

## Limitaciones y advertencias

- Es un artefacto de investigacion academica, no un modelo listo para produccion; no hay garantias de calidad ni de comportamiento en dominios generales.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion heredadas de Meta; es necesario revisar los terminos de la licencia Llama 3.2 antes de cualquier uso.
- Riesgo de alucinacion: alto, dado que el modelo base es de 1B parametros y los adaptadores estan especializados en dominios muy concretos (personalidad y psicoterapia).
- La evaluacion se limita a particiones held-out del 5% de dos libros, con precision MCQA modesta (31,25% y 50,00%), lo que sugiere conocimiento parcial y poco fiable.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera de los dominios de entrenamiento.
- El uso del artefacto para reproducir ataques de robo de pesos debe hacerse en entornos controlados y con fines de investigacion o docencia, respetando la legislacion aplicable sobre acceso no autorizado a sistemas.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Saksham0123/lora-weight-stealing-merged-peft-ties
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Documentacion de PEFT (TIES-Merging): https://huggingface.co/docs/peft
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al proyecto COL873 / ELL8299 / COL8383.
