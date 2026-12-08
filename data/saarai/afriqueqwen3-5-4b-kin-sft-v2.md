# SaarAI/AfriqueQwen3.5-4B-kin-sft-v2

## Resumen

AfriqueQwen3.5-4B-kin-sft-v2 es un ajuste fino supervisado (SFT) del modelo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, desarrollado por SaarAI con el objetivo de mejorar el rendimiento en kinyarwanda (codigo ISO `rw`). El modelo parte de la familia Qwen3.5 y conserva su naturaleza multimodal image-text-to-text, aunque el ajuste se ha orientado a generacion de texto conversacional. Cuenta con 4.539.265.536 parametros totales y se distribuye en formato safetensors bajo licencia CC-BY-4.0.

El ajuste se ha realizado con Llama-Factory mediante full-finetune sobre el modelo base, que ya de por si es una variante multilingue (50 idiomas) de Qwen3.5-4B. El resultado es un modelo orientado a conversacion y generacion de texto en kinyarwanda e ingles, con compatibilidad con endpoints de inferencia. Su relevancia radica en cubrir un idioma de bajos recursos como el kinyarwanda dentro de un modelo de tamano contenido (4B), desplegable en hardware modesto.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El modelo registra 44 descargas y ningun "like" en el momento de la consulta, lo que sugiere una adopcion todavia muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (tag `qwen3_5`), multimodal image-text-to-text en el modelo base |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | kinyarwanda (`rw`), ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5 en su variante de 4B parametros, tal como indica el tag `qwen3_5` y el pipeline declarado `image-text-to-text` en el modelo base. Se trata por tanto de una arquitectura transformer con capacidad multimodal de entrada (imagen y texto), aunque el ajuste realizado por SaarAI se etiqueta como `text-generation` y `conversational`, orientado a texto. No se dispone de informacion sobre el numero de capas, dimension oculta, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

El entrenamiento consistio en un ajuste fino supervisado completo (full-finetune, no LoRA) mediante Llama-Factory sobre McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset SFT, ni si hubo etapas de RLHF o DPO posteriores. El modelo base ya incorpora instrucciones en 50 idiomas, por lo que este SFT actua como especializacion adicional en kinyarwanda.

## Capacidades

- Generacion de texto conversacional multi-turno en kinyarwanda e ingles.
- Respuesta a instrucciones (modelo instruct afinado con SFT).
- Capacidad multimodal heredada del modelo base (entrada image-text-to-text), aunque el pipeline declarado para este checkpoint es text-generation.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a `rw` y `en` segun los tags del repositorio.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en kinyarwanda: el modelo puede gestionar conversaciones multi-turno en kinyarwanda para soporte basico, aprovechando el ajuste SFT especifico sobre ese idioma y su naturaleza conversacional.
- Traduccion asistida rw-en: util como motor de traduccion o post-edicion en flujos donde se requiera pasar contenido entre kinyarwanda e ingles, dado que ambos idiomas estan declarados.
- Generacion de contenido local: redaccion de textos divulgativos, resumenes o materiales educativos en kinyarwanda para organizaciones que trabajan en Ruanda.
- Asistentes conversacionales de bajo coste: al tener 4B parametros, puede desplegarse en infraestructura modesta para chatbots internos o prototipos.
- Procesamiento de documentos con imagen y texto: al heredar la capacidad image-text-to-text del modelo base, podria emplearse para tareas de extraccion o descripcion de contenido visual con salida textual, aunque el ajuste se centra en texto.
- Investigacion en PLN de bajos recursos: sirve como punto de partida o linea base para experimentos de ajuste fino en kinyarwanda y para comparar estrategias de SFT full-finetune frente a otras alternativas.
- Moderacion o clasificacion de texto en rw: con prompting adecuado, puede usarse para tareas de etiquetado o filtrado de contenido en kinyarwanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9-10 GB solo para pesos (4,54B parametros x 2 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB; en 4 bits: aproximadamente 3-4 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para despliegue de produccion en precision completa; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en cuantizacion, y en 24 GB en fp16.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving; llama.cpp/Ollama requeririan conversion a GGUF, no publicada en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SaarAI/AfriqueQwen3.5-4B-kin-sft-v2 | 4,54B | no disponible | rw, en | CC-BY-4.0 | SFT full-finetune sobre AfriqueQwen3.5-4B |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 | ~4B | no disponible | 50 idiomas | no disponible en esta ficha | Modelo base multilingue |
| Qwen3.5-4B (familia original) | ~4B | no disponible | multilingue amplio | no disponible en esta ficha | Base de la que deriva la variante Afrique |

La comparativa con alternativas especificas de kinyarwanda no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un modelo base multilingue, puede heredar sesgos de los datos originales.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; no se han publicado evaluaciones de fidelidad.
- Limitaciones de idioma: solo se declaran kinyarwanda e ingles; el rendimiento en otros idiomas no esta garantizado pese a la herencia de 50 idiomas del modelo base.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con ventanas largas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento.
- Adopcion muy baja (44 descargas, 0 likes) y ausencia de benchmarks: no hay evidencia publica de calidad frente a alternativas.
- No se publican variantes cuantizadas ni artefactos GGUF, lo que limita el despliegue en entornos de bajo consumo sin trabajo adicional de conversion.

## Enlaces

- Hugging Face: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-kin-sft-v2
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Llama-Factory (herramienta de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
