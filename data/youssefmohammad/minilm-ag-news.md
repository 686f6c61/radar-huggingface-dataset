# youssefmohammad/minilm-ag-news

## Resumen

`minilm-ag-news` es un clasificador de temas de noticias en ingles obtenido por ajuste fino de `sentence-transformers/all-MiniLM-L6-v2` (22,7 millones de parametros) sobre 20.000 articulos del corpus AG News. Asigna cada texto breve a una de cuatro categorias: World, Sports, Business o Sci/Tech. Lo publica el usuario de Hugging Face youssefmohammad bajo licencia MIT.

El modelo resuelve una tarea acotada de clasificacion multietiqueta de un solo nivel, con una ventana de 128 tokens, y su interes practico es la eficiencia: el autor lo entreno en 55 minutos sobre la CPU de un portatil y distribuye una version cuantizada en int8 de 23 MB que clasifica un texto en 5,3 ms de mediana en un Ryzen 7 4750U. Declara un 92,25% de exactitud en el conjunto de test de AG News.

Es relevante para quienes necesitan un clasificador de topicos de noticias ligero, desplegable en CPU o en el navegador, con alternativas de ejecucion en PyTorch y en ONNX Runtime sin dependencia de PyTorch. Conviene tener presente que el corpus de entrenamiento tiene unos 20 anos y que el rendimiento cae sobre noticias recientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM, derivado de all-MiniLM-L6-v2) con cabeza de clasificacion de secuencia |
| Parametros totales | 22.714.756 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | int8 (`onnx/model_quantized.onnx`); pesos completos en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (modelo); el modelo base es Apache 2.0 |
| Formato de pesos | safetensors, ONNX (incluida variante cuantizada int8), compatible con transformers y text-embeddings-inference |

Datos adicionales: pipeline `text-classification`, tamano del repositorio 0,1 GB, 4 etiquetas (World, Sports, Business, Sci/Tech), descargas y likes registrados en el Hub: 0 en ambos casos en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura es la de `all-MiniLM-L6-v2`: un encoder Transformer tipo BERT destilado y compactado a 6 capas y dimension oculta 384, con 22,7 millones de parametros, al que se anade una cabeza lineal de clasificacion sobre el token de agregacion de secuencia. El modelo procesa hasta 128 tokens por entrada.

El ajuste fino se realizo sobre 20.000 articulos del split de entrenamiento de AG News (5.000 por cada una de las cuatro categorias), con reparacion de escapes HTML danados. Se uso AdamW con tasa de aprendizaje 1e-4, calentamiento lineal con decaimiento posterior, tamano de lote 32, 2 epocas y semilla 0. Tanto el numero de epocas como la eleccion del modelo int8 se decidieron sobre 2.000 articulos adicionales del entrenamiento reservados para validacion. No se documenta uso de RLHF, DPO ni datos sinteticos. El autor indica que probo tres conjuntos de entrenamiento mayores o mas recientes y ninguno supero la regla de aceptacion fijada de antemano.

## Capacidades

- Clasificacion de texto breve en cuatro topicos de noticias: World, Sports, Business y Sci/Tech.
- Inferencia en CPU con PyTorch (15,4 ms por texto en el hardware de referencia) y con ONNX Runtime en int8 (5,3 ms).
- Ejecucion sin PyTorch mediante `onnxruntime`, `tokenizers` y `huggingface_hub`.
- Compatibilidad con la API `pipeline("text-classification")` de transformers y con text-embeddings-inference y endpoints compatibles.
- Capacidad de calibrar la confianza dividiendo los logits por 1,22 antes de la softmax, documentada por el autor (no aplicada por el pipeline por defecto).
- No soporta tool calling, ni razonamiento multi-paso, ni agentes, ni vision, ni audio, ni modo de pensamiento.

## Casos de uso

- Enrutado de noticias en un agregador: clasificar titulares y entradillas en las cuatro categorias para decidir seccion o cola de moderacion, con 128 tokens suficientes para titulo y primer parrafo.
- Etiquetado masivo de archivos historicos: procesar lotes de titulares en CPU a 5,3 ms por elemento con la version int8 permite anotar cientos de miles de registros sin GPU.
- Filtrado previo en pipelines de extraccion: separar noticias de negocio frente a ciencia y tecnologia antes de aplicar modelos mas grandes y costosos, reduciendo el volumen a procesar.
- Clasificacion en el borde o en el navegador: el modelo int8 de 23 MB cabe en paginas web y dispositivos sin acelerador (el autor publica una demo que se ejecuta en el dispositivo y muestra que palabras motivaron la respuesta).
- Analisis de tendencias por sector: contar articulos por topico y dia en fuentes en ingles para construir series temporales de cobertura de negocios, deportes o tecnologia.
- Prototipado academico y comparacion de baselines: el autor incluye un baseline de TF-IDF con regresion logistica (89,50% de exactitud, 5,7 MB, 0,6 ms) que sirve como referencia de coste frente a rendimiento.
- Control de calidad de feeds: detectar articulos mal etiquetados por proveedores externos comparando la etiqueta declarada con la predicha.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (exactitud y Macro-F1 sobre el test de AG News, 7.600 articulos, no verificados por tercera parte):

