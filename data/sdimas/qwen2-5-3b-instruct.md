# sdimas/Qwen2.5-3B-Instruct

## Resumen

Qwen2.5-3B-Instruct es la version instructiva del modelo base Qwen2.5-3B, desarrollado por el equipo Qwen de Alibaba Cloud. Pertenece a la serie Qwen2.5, que abarca modelos de 0,5 a 72 mil millones de parametros, tanto en variante base como ajustada por instrucciones. El modelo resuelve tareas de generacion de texto, chat conversacional, comprension de datos estructurados y generacion de codigo y matematicas, con soporte de contexto largo.

La arquitectura es un transformer causal con RoPE, SwiGLU, RMSNorm, sesgo en las proyecciones QKV de atencion y embeddings de palabras atados. Cuenta con 3.085.938.688 parametros totales (2,77 mil millones sin contar embeddings), 36 capas y atencion con GQA de 16 cabezas para consultas y 2 para claves y valores. Su ventana de contexto completa es de 32.768 tokens, con generacion de hasta 8.192 tokens.

Es relevante porque ofrece capacidades de la familia Qwen2.5 (mejora en conocimiento, codigo, matematicas, seguimiento de instrucciones y salidas JSON) en un tamano de 3B que cabe en GPU de consumo. Esta ficha corresponde a la republicacion `sdimas/Qwen2.5-3B-Instruct`, que es un fine-tune del modelo base Qwen2.5-3B y conserva la licencia qwen-research. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el tamano del repo es de 6,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados |
| Parametros totales | 3.085.938.688 (3,09B); 2,77B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (generacion hasta 8.192 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | La model card declara mas de 29 idiomas (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, entre otros); los metadatos del Hub solo listan "en" |
| Licencia | qwen-research (etiqueta "other", con enlace a la licencia de Qwen/Qwen2.5-3B-Instruct) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 36 capas con atencion por query grouped attention (16 cabezas Q, 2 cabezas KV), RoPE para codificacion posicional, SwiGLU en las capas feed-forward, normalizacion RMSNorm y embeddings de palabras atados. Segun la model card, el modelo pasa por dos etapas: preentrenamiento y postentrenamiento (la variante es instruction-tuned). La model card de Qwen2.5 indica que las mejoras en conocimiento, codigo y matematicas provienen de modelos expertos especializados en esos dominios, aunque no se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

No se especifican en la informacion disponible detalles sobre el uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card menciona mejoras en seguimiento de instrucciones, generacion de textos largos de mas de 8K tokens, comprension de datos estructurados (tablas) y generacion de salidas estructuradas, especialmente JSON, asi como mayor resiliencia a la diversidad de system prompts. El modelo esta registrado con el arXiv 2407.10671 (Qwen2 Technical Report) y la cita de Qwen2.5.

## Capacidades

- Generacion de texto y chat conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento, codigo y matematicas, con mejoras respecto a Qwen2 segun la model card.
- Generacion de textos largos (mas de 8K tokens) y contexto de hasta 32.768 tokens.
- Comprension y generacion de datos estructurados, incluido JSON.
- Seguimiento de instrucciones y resiliencia ante distintos system prompts.
- Capacidades multilingues segun la model card (mas de 29 idiomas); los metadatos del Hub solo declaran ingles.
- No se documentan en la informacion proporcionada capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Chat conversacional y atencion al usuario: el modelo puede mantener conversaciones multi-turno usando `apply_chat_template` y una ventana de 32.768 tokens, adecuada para historiales largos o documentos de referencia extensos.
- Generacion y transformacion de datos estructurados: su capacidad declarada para generar JSON y comprender tablas lo hace util para extraer campos de texto libre y devolver respuestas parseables en pipelines de integracion.
- Asistente de codigo en entornos de desarrollo: puede generar y explicar fragmentos de codigo y matematicas, con la ventaja de que un modelo de 3B cabe en GPU de consumo para uso local o en portatiles con GPU.
- Prototipado rapido de asistentes: al ser un modelo pequeno con soporte en `transformers` y `text-generation-inference`, permite iterar sobre prompts y system prompts en un portatil o en una unica GPU.
- Resumen y reescritura de textos largos: los 32.768 tokens de contexto permiten resumir informes o articulos extensos y generar versiones mas largas de hasta 8.192 tokens.
- Clasificacion y extraccion en lote: puede procesar lotes de solicitudes con `batch_decode` y `generate` en `transformers` para tareas de etiquetado, extraccion de entidades o normalizacion de texto.
- Evaluacion academica y experimentacion: al ser un fine-tune publicado en el Hub con licencia qwen-research, sirve como punto de partida para investigacion sobre ajuste fino y comparacion con el modelo base Qwen2.5-3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5 para los resultados detallados de evaluacion y a la documentacion de Qwen para los requisitos de memoria GPU y throughput, pero no incluye cifras concretas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 6,2 GB en safetensors, lo que da una referencia del peso en precision completa.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; por el tamano de 3,09B de parametros, el modelo es candidato a GPU de consumo, pero no se aportan cifras verificadas.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en los metadatos del Hub). No se confirma soporte de llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; la model card enlaza a la pagina de speed benchmark de Qwen para resultados.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada para realizar una comparativa cuantitativa fiable. La unica referencia interna es el propio modelo base Qwen/Qwen2.5-3B, del que este repositorio es un fine-tune, y la serie Qwen2.5, que abarca modelos de 0,5 a 72 mil millones de parametros segun la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sdimas/Qwen2.5-3B-Instruct (este repo) | 3,09B | 32.768 tokens | qwen-research | Hub de Hugging Face |
| Qwen/Qwen2.5-3B (base) | 3,09B | no disponible | no disponible | Hub de Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | no disponible | no disponible | qwen-research (segun enlace de licencia) | Hub de Hugging Face |
| Otras alternativas de 3B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; la model card no incluye una seccion de sesgos.
- Riesgo de alucinacion: no se cuantifica en la informacion proporcionada; como modelo de lenguaje generativo, existe riesgo de generar contenido incorrecto, pero no hay datos especificos.
- Limitaciones de contexto o idioma: la model card declara mas de 29 idiomas, pero los metadatos del Hub solo listan "en"; conviene verificar el rendimiento real en espanol antes de usarlo en produccion. El contexto maximo es de 32.768 tokens y la generacion de 8.192 tokens.
- Restricciones de licencia: la licencia es qwen-research (etiqueta "other" con enlace a la licencia de Qwen/Qwen2.5-3B-Instruct); no se detallan en la informacion proporcionada los terminos de uso comercial, por lo que debe revisarse el enlace de licencia antes de un despliegue comercial.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-28, por lo que no hay evidencia publica de uso ni validacion comunitaria. Es un fine-tune de un tercero (`sdimas`) sobre Qwen/Qwen2.5-3B, no el modelo oficial de Qwen; se recomienda evaluar su calidad frente al modelo oficial Qwen/Qwen2.5-3B-Instruct antes de adoptarlo.
- Requiere `transformers>=4.37.0`; con versiones anteriores aparece el error `KeyError: 'qwen2'`.

## Enlaces

- Hugging Face: https://huggingface.co/sdimas/Qwen2.5-3B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Speed benchmark de Qwen: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- arXiv Qwen2 Technical Report: https://arxiv.org/abs/2407.10671
