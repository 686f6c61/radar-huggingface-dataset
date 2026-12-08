# OrceAI/Orce-0.2-0.3K

## Resumen

Orce 0.2 0.3K es un experimento de tamano extremo desarrollado por OrceAI: un modelo de generacion de texto con exactamente 300 parametros. Se trata de un transformer de una sola capa y anchura 4, entrenado sobre cuentos infantiles del dataset TinyStories, que genera texto en ingles caracter a caracter. Su proposito no es practico sino demostrativo: explorar el limite inferior absoluto de capacidad de un modelo de lenguaje y medir que tipo de estructura estadistica puede capturar un numero tan ridiculo de parametros.

El modelo aprende unicamente que letras siguen a otras, donde van los espacios y los puntos, y unas pocas palabras muy frecuentes en ingles ("the", "and", "he", "she", "was", "they"). No produce frases ni historias con sentido. Su valor esta como referencia pedagogica y como curiosidad de investigacion: con 300 parametros supera a una tabla de frecuencias de letras (unigramas) pero no llega a igualar a una tabla de bigramas de 1.024 numeros.

Es relevante ahora como caso limite en la discusion sobre escalado y capacidad: sirve para ilustrar empiricamente que el conocimiento linguistico minimo exige mas de unos cientos de parametros, y que el entrenamiento completo puede completarse en menos de un minuto en una sola GPU de consumo (RTX 3060 Ti). La licencia Apache-2.0 permite reutilizar pesos y codigo sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 1 capa, anchura 4, 1 cabeza de atencion, RoPE, MLP 4 -> 8 -> 4 (GELU), RMSNorm |
| Parametros totales | 300 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 caracteres (ventana deslizante para textos mas largos) |
| Tipos de cuantizacion | no disponible (el modelo es ya de 300 parametros; la cuantizacion carece de sentido practico) |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria PyTorch) |

Desglose de parametros segun la model card: embedding 128 (compartido con la salida), sesgo de salida 32, atencion 64, MLP 64, normas 12. Vocabulario de 32 simbolos: `<p>`, `<s>`, salto de linea (fin de cuento), espacio, `.`, `,` y las letras `a`-`z`.

## Arquitectura y entrenamiento

El modelo es un transformer minimo de una sola capa con anchura 4 y una unica cabeza de atencion. Usa embeddings rotatorios (RoPE), normalizacion RMSNorm y una MLP de dimension 4 -> 8 -> 4 con activacion GELU. El embedding de entrada esta atado (tied) al de salida, lo que reduce el recuento total a 300 parametros. El vocabulario es de 32 simbolos a nivel de caracter, con tokens especiales para prompt (`<p>`), inicio de cuento (`<s>`) y fin de cuento (salto de linea). El texto se normaliza a minusculas y se eliminan digitos, comillas, apostrofes y otros caracteres; `!` y `?` se convierten en `.`, y `;` y `:` en `,`.

El entrenamiento consta de dos etapas, ambas en una sola RTX 3060 Ti y con una duracion total inferior a un minuto. La primera es un preentrenamiento sobre 1.000.079.360 caracteres de TinyStoriesV2-GPT4 (menos de una pasada, sin repeticiones), con 7.630 pasos de 131.072 caracteres, optimizador AdamW, tasa de aprendizaje 1e-2 con warmup y decaimiento coseno, y 47 segundos de duracion. La segunda es un ajuste fino sobre 200.000.000 caracteres de TinyStories-Instruct, con 1.562.500 ejemplos de la forma `<p> palabra <s> cuento` recortados al contexto de 128 caracteres, con la perdida calculada solo sobre el cuento, tasa 3e-3 y 10 segundos. La palabra del prompt se toma de las palabras requeridas del ejemplo o, en el 33 % de ejemplos sin lista de palabras, de una palabra de contenido del propio cuento. Los pesos publicados corresponden al modelo tras el ajuste fino.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, con salida en minusculas.
- Modelado de transiciones entre letras y colocacion de espacios y puntuacion basica (punto y coma).
- Reproduccion de un conjunto reducido de palabras muy frecuentes del corpus TinyStories.
- Generacion condicionada por una palabra de prompt en el formato `<p> palabra <s> cuento`.
- Control de temperatura de muestreo (0.5 produce la salida mas parecida a palabras; 0.8 o superior degenera rapidamente en sopa de letras).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No soporta multilinguismo: solo ingles.

## Casos de uso

- Material didactico sobre limites del escalado: usar el modelo para mostrar en clase o en un articulo que 300 parametros solo capturan estadistica de caracteres, comparando su perdida en bits por caracter con tablas de unigramas y bigramas.
- Prueba de infraestructura de entrenamiento: como el entrenamiento completo dura menos de un minuto, sirve para validar pipelines de datos, tokenizacion a nivel de caracter y bucles de entrenamiento antes de escalar a modelos mayores.
- Referencia base (baseline) en experimentos de investigacion: cualquier modelo nuevo sobre TinyStories puede compararse contra este suelo de 300 parametros en bits por caracter.
- Demostracion de tokenizacion a nivel de caracter: ilustra como se normaliza texto (minusculas, eliminacion de digitos y comillas) y como afecta al vocabulario de 32 simbolos.
- Prueba de juguete de generacion con temperatura: permite experimentar con el efecto de la temperatura en un modelo diminuto y observar la transicion de palabras sueltas a ruido.
- Verificacion de carga de safetensors y de codigo de inferencia minimo: util para testear entornos de PyTorch y el script `orce_03k.py` en maquinas sin GPU.
- Ejemplo de publicacion reproducible: como caso de model card honesta que documenta limitaciones y resultados negativos (la palabra de prompt nunca aparece en la salida).