| Metrica | Valor | Verificado |
|---|---|---|
| Accuracy (AG News test) | 0,9225 | No |
| Macro-F1 (AG News test) | 0,922 | No |

Comparativa de coste y rendimiento publicada por el autor en la model card:

| Modelo | Accuracy | Tamano | Tiempo mediano |
|---|---|---|---|
| TF-IDF + regresion logistica (mismos datos de entrenamiento) | 89,50% | 5,7 MB | 0,6 ms |
| Este modelo, PyTorch | 92,25% | 90,9 MB | 15,4 ms |
| Este modelo, `onnx/model_quantized.onnx` | 92,18% | 23,0 MB | 5,3 ms |

Tiempos medidos para un texto en un AMD Ryzen 7 4750U con 8 hilos. Evaluacion adicional sobre Wikinews con el modelo int8:

| Textos | Accuracy |
|---|---|
| 260 articulos de 2018 a 2026, titular + primera frase | 84,2% (intervalo del 95%: 79 a 89%) |
| Los mismos articulos, solo titular | 81,8% (77 a 87%) |
| 240 titulares adicionales de 2011 a 2025 | 89,2% (85 a 93%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el entrenamiento y la inferencia documentados se ejecutaron en CPU. El peso en PyTorch es de 90,9 MB y en int8 de 23,0 MB, por lo que cualquier GPU de consumo puede alojarlo.
- GPU recomendadas: ninguna en particular; el modelo entra holgadamente en cualquier consumer GPU (incluso integrada) y en servidores como A100 o H100 sin aprovechamiento significativo de su capacidad.
- Cabe en consumer GPU: si, en todas; tambien funciona sin GPU.
- Opciones de despliegue: transformers `pipeline`, ONNX Runtime (sin PyTorch), text-embeddings-inference y endpoints compatibles del Hub. No se documenta compatibilidad con vLLM, llama.cpp ni Ollama (son formatos y motores orientados a modelos generativos).
- Latencia y throughput: 15,4 ms por texto con PyTorch y 5,3 ms con la version int8 en un Ryzen 7 4750U de 8 hilos, segun el autor. No se publica throughput por lote.
- Entrenamiento: 20.000 articulos en 55 minutos sobre la CPU de un portatil, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minilm-ag-news (este modelo) | 22,7 M | 128 tokens | 92,25% | MIT | Hugging Face, ONNX int8 |
| TF-IDF + regresion logistica (baseline del autor) | no aplica | sin limite practico | 89,50% | no disponible en la informacion | Incluido en el proyecto del autor |
| all-MiniLM-L6-v2 (modelo base) | 22,7 M | 128 tokens | no disponible (no es un clasificador de topicos) | Apache 2.0 | Hugging Face |
| Otras alternativas de clasificacion de topicos en AG News | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de terceros sobre otros clasificadores de AG News, por lo que la comparativa se limita al baseline del propio autor y al modelo base.

## Limitaciones y advertencias

- AG News tiene unos 20 anos: nombres propios, empresas y tecnologias posteriores pueden confundir al modelo y degradar la precision sobre noticias actuales (84,2% en el subconjunto de Wikinews de 2018 a 2026).
- Siempre elige una de las cuatro categorias, incluso si el texto no es una noticia o no esta en ingles, y puede mostrar una confianza muy alta en esos casos. La comprobacion adicional que el autor describe (avisos sobre 42 de 48 textos ajenos) vive en su proyecto de GitHub, no en los ficheros del repositorio.
- Exceso de confianza calibrada: los logits deben dividirse por 1,22 antes de la softmax para reducir la brecha media entre confianza y exactitud de 3,3 a 1,9 puntos en AG News. El `pipeline` de transformers no aplica esta correccion.
- Confusion entre Business y Sci/Tech: segun el autor, casi la mitad de los errores corresponden a esta pareja.
- Limite estricto de 128 tokens: hay que truncar los textos mas largos, como hacen los ejemplos de la model card.
- Licencia del modelo MIT, pero el modelo base es Apache 2.0 y AG News se recopilo con fines de investigacion y otros usos no comerciales: hay que revisar la pagina del corpus antes de un uso comercial.
- No debe usarse para decisiones sobre personas ni para juzgar si una noticia es verdadera.
- El modelo solo cubre ingles.
- Los resultados del model-index figuran como no verificados y proceden de una unica evaluacion del autor.

## Enlaces

- https://huggingface.co/youssefmohammad/minilm-ag-news
- https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- https://youssefmohammedex-code.github.io/cpu-text-classifier/ (demo en el navegador)
- https://github.com/youssefmohammedex-code/cpu-text-classifier (codigo, experimentos y resultados completos)
- http://groups.di.unipi.it/~gulli/AG_corpus_of_news_articles.html (pagina del corpus AG News)
