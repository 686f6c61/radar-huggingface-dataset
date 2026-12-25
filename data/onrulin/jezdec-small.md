# Onrulin/Jezdec-small

## Resumen

Jezdec Small es un modelo de lenguaje de 89,9 millones de parametros desarrollado por Onrulin, entrenado desde cero en hardware de consumo (RTX 5060 y RTX 4070 SUPER) con enfoque principal en checo y soporte secundario de ingles. Se trata de un proyecto de demostracion de que es viable entrenar un LLM pequeno en equipos domesticos, con seis versiones internas previas y una version final (v6) publicada el 1 de diciembre de 2026.

El modelo emplea una arquitectura Llama estandar (`LlamaForCausalLM`) con 14 capas, dimension de modelo 640, 10 cabezas de atencion y FFN SwiGLU de 1728 unidades. Su ventana de contexto maxima es de 8192 tokens, aunque el autor advierte que el ajuste fino (SFT) y el DPO se realizaron sobre conversaciones cortas, por lo que el rendimiento en textos largos es inferior.

Su relevancia radica en su caracter de experimento reproducible y abierto (licencia Apache 2.0), util como punto de partida para investigadores que quieran estudiar el entrenamiento de LLMs pequenos en checo o replicar el pipeline en GPU de consumo. No obstante, el propio autor lo describe como un modelo orientado a la lectura de texto checo y la conversacion basica, con fiabilidad limitada para tareas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`) |
| Parametros totales | 89.884.800 (89,9M) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en F32; el autor no documenta GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | checo (principal), ingles (secundario) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (F32, aproximadamente 360 MB) |
| Capas | 14 |
| Dimension (d_model) | 640 |
| Cabezas de atencion | 10 |
| FFN | 1728 (SwiGLU) |
| Vocabulario | 32.000 tokens |

## Arquitectura y entrenamiento

Arquitectura transformer causal tipo Llama densa, sin mezcla de expertos. Cuenta con 14 bloques, ancho de 640, 10 cabezas de atencion y una capa feed-forward con activacion SwiGLU de 1728 unidades; el vocabulario es de 32.000 tokens. El contexto declarado es de 8192 tokens.

El pretraining se realizo exclusivamente sobre contenido con licencia y textos propios del autor, en una proporcion aproximada de 70 % checo y 30 % ingles. Las fuentes citadas incluyen FineWeb2-HQ (checo), FineMath, FineWeb-Edu (ingles), Project Gutenberg, Wikilibros checos, wikis de Fandom, Wikipedia en checo, ingles y Simple English, Wikitextos checos, obras libres checas, MLP wiki, Umamusume Wiki y SCP Wiki. El ajuste fino (SFT) consta de 25.689 lineas, de las cuales 22.004 (86 %) fueron generadas por Gemma 4 12B de Unsloth; el DPO consta de 3.918 lineas, 2.662 (68 %) procedentes del mismo modelo. El autor aplico topes por fuente en DPO (800 + 500 pares para conversaciones entre Gemma y Jezdec; 150 para el resto de fuentes) para evitar desequilibrios. Los pesos completos se publican en F32 sin cuantizar.

## Capacidades

- Lectura y respuesta en checo como tarea principal.
- Conversacion basica en checo y, ocasionalmente, en ingles.
- Aritmetica y redaccion de relatos breves, con fiabilidad baja.
- Generacion de texto libre y continuacion de contextos.
- Adaptacion a plantillas conversacionales tipo chat mediante `apply_chat_template`.
- No documenta soporte de tool calling, function calling, razonamiento multi-paso ni capacidades de vision o audio.
- No dispone de modo thinking ni de etiquetas think; el autor no menciona ninguna de estas caracteristicas.

## Casos de uso

- Investigacion y docencia en checo: util como modelo de referencia pequeno para estudiar tokenizacion, entrenamiento desde cero y comportamiento de LLMs en idiomas con menos recursos, gracias a su licencia Apache 2.0 y pesos abiertos.
- Pruebas de pipelines de entrenamiento en hardware de consumo: sirve para validar scripts de SFT, DPO y evaluacion en una RTX 5060 o 4070 SUPER, replicando el flujo del autor.
- Clasificacion o etiquetado ligero de texto checo: con prompts cortos permite tareas de extraccion y resumen sencillo, aunque la fiabilidad factual es limitada.
- Generacion de texto ludico: creacion de relatos cortos o dialogos de ficcion en checo a partir de prompts breves, aprovechando su entrenamiento en wikis y ficcion (Fandom, SCP, Umamusume).
- Conversacion basica offline en checo: integrado via `transformers` en un servicio local, puede gestionar interacciones cortas de pocos turnos con plantilla de chat.
- Evaluacion comparativa de cuantizacion y decodificacion: al ser F32 y pequeno, es adecuado como banco de pruebas para medir latencia, bucle y calidad bajo distintas estrategias de muestreo (el autor recomienda temperatura 0.7, top-k 40, top-p 0.95 y repetition penalty 1.1).
- Baseline para futuras versiones: referencia para medir mejoras en Jezdec Medium 180M y en la futura v1.1 anunciada por el autor.

## Benchmarks y rendimiento

| Test | Version | Resultado |
|---|---|---|
| Precision de hechos (base, antes de SFT y DPO) | base | 12/16 |
| Bits por caracter, checo (menor es mejor) | base | 1,162 |
| SQAD, comprension lectora (coincidencia de contenido, 300 preguntas) | final (v6) | 40,3 % (v5: 34,0 %) |
| Bucle de respuesta (temperatura 0.7, 198 preguntas) | final (v6) | 1,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F32: aproximadamente 350-400 MB solo para pesos, mas margen para el contexto y las estructuras de atencion; cabe holgadamente en cualquier GPU con 1 GB de VRAM.
- GPU recomendadas: RTX 5060 y RTX 4070 SUPER (las empleadas por el autor en entrenamiento); cualquier GPU moderna con al menos 1 GB (GTX 1060 en adelante) es suficiente para inferencia.
- Cabe en GPU de consumo sin cuantizacion.
- Opciones de despliegue: `transformers` es la via documentada por el autor; el tag `text-generation-inference` y la compatibilidad con endpoints sugieren soporte en TGI; no se documentan pesos GGUF ni Ollama, aunque podrian generarse.
- Latencia y throughput: no disponibles; por el tamano (89,9M parametros) se espera una inferencia en CPU en el orden de decenas de tokens por segundo, pero el dato no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Jezdec Small | 89,9M | 8192 tokens | checo, ingles | Apache 2.0 | Hugging Face | F32 safetensors; creado en 2026 |
| Qwen2.5-0.5B | 0,5B | 32.768 tokens | multilingue | Apache 2.0 | Hugging Face | Mayor tamano y contexto; sin enfoque especifico en checo |
| Gemma 2 2B | 2,6B | 8192 tokens | multilingue | Gemma Terms | Hugging Face | Mucho mayor tamano; uso comercial con restricciones |
| SmolLM2-135M | 135M | 8192 tokens | ingles | Apache 2.0 | Hugging Face | Referente en LLM pequenos; no entrenado en checo |

Los tres modelos comparativos son ampliamente conocidos, pero no se han publicado en la informacion disponible evaluaciones side-by-side con Jezdec Small.

## Limitaciones y advertencias

- Riesgo alto de alucinacion: el propio autor advierte que el modelo inventa informacion con apariencia de veracidad y no debe emplearse como fuente de hechos.
- No rechaza de forma fiable peticiones inapropiadas; no ha recibido alineamiento de seguridad documentado.
- Ventana de contexto amplia (8192 tokens) pero SFT y DPO entrenados en conversaciones cortas: se recomienda no superar contextos largos en produccion.
- Ingles como idioma secundario; calidad inferior al checo.
- Tendencia a bucles en generacion: el autor recomienda usar `repetition_penalty` 1.1 y probar varias regeneraciones; a temperatura 0.7 el bucle documentado es del 1,0 %.
- Tamano muy reducido: no apto para tareas complejas de razonamiento, codigo de produccion ni matematicas avanzadas.
- Licencia Apache 2.0: uso comercial permitido con atribucion; los datos de pretraining proceden de fuentes con licencias heterogeneas (CC BY-SA en wikis, ODC-By 1.0 con condiciones de Common Crawl en FineWeb/FineMath), lo que conviene revisar si se redistribuye el modelo.
- Los datos de SFT y DPO provienen en su mayoria (86 % y 68 %) de Gemma 4 12B, sujeto a sus propios terminos.
- Modelo experimental con 0 descargas y 0 likes en el momento de la redaccion: soporte comunitario y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Onrulin/Jezdec-small
- Dataset FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Umamusume Wiki: https://umamusu.wiki
- SCP Wiki: https://scp-wiki.wikidot.com
