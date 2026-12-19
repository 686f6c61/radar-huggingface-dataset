# pcuenq/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, publicado en el Hub por el usuario pcuenq a partir del checkpoint original de meta-models. Se trata de un transformer causal denso de 29,6B de parametros y 52 capas que combina atencion con ventana deslizante de 2048 tokens (en proporcion 3:1 respecto a capas globales NoPE) con un codificador de percepcion ViT-G/14 de unos 1,8B de parametros, lo que le permite procesar entradas de imagen y video junto con texto.

El modelo resuelve tareas de razonamiento multimodal con contexto muy largo (mas de 1M de tokens segun la model card) y se distribuye bajo licencia Apache 2.0. Su relevancia practica radica en que las cuantizaciones GGUF permiten ejecutar un modelo de casi 30B en hardware de consumo: la variante Q4_K_M ocupa 19,2 GB y la Q6_K 22,9 GB, frente a los 55,7 GB del BF16 original.

La ficha se centra en la version cuantizada, pero hereda las capacidades y limitaciones del modelo base. No se han publicado datos de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso multimodal (texto + vision), 52 capas, atencion con ventana deslizante de 2048 tokens en proporcion 3:1 con capas globales NoPE; codificador ViT-G/14 (~1,8B) |
| Parametros totales | 27.854.794.240 (~29,6B, denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens (segun la model card) |
| Tipos de cuantizacion | BF16 (55,7 GB), Q8_0 (29,6 GB), Q6_K (22,9 GB), Q4_K_M (19,2 GB); mmproj en BF16 (3,85 GB) y Q8_0 (2,06 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj para el codificador de vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 52 capas con un patron de atencion hibrido: tres capas de ventana deslizante de 2048 tokens por cada capa de atencion global sin positional encoding (NoPE), lo que reduce el coste computacional en secuencias largas y permite alcanzar contextos de mas de 1M de tokens. El componente de vision es un ViT-G/14 de aproximadamente 1,8B de parametros, con un proyector `muse-glimmer-1.5` que emplea embeddings de parche temporales con `pt=2` para soportar tanto imagenes como video.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un parametro `reasoning_effort` con cuatro niveles (`low`, `medium`, `high`, `xhigh`) y parametros de muestreo recomendados (`temperature=1.0`, `top_p=0.95`, `top_k=64`), lo que sugiere un modo de razonamiento configurable, aunque la informacion disponible no detalla como se entreno.

Las cuantizaciones de este repositorio aplican una estrategia mixta: en Q4_K_M se mantienen en Q8_0 los pesos de embeddings (`token_embd.weight`), la cabeza de salida (`output.weight`) y las matrices de atencion (`attn_`), dejando solo las FFN en Q4_K. La divergencia KL frente a BF16 (wikitext-2, 64 x 512 tokens) es de 0,00027 para Q8_0, 0,00265 para Q6_K y 0,02036 para Q4_K_M (94,1% mismo token top), frente a 0,02901 (93,0%) de la cuantizacion Q4_K_M estandar de Meta.

## Capacidades

- Generacion de texto y razonamiento multimodal con contexto de mas de 1M de tokens.
- Entrada de imagen y video mediante el codificador ViT-G/14 y el proyector `muse-glimmer-1.5` (pipeline `image-text-to-text`).
- Modo de razonamiento configurable mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`).
- Conversacion multi-turno (tag `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, graficos o paginas escaneadas junto con instrucciones de texto y responder sobre su contenido, aprovechando el contexto de 1M+ tokens para procesar documentos extensos en una sola pasada.
- Procesamiento de video de larga duracion: el proyector con embeddings temporales (`pt=2`) permite pasar secuencias de fotogramas y hacer preguntas sobre eventos, resumenes o descripciones, con la ventana de contexto larga evitando truncar el video.
- Asistente conversacional multimodal en local: con la cuantizacion Q4_K_M (19,2 GB) puede desplegarse en una GPU de consumo de 24 GB y gestionar conversaciones multi-turno con imagenes adjuntas, sin depender de APIs externas.
- Revision de codigo a partir de capturas o diagramas: el modelo puede interpretar diagramas de arquitectura, capturas de errores o interfaces y generar explicaciones o parches de codigo, aunque la informacion disponible no confirma soporte especifico de tool calling.
- Razonamiento de largo alcance sobre corpus extensos: el contexto de 1M+ tokens y el modo `reasoning_effort` permiten tareas de sintesis y preguntas sobre libros, informes o registros completos en una unica llamada.
- Despliegue en entornos con requisitos de soberania de datos: al ser Apache 2.0 y ejecutable con llama.cpp, puede integrarse en infraestructura propia sin restricciones de licencia comercial, usando `llama serve -hf ggml-org/Muse-Glimmer-1.5-30B-GGUF:Q4_K_M`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad proporcionada son las divergencias KL frente a BF16 en wikitext-2 (64 x 512 tokens):

| Cuantizacion | Tamano | KL divergence | Mismo token top |
|---|---|---|---|
| Q8_0 | 29,6 GB | 0,00027 | 99,3% |
| Q6_K | 22,9 GB | 0,00265 | 98,0% |
| Q4_K_M | 19,2 GB | 0,02036 | 94,1% |
| Q4_K_M estandar de Meta | Menor | 0,02901 | 93,0% |

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de KV cache y activaciones): Q8_0 ~30-32 GB; Q6_K ~23-25 GB; Q4_K_M ~20-22 GB; BF16 ~56-60 GB. El mmproj anade 2,06 GB (Q8_0) o 3,85 GB (BF16).
- GPU recomendadas: A100 40/80 GB o H100 para BF16 y Q8_0; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M y Q6_K; GPUs de 16 GB no son suficientes para los pesos completos en las cuantizaciones listadas.
- Cabe en GPU de consumo: si, en Q4_K_M (19,2 GB) y Q6_K (22,9 GB) sobre tarjetas de 24 GB; Q4_K_M tambien es viable en GPUs de 20-24 GB con margen ajustado.
- Opciones de despliegue: llama.cpp / llama.app (`llama serve -hf ggml-org/Muse-Glimmer-1.5-30B-GGUF:Q4_K_M`), Ollama y cualquier runtime compatible con GGUF; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel de formato, la unica comparacion documentada es frente a la cuantizacion Q4_K_M estandar de Meta para el mismo modelo base: la de este repositorio logra menor divergencia KL (0,02036 frente a 0,02901) con un tamano ligeramente mayor.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (este) | ~29,6B denso | 1M+ | Apache 2.0 | GGUF | Cuantizacion mixta Q8_0/Q4_K en Q4_K_M |
| Muse-Glimmer-1.5-30B (base) | ~29,6B denso | 1M+ | Apache 2.0 | No disponible | Checkpoint original de meta-models |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento multimodal.
- Limitaciones de contexto o idioma: el contexto de 1M+ tokens es una cifra declarada en la model card sin verificacion independiente; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: la cuantizacion Q4_K_M introduce una divergencia KL de 0,02036 frente a BF16 (94,1% de coincidencia en el token top), lo que puede afectar a tareas sensibles a la precision; para cargas criticas se recomienda Q8_0 o Q6_K. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso en produccion. Es necesario descargar tambien el fichero mmproj (2,06 GB en Q8_0) para las capacidades de vision. La ejecucion requiere un runtime que soporte el proyector multimodal de este modelo concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pcuenq/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Seccion de mejores practicas del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B#best-practices
- Runtime recomendado: https://llama.app
