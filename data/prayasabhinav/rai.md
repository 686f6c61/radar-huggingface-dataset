# prayasabhinav/rai

## Resumen

rai reader 0.3.8 es un modelo de question answering extractivo desarrollado por prayasabhinav (Koher Architecture) como componente de lectura del sistema rai, una herramienta que determina si una descripcion esta completa segun una nocion de completitud definida de antemano. El modelo no genera texto: recibe una pregunta y una respuesta escrita por el usuario y devuelve el fragmento de esa respuesta que contesta a la pregunta, o nada si no hay respuesta valida. Toda decision posterior a la lectura se toma en codigo convencional, lo que lo convierte en un componente determinista dentro de un pipeline mas amplio.

Tecnicamente es un fine-tune de deepset/minilm-uncased-squad2, a su vez un ajuste de MiniLM-L12-H384-uncased de Microsoft sobre SQuAD 2.0. Conserva la misma arquitectura y los mismos 33 millones de parametros, sin anadir cabezas ni modulos adicionales. La version 0.3.8 incorpora capacidad para respuestas escritas en Hinglish (hindi romanizado mezclado con ingles) mediante un promedio de pesos (model soup) entre el lector 0.3.7 y un lector ensenado por HingBERT, un BERT-base de L3Cube Pune entrenado con Hinglish romanizado.

La relevancia del modelo reside en su enfoque: entrenamiento exclusivamente con datos sinteticos generados por construccion (29.000 pares con etiquetas conocidas a priori), evaluacion con umbrales fijos y reglas de tipo, y una orientacion clara hacia el despliegue en CPU. Es un caso practico de destilacion de conocimiento desde un modelo mayor (HingBERT) hacia un modelo pequeno, con cuantificacion del rendimiento en conjuntos de prueba que nunca aparecen en los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (MiniLM-L12-H384-uncased), 12 capas, 384 dimensiones ocultas |
| Parametros totales | 33.212.930 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en safetensors; admite cuantizacion dinamica estandar de PyTorch y ONNX, no documentada por el autor) |
| Idiomas soportados | Ingles (principal); Hinglish romanizado (soporte parcial, 27 de 58 en el conjunto de prueba) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT de 12 capas y 384 dimensiones ocultas (MiniLM-L12-H384), con una cabeza de question answering extractiva que predice puntuaciones de inicio y fin sobre los tokens de la respuesta proporcionada. No hay innovaciones arquitectonicas: se reutiliza integramente la topologia de deepset/minilm-uncased-squad2. La innovacion esta en el procedimiento de entrenamiento y en el tratamiento de las puntuaciones.

El entrenamiento usa 29.000 pares sinteticos con etiquetas conocidas por construccion. De ellos, 23.200 provienen de la version 0.3.6 (script `scripts/synth.py`, semilla 7), distribuidos en diecinueve formas: respuestas honestas presentadas solas o tras el stem de la pregunta, y respuestas evasivas, diferidas, genericas, vacias o fuera de pregunta etiquetadas como sin respuesta, con tres filas de cada diez sin stem. Los 5.800 restantes (script `scripts/synth_live.py`, semilla 37) son preguntas redactadas como las escribe la gente, sin stem, con respuestas del tipo que cada pregunta solicita (persona, lugar, hora, numero, marca, comida, nombre indio), la mitad escritas con errores tipograficos deliberados y con respuestas de tipo incorrecto etiquetadas como sin respuesta. El regimen es de dos epocas, batch 32, learning rate 2e-5, longitud maxima 384 y aproximadamente tres minutos por semilla en GPU de un Mac. La receta se ejecuto con semillas 7, 1 y 2, y los pesos de los tres lectores se promediaron en un model soup uniforme (Wortsman et al. 2022).

