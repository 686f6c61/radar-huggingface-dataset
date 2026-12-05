# syedtaha22/urdu-english-words2sentence-19m

## Resumen

urdu-english-words2sentence-19m es un modelo de generacion de texto de tipo decoder-only transformer con 18,8 millones de parametros, desarrollado por el usuario syedtaha22 y publicado en Hugging Face. Su tarea es concreta: recibe entre una y cuatro palabras clave en urdu (posiblemente mezcladas con ingles, code-mixing) y genera una frase en urdu con sentido completo, seguida de su traduccion al ingles. Un unico conjunto de pesos produce ambas lenguas, lo que lo convierte en una herramienta compacta para generacion bilingue controlada por palabras clave.

El modelo es una extension de urdu-words2sentence-17m, del que hereda los pesos preentrenados en 280 millones de tokens de texto urdu y el ajuste fino sobre pares de palabras clave y frases. La novedad principal es la incorporacion de una cabeza de salida separada para el ingles, junto con un vocabulario dual (8000 piezas urdu y 2000 piezas inglesas) que permite escribir la frase inglesa equivalente sin perder calidad en urdu.

Es relevante por su tamano minimo (75 MB en float32, 22,8 MB en ONNX int8), su capacidad de ejecutarse en navegador mediante ONNX Runtime Web y su licencia Apache 2.0, que facilita su integracion en productos de accesibilidad, aprendizaje de idiomas o prototipado rapido de sistemas de generacion de frases. Su contexto es muy limitado (128 tokens), coherente con la tarea acotada que resuelve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer, pre-norm, RMSNorm, SwiGLU, posiciones aprendidas, cabeza de salida atada para urdu y cabeza separada para ingles |
| Parametros totales | 18.819.456 (14.930.304 fuera de los embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | float32 (75 MB) y ONNX int8 (22,8 MB) |
| Idiomas soportados | urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (int8 para navegador) |

Otros datos tecnicos: 8 capas, anchura 384, 6 cabezas de atencion. Vocabulario de 10.000 piezas: 8000 piezas urdu (SentencePiece, `tokenizer.model`) y 2000 piezas inglesas (`english_tokenizer.model`), que ocupan los ids 8000 a 9999 mediante `english_token_offset`. El token `<sep>` separa las palabras clave de la frase, y `marker_token_id` (la pieza BOS inglesa) separa la frase urdu de la inglesa.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con normalizacion previa, RMSNorm, activacion SwiGLU y posiciones aprendidas. La innovacion estructural es el uso de dos cabezas de salida: la matriz de embeddings urdu se reutiliza como matriz de salida atada para las piezas urdu y el token de fin, mientras que las piezas inglesas emplean una matriz separada `english_head.weight`. El vocabulario se divide en dos tokenizadores SentencePiece independientes (8000 piezas urdu y 2000 inglesas), lo que permite controlar por separado la generacion en cada idioma.

El entrenamiento parte de los pesos de urdu-words2sentence-17m, preentrenado en 280 millones de tokens de urdu y ajustado en pares de palabras clave y frases. Sobre esa base se realizo un ajuste fino de 12 epocas sobre 20.929 tripletas de palabras clave, frase urdu y frase inglesa, con learning rate 1e-3, dropout 0,2 y semilla 1. Durante el ajuste, el learning rate de los bloques del transformer es 0,1 veces el de las partes inglesas (filas del embedding ingles y matriz de salida inglesa), y las filas del embedding urdu permanecen congeladas para preservar la calidad del modelo original. Se conservo el checkpoint con la menor media de perdida de validacion en urdu e ingles (1,963 y 1,101). Las frases inglesas de entrenamiento fueron generadas por `gemma4:e4b` a partir de las frases urdu (19.423 de 19.479 frases distintas); el modelo no invoca a `gemma4:e4b` en inferencia. La decodificacion combina beam search de 5 haces para el urdu (con `length_alpha` 0,7 y parada en el marcador) y generacion greedy para el ingles.

## Capacidades

- Generacion de frases en urdu a partir de una a cuatro palabras clave, con beam search de 5 haces.
- Traduccion al ingles de la frase urdu generada, mediante cabeza de salida separada y decodificacion greedy.
- Manejo de entradas code-mixed (palabras clave en urdu e ingles mezcladas), con 32 de los 125 casos de evaluacion de este tipo.
- Generacion bilingue con un unico conjunto de pesos y un unico paso de inferencia por frase.
- Ejecucion en navegador mediante ONNX Runtime Web con pesos int8 y cache KV por haz (`beam_idx`, `past_k_*`, `past_v_*`).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; la tarea esta acotada a la generacion de frases a partir de palabras clave.

## Casos de uso

- Aprendizaje de idiomas: el alumno introduce palabras clave en urdu y obtiene una frase completa en urdu y su equivalente en ingles, lo que sirve como ejercicio de construccion de oraciones con retroalimentacion inmediata y bajo coste computacional.
- Accesibilidad y comunicacion aumentativa (AAC): el modelo esta etiquetado con `aac`; un usuario que solo puede seleccionar palabras clave puede generar frases completas en urdu e ingles, con latencia mediana de 39 ms en el beam search y el ingles.
- Prototipado de traduccion asistida por palabras clave: para pares urdu-ingles, permite construir rapidamente un borrador de frase que luego se revisa, adecuado por su tamano (75 MB) para entornos con recursos limitados.
- Herramientas educativas en navegador: gracias al grafo ONNX int8 (22,8 MB) y a los tokenizadores en JSON, se puede desplegar la generacion en el cliente sin servidor, con tiempos de 70 a 83 ms por peticion en WebAssembly sobre un portatil.
- Generacion de datos sinteticos bilingues: util para aumentar corpus paralelos urdu-ingles de dominio acotado a partir de listas de palabras clave, con la advertencia de que las frases deben revisarse.
- Demostraciones y pruebas de concepto de code-mixing: permite ilustrar como un modelo pequeno maneja entradas mezcladas urdu-ingles (exact match at 3 de 0,531 en casos code-mixed) en articulos, cursos o talleres.
- Integracion en aplicaciones moviles o edge: el modelo cabe en dispositivos de gama baja y puede ejecutarse sin GPU, lo que facilita su inclusion en apps de vocabulario o de practica de frases.

## Benchmarks y rendimiento

La evaluacion se realizo sobre 125 selecciones de palabras clave reservadas (93 en urdu, 32 code-mixed), con beam search de 5 haces y las tres mejores frases. La comparacion del ingles se hace entre la frase inglesa de la mejor frase urdu y las referencias.

| Metrica | Semilla 1 (este modelo) | Media de semillas 0 a 3 |
|---|---|---|
| Exact match urdu at 1 | 0,360 | no disponible |
| Exact match urdu at 3 | 0,736 | 0,730 (sd 0,014) |
| Casos urdu, exact match at 3 | 0,806 | 0,801 |
| Casos code-mixed, exact match at 3 | 0,531 | 0,523 |
| Exact match ingles | 0,504 | 0,504 |
| F1 de palabra ingles | 0,788 | 0,772 |
| Latencia mediana (beam search + ingles) | 39 ms | no disponible |

Referencias comparativas incluidas en la model card: el modelo solo-urdu urdu-words2sentence-17m alcanza exact match at 3 de 0,728; `gemma4:e4b`, para la frase inglesa de la referencia urdu, alcanza exact match 0,520 y F1 de palabra 0,795 con latencia mediana de 589 ms. En navegador, el grafo ONNX int8 alcanza exact match at 3 de 0,736 y tarda entre 70 y 83 ms por peticion en WebAssembly; el grafo float32 produjo los mismos candidatos que el modelo PyTorch en 250 peticiones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (pesos de 75 MB mas cache KV de 8 capas, 6 cabezas, contexto 128); en ONNX int8, aproximadamente 23 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Cabe en GTX 1650, RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer y en CPU: el modelo esta disenado para ejecutarse en portatiles y navegadores.
- Opciones de despliegue: PyTorch con `modeling.py`, `joint.py` y `generation.py`; ONNX Runtime Web para navegador; el formato safetensors permite cargarlo con `safetensors.torch.load_file`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: mediana de 39 ms para beam search mas generacion inglesa en la evaluacion; 70 a 83 ms por peticion en WebAssembly con int8 sobre un procesador de portatil (dos ejecuciones). No se publican datos de throughput por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| urdu-english-words2sentence-19m | 18,8 M | 128 | ur, en | Apache 2.0 | Genera urdu e ingles; exact match at 3 de 0,736; 39 ms |
| urdu-words2sentence-17m | 17 M (aprox.) | no disponible | ur | no disponible | Solo urdu; exact match at 3 de 0,728; modelo base |
| gemma4:e4b | no disponible | no disponible | multilingue | no disponible | Usado como referencia para el ingles; exact match 0,520 y F1 0,795; 589 ms |

No se dispone de datos de otros modelos comparables de generacion de frases a partir de palabras clave en urdu en la informacion proporcionada.

## Limitaciones y advertencias

- Las frases generadas deben leerse y revisarse antes de usarse; la model card lo indica explicitamente.
- El modelo puede omitir alguna palabra clave o anadir palabras que no estaban en la entrada.
- El contexto esta limitado a 128 tokens, suficiente para la tarea pero insuficiente para dialogos o documentos largos.
- La cobertura linguistica se restringe a urdu e ingles; no hay soporte para otras lenguas.
- El exact match en casos code-mixed es notablemente inferior (0,531 at 3) que en casos urdu (0,806 at 3).
- Las frases inglesas de entrenamiento fueron generadas por `gemma4:e4b`, por lo que pueden heredar sesgos o errores de ese modelo generador.
- No se han publicado analisis de sesgos demograficos, culturales o de genero en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de calidad ni de exactitud de las frases generadas.
- No soporta tool calling, agentes ni razonamiento multi-paso; su uso en produccion debe limitarse a la tarea de generacion de frases a partir de palabras clave.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syedtaha22/urdu-english-words2sentence-19m
- Modelo base: https://huggingface.co/syedtaha22/urdu-words2sentence-17m
- Datasets citados: https://huggingface.co/datasets/cc100, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/tatoeba
