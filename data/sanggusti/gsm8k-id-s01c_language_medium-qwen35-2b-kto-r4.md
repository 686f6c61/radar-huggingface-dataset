# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

Este modelo es un checkpoint de ajuste fino supervisado mediante KTO (Kahneman-Tversky Optimization) sobre una base identificada en el repositorio como Qwen 3.5 de aproximadamente 2 mil millones de parametros (1.881.825.088 parametros reales en safetensors). Lo publica el usuario sanggusti en Hugging Face bajo el identificador `gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4`, un nombre que sugiere un experimento de alineacion sobre el dataset GSM8K en indonesio, con una variante de configuracion etiquetada como "language medium" y rango LoRA 4.

El modelo resuelve un problema acotado: explorar como responde un modelo pequeno de la familia Qwen 3.5 a un ajuste por preferencias con KTO sobre datos de razonamiento matematico en indonesio. KTO es una alternativa a DPO que aprende de senales binarias de utilidad (buena o mala respuesta) en lugar de pares de preferencia, lo que lo hace atractivo cuando solo se dispone de etiquetas de aprobacion por muestra.

Es relevante ahora porque demuestra el flujo completo de alineacion con TRL sobre un modelo de ~2B parametros, un tamano que cabe en GPU de consumo y que interesa a quien investiga tecnicas de post-entrenamiento baratas. La model card es una plantilla automatica sin contenido sustantivo: no documenta datos, hiperparametros ni evaluacion, por lo que la ficha se limita a lo verificable en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `qwen3_5_text`), base Qwen 3.5 |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se confirman GGUF ni otras) |
| Idiomas soportados | no disponible (el nombre sugiere entrenamiento en indonesio) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Metodo de ajuste | KTO (TRL) |
| Tamano del repo | 3,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen 3.5, segun el tag `qwen3_5_text` del repositorio. El checkpoint incorpora un ajuste fino con KTO, implementado con la libreria TRL, que optimiza el modelo frente a etiquetas binarias de utilidad en lugar de pares de preferencia. El sufijo "r4" del identificador apunta a un rango LoRA de 4, lo que sugiere un ajuste de bajo rango sobre los pesos base, aunque no se confirma si los pesos publicados son los adaptadores fusionados o el modelo completo.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el regimen de precision (fp16, bf16, fp32), la configuracion de hiperparametros ni si hubo etapas previas de SFT. El nombre indica que los datos de entrenamiento estan vinculados a GSM8K en indonesio y a una configuracion de "language medium", pero la model card no detalla nada de esto. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, modo de razonamiento explicito).

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el pipeline `text-generation`.
- Razonamiento matematico de tipo GSM8K, presumiblemente en indonesio por el nombre del checkpoint.
- Ajuste por preferencias con KTO, orientado a mejorar la calidad de las respuestas frente a senales binarias de utilidad.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita el despliegue como API.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (solo se infiere indonesio por el identificador).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en alineacion con KTO: sirve como referencia reproducible para comparar KTO frente a DPO o RLHF en modelos de ~2B parametros sobre tareas de razonamiento matematico.
- Evaluacion de razonamiento aritmetico en indonesio: util para medir la calidad de las respuestas de un modelo pequeno en GSM8K traducido o adaptado a ese idioma.
- Base para experimentos de ajuste de bajo rango: el sufijo "r4" sugiere que puede emplearse como punto de partida para estudiar el efecto del rango LoRA en tareas de preferencias.
- Prototipado local en GPU de consumo: con ~1,88 mil millones de parametros, el modelo cabe en tarjetas de 8-16 GB en cuantizacion de 8 o 4 bits, lo que permite iterar sin infraestructura dedicada.
- Generacion de respuestas conversacionales acotadas: adecuado para demos de chatbot en entornos de investigacion donde no se requiere alta fidelidad factual.
- Analisis de sesgos en post-entrenamiento: permite estudiar como un ajuste KTO sobre un dataset especifico altera el comportamiento del modelo base en dominios fuera de las matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,8 GB en fp16/bf16 (2 bytes por parametro), ~1,9 GB en cuantizacion de 8 bits y ~1 GB en 4 bits, sin contar overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con margen; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10, L4, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 8 GB o mas en fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp y Ollama si se generan pesos GGUF (no confirmados en el repo), y endpoints compatibles por el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4 | ~1,88 B | no disponible | no disponible | Ajuste KTO sobre Qwen 3.5 2B, datos GSM8K en indonesio |
| Qwen 2.5 1.5B Instruct | ~1,54 B | 32k (segun model card publica) | Apache 2.0 | Base generalista de referencia de la generacion anterior |
| Qwen 2.5 3B Instruct | ~3,09 B | 32k (segun model card publica) | Apache 2.0 (con condiciones para modelos derivados) | Alternativa de mayor tamano en la misma familia |
| SmolLM2 1.7B Instruct | ~1,71 B | 8k (segun model card publica) | Apache 2.0 | Modelo pequeno de Hugging Face para despliegue en consumo |

La comparativa es orientativa: no hay datos de rendimiento del checkpoint evaluado y la base exacta Qwen 3.5 2B no esta documentada en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es una plantilla automatica sin informacion sustantiva: no se documentan datos, hiperparametros, evaluacion ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Verificar antes de cualquier despliegue en produccion.
- El identificador sugiere un ajuste especifico sobre GSM8K en indonesio; es probable que el rendimiento fuera de ese dominio sea limitado o degrade respecto al modelo base.
- Riesgo de alucinacion propio de un modelo de ~2B parametros, especialmente en tareas de conocimiento factual y matematicas fuera del dominio de entrenamiento.
- Sesgos conocidos: no documentados; se heredan los del modelo base y los del dataset de ajuste, que no se especifica.
- Contexto e idiomas no confirmados: no se puede garantizar soporte multilingue mas alla del indonesio ni una ventana de contexto concreta.
- Al ser un checkpoint de investigacion con 0 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion externa.
- No se confirma si los pesos publicados son adaptadores LoRA sin fusionar o el modelo completo; esto afecta al proceso de carga con transformers.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4
- Paper de KTO (referenciado en los tags): https://arxiv.org/abs/2402.01306
- Paper de TRL (referenciado en los tags): https://arxiv.org/abs/1910.09700 (corresponde al calculador de impacto de ML citado en la model card)
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio transformers: https://github.com/huggingface/transformers