La version 0.3.8 es el promedio de dos lectores: 0,4 de los pesos de 0.3.7 y 0,6 de un lector ensenado por HingBERT (l3cube-pune/hing-bert, CC-BY-4.0, Nayak y Joshi 2022), que no se distribuye. El lector Hinglish se entreno con los mismos 29.000 pares mas 5.800 filas Hinglish (script `scripts/synth_hinglish.py`, semilla 38), y ademas se le enseno a igualar las puntuaciones de inicio y fin del profesor. Ambas puntuaciones se reescalaron por fila a media 0 y desviacion 1 (Sun et al. 2024) y se igualaron por diferencia cuadratica (Kim et al. 2021); igualar las puntuaciones en bruto producia margenes grandes en respuestas vagas y un umbral que bloqueaba casi todas las respuestas reales.

## Capacidades

- Question answering extractivo: devuelve el fragmento exacto de la respuesta proporcionada que contesta a la pregunta, o nada.
- Deteccion de respuestas incompletas o invalidas: clasifica como sin respuesta las evasivas, diferidas, genericas, vacias y de tipo incorrecto.
- Soporte parcial de Hinglish: reconoce respuestas en hindi romanizado con palabras inglesas intercaladas, con 27 de 58 aciertos en el conjunto de prueba especifico.
- Reconocimiento de nombres indios: 125 de 131 nombres indios en sondas para preguntas con "who".
- Aplicacion de reglas de tipo: el sistema rai aplica reglas de tipo (`rai/kind.py`, `rai/fit.py`) que rechazan respuestas vagas o valorativas en Hinglish (koi, kisi ke paas hogi, sab kuch, sasta tha).
- Ejecucion en CPU: el modelo esta disenado y etiquetado para inferencia en CPU.
- No genera texto libre, no hace tool calling, no soporta agentes multi-paso ni razonamiento encadenado, y no procesa vision ni audio.

## Casos de uso

- Validacion de formularios y descripciones: dado un campo de texto libre y una pregunta de control ("que se fotografio"), el modelo extrae la respuesta concreta y el codigo circundante decide si la descripcion es completa segun la regla de completitud definida.
- Moderacion de respuestas evasivas en encuestas: el modelo distingue respuestas sustantivas de evasivas ("ya se vera", "lo que haga falta") y las marca como no respuesta para su revision.
- Extraccion de entidades en respuestas cortas: en un pipeline de captura de datos, identifica personas, lugares, horas, cantidades, marcas o alimentos dentro de una respuesta escrita por el usuario.
- Procesamiento de texto escrito informalmente: tolera errores tipograficos y ausencia de stem, lo que lo hace apto para entradas de usuarios moviles o transcripciones.
- Soporte de Hinglish en mercados indios: atiende respuestas mezcladas hindi-ingles en encuestas o formularios de atencion al cliente en la India, con la limitacion de cobertura descrita.
- Clasificacion de completitud en pipelines documentales: integrado en rai, sirve como primer filtro de lectura antes de reglas de negocio codificadas en Python, sin necesidad de GPU.
- Despliegue en entornos con recursos limitados: al ser un modelo de 33 millones de parametros, puede ejecutarse en CPU en servicios de bajo coste o en el borde.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos de prueba no vistos en entrenamiento, con un unico umbral y las dos reglas de tipo aplicadas. No se cuenta ninguna no-respuesta en ningun conjunto.

| Conjunto de prueba | rai reader 0.3.7 (umbral 8,92) | rai reader 0.3.8 (umbral 11,53) |
|---|---|---|
| Test set v1 (ingles) | 157 de 180 | 152 de 180 |
| Conjunto de ilustraciones | 20 de 24 | 18 de 24 |
| Formas no vistas | 66 de 96 (33 de 48 con stem, 33 sin) | 64 de 96 |
| Rondas rai ka pahad | 52 de 60 | 48 de 60 |
| Conjunto de escritura 1 | 21 de 24 | 21 de 24 |
| Conjunto de escritura 2 | 44 de 46 | 42 de 46 |
| Conjunto Hinglish | 16 de 58 | 27 de 58 |

