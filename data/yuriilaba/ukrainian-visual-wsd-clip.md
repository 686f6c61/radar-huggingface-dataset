# yuriilaba/ukrainian-visual-wsd-clip

## Resumen

Ukrainian Visual-WSD CLIP es un checkpoint de fine-tuning del modelo CLIP ViT-B/32 con codificador de texto XLM-R base (`laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k`) desarrollado por yuriilaba para desambiguacion visual del sentido de palabras (visual word sense disambiguation, WSD) en ucraniano. Dado un termino ambiguo y una frase de contexto breve, el modelo ordena imagenes candidatas segun lo bien que representan el sentido pretendido. Resuelve un problema especifico: distinguir el sentido correcto de una palabra polisemica en un escenario multimodal cuando el texto por si solo es insuficiente.

El checkpoint corresponde a la reproduccion con semilla 42 y epoca 5 del experimento de fine-tuning SenseWiki-UA + RA-Wiki-UA presentado en CoNLL 2026. El backbone combina un vision transformer ViT-B/32 con un transformer de texto XLM-R base; el repo ocupa 1,5 GB en safetensors y se distribuye via `open_clip`. Es relevante ahora porque publica una evaluacion reproducible con cinco semillas y una mejora documentada frente al backbone preentrenado en un benchmark ucraniano de 381 consultas.

No es un modelo generativo: es un modelo de embeddings y similitud texto-imagen. Su utilidad depende de integrarlo en pipelines de recuperacion o ranking, no de generar respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (dual encoder): ViT-B/32 como codificador visual + XLM-R base como codificador de texto con cabezas de proyeccion |
| Parametros totales | No disponible de forma explicita; el backbone de referencia es CLIP ViT-B/32 + XLM-R base y el repo pesa 1,5 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; heredada del limite de 512 tokens de XLM-R base (no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `open_clip`) |

## Arquitectura y entrenamiento

El modelo parte de `laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k`, un CLIP con encoder de imagen ViT-B/32 y encoder de texto XLM-R base. El fine-tuning se realizo con 26.165 pares de entrenamiento de SenseWiki-UA (definiciones de diccionario) y 38.161 pares originales de RA-Wiki-UA con leyendas generadas. Se entrenaron los 12 bloques del transformer de texto y las cabezas de proyeccion, lo que representa el 23,56 % de los parametros; los bloques del encoder visual no aparecen como entrenables en la informacion disponible.

El entrenamiento duro cinco epocas, con tamano de lote 512 y optimizador AdamW a una tasa de aprendizaje de 1e-5. Se libera la repeticion con semilla 42 y epoca 5. El codigo de entrenamiento esta publico en el repositorio de GitHub del autor. No aparece informacion sobre RLHF, DPO u otros ajustes de alineacion, algo esperable en un modelo de embeddings.

## Capacidades

- Recuperacion y ranking texto-imagen: puntua imagenes candidatas por similitud coseno con una frase de texto ucraniana.
- Desambiguacion visual del sentido de palabras (visual WSD): ordena candidatas segun el sentido pretendido de una palabra polisemica.
- Representaciones multimodales de imagen y de texto por separado, utiles para busqueda visual y similitud.
- Evaluacion reproductible en el benchmark ucraniano Visual-WSD de 381 consultas.
- No soporta generacion de texto, tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo.
- Capacidades multilingues: no documentadas; la model card declara solo ucraniano (`uk`).

## Casos de uso

- Desambiguacion visual del sentido en aplicaciones lexicograficas: dado un termino polisemico y una frase de contexto, el modelo ordena imagenes candidatas para seleccionar la que representa el sentido correcto; es exactamente el escenario para el que se entreno.
- Construccion o validacion de diccionarios ilustrados: para cada acepcion de una palabra ucraniana, se puntuan posibles ilustraciones y se elige la de mayor similitud; reduce el trabajo manual de seleccion editorial.
- Ensamblaje de bancos de datos de evaluacion visual WSD: el modelo genera rankings de referencia sobre conjuntos de candidatos para comparar sistemas o detectar consultas ambiguas.
- Busqueda de imagenes por texto en ucraniano: se codifican frases o consultas cortas y se recuperan las imagenes mas afines de un indice previamente vectorizado con `encode_image`.
- Moderacion y filtrado de recursos multimedia por contexto linguistico: se puntuan imagenes candidatas frente a una frase de contexto para filtros de pertinencia en pipelines de contenido.
- Investigacion academica en vision-lenguaje para lenguas de baja y media carga de recursos: sirve como linea base reproducible (semilla y epoca documentadas) para comparar tecnicas de fine-tuning en ucraniano.
- Seleccion de arte o ilustracion en flujos editoriales: dado un contexto breve y una coleccion de imagenes, se obtienen los primeros candidatos por `HIT@1` para revision humana.

## Benchmarks y rendimiento

