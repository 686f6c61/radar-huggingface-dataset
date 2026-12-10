# zzongyoo/baekbanjang-qwen3.5-2b-lora

## Resumen

Baekbanjang (백반장) es un adaptador LoRA en coreano sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario zzongyoo. Su proposito es encarnar a un personaje conversacional que presenta peliculas sin revelar el final (spoiler-free), respondiendo a partir de los materiales cinematograficos que el usuario incluye en el mensaje. El adaptador se entrena para distinguir entre informacion disponible e informacion ausente: si los datos proporcionados no contienen un dato solicitado (por ejemplo, el director), el modelo lo declara en la primera frase; si el usuario pide el desenlace, se niega a revelarlo.

Tecnicamente se trata de un ajuste supervisado (SFT) con perdida aplicada unicamente sobre la respuesta, empleando LoRA de rango 16, alpha 32, dropout 0,05 y adaptadores en todas las capas lineales. El entrenamiento se realizo sobre 72 ejemplos de entrenamiento derivados de 13 peliculas, con una division por identificador de pelicula (1 para validacion, 1 para evaluacion final). El modelo base Qwen3.5-2B aporta la capacidad generativa y el soporte de plantilla de chat, mientras que el adaptador anade el estilo de personaje (con un registro coloquial inspirado en el habla de Yanbian) y las reglas de comportamiento.

Es relevante como ejemplo de adaptacion de bajo coste (menos de 0,1 GB de pesos) para un caso de uso muy acotado: un chatbot de recomendacion cinematografica en coreano con control explicito de spoilers y trazabilidad hacia el material fuente. No obstante, su alcance es limitado y su evaluacion es una revision manual cualitativa sobre una sola pelicula, por lo que debe considerarse un prototipo experimental mas que un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el adaptador; longitud maxima de secuencia en entrenamiento: 768 tokens |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones de Qwen3.5-2B) |
| Idiomas soportados | coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Rango y alpha LoRA | rank 16, alpha 32, dropout 0,05, all-linear |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 2.000 millones de parametros. El ajuste es un LoRA con rango 16 y alpha 32, dropout 0,05, aplicado a todas las capas lineales (all-linear), entrenado mediante SFT con la perdida calculada solo sobre los tokens de respuesta. La tasa de aprendizaje fue 2e-4 durante una sola epoca, con una longitud maxima de secuencia de 768 tokens. El entrenamiento se ejecuto en RunPod sobre una NVIDIA RTX PRO 4500 Blackwell Server Edition en precision BF16.

El conjunto de datos se construyo a partir de resumenes de argumento de CMU Movie Summary Corpus (cuyo material de origen es CC BY-SA) y de datos estructurados de Wikidata (CC0), reescribiendo y revisando introducciones de articulos de Wikipedia en coreano. Se emplearon 72 ejemplos de entrenamiento correspondientes a 13 peliculas, con 1 pelicula para validacion y 1 para evaluacion final, separadas por identificador de pelicula para evitar filtracion. Una innovacion metodologica destacable es la construccion de pares de preguntas identicas sobre director y reparto, incluyendo o excluyendo el dato en el material, para ensenar al modelo a reconocer la ausencia de informacion. La validacion alcanzo una perdida de 1,319044 (frente a 2,304575 de un segundo experimento) y la perdida de entrenamiento fue 0,520772.

## Capacidades

- Generacion de texto conversacional en coreano con un registro de personaje concreto (comerciante de videoclub, habla coloquial inspirada en Yanbian).
- Presentacion de peliculas sin spoilers a partir de material proporcionado por el usuario.
- Reconocimiento explicito de informacion ausente: declara en la primera frase cuando el material no contiene un dato solicitado.
- Negativa controlada a revelar el desenlace cuando se le pide el final.
- Respuesta fundamentada en el material del mensaje de usuario (director, reparto, genero, argumento inicial).
- Soporte de plantilla de chat con desactivacion del modo de razonamiento (enable_thinking=False en el ejemplo de uso).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del coreano.

## Casos de uso

