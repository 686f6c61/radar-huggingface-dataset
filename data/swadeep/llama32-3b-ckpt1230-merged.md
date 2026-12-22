# swadeep/llama32-3b-ckpt1230-merged

## Resumen

`swadeep/llama32-3b-ckpt1230-merged` es un ajuste fino (fine-tune) del modelo instructivo Llama 3.2 3B de Meta, publicado por el usuario swadeep en Hugging Face. Se trata de un modelo de 3.212.749.824 parametros (aproximadamente 3,2 mil millones) en precision de 16 bits, obtenido al fusionar el adaptador LoRA `swadeep/llama32-24k-adapter-1230` (checkpoint del paso 1230 de 1500) sobre la base `unsloth/Llama-3.2-3B-Instruct` mediante el metodo `save_pretrained_merged(..., save_method="merged_16bit")` de Unsloth.

El modelo esta orientado a generacion de texto conversacional y a tool calling, segun las etiquetas declaradas por el autor. El entrenamiento se realizo sobre el dataset `swadeep/ultra-llama-24k`, que por el nombre sugiere un conjunto de aproximadamente 24.000 ejemplos orientados a function calling, aunque el autor no detalla su composicion en la model card.

Su relevancia es limitada: se trata de un experimento personal con 9 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica extensa. Resulta util como ejemplo de pipeline de ajuste LoRA con Unsloth y fusion a 16 bits, pero no como modelo listo para produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, inferida del modelo base) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el autor no lo confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en 16 bits; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 6,4 GB, merge a 16 bits) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama 3.2 3B Instruct de Meta: un transformer decoder-only con atencion por grupos (GQA), activaciones SwiGLU y normalizacion RMSNorm, disenado para generacion de texto y con soporte nativo de tool calling en su version instructiva. El autor no aporta detalles adicionales sobre la configuracion de capas, cabezas de atencion o dimensiones del modelo.

El proceso de entrenamiento consistio en un ajuste LoRA sobre la base `unsloth/Llama-3.2-3B-Instruct` durante 1500 pasos, del cual se extrajo el checkpoint 1230. El adaptador resultante (`swadeep/llama32-24k-adapter-1230`) se fusiono posteriormente con los pesos base mediante la utilidad de Unsloth `save_pretrained_merged` en modo `merged_16bit`, generando un modelo completo de 3,2 mil millones de parametros en precision de 16 bits. El dataset de entrenamiento es `swadeep/ultra-llama-24k`, cuyo contenido, numero de tokens, composicion y posibles tecnicas de alineacion (RLHF, DPO) no se documentan en la informacion disponible. No se declara ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en formato instructivo, heredada de Llama 3.2 3B Instruct.
- Tool calling / function calling: el autor etiqueta el modelo con `tool-calling`, lo que sugiere que el fine-tune se ha orientado a invocar herramientas, aunque no se documenta el formato exacto esperado.
- Razonamiento multi-turno basico, propio de la familia Llama 3.2 Instruct.
- Generacion de codigo y matematicas: capacidad heredada del modelo base, no verificada tras el fine-tune.
- Capacidades multilingues: no disponibles; el autor no declara idiomas soportados.
- Modo thinking, vision o audio: no disponibles en esta variante (Llama 3.2 3B es un modelo solo texto; las variantes con vision son 11B y 90B).

## Casos de uso

- Prototipado de asistentes con tool calling: el modelo puede usarse como base para experimentar con invocacion de funciones en entornos de desarrollo, ya que el autor lo entrena especificamente con etiqueta `tool-calling` sobre un dataset de 24.000 ejemplos.
- Evaluacion de pipelines de ajuste LoRA: sirve como referencia para comparar el efecto de fusionar un adaptador LoRA a 16 bits frente al adaptador sin fusionar o a cuantizaciones de 4 bits.
- Generacion de texto en local en GPUs de consumo: con 3,2 mil millones de parametros en 16 bits, el modelo cabe en GPUs de gama media (por ejemplo, RTX 3060 de 12 GB o superiores) y permite experimentar con inferencia local sin infraestructura de servidor.
- Chat conversacional de bajo coste: puede integrarse en aplicaciones de chat interno o demos donde el coste de inferencia en GPU pequena sea prioritario frente a la calidad maxima.
- Generacion de codigo asistida en editores: al heredar capacidades de Llama 3.2 Instruct, puede emplearse en tareas de autocompletado o explicacion de codigo, siempre que se valide su calidad tras el fine-tune.
- Investigacion sobre datasets sinteticos de function calling: el dataset `ultra-llama-24k` y el checkpoint 1230 permiten reproducir el proceso de entrenamiento y analizar el impacto del numero de pasos en el rendimiento de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de MMLU, HumanEval, GSM8K, BFCL ni ninguna otra evaluacion en la model card, y no hay informacion sobre comparaciones con el modelo base o con otros fine-tunes.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 6,5-7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 8-10 GB de VRAM para secuencias moderadas.
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 3,5-4 GB; a 4 bits: aproximadamente 2-2,5 GB (requiere cuantizar el modelo, ya que el repo solo publica pesos en 16 bits).
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10G, L4, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en 16 bits; con cuantizacion 4 bits cabe en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`); vLLM, llama.cpp y Ollama son compatibles en teoria tras convertir los pesos, pero no se documentan en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swadeep/llama32-3b-ckpt1230-merged | 3,2B | no disponible | sin benchmarks publicados | llama3.2 | Hugging Face (9 descargas) |
| unsloth/Llama-3.2-3B-Instruct (base) | 3,2B | 128.000 tokens (segun documentacion de Meta) | benchmarks publicados por Meta | llama3.2 | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct (oficial Meta) | 3,2B | 128.000 tokens | benchmarks publicados por Meta | llama3.2 | Hugging Face, Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (ampliable) | benchmarks publicados por Alibaba | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano similar de la familia Llama 3.2 y alternativas cercanas; no hay datos de rendimiento del fine-tune que permitan afirmar mejoras sobre la base.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.2 3B Instruct, no evaluados en este fine-tune.
- Riesgo de alucinacion: presente como en cualquier modelo de 3B; el fine-tune sobre un dataset de 24.000 ejemplos no garantiza reduccion de alucinaciones y puede incrementarlas si el dataset contiene ruido.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto efectiva ni los idiomas soportados; el autor no confirma si el fine-tune preserva la ventana de 128.000 tokens del modelo base.
- Restricciones de licencia: la licencia Llama 3.2 Community License impone condiciones de uso comercial (incluida la obligacion de mostrar "Built with Llama" y restricciones para empresas con mas de 700 millones de usuarios mensuales); es necesario revisar el texto completo antes de uso comercial.
- Caveats para produccion: el modelo tiene 9 descargas y 0 likes, sin evaluacion independiente ni benchmarks; el checkpoint 1230 de 1500 pasos sugiere un entrenamiento no completado; no se publican variantes cuantizadas ni instrucciones de despliegue en servidor; el dataset de entrenamiento no esta documentado en detalle, lo que dificulta evaluar su calidad y posibles sesgos.
- El autor no indica si el fine-tune preserva las capacidades originales de tool calling de Llama 3.2 Instruct o si las modifica, por lo que cualquier uso en produccion requiere evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swadeep/llama32-3b-ckpt1230-merged
- Adaptador LoRA de origen: https://huggingface.co/swadeep/llama32-24k-adapter-1230
- Dataset de entrenamiento: https://huggingface.co/datasets/swadeep/ultra-llama-24k
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Repositorio de Unsloth (herramienta de fusion): https://github.com/unslothai/unsloth
