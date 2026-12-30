# SC117/Agents-A1-MTP-APEX-GGUF

## Resumen

Agents-A1-MTP-APEX-GGUF es una distribucion cuantizada en formato GGUF de Agents-A1, un modelo MoE (Mixture of Experts) de 35.000 millones de parametros desarrollado por InternScience. Se trata de un modelo orientado a tareas agenticas (razonamiento de multiples pasos, uso de herramientas y resolucion de problemas), post-entrenado sobre Qwen3.5-35B-A3B mediante un paradigma de tres fases: SFT de dominio completo, entrenamiento de profesores por dominio y destilacion on-policy multi-profesor y multi-dominio.

La version de SC117 anade tres elementos diferenciadores respecto al modelo base: tier de cuantizacion APEX (aunque ahora solo se distribuye la receta de cuantizacion, no los binarios), capas MTP (Multi-Token Prediction) extraidas de los tensores `mtp.*` publicos de Qwen3.5-35B-A3B y verificadas bit-exact mediante probing, y un proyector multimodal `mmproj-F16.gguf` que habilita capacidades de imagen y texto en llama.cpp. El paquete conserva el fichero maestro en BF16/F16.

Es relevante para desarrolladores e investigadores porque demuestra que un modelo de la clase 35B puede competir con sistemas frontera (GPT-5.5, DeepSeek-V4-pro, Kimi-K2.6 segun el autor) en benchmarks agenticos, dentro de una licencia Apache-2.0 y con despliegue viable en llama.cpp. La publicacion solo como receta, sin pesos cuantizados empaquetados, exige un flujo de reconstruccion manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (Mixture of Experts) |
| Parametros totales | 35B (clase del modelo, segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | APEX (receta por tensor, ver `recipe/quant-recipe.json`); maestro BF16/F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (receta + maestro BF16/F16); mmproj-F16.gguf |

## Arquitectura y entrenamiento

Agents-A1 se basa en una arquitectura MoE de Qwen3.5, concretamente la variante 35B-A3B, y fue post-entrenado por InternScience en tres etapas: SFT sobre dominios completos, entrenamiento de profesores por dominio y destilacion on-policy multi-profesor y multi-dominio. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

Esta distribucion de SC117 incorpora dos innovaciones tecnicas. En primer lugar, las capas MTP (Multi-Token Prediction) se extrajeron de los tensores publicos `mtp.*` de Qwen/Qwen3.5-35B-A3B y se inyectaron en los safetensors de Agents-A1; segun el autor, la operacion fue verificada bit-exact mediante probing y la receta queda registrada en `recipe/source-recipe.json`. En segundo lugar, se anade el proyector `mmproj-F16.gguf` para multimodalidad imagen+texto en llama.cpp. La cuantizacion APEX se distribuye unicamente como receta: el proceso original uso una imatrix que no se archivo, por lo que la reproduccion es aproximada, no bit-exact.

## Capacidades

- Razonamiento de multiples pasos y modo thinking (la model card menciona etiquetas think como parte del comportamiento agentico).
- Razonamiento agentico con soporte de tool calling y function calling, orientado a tareas en varios turnos.
- Resolucion de problemas de nivel frontera en dominios cientificos y olympiadas (segun los benchmarks reportados por el autor).
- Generacion de codigo, incluida la evaluacion en tareas de code science (SciCode).
- Capacidades multimodales imagen + texto mediante el proyector `mmproj-F16.gguf` en llama.cpp.
- Navegacion web y tareas de browse/agente guiado (galardonado por el autor en BrowseComp, GAIA y XBench-DS-2510).
- Capacidades scientific y de binding molecular (MolBench-bind segun la model card).
- Soporte multiidioma no documentado en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de tareas en entornos de desarrollo: el modelo integra tool calling y razonamiento multi-paso, lo que permite conectar un bucle de agente con llamadas a APIs, ejecucion de comandos y lectura de ficheros. Es adecuado para CI/CD asistido por IA donde se requiere encadenar pasos con verificacion intermedia.
- Asistentes de investigacion cientifica: el autor reporta resultados competitivos en FrontierScience-Olympiad (79.0), HiPhO (46.4) y SciCode (44.3), por lo que puede emplearse como asistente para formular hipotesis, derivar ecuaciones y documentar resultados en cuadernos de investigacion.
- Automatizacion de navegacion web: en caso de desplegarse con herramientas de browser y memoria a largo plazo, los resultados reportados en BrowseComp (75.5) y XBench-DS-2510 (86.0) sugieren que es util para extraccion automatizada de informacion en portales y comparacion entre fuentes.
- Atencion al cliente con imagen adjunta: el proyector multimodal permite procesar capturas o fotos de producto y combinar esa informacion con un dialogo multi-turno. Requiere cargar el `mmproj-F16.gguf` junto al GGUF principal en llama.cpp.
- Procesamiento de documentos scientificos: combina lectura de figuras, tablas y texto para resumir papers, extraer parametros y contrastar metodos, aprovechando las capacidades de razonamiento y codigo del modelo.
- Tareas de enlace moleculario y quimico-computacional: la model card reporta 56.8 en MolBench-bind, por lo que puede usarse como apoyo en pipelines de cribado precoz o priorizacion de candidatos en quimica medicinal.
- Evaluacion de instrucciones y sistemas: con 94.8 en IFEval y 80.6 en IFBench segun el autor, es util como evaluador auxiliar de calidad de prompts o de sistemas docentes automaticos.

## Benchmarks y rendimiento

| Benchmark | Agents-A1 | Referencia segun el autor |
|---|---|---|
| Seal-0 | 56.4 (SOTA segun el autor) | no disponible |
| HiPhO | 46.4 (SOTA segun el autor) | no disponible |
| FrontierScience-Olympiad | 79.0 (SOTA segun el autor) | no disponible |
| IFBench | 80.6 (SOTA segun el autor) | no disponible |
| IFEval | 94.8 (SOTA segun el autor) | no disponible |
| BrowseComp | 75.5 (best-among-comparable segun el autor) | no disponible |
| XBench-DS-2510 | 86.0 (best-among-comparable segun el autor) | no disponible |
| GAIA | 96.0 (best-among-comparable segun el autor) | no disponible |
| SciCode | 44.3 (best-among-comparable segun el autor) | no disponible |
| HLE | 47.6 (best-among-comparable segun el autor) | no disponible |
| MolBench-bind | 56.8 (best-among-comparable segun el autor) | no disponible |

La model card reporta comparaciones con GPT-5.5, DeepSeek-V4-pro y Kimi-K2.6, pero no se proporcionan las puntuaciones concretas de esos modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. La model card clasifica el modelo como MoE de 35B; el tamano del repo (72,0 GB) incluye varios artefactos y no es un indicativo directo de los pesos en una unica cuantizacion. Al no distribuirse los GGUF cuantizados, la huella real depende de la reconstruccion y de la cuantizacion que se aplique.
- GPU recomendadas: no disponibles en la documentacion.
- Ejecucion en GPU de consumo: no disponible; la model card no indica si cabe en una unica RTX 4090 u otros modelos.
- Opciones de despliegue: llama.cpp (el paquete GGUF y el `mmproj-F16.gguf` estan pensados para este runtime); vLLM, TGI y Ollama no mencionados por el autor.
- Latencia y throughput: no disponibles.

Nota: la model card advierte que no se infiera tamano de pesos ni VRAM del recuento de parametros sin verificar; los requisitos reales solo se pueden determinar tras reconstruir el modelo y cuantizarlo segun la receta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agents-A1-MTP-APEX-GGUF | 35B MoE | no disponible | ver seccion de benchmarks | Apache-2.0 | Hugging Face (receta + BF16) |
| Qwen/Qwen3.5-35B-A3B | 35B MoE | no disponible | no disponible | no disponible | Hugging Face |
| InternScience/Agents-A1 | 35B MoE | no disponible | ver benchmarks base | Apache-2.0 | Hugging Face |
| GPT-5.5 | no disponible | no disponible | citado como frontera | propietaria | API |
| DeepSeek-V4-pro | no disponible | no disponible | citado como frontera | no disponible | no disponible |
| Kimi-K2.6 | no disponible | no disponible | citado como frontera | no disponible | no disponible |

La model card posiciona a Agents-A1 como competitivo con sistemas frontera pese a estar en la clase 35B; no obstante, no se aportan los datos concretos de comparacion.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible.
- Alucinacion: no se reporta evaluacion especifica de tasas de alucinacion; en tareas scientificas y de navegacion web el modelo puede producir afirmaciones no verificadas.
- Idiomas: el conjunto de idiomas soportados no esta documentado.
- Contexto: la longitud de contexto no se indica en la model card.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar el LINK a la licencia del modelo base para conocer avisos adicionales.
- Distribucion como receta: los GGUF cuantizados no estan empaquetados; hay que reconstruir el modelo base, convertirlo a GGUF y ejecutar `llama-quantize` con los tipos por tensor guardados.
- Reproduccion no bit-exact: la imatrix original no fue archivada, por lo que los pesos cuantizados reconstruidos diferiran ligeramente de los originales.
- MTP: las capas MTP fueron transplantadas desde Qwen3.5-35B-A3B; la model card afirma que la verificacion fue bit-exact, pero es un proceso manual sensible a errores si se rehace fuera de la receta.
- Multimodalidad: solo esta disponible via `mmproj-F16.gguf` en llama.cpp; otros runtimes no tienen soporte documentado.
- Estado de la release: la model card indica que la publicacion de tier GGUFs se retiro en favor de la receta, por lo que el paquete en 72,0 GB contiene multiples artefactos y no un unico fichero listo para servirse.

## Enlaces

- Hugging Face (esta distribucion): https://huggingface.co/SC117/Agents-A1-MTP-APEX-GGUF
- Modelo base: https://huggingface.co/InternScience/Agents-A1
- Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Licencia: https://huggingface.co/InternScience/Agents-A1/blob/main/LICENSE
- README en chino: https://huggingface.co/SC117/Agents-A1-MTP-APEX-GGUF/blob/main/README_zh.md
- Articulo arXiv referenciado: arxiv:2606.30616
- Resultado de busqueda web (contexto sobre agentes IA, no especifico del modelo): https://beincrypto.com/ai-agent-adoption-in-crypto/