Sondas adicionales de 0.3.8 (reescaladas sobre las 131 entradas del archivo de nombres): 125 de 131 nombres indios contados para "who" (0.3.7: 127). Sondas de 0.3.7: 20 de 20 en un lote de escritura de personas, 120 de 123 nombres indios ausentes del entrenamiento y 17 de 20 respuestas correctas en redaccion libre, con una no-respuesta contada ("the peon" para lo que se fotocopiaba). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33 millones de parametros, aproximadamente 133 MB de pesos); en fp16 alrededor de 67 MB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente y el modelo esta etiquetado como apto para CPU.
- Cabe en cualquier GPU consumer e incluso en Raspberry Pi y dispositivos de borde.
- Opciones de despliegue: transformers con pipeline `question-answering`, exportacion a ONNX, TorchScript y despliegue en CPU con PyTorch o servidores de inferencia ligeros. No se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica aproximadamente tres minutos de entrenamiento por semilla en GPU de un Mac, lo que sugiere inferencia en milisegundos por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| rai reader 0.3.8 | 33,2 M | 384 tokens | CC-BY-4.0 | QA extractivo con deteccion de completitud y soporte Hinglish |
| deepset/minilm-uncased-squad2 | 33,2 M | 384 tokens | CC-BY-4.0 | QA extractivo estandar sobre SQuAD 2.0 |
| l3cube-pune/hing-bert | 110 M (BERT-base) | 512 tokens | CC-BY-4.0 | Modelo base para Hinglish romanizado, sin cabeza QA especifica |
| microsoft/MiniLM-L12-H384-uncased | 33,4 M | 512 tokens | MIT | Modelo base sin ajuste de QA |

La comparativa se limita a la familia de modelos base y al profesor, ya que el autor no proporciona comparaciones con otros sistemas de QA. rai reader se distingue por su entrenamiento con datos sinteticos etiquetados por construccion y por las reglas de tipo que rechazan respuestas vagas, capacidades ausentes en los modelos base.

## Limitaciones y advertencias

- No genera texto: solo extrae fragmentos de la respuesta proporcionada; no puede responder preguntas sin una respuesta candidata.
- Cobertura limitada de Hinglish: 27 de 58 aciertos en el conjunto de prueba, con reglas de tipo que rechazan respuestas vagas o valorativas.
- Contexto maximo de 384 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Entrenamiento con datos sinteticos generados por modelos (Comma v0.1 y un modelo frontera no identificado en Claude Code), lo que puede introducir sesgos de estilo y vocabulario de esos generadores.
- El modelo base deepset/minilm-uncased-squad2 no fue construido con texto de licencia abierta, segun reconoce el propio autor, lo que puede afectar a la trazabilidad de la licencia CC-BY-4.0 declarada.
- Riesgo de alucinacion acotado por diseno (solo extrae fragmentos), pero puede seleccionar un fragmento incorrecto de la respuesta como valido.
- Sesgos geograficos y culturales: el entrenamiento incluye nombres indios y contextos de la India, lo que puede reducir el rendimiento con nombres y expresiones de otras regiones.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso.
- El umbral de decision (11,53 en 0.3.8) es fijo y especifico de los conjuntos evaluados; su transferencia a otros dominios no esta validada.
- La licencia CC-BY-4.0 exige atribucion; no se documentan restricciones adicionales para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prayasabhinav/rai
- Repositorio del sistema rai: https://github.com/koherarchitecture/rai
- Modelo base deepset/minilm-uncased-squad2: https://huggingface.co/deepset/minilm-uncased-squad2
- Modelo base Microsoft MiniLM-L12-H384-uncased: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- Profesor HingBERT (L3Cube Pune): https://huggingface.co/l3cube-pune/hing-bert
- Referencia model soup (Wortsman et al. 2022): https://arxiv.org/abs/2203.05482
- Referencia reescalado de puntuaciones (Sun et al. 2024): no disponible
- Referencia igualado por diferencia cuadratica (Kim et al. 2021): no disponible
