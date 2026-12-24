# Spasy7h/Kotoba-1.0-Eclipse

## Resumen

Kotoba 1.0 Eclipse es un modelo de lenguaje de 137,85 millones de parametros entrenado desde cero en ruso por el autor Spasy7h. Se trata de la version superior de la linea Kotoba, tras Kotoba 1.0 Quark (31,8 M): multiplica por 4,3 el numero de parametros, por 8 los tokens de preentrenamiento (6,5 mil millones frente a 820 millones) y amplia el contexto a 2048 tokens. Tanto el tokenizador como los pesos son propios, no un ajuste fino de un modelo existente.

Su proposito es acotado: escribir cuentos infantiles cortos en ruso, continuarlos en segunda y tercera capitulo a peticion del usuario, entender confirmaciones y negativas breves, responder a preguntas basicas sobre si mismo y rechazar cortesmente el resto de peticiones (datos facticos, codigo, lenguaje malsonante o texto ininteligible). No es un asistente generalista.

La relevancia actual reside en que demuestra que un modelo de este tamano, entrenado integramente desde cero con datos rusos filtrados (FineWeb-2, prosa de Taiga y Wikipedia), puede ejecutarse en CPU sin tarjeta grafica y distribuirse en GGUF Q8_0 de 141 MB bajo licencia Apache 2.0, lo que lo hace adecuado para experimentacion educativa, despliegue embebido y estudio de pipelines de entrenamiento desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (16 capas, d_model 768, 12 cabezas de atencion, FFN 2048 con SwiGLU, RoPE, pesos de entrada y salida compartidos) |
| Parametros totales | 137.847.552 (137,85 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | F16 (GGUF), Q8_0 (GGUF); pesos originales en fp32 (safetensors) |
| Idiomas soportados | Ruso unicamente (segun model card; metadatos del Hub sin idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers, fp32), GGUF (F16 y Q8_0) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno Llama clasico: 16 bloques con atencion multi-cabeza de 12 cabezas, dimension de modelo 768, capa feed-forward de 2048 con activacion SwiGLU, codificacion posicional rotatoria (RoPE) y atencion causal con ventana de 2048 tokens. Los embeddings de entrada y la cabeza de salida comparten pesos. El tokenizador es un BPE SentencePiece propio de 32.000 tokens, con byte fallback y separacion de digitos, disenado especificamente para ruso.

El preentrenamiento consume 6.500 millones de tokens en 12.398 pasos de 524.288 tokens, con una mezcla del 60 % de web en ruso de FineWeb-2 (`rus_Cyrl`) filtrado, 25 % de prosa del corpus Taiga y 15 % de Wikipedia en ruso. El calendario es WSD con LR 1e-3, calentamiento del 2 %, meseta sobre contexto de 1024 durante el 85 % de los pasos, y decaimiento en raiz cuadrada inversa sobre contexto de 2048 con mayor proporcion de documentos largos. El ajuste para chat (SFT) se realiza con 31.680 dialogos durante 2,5 epocas (2.428 pasos, LR 2e-4), calculando la perdida unicamente sobre las respuestas del modelo; la base proviene de Kotoba 1.0 Quark y se amplia con unas 3.750 pares de continuacion de cuento (capitulo 1 a capitulo 2), unas 1.700 cadenas triples (capitulo 1 a 2 a 3), preguntas cortas sobre si mismo, confirmaciones breves y negativas breves.

## Capacidades

- Generacion de cuentos infantiles cortos en ruso con personaje, lugar, moraleja o dialogo especificados por el usuario.
- Continuacion de cuentos ya escritos en segunda y tercera capitulo, con hasta 2048 tokens de contexto.
- Comprension de confirmaciones breves en ruso ("давай", "пиши", "валяй") y negativas ("не надо", "потом", "нет").
- Respuestas basicas sobre su propia identidad (nombre, creador) y sus capacidades.
- Rechazo educado de peticiones de datos facticos, codigo, insultos o texto no comprensible.
- Formato de chat ChatML con plantilla incluida en GGUF y en `tokenizer_config.json`.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking, vision, audio ni capacidades de agente.

## Casos de uso

- Generacion de cuentos infantiles personalizados: un adulto introduce nombre de personaje, escenario y tono, y el modelo produce un relato de pocas decenas de lineas en ruso con la temperatura recomendada (0,7) y `max_new_tokens` en torno a 600, como muestra la propia model card con el cuento del leoncito Bublik.
- Continuacion serializada de cuentos en aplicaciones de lectura interactiva: gracias a los datos SFT de cadenas capitulo 1 a 2 a 3 y a la ventana de 2048 tokens, el modelo puede encadenar capitulos cortos manteniendo personajes y escenario.
- Prototipado de chatbots acotados con personalidad: el modelo responde a preguntas sobre su identidad y rechaza lo que no sabe hacer, lo que permite integrar un asistente de dominio muy limitado sin salidas imprevisibles.
- Investigacion sobre entrenamiento desde cero: con tokenizador propio, receta WSD y mezcla de datos documentada, sirve como referencia reproducible para quien quiera validar pipelines de preentrenamiento de modelos pequenos en idiomas no ingleses.
- Despliegue embebido en CPU o dispositivos con poca memoria: la variante Q8_0 ocupa 141 MB y no necesita GPU, lo que permite ejecutarlo en un portatil, un Raspberry Pi de gama alta o un contenedor ligero mediante llama.cpp o LM Studio.
- Docencia y demostracion de LLM en el aula: al ser pequeno y con licencia Apache 2.0, se puede mostrar en directo como un modelo de 138M parametros genera texto coherente en ruso, discutir limitaciones y examinar pesos e hiperparametros.
- Investigacion de seguridad y comportamiento ante entradas fuera de dominio: el modelo esta entrenado para rechazar groserias, facticos y texto ilegible, por lo que es util para estudiar el calibrado de rechazos tras SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo cita una evaluacion cualitativa a ciegas: una de las mejores historias generadas recibio 7 sobre 10, frente a una puntuacion tipica de alrededor de 4 en el conjunto evaluado.

## Requisitos de hardware

- Inferencia en fp32 (safetensors): en torno a 550 MB de memoria; no requiere GPU.
- Inferencia GGUF F16: fichero de 264 MB; cabe en cualquier equipo de escritorio o portatil actual, incluso en CPU.
- Inferencia GGUF Q8_0: fichero de 141 MB; la model card indica que la calidad es practicamente identica a F16 con menor huella.
- GPU: no se especifican GPU recomendadas; el modelo cabe con holgura en cualquier GPU de consumo (incluso 4 GB de VRAM) y no necesita aceleracion grafica.
- Opciones de despliegue: llama.cpp (`llama-server -hf Spasy7h/Kotoba-1.0-Eclipse:Q8_0 --jinja`), LM Studio (busqueda de `Spasy7h/Kotoba-1.0-Eclipse`), Transformers con Python y text-generation-inference por compatibilidad de formato ChatML.
- Latencia y throughput: no disponibles; al ser un modelo de 138 M ejecutado en CPU o GPU modesta, el coste por token sera bajo, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kotoba 1.0 Eclipse | 137,85 M | 2048 | Ruso | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Kotoba 1.0 Quark | 31,8 M | no disponible | Ruso | no disponible | Hugging Face (`Spasy7h/Kotoba-1.0-Quark`) |
| Modelos multilingues generalistas pequenos (p. ej. Qwen2.5 0.5B) | ~0,5 B | 32 K | Multiples, incluido ruso | Apache 2.0 | Hugging Face |

Comparado con Kotoba 1.0 Quark, Eclipse multiplica por 4,3 los parametros, por 8 los tokens de preentrenamiento y anade la capacidad de continuar cuentos con contexto de 2048 tokens, con cuentos notoriamente mas gramaticales y coherentes segun la model card. Frente a modelos multilingues generalistas de tamano similar o algo mayor como Qwen2.5 0.5B, Eclipse es mucho mas pequeno, carece de capacidades facticas, de codigo o tool calling, pero esta especializado en cuentos infantiles en ruso y cuenta con un dataset y una receta de entrenamiento completamente documentados. No hay datos de benchmarks que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Dominio muy estrecho: fuera de cuentos, continuaciones, confirmaciones/negativas breves y respuestas sobre si mismo, el modelo declina la peticion o responde con texto intrascendente.
- Logica narrativa debil: la model card reconoce explicitamente que "la logica del argumento todavia cojea a menudo".
- No responde a preguntas facticas, no programa, no hace matematicas, no admite tool calling ni razonamiento multi-paso.
- Monolinguee en ruso: las entradas en otros idiomas se consideran texto no comprensible y el modelo pide escribir algo entendible.
- Posibles sesgos derivados de los datos de preentrenamiento (web rusa, prosa y Wikipedia), sin analisis publicado de sesgos ni de seguridad.
- Riesgo de alucinacion controlado por diseno mediante rechazos, pero puede generarse contenido facticamente incorrecto dentro de los cuentos.
- Contexto maximo de 2048 tokens: las historias o conversaciones que excedan esa ventana deben truncarse o gestionarse manualmente.
- Licencia Apache 2.0 permisiva, sin restricciones conocidas para uso comercial; aun asi, no se publican condiciones adicionales por parte del autor.
- No se detallan capacidades de seguridad ni existe una evaluacion independiente; se recomienda no usar la salida del modelo como contenido sensible sin revision humana.
- Las etiquetas del Hub no declaran idiomas, aunque la model card especifica ruso unicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spasy7h/Kotoba-1.0-Eclipse
- Modelo predecesor Kotoba 1.0 Quark: https://huggingface.co/Spasy7h/Kotoba-1.0-Quark
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset cointegrated/taiga_stripped_proza: https://huggingface.co/datasets/cointegrated/taiga_stripped_proza
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