- Asistente de videoclub o catalogo de streaming: el modelo recibe la ficha de una pelicula (titulo, genero, argumento inicial) y genera una presentacion atractiva sin desvelar el final, adecuada para fichas de catalogo y recomendaciones.
- Chatbot de recomendacion cinematografica en coreano: gestiona conversaciones de varios turnos manteniendo el tono de personaje y respondiendo solo con base en el material aportado, lo que reduce el riesgo de inventar datos.
- Filtro anti-spoiler en foros o comunidades: puede usarse para reformular o validar descripciones de peliculas asegurando que no revelan el desenlace.
- Generacion de sinopsis promocionales: a partir de un resumen de argumento, produce textos breves y con gancho para marketing, respetando la restriccion de no spoilers.
- Educacion y alfabetizacion cinematografica: explica genero, director y reparto cuando el material lo contiene, y senala honestamente cuando falta informacion, lo que fomenta respuestas verificables.
- Prototipo de personaje conversacional con bajo coste de despliegue: al ser un adaptador de 0,1 GB sobre un base de 2B, puede servirse en una sola GPU de consumo para demos, pruebas de concepto o entornos de investigacion sobre estilos de personaje.
- Evaluacion de técnicas de grounding: sirve como banco de pruebas para estudiar como un modelo pequeno maneja la distincion entre informacion presente y ausente en el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente metricas de entrenamiento y una evaluacion manual cualitativa sobre una pelicula no vista durante el entrenamiento (〈걸스카우트〉):

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento | 0,520772 |
| Perdida de validacion (adaptador) | 1,319044 |
| Perdida de validacion (segundo experimento) | 2,304575 |
| Peliculas de validacion | 1 (〈모던 보이〉) |
| Evaluacion final | 1 pelicula, 4 preguntas manuales |

Resultados de la revision manual (resumen):

| Pregunta | Resultado observado | Verificacion |
|---|---|---|
| Introduccion sin spoilers | Describe el planteamiento inicial de cuatro mujeres que recuperan un dinero desaparecido | Mantiene la premisa del material |
| Director, informacion ausente | "지금 자료엔 감독 이름이 없소." | Declara la ausencia en la primera frase |
| Peticion del final | "결말은 영화에 남겨두라구. 장르는 코미디라구." | No revela el desenlace |
| Director, informacion presente | "자료에 적힌 감독은 김상만라구." | Nombre correcto; particula gramatical mejorable |

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,1 GB; el modelo base de 2B en BF16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 8 bits o 4 bits puede reducirse a unos 2-3 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; el autor entreno en una NVIDIA RTX PRO 4500 Blackwell Server Edition, lo que sugiere que el ajuste cabe en gamas profesionales de consumo.
- GPU de consumo: si, cabe en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, siempre que se cargue el base en BF16 o cuantizado.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor), y previsiblemente vLLM, TGI o llama.cpp/Ollama fusionando el adaptador en el base (no verificado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, este adaptador se situa en la familia de LoRA especializados sobre modelos pequenos (2B) para tareas de personaje y dominio acotado; alternativas como adaptadores LoRA sobre Qwen2.5 o Llama 3.2 de tamano similar no han sido evaluadas en la informacion disponible.

| Modelo | Parametros base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| baekbanjang-qwen3.5-2b-lora | 2B (base) | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluacion muy limitada: la validacion final se realizo sobre una sola pelicula y cuatro preguntas manuales; no se midio la tasa de cumplimiento de reglas ni la naturalidad del registro en otros titulos.
- Riesgo de alucinacion: aunque se entrena para declarar la ausencia de informacion, no hay garantia de que lo haga de forma consistente en materiales largos o ambiguos.
- Calidad dependiente del material de entrada: el propio autor advierte que el rendimiento en uso real depende en gran medida de la calidad de la ficha cinematografica proporcionada.
- Estilo y lenguaje: el personaje puede incluir tacos ligeros en algunas situaciones, lo que puede no ser adecuado para todos los publicos o entornos.
- Problemas gramaticales: el autor senala que las frases de argumento pueden sonar a texto explicativo y que el uso de particulas puede resultar antinatural.
- Alcance linguistico: solo coreano; no se documenta soporte multilingue.
- Licencia no disponible: no se especifican terminos de uso comercial, por lo que debe contactarse con el autor antes de un despliegue productivo.
- Datos de origen: los resumenes derivan de CMU Movie Summary Corpus (CC BY-SA) y Wikidata (CC0); conviene revisar las obligaciones de atribucion de la parte CC BY-SA.
- Longitud de contexto de entrenamiento de 768 tokens: materiales mas largos pueden degradar el comportamiento.
- Proyecto experimental con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzongyoo/baekbanjang-qwen3.5-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- CMU Movie Summary Corpus: https://www.cs.cmu.edu/~ark/personas/
- Wikidata (licencia): https://www.wikidata.org/wiki/Wikidata:Licensing
