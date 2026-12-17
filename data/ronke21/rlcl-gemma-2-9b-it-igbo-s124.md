# ronke21/rlcl-gemma-2-9b-it-igbo-s124

## Resumen

`ronke21/rlcl-gemma-2-9b-it-igbo-s124` es un ajuste fino (fine-tune) del modelo `google/gemma-2-9b-it` publicado por el usuario ronke21 en Hugging Face. El identificador y las etiquetas (`rlcl`, `forgetting`, `lora-merged`) indican que se trata de un experimento de aprendizaje continuo con regularizacion (probablemente *Replay/Learning without Catastrophic Forgetting* o una variante RLCL) orientado al idioma igbo, con adaptadores LoRA fusionados en los pesos base.

El modelo conserva la arquitectura y el tamano del Gemma 2 9B Instruct original (9.241.705.984 parametros), por lo que hereda su ventana de contexto y su tokenizador. Su relevancia es fundamentalmente de investigacion: sirve para estudiar olvido catastrofico y adaptacion multilingue de bajo recurso sobre un modelo instruct ya entrenado, no como un modelo de produccion generalista.

La ficha se redacta con la informacion disponible en los metadatos del Hub; la model card no aporta detalles sobre datos de entrenamiento, hiperparametros ni evaluaciones, por lo que muchos campos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atencion alterna local/global y logit soft-capping |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 2 9B soporta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | no disponibles (el identificador sugiere igbo; el modelo base es multilingue) |
| Licencia | no disponible en los metadatos del Hub (acceso restringido, gated) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 18,5 GB |
| Modelo base | google/gemma-2-9b-it |
| Tipo de ajuste | LoRA fusionado (lora-merged) |
| Pipeline | text-generation |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-9b-it`, un transformer decoder-only denso de 9,24 mil millones de parametros. Gemma 2 introduce atencion alterna entre capas locales y globales, *logit soft-capping* y *grouped-query attention*, lo que reduce el coste de inferencia frente a un transformer clasico del mismo tamano. El ajuste publicado mantiene esa arquitectura intacta: las etiquetas `lora-merged` indican que se entreno un adaptador LoRA sobre el modelo base y despues se fusiono en los pesos, de modo que el checkpoint resultante es un modelo completo en safetensors, no un adaptador separado.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el metodo de optimizacion ni si hubo etapas de RLHF o DPO adicionales. Las etiquetas `rlcl` y `forgetting` sugieren un protocolo de aprendizaje continuo con regularizacion para mitigar el olvido catastrofico al adaptar el modelo al igbo, pero los detalles experimentales (tamano del conjunto de replay, coeficientes de regularizacion, numero de pasos) no estan documentados en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de Gemma 2 9B IT.
- Razonamiento y respuesta a instrucciones en el idioma principal del modelo base (ingles y otros idiomas europeos).
- Adaptacion experimental al igbo, segun sugiere el identificador del repositorio (no verificable con datos publicados).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el modelo base Gemma 2 IT no lo documenta de forma nativa).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo base es multilingue pero el ajuste puede haber degradado idiomas no incluidos en el entrenamiento.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; Gemma 2 9B IT es solo texto.

## Casos de uso

- Investigacion sobre olvido catastrofico: el checkpoint permite comparar el rendimiento en ingles y en tareas generales antes y despues del ajuste LoRA, midiendo la degradacion introducida por la adaptacion al igbo.
- Experimentos de adaptacion a idiomas de bajo recurso: sirve como punto de partida para replicar el protocolo RLCL con otros idiomas o con conjuntos de datos de distinto tamano.
- Evaluacion de tecnicas de fusion de LoRA: al estar los adaptadores fusionados en safetensors, se puede analizar el efecto de la fusion sobre los pesos originales de Gemma 2.
- Generacion de texto en igbo para prototipos: util como base para construir un asistente conversacional en igbo, siempre que se valide la calidad con hablantes nativos antes de cualquier uso real.
- Banco de pruebas de pipelines de transformers y TGI: el modelo es compatible con `text-generation-inference` y `endpoints_compatible`, por lo que puede desplegarse en infraestructura estandar para comparar latencia y throughput frente al base.
- Docencia y formacion: ejemplo practico de fine-tuning con LoRA fusionado sobre un modelo instruct de 9B, reproducible en una GPU consumer con cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18-20 GB, suficiente para una A100 40 GB, H100 o RTX 4090 de 24 GB (con margen ajustado).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 10-11 GB; cabe en RTX 4080, RTX 3090 y GPUs de 12 GB o mas.
- VRAM estimada en cuantizacion 4 bits (GGUF q4): aproximadamente 6-7 GB; cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y GPUs consumer de gama media.
- GPU recomendadas: A100 40 GB o H100 para produccion; RTX 4090 para inferencia local en bf16; RTX 3090/4080 para cuantizacion 8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference`), y en principio llama.cpp/Ollama si se generan conversiones GGUF, aunque no se publican en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-9b-it-igbo-s124 | 9,24 B | no disponible (base: 8.192) | no disponible (gated) | Hugging Face, acceso restringido | Ajuste LoRA fusionado para igbo con protocolo RLCL |
| google/gemma-2-9b-it | 9,24 B | 8.192 | Gemma Terms of Use | Hugging Face, gated | Modelo base instruct multilingue |
| google/gemma-2-2b-it | 2,61 B | 8.192 | Gemma Terms of Use | Hugging Face, gated | Version mas ligera para GPUs consumer |
| Meta-Llama-3.1-8B-Instruct | 8,03 B | 131.072 | Llama 3.1 Community License | Hugging Face | Alternativa instruct de tamano similar con contexto mucho mayor |

No hay datos de rendimiento publicados para el modelo ajustado, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- No se documenta la licencia en los metadatos; el acceso esta restringido (gated) y las condiciones reales deben consultarse en la model card antes de cualquier uso.
- El ajuste puede haber degradado capacidades del modelo base en ingles y otros idiomas (olvido catastrofico), algo que las propias etiquetas `forgetting` sugieren.
- Riesgo de alucinacion: no evaluado; al ser un fine-tune de bajo recurso, la probabilidad de respuestas incorrectas en igbo es alta sin validacion humana.
- No hay informacion sobre sesgos, toxicidad ni evaluaciones de seguridad.
- No se publican datos de entrenamiento, por lo que no se puede verificar la procedencia ni la calidad del corpus utilizado.
- El modelo es solo texto; no soporta vision, audio ni tool calling documentado.
- Uso en produccion desaconsejado sin una evaluacion previa exhaustiva: el repositorio tiene 0 descargas y 0 likes, sin senales de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-9b-it-igbo-s124
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
