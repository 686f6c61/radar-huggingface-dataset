# yurvon-screamo/origa-word-difficulty-v1

## Resumen

Origa word difficulty v1 es un adaptador LoRA publicado por yurvon-screamo sobre el modelo base Cloudflare/clef-flash, orientado a la clasificacion de la dificultad de palabras japonesas para estudiantes. El modelo recibe una palabra junto con su lectura en kana, su categoria gramatical y sus glosas en ingles, y devuelve una puntuacion de dificultad expresada como distribucion de probabilidad sobre una lista fija de niveles (escala de cinco niveles tipo JLPT N5-N1 y escala de seis niveles de principiante a avanzado). No genera texto: es un clasificador puro.

El proyecto forma parte de la aplicacion de aprendizaje de japones Origa, que traduce esas puntuaciones a bandas CEFR (A1 a C2) mediante umbrales derivados de las puntuaciones del propio modelo sobre datos etiquetados. El repositorio de 0,4 GB contiene unicamente el adaptador LoRA, la cabeza de esquema conjunto entrenada y los scripts de entrenamiento e inferencia; no incluye datos de entrenamiento ni de evaluacion.

Su relevancia radica en que aborda una tarea concreta y poco cubierta (estimacion lexica de dificultad en japones con granularidad fina) mediante un adaptador ligero y de licencia permisiva Apache-2.0, reutilizable sobre el backbone de Cloudflare con el stack de PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r = 16) sobre el modelo base Cloudflare/clef-flash, con cabeza de esquema conjunto entrenada en su totalidad |
| Parametros totales | No disponible (adaptador LoRA sobre clef-flash; el tamano del backbone no se indica en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia del ejemplo en BF16, sin cuantizacion especificada) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) mas head.pt (cabeza de esquema); libreria peft; tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado al "text stack" de Cloudflare/clef-flash, manteniendo el backbone congelado en BF16. Ademas del adaptador, se entrena por completo una "cabeza de esquema conjunto" (joint schema head) que produce la respuesta sobre el esquema de la pregunta planteada. Las palabras se tratan como tokens unicos bajo el tokenizer de Origa (lindera con el diccionario Sudachi). La inferencia pasa por el modelo del backbone y la cabeza de esquema, cuyo estado se carga desde head.pt.

El entrenamiento se realizo durante dos epocas con AdamW, tasa de aprendizaje 1e-4 y entropia cruzada ordinal con sigma 0,6. Cada escala de etiquetado se formula como una pregunta independiente: una escala de cinco niveles (N5 a N1) y una de seis niveles (de principiante a avanzado), ambas con listas fijas de criterios. La puntuacion final de dificultad de una palabra en Origa es la media normalizada a 0..1 de las respuestas de ambas escalas; los umbrales de banda CEFR se calculan a partir de las puntuaciones medias por nivel en palabras etiquetadas.

## Capacidades

- Clasificacion de dificultad de palabras japonesas en dos escalas fijas (cinco niveles tipo JLPT N5-N1 y seis niveles de principiante a avanzado).
- Acepta como entrada palabra, lectura en kana, categoria gramatical y glosas en ingles.
- Respuesta como distribucion de probabilidad sobre las categorias de la pregunta; no hay generacion de texto libre.
- No realiza tool calling ni function calling.
- No hojas de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada: solo japones.
- Salida convertible a bandas CEFR A1-C2 mediante umbrales calibrados sobre datos etiquetados.

## Casos de uso

