# Rustxm/Orion-4B

## Resumen

Orion-4B es un modelo de lenguaje de 4.022 millones de parametros creado por el usuario Rustxm mediante la fusion de tres modelos de la familia Qwen3-4B. No se trata de un entrenamiento desde cero, sino de un merge de pesos realizado con la herramienta mergekit y el metodo DARE TIES, que combina las capacidades de Qwen3-4B-Instruct-2507, Qwen3-4B-Thinking-2507 y ValiantLabs/Qwen3-4B-ShiningValiant3 sobre una base comun.

El objetivo declarado por el autor es obtener un modelo conversacional que herede simultaneamente el comportamiento instructivo, la capacidad de razonamiento del modo thinking y los sesgos de estilo del modelo ShiningValiant3. La relevancia de este tipo de fusiones radica en que permiten explorar combinaciones de capacidades sin coste de preentrenamiento, aunque su rendimiento real depende de la calidad del merge y no esta respaldado por evaluaciones publicadas.

La informacion disponible es escasa: la model card se limita a documentar el metodo y la configuracion del merge, sin datos sobre licencia, idiomas soportados, benchmarks ni limitaciones. El repositorio tiene 8,1 GB en formato safetensors y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Metodo de creacion | merge DARE TIES con mergekit |
| Modelos fusionados | Qwen3-4B-Instruct-2507, Qwen3-4B-Thinking-2507, Qwen3-4B-ShiningValiant3 |
| Tamano del repositorio | 8,1 GB |

## Arquitectura y entrenamiento

Orion-4B no se ha entrenado: es el resultado de un merge de pesos con mergekit usando el metodo DARE TIES, que combina la poda de deltas (DARE) con la seleccion de signos de TIES para reducir interferencias entre modelos. La configuracion publicada asigna densidad 0,65 a los tres modelos y pesos de 0,45 a Qwen3-4B-Instruct-2507, 0,35 a Qwen3-4B-Thinking-2507 y 0,20 a ValiantLabs/Qwen3-4B-ShiningValiant3, tomando Qwen3-4B-Instruct-2507 como modelo base. Se activa `int8_mask: true` y se guarda en bfloat16.

Al derivar de Qwen3-4B, la arquitectura subyacente es un transformer decoder-only de la familia Qwen3, con los mismos hiperparametros que el modelo base. No hay informacion sobre el dataset de entrenamiento original, el numero de tokens, ni procesos de RLHF o DPO especificos de esta fusion; todo ello se hereda de los modelos de origen, cuyos detalles no se recogen en la model card. La innovacion tecnica se limita al propio metodo de merge.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento multi-paso en modo thinking, heredado de Qwen3-4B-Thinking-2507, con etiquetas think.
- Estilo de respuesta y sesgos de Qwen3-4B-ShiningValiant3, presumiblemente orientado a respuestas mas elaboradas o creativas.
- Soporte de tool calling y function calling: probable por herencia de Qwen3, aunque no confirmado en la model card.
- Capacidades multilingues: no disponibles de forma explicita; dependen de los modelos base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta fusion concreta.

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo puede emplearse como base para chatbots de proposito general en entornos de desarrollo, aprovechando la herencia instructiva de Qwen3-4B-Instruct-2507.
- Experimentacion con razonamiento explicito: al incorporar pesos de Qwen3-4B-Thinking-2507, permite probar flujos con etiquetas think en tareas de matematicas o logica, aunque sin garantias de calidad medidas.
- Generacion de texto creativo y redaccion: el componente ShiningValiant3 puede aportar variabilidad estilistica util para borradores, resumenes o reescritura.
- Evaluacion comparativa de tecnicas de merge: util para investigadores que quieran reproducir o contrastar el metodo DARE TIES frente a otras fusiones.
- Despliegue en hardware limitado: con 4.022 millones de parametros, es viable en GPU de consumo si se cuantiza, aunque no se publican recetas oficiales de cuantizacion.
- Base para fine-tuning ligero: al ser un modelo pequeno, puede servir como punto de partida para ajustes con LoRA en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 8 GB solo para pesos, mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia local.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers, vLLM, llama.cpp u Ollama si se generan pesos GGUF (no publicados en el repositorio), y text-generation-inference segun los tags del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Orion-4B | 4.022 M | no disponible | no disponible | Hugging Face (Rustxm/Orion-4B) |
| Qwen3-4B-Instruct-2507 | 4.022 M (aprox.) | no disponible en esta ficha | Apache 2.0 (segun modelo original) | Hugging Face (Qwen) |
| Qwen3-4B-Thinking-2507 | 4.022 M (aprox.) | no disponible en esta ficha | Apache 2.0 (segun modelo original) | Hugging Face (Qwen) |
| ValiantLabs/Qwen3-4B-ShiningValiant3 | 4.022 M (aprox.) | no disponible en esta ficha | no disponible | Hugging Face (ValiantLabs) |

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real del merge es desconocido y puede degradarse respecto a los modelos de origen por interferencia de pesos.
- Licencia no especificada: no se puede garantizar el uso comercial sin verificar las licencias de los tres modelos fusionados.
- Idiomas no documentados: el soporte multilingue depende de los modelos base y no esta confirmado.
- Riesgo de alucinacion: inherente a los modelos de 4.000 millones de parametros, especialmente en tareas de conocimiento factual.
- Sesgos: heredados de los modelos de origen y potencialmente amplificados por el merge; no se documentan evaluaciones de sesgo.
- Contexto no confirmado: aunque Qwen3-4B suele soportar ventanas amplias, la model card no especifica la longitud efectiva de contexto de esta fusion.
- Sin garantias de soporte: el autor no publica guia de uso, recetas de cuantizacion ni mantenimiento.
- Fecha de creacion atipica en los metadatos (2026), lo que sugiere posible inconsistencia en el registro del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rustxm/Orion-4B
- Modelo base instructivo: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo base thinking: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Modelo ShiningValiant3: https://huggingface.co/ValiantLabs/Qwen3-4B-ShiningValiant3
- Repositorio de mergekit: https://github.com/cg123/mergekit
- Paper DARE TIES: https://arxiv.org/abs/2311.03099