Evaluacion en el benchmark ucraniano Visual-WSD de 381 consultas. Las cinco repeticiones se puntuaron en la epoca 5; la desviacion estandar es la desviacion muestral entre semillas.

| Modelo o repeticion | HIT@1 | MRR |
|---|---:|---:|
| Backbone preentrenado | 37,01 % (141/381) | 54,29 % |
| Checkpoint liberado (semilla 42) | 42,78 % (163/381) | 58,26 % |
| Semilla 43 | 43,04 % (164/381) | 58,40 % |
| Semilla 44 | 42,52 % (162/381) | 58,22 % |
| Semilla 45 | 42,78 % (163/381) | 58,42 % |
| Semilla 46 | 42,78 % (163/381) | 58,28 % |
| Media de cinco semillas ± SD | 42,78 % ± 0,19 pp | 58,32 % ± 0,09 pp |

La mejora frente al backbone preentrenado es de +5,77 puntos porcentuales en HIT@1 y +3,97 puntos en MRR, con variacion entre semillas inferior a 0,2 puntos porcentuales. No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un modelo CLIP con ViT-B/32 y XLM-R base en precision fp16 ocupa del orden de 1 GB de pesos; el repo en disco pesa 1,5 GB.
- GPU recomendadas: no se especifican en la model card. El ejemplo de uso admite CPU o CUDA; por tamano cabe en GPU consumer (por ejemplo, RTX 4090, RTX 3090 o cualquier GPU con >= 4 GB de VRAM), aunque no hay datos de throughput publicados.
- Opciones de despliegue: `open_clip_torch==3.2.0` y `transformers==4.51.3`, segun el ejemplo de la model card, con carga via `hf-hub:yuriilaba/ukrainian-visual-wsd-clip`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos generativos).
- Latencia y throughput: no disponibles.
- Nota de uso: las imagenes candidatas deben pasarse como archivos locales y convertirse a RGB antes del preprocesado; el ejemplo usa `torch.inference_mode()` y similitud coseno sobre vectores normalizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLIP ViT-B/32 XLM-R base (laion, backbone preentrenado) | No disponible explicitamente | No disponible | 37,01 % HIT@1 / 54,29 % MRR en el benchmark ucraniano Visual-WSD | No disponible en esta informacion | Hugging Face (`laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k`) |
| Ukrainian Visual-WSD CLIP (este modelo) | No disponible explicitamente | No disponible | 42,78 % HIT@1 / 58,26 % MRR | No disponible | Hugging Face |
| Otros modelos CLIP especializados en WSD en ucraniano | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de comparacion directa con su backbone preentrenado, que es el mismo backbone en estado original. No hay informacion en la fuente sobre modelos equivalentes de otros autores para la misma tarea.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial es permitido; hay que contactar con el autor o revisar el repositorio antes de desplegar en produccion.
- Solo ucraniano: la model card declara unicamente `uk`; no hay soporte multilingue documentado pese a que el backbone usa XLM-R.
- No es generativo: no responde preguntas ni produce texto; solo genera embeddings y puntuaciones de similitud. Usarlo para generacion seria un error de aplicacion.
- Riesgo de sesgo: hereda los sesgos de los corpus `laion5B` y de las leyendas generadas de RA-Wiki-UA; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en la forma de recuperaciones incorrectas cuando la frase de contexto o las imagenes candidatas son ambiguas; el HIT@1 es del 42,78 %, es decir, mas de la mitad de las consultas del benchmark no aciertan en primer lugar.
- Entrenamiento parcial: solo se entrenaron los 12 bloques de texto y las cabezas de proyeccion (23,56 % de parametros); el encoder visual conserva los pesos de LAION, lo que puede limitar la adaptacion a contenido visual especificamente ucraniano.
- Reproduccion: el resultado depende de la semilla; se publica la semilla 42, con variacion entre semillas de 0,19 pp en HIT@1.
- Dependencias fijadas: `open_clip_torch==3.2.0` y `transformers==4.51.3`; versiones distintas pueden causar incompatibilidades.
- Contexto corto probable: al heredar XLM-R base, las frases de contexto deben ser breves (limite de 512 tokens no confirmado en la fuente).
- Estadisticas de adopcion bajas: 146 descargas y 0 likes en el momento de la consulta; no es un modelo ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuriilaba/ukrainian-visual-wsd-clip
- Codigo de entrenamiento: https://github.com/YuriiLaba/ukrainian-visual-wsd
- Articulo (CoNLL 2026): https://aclanthology.org/2026.conll-main.29/
- DOI del articulo: https://doi.org/10.18653/v1/2026.conll-main.29
- Dataset SenseWiki-UA: https://huggingface.co/datasets/yuriilaba/sensewiki-ua
- Dataset RA-Wiki-UA: https://huggingface.co/datasets/yuriilaba/ra-wiki-ua
- Backbone base: https://huggingface.co/laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k
