# zxver3/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de unos 29,6 mil millones de parametros con un codificador de percepcion dedicado (ViT-G/14 de unos 1,8B), desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. La ficha de Hugging Face analizada es la replica de terceros `zxver3/Muse-Glimmer-1.5-30B`, que aloja los pesos completos en BF16 (29.776.626.688 parametros, repositorio de 59,6 GB).

El modelo esta disenado para flujos de trabajo agenticos y codigo, con enfasis en despliegue local eficiente: soporta entradas de texto, imagen y video con salida de texto, ventana de contexto de mas de 1 millon de tokens y razonamiento con trazas mas cortas que su predecesor, Muse Glimmer 1.0, sin aumentar el tamano del modelo. Su relevancia actual radica en que combina modalidades nativas, contexto extremadamente largo y esquemas de cuantizacion entrenados mediante destilacion con conocimiento de cuantizacion (QAD), pensados para ejecutarse en GPU de consumo.

La arquitectura es un transformer causal denso de 52 capas con atencion alterna local/global, GQA de ratio 16:1, FFN SwiGLU y codificacion posicional RoPE solo en las capas locales. El pipeline declarado en el Hub es `image-text-to-text` y la libreria es `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion ViT-G/14 |
| Parametros totales | 29,6B (29.776.626.688 segun metadatos del Hub, incluye codificador de vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4 y INT4 (INT4w/INT8a) entrenados por QAD; drafter DFlash-2 en W4A16 |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 en esta replica); variantes cuantizadas en el ecosistema y formatos GGUF con tipos `Q4_1` / `Q8_0` para el codificador de percepcion |

Detalles arquitectonicos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido (13 capas globales / 39 locales) |
| Ventana deslizante | 2048 |
| Atencion con puerta (gated) | Si |
| Cabezas Q / KV | 32 / 2 (GQA 16:1), dimension de cabeza 128 |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Codificador de percepcion | ViT-G/14 de ~1,8B, 50 capas, anchura 1536, patch 14 |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 emplea un transformer causal denso con soporte de atencion con puerta y un patron hibrido de atencion en el que tres capas de ventana deslizante local (2048 tokens) se alternan con una capa de atencion global, lo que reduce el coste de atencion en secuencias largas mientras mantiene acceso global periodico. La que denominan "gated attention" esta activada, y la codificacion posicional RoPE con theta = 500.000 se aplica unicamente en las capas locales. El modelo integra un codificador de percepcion ViT-G/14 de unos 1,8B parametros con hasta 4.096 tokens visuales por imagen, referenciado en el paper arXiv:2504.13181.

La model card indica que los datos de entrenamiento son contenido multimodal procedente de fuentes publicas, de terceros y de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta. No se detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron determinadas fases de RLHF o DPO, datos que figuran como no disponibles. La innovacion tecnica destacada es la destilacion con conocimiento de cuantizacion (QAD), que produce esquemas NVFP4 e INT4 (INT4w/INT8a) a partir del modelo BF16, cada uno acompanado de un drafter DFlash-2 de unos 2,8B y 5 capas para decodificacion especulativa, y de codificadores de percepcion en precision mixta aplicados por PTQ. Segun el autor, NVFP4 presenta una perdida media de precision del 1,3% frente al 2,0% de INT4.

## Capacidades

- Generacion de texto en modo conversacional multi-turno.
- Razonamiento y resolucion de tareas de codigo de varios pasos, orientado a flujos agenticos.
- Entrada multimodal: imagen y video, con salida exclusivamente de texto y hasta 4.096 tokens visuales por imagen.
- Soporte de tool calling / function calling y encadenamiento de llamadas a herramientas.
- Razonamiento agentico de multiples pasos con secuencias de llamadas a herramientas mas concisas que la version 1.0.
- Manejo de contexto largo de mas de 1M de tokens gracias al entrenamiento en contexto extendido.
- Decodificacion especulativa mediante el drafter DFlash-2 para acelerar la inferencia local.
- Compatible con `endpoints_compatible` segun las etiquetas del Hub.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- **Asistentes de programacion en local**: el modelo completa tareas de codigo multi-archivo con tool calling y un contexto de 1M+ tokens, lo que permite cargar repositorios completos o historiales extensos sin truncar. Su orientacion a despliegue local encaja con estaciones de trabajo con GPU de consumo.
- **Agentes autonomos de varios pasos**: la reduccion de la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas disminuye el coste por tarea en pipelines agenticos con muchos ciclos de planificacion y ejecucion.
- **Analisis de documentacion tecnica extensa**: la ventana de 1M+ tokens permite procesar manuales, contratos o informes completos de una sola pasada, con busqueda y resumen dentro del mismo contexto sin recuperacion externa.
- **Comprension de imagenes y video en herramientas de soporte**: el codificador ViT-G/14 acepta capturas de pantalla, diagramas o fotogramas de video, util en diagnosticos tecnicos donde el usuario aporta evidencia visual.
- **Revision de codigo asistida en CI/CD**: integrado como servicio HTTP local (via `muse-inference`), puede consumir diffs y registros de compilacion large y emitir comentarios o parches sugeridos sin enviar codigo a la nube.
- **Servidores locales multiusuario**: el servidor HTTP de `muse-inference` soporta tool calling y multiples sesiones, adecuado para desplegar un asistente interno en una red corporativa con varias sesiones concurrentes.
- **Aplicaciones de escritorio y edge con cuantizacion**: las variantes INT4 (INT4w/INT8a) y NVFP4, con soporte de aceleracion en Apple M5+, GPUs NVIDIA pre-Blackwell y AMD/Intel, permiten ejecutar el modelo en portatiles y estaciones sin GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion proporcionada. La model card solo cuantifica la perdida de precision relativa de los esquemas cuantizados frente al modelo BF16: 1,3% de media para NVFP4 y 2,0% para INT4.

## Requisitos de hardware

- **VRAM para BF16**: el repositorio pesa 59,6 GB en safetensors BF16; se necesita del orden de 60-70 GB de memoria total para pesos mas cache KV y activaciones, lo que exige una GPU de 80 GB o multiples GPUs.
- **VRAM en cuantizacion**: los esquemas INT4 (INT4w/INT8a) y NVFP4 tienen un consumo de memoria similar segun el autor, y la model card los presenta como orientados a despliegue local en hardware de consumo; no se indica el tamaño de VRAM exacto requerido.
- **GPU recomendadas**: NVIDIA Blackwell para NVFP4 nativo; NVIDIA pre-Blackwell, AMD, Intel y Apple M5+ (aceleradores neuronales) para INT8/INT4 nativos.
- **GPU de consumo**: la model card afirma aceleracion de inferencia en hardware de consumo soportado mediante QAD y decodificacion especulativa, aunque no detalla que tarjetas concretas (RTX 4090, etc.) ni con que cuantizacion.
- **Runtimes**: `transformers`; motor propio `muse-inference` (PyTorch, ExecuTorch, Helion) con servidor HTTP local; formatos GGUF (`Q4_1` / `Q8_0`) para el codificador de percepcion. vLLM, TGI, llama.cpp y Ollama no aparecen como soportados en la informacion disponible, y la propia model card advierte que el soporte nativo en motores upstream aun no ha llegado.
- **Latencia y throughput**: no disponibles; se cita como ventaja la decodificacion especulativa con el drafter DFlash-2, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | 29,6B denso | 1M+ | Texto, imagen, video -> texto | Apache 2.0 | Se publica via collection de Meta; esta replica `zxver3/Muse-Glimmer-1.5-30B` (0 descargas, 0 likes) |
| Muse Glimmer 1.0 | 30B (arquitectura base) | No disponible | No disponible | No disponible en la informacion | Version anterior de la misma familia |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento ni de modelos terceros con los que comparar dentro de la informacion proporcionada.

## Limitaciones y advertencias

- **Alucinacion**: como cualquier modelo generativo, puede producir contenido falso; no se documentan tasas de alucinacion ni evaluaciones especificas.
- **Sesgos**: los datos de entrenamiento provienen de contenido publico, de terceros y de productos de Meta; no se publican analisis de sesgos.
- **Idiomas**: la model card no enumera los idiomas soportados, por lo que el rendimiento multilingue no esta garantizado.
- **Soporte en motores**: la guia de inicio de la model card indica que el soporte nativo de Muse Glimmer 1.5 en motores upstream es temporalmente inexistente y requiere la guia `GETTING_STARTED.md` y el motor `muse-inference`.
- **Repositorio replica**: la ficha corresponde a `zxver3/Muse-Glimmer-1.5-30B`, con 0 descargas y 0 likes, creado el 2026-12-29; la model card apunta a los repositorios oficiales de Meta (`meta-models/Muse-Glimmer-1.5-30B`). Para uso en produccion conviene verificar procedencia e integridad frente al repositorio oficial.
- **Formato de cuantizacion y calidad**: las variantes cuantizadas pierden entre un 1,3% y un 2,0% de precision media segun el autor; los resultados reales dependen del runtime y del hardware.
- **Contexto largo**: aunque se soporta 1M+ tokens, el rendimiento efectivo en ventanas muy largas no esta cuantificado en la informacion proporcionada.
- **Licencia**: Apache 2.0 permite uso comercial, con las obligaciones habituales de aviso de cambios y conservacion de la licencia; no se indican restricciones adicionales, aunque habria que verificar el aviso completo del repositorio oficial.

## Enlaces

- Repositorio analizado: https://huggingface.co/zxver3/Muse-Glimmer-1.5-30B
- Coleccion oficial: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Repositorio oficial de Meta (referenciado en la model card): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor de inferencia `muse-inference`: https://github.com/meta-models/muse-inference
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper referenciado sobre KV cache sin escala global: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Entrada de NVIDIA sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