## Benchmarks y rendimiento

Perdida de validacion en bits por caracter (menor es mejor) sobre TinyStoriesV2-GPT4-valid, con lineas base de conteo construidas a partir de 200M caracteres de entrenamiento:

| Modelo | Bits por caracter |
|---|---|
| Adivinanza uniforme sobre 32 simbolos | 5,000 |
| Tabla de unigramas (32 numeros) | 4,177 |
| Orce 0.2 0.3K antes del ajuste fino (300 parametros) | 3,330 |
| Orce 0.2 0.3K tras el ajuste fino (estos pesos) | 3,471 |
| Tabla de bigramas (1.024 numeros) | 3,198 |
| Tabla de trigramas (32.768 numeros) | 2,392 |

Generacion con palabras de prompt (50 palabras del conjunto de validacion de TinyStories-Instruct, hasta 400 caracteres cada una):

| Medida | Temperatura 0,5 | Temperatura 0,8 |
|---|---|---|
| Palabras generadas de 3+ letras que son palabras reales de TinyStories | 62,1 % | 25,7 % |
| Todas las palabras generadas que son palabras reales de TinyStories | 67,8 % | 44,3 % |
| Cuentos que contienen la palabra de prompt | 0 / 50 | 0 / 50 |
| Cuentos que terminan solos antes de 400 caracteres | 15 / 50 | 12 / 50 |

El ajuste fino desplaza el estilo hacia los cuentos de TinyStories-Instruct (3,199 bits por caracter en sus cuentos de validacion), a costa de perder algo de perdida en el conjunto TinyStoriesV2.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable (el modelo ocupa unos pocos kilobytes en memoria; el repositorio pesa 0,0 GB).
- GPU recomendadas: cualquiera; el entrenamiento se hizo en una RTX 3060 Ti y la inferencia funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo e incluso en CPU y en entornos embebidos.
- Opciones de despliegue: el autor proporciona el script `orce_03k.py` con PyTorch y safetensors. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI; el modelo es demasiado pequeno para que esos frameworks aporten valor.
- Latencia y throughput: no se han publicado mediciones formales. Dado el tamano, la generacion de 400 caracteres es instantanea en cualquier hardware moderno.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados con 300 parametros en la informacion proporcionada. La comparacion mas cercana son las lineas base estadisticas que el propio autor incluye en la evaluacion:

| Referencia | Parametros o entradas | Bits por caracter | Tipo |
|---|---|---|---|
| Orce 0.2 0.3K (ajustado) | 300 | 3,471 | Transformer caracter a caracter |
| Tabla de unigramas | 32 | 4,177 | Conteo estadistico |
| Tabla de bigramas | 1.024 | 3,198 | Conteo estadistico |
| Tabla de trigramas | 32.768 | 2,392 | Conteo estadistico |

Frente a modelos de lenguaje convencionales (de millones o miles de millones de parametros) la diferencia de capacidad es de varios ordenes de magnitud y no resulta una comparacion significativa.

## Limitaciones y advertencias

- No produce frases ni cuentos con sentido: la salida es texto parecido a palabras con fragmentos cortos frecuentes.
- La palabra de prompt casi no influye: en la prueba del autor nunca aparecio en el texto generado (0 de 50 casos).
- Solo ingles, solo minusculas, sin digitos ni comillas.
- A temperatura 0,8 o superior degenera rapidamente en ruido de letras.
- No alcanza el rendimiento de una simple tabla de bigramas de 1.024 numeros en bits por caracter.
- El ajuste fino empeora la perdida en TinyStoriesV2 respecto al modelo preentrenado (3,471 frente a 3,330), aunque mejora el estilo en el conjunto de instrucciones.
- Es una curiosidad de investigacion: no debe usarse para nada que requiera texto correcto o con significado.
- Licencia Apache-2.0 para pesos y codigo, sin restricciones de uso comercial; los datos de entrenamiento (TinyStories y TinyStoriesInstruct) estan bajo CDLA-Sharing-1.0, lo que conviene revisar si se redistribuyen derivados.
- Riesgo de alucinacion: irrelevante en el sentido habitual, ya que el modelo no genera contenido factual; el riesgo real es interpretar su salida como texto linguistico valido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrceAI/Orce-0.2-0.3K
- Paper de TinyStories (Ronen Eldan y Yuanzhi Li): https://arxiv.org/abs/2305.07759
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset TinyStoriesInstruct: https://huggingface.co/datasets/roneneldan/TinyStoriesInstruct