- Etiquetado de diccionarios japoneses: puntuar cada lema de un diccionario con su dificultad estimada para ordenar la presentacion de vocabulario en niveles; el modelo consume directamente palabra, lectura, categoria y glosa, la misma estructura de un diccionario JMDict.
- Generacion de mazos de estudio adaptativos: en una app de aprendizaje como Origa, asignar a cada palabra una banda A1-C2 y filtrar el vocabulario segun el nivel del usuario.
- Evaluacion de textos por vocabulario: dada una lista de palabras de un texto, estimar la dificultad media o la distribucion de bandas para decidir si un articulo es adecuado para un estudiante de nivel concreto.
- Recomendacion de lectura graduada: puntuar el vocabulario de articulos candidatos y clasificarlos en niveles antes de mostrarlos a usuarios.
- Investigacion en lexica pedagogica: obtener puntuaciones continuas de dificultad para estudiar correlaciones con frecuencia, longitud o composicion morfologica.
- Generacion de datos de entrenamiento de curricula: usar las puntuaciones como pseudo-etiquetas para ordenar vocabulario en secuencias de aprendizaje.
- Deteccion de palabras fuera de nivel en contenido educativo: marcar automaticamente lemas por encima de N3 o B1 en materiales destinados a principiantes.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion sobre palabras retenidas no vistas en entrenamiento, medidos como exactitud de nivel y exactitud dentro de un nivel de tolerancia:

| Prueba | Exacto | Dentro de un nivel |
| --- | --- | --- |
| Seis niveles, 951 palabras | 0,603 | 0,942 |
| Cuatro niveles, 498 palabras | 0,534 | 0,867 |
| Tres niveles, 1052 palabras | 0,744 | 1,000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio pesa 0,4 GB e incluye adaptador y cabeza. El modelo base Cloudflare/clef-flash debe descargarse aparte y cargarse en BF16 junto con el adaptador y la cabeza.
- GPU recomendadas: CUDA recomendada; el ejemplo de inferencia usa device="cuda". No se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido del adaptador, aunque el consumo dependera del backbone clef-flash, cuyas dimensiones no se detallan.
- Opciones de despliegue: el ejemplo oficial usa transformers con PEFT (PeftModel) y la utilidad load_release_model de Cloudflare/clef-flash; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, probablemente porque no hay generacion de texto y el modelo usa una cabeza de esquema personalizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Origa word difficulty v1 | Adaptador LoRA r=16 sobre clef-flash | No disponible | Exactitud 0,603 en 6 niveles; 0,744 en 3 niveles | Apache-2.0 | Hugging Face |
| Clasificadores JLPT basados en texto (p. ej. modelos BERT japoneses ajustados) | Variable, no disponible | Tipico 512 tokens | No comparable en la informacion disponible | Variable | Hugging Face |
| Estimadores de dificultad por frecuencia (p. ej. derivados de listas JLPT y JMDict) | No aplica | No aplica | No aplica | Variable | Listas publicas |

No se dispone de comparativas cuantitativas con modelos equivalentes en la informacion proporcionada; la comparativa anterior es orientativa de categoria y se basa en aproximaciones comunes, no en datos verificados del ecosistema.

## Limitaciones y advertencias

- La salida no es un nivel CEFR: el modelo responde en escalas fijas de cinco y seis niveles; la conversion a bandas A1-C2 requiere los umbrales calibrados por Origa (0,311, 0,488, 0,647, 0,766, 0,838) y la media de ambas escalas.
- Exactitud exacta moderada: 0,603 en seis niveles y 0,534 en cuatro niveles sobre palabras retenidas; conviene usar la tolerancia de un nivel (0,867-1,000) en aplicaciones sensibles.
- Dependencia de datos de entrada: requiere lectura, categoria gramatical y glosas en ingles; sin ellos el rendimiento no esta documentado.
- Cobertura lexical dependiente del tokenizer de Origa (lindera con Sudachi), que segmenta las palabras como tokens unicos; fuera de ese esquema de tokenizacion no se garantiza el comportamiento.
- Solo japones; no se documenta soporte para otros idiomas.
- No es un modelo generativo: no debe usarse para dialogos, explicaciones ni traduccion.
- Licencia Apache-2.0 tanto en codigo como en pesos del adaptador, en linea con la del modelo base; el uso comercial queda permitido en los terminos de dicha licencia.
- Riesgo de sesgo derivado de los datos de etiquetado (listas JLPT y criterios elegidos por el autor), no documentado en detalle.
- No se han publicado datos sobre datos de entrenamiento, sesgos de alucinacion (irrelevante al no ser generativo) ni evaluacion fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/yurvon-screamo/origa-word-difficulty-v1
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio Origa: https://github.com/yurvon-screamo/origa
