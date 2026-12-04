# Sherhom/evo-decision-vision-4b-v1

## Resumen

evo-decision-vision-4b-v1 es un adaptador LoRA de tres etapas sobre el modelo vision-language Qwen3.5-4B, publicado por el usuario Sherhom en Hugging Face. No es un modelo generativo al uso: dado un conjunto de una a cuatro imagenes, una pregunta y un conjunto explicito de opciones etiquetadas con letras, devuelve la opcion elegida junto con una probabilidad para cada alternativa. La innovacion clave es que no genera texto; lee directamente los logits de las letras de las opciones en la posicion de decision en un unico forward pass.

El modelo resuelve el problema de la evaluacion determinista de decisiones visuales tipadas, un patron comun en pipelines de agentes y evaluacion de modelos donde se necesita una respuesta categorial con puntuacion de confianza, en lugar de una generacion libre sujeta a variabilidad de muestreo. La arquitectura combina el transformer multimodal Qwen3.5-4B con dos torres de vision congeladas y tres adaptadores LoRA de rango 32 que deben cargarse en un orden estricto.

Es relevante ahora porque propone una metodologia reproducible (Public Decision Index 0.3) con 11 benchmarks y 12.210 filas evaluadas, todas respondidas sin filas faltantes, obteniendo un indice publico de vision de 73,76. El modelo base tiene 4 mil millones de parametros y los pesos originales permanecen inalterados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B) con LoRA de rango 32 en tres etapas; torre de vision y lm_head congelados |
| Parametros totales | 4 mil millones (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT adapter_model.safetensors, 244 MB por etapa) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer multimodal con torre de vision. Sobre el se aplica una cadena de tres LoRA de rango 32: la etapa 1 se entrena desde el modelo base tras rondas de video e imagen mas destilacion; la etapa 2 se entrena con la etapa 1 fusionada y un LoRA nuevo (con la opcion `--merge-init`); la etapa 3 se entrena con las etapas 1 y 2 fusionadas y un LoRA nuevo, y queda en la raiz del repositorio como adaptador PEFT estandar. La torre de vision y el `lm_head` permanecen congelados durante todo el proceso.

El entrenamiento emplea un esquema de atencion particular: el bloque State (desde el inicio del texto hasta el ultimo token de vision) es bidireccional internamente pero no puede ver el bloque Question, mientras que el bloque Question es bidireccional y lee todo el State. Solo las capas de atencion completa se ven afectadas; las capas Gated DeltaNet mantienen su recursion causal. Esta mascara de atencion requiere el backend sdpa o eager, ya que los kernels flash calculan con `causal=True` y descartan silenciosamente las mascaras 4D, por lo que el motor de inferencia rechaza ejecutarse sobre ellos. El orden de la cadena esta fijado en `inference/engine.py` (constante `CHAIN`), se verifica contra `decision_config.json` y contra el sha256 de cada adaptador en `manifest.json` cuando se ejecuta con `--option verify=full`.

## Capacidades

- Decision visual tipada: dada una a cuatro imagenes, una pregunta y opciones etiquetadas A, B, C, etc., devuelve una opcion y una probabilidad por opcion en un solo forward pass.
- Lectura de logits determinista: sin muestreo, sin promediado de dos ordenes y sin calibracion de temperatura; el resultado es reproducible.
- Razonamiento sobre imagenes en resolucion nativa hasta 1.638.400 pixeles (1,6 MP) por imagen; las imagenes mas grandes se reescalan con LANCZOS preservando aspecto.
- Preguntas de eleccion unica con criterios indexados por letras; otras formas de peticion lanzan `Unsupported`.
- Soporte para formatos de prompt de tablero (board) con el formato de referencia: imagenes, pregunta, lineas `A. opcion` y la instruccion de responder con la letra.
- Filas de readout (R-Bench-M y MMMU-Pro vision) que continuan con `The answer is (`.
- No soporta video (se uso en una ronda temprana de entrenamiento y se descarto despues; no se evalua ni se soporta).
- No soporta generacion de texto libre ni conversacion multi-turno.

## Casos de uso

- Evaluacion de modelos de vision: el adaptador puede integrarse en el pipeline `decision-index vision` para medir accuracy y skill frente a la linea base de azar en benchmarks como CV-Bench, BLINK o RealWorldQA, con resultados deterministas y reproducibles.
- Moderacion de contenido visual: con Hateful Memes como referencia (accuracy 0,7708 sobre 1.213 filas), puede clasificar memes como ofensivos o no ofensivos devolviendo una opcion y su probabilidad, lo que permite fijar umbrales de confianza en produccion.
- Extraccion de informacion de documentos: en KIE (CORD+FUNSD, 2.465 filas, accuracy 0,9619) el modelo responde preguntas de tipo eleccion sobre campos de facturas y formularios, adecuado para pipelines de digitalizacion con validacion por confianza.
- Analisis de graficos e infografias: con CharXiv (accuracy 0,8064) e InfographicVQA (accuracy 0,9549) puede responder preguntas de eleccion multiple sobre graficos cientificos e infografias, util en herramientas de analisis documental automatizado.
- Automatizacion de interfaces web: en Mind2Web (accuracy 0,9209 sobre 973 filas) puede decidir la siguiente accion entre opciones predefinidas en un flujo de navegacion, como paso de decision dentro de un agente de automatizacion.
- Razonamiento espacial y de composicion: con Winoground (accuracy 0,9062) y CV-Bench (accuracy 0,8994) puede resolver tareas de correspondencia imagen-texto y conteo de objetos, util para validacion de datasets multimodales.
- Clasificacion de imagenes en entornos con restricciones de latencia: la inferencia en una sola pasada sobre una A10 con mediana de 682 ms permite desplegar el modelo en servicios de decision por lotes o en tiempo casi real.

## Benchmarks y rendimiento

Indice publico de vision: 73,76 (11 benchmarks, 12.210 filas, `complete: true`, `missing_rows: 0`).

| Benchmark | Filas | Accuracy | Azar | Skill | Peso |
|---|---:|---:|---:|---:|---:|
| CV-Bench | 2.038 | 0,8994 | 0,3938 | 0,8341 | 1,0 |
| BLINK | 961 | 0,7784 | 0,3541 | 0,6569 | 1,0 |
| RealWorldQA | 589 | 0,7793 | 0,3881 | 0,6393 | 1,0 |
| CharXiv | 532 | 0,8064 | 0,2500 | 0,7419 | 1,0 |
| InfographicVQA | 244 | 0,9549 | 0,2500 | 0,9399 | 1,0 |
| Mind2Web | 973 | 0,9209 | 0,2500 | 0,8945 | 1,0 |
| Winoground | 800 | 0,9062 | 0,5000 | 0,8125 | 1,0 |
| KIE (CORD+FUNSD) | 2.465 | 0,9619 | 0,3926 | 0,9372 | 1,0 |
| Moderation (Hateful Memes) | 1.213 | 0,7708 | 0,5000 | 0,5416 | 1,0 |
| R-Bench-M | 665 | 0,3654 | 0,1668 | 0,2384 | 0,5 |
| MMMU-Pro vision | 1.730 | 0,3867 | 0,1281 | 0,2966 | 0,25 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 4 mil millones de parametros y los adaptadores suman 244 MB cada uno (0,7 GB de repositorio en total), por lo que la inferencia en precision completa requiere aproximadamente 8-10 GB de VRAM para los pesos del modelo base mas los adaptadores.
- GPU recomendadas: el autor publica latencias medidas en una A10 (un solo proceso, una fila a la vez); el tablero de referencia mide latencia en una RTX PRO 6000, aunque esas cifras no se incluyen en la informacion disponible.
- GPU de consumo: es probable que quepa en GPUs de consumo con 12-16 GB de VRAM (por ejemplo RTX 4080 o RTX 4090) dado el tamano del modelo base, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: motor propio `DecisionEngine` del paquete `inference` del repositorio, que requiere backend de atencion sdpa o eager (rechaza kernels flash). El pipeline de evaluacion se instala como `decision-index[vision]` desde el repositorio de GitHub.
- Latencia medida (una A10, un proceso, una fila a la vez, sobre 12.210 filas): mediana 682 ms, media 750 ms, p80 1.072 ms, p95 1.577 ms. Las filas mas lentas son MMMU-Pro vision y las de BLINK con multiples imagenes.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evo-decision-vision-4b-v1 | 4 mil millones (base) + LoRA rango 32 | no disponible | Decision visual tipada determinista | Apache-2.0 | Hugging Face (23 descargas) |
| Qwen3.5-4B (modelo base) | 4 mil millones | no disponible | Generacion multimodal | Apache-2.0 | Hugging Face |
| Alternativas de decision visual determinista | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Solo imagenes: el video se uso en una ronda temprana de entrenamiento y se descarto; no se evalua ni se soporta. La suite de Decision Index de texto no se ha ejecutado sobre este modelo.
- Una unica pregunta de eleccion por peticion, con criterios indexados como A, B, C, etc.; otras formas lanzan `Unsupported`.
- Solo admite el formato de prompt de tablero (board); el formato usado durante el entrenamiento difiere y no se distribuye en el repositorio.
- La cadena de tres etapas debe cargarse en orden estricto: cargar una cadena mas corta o en otro orden no lanza error y simplemente reduce la puntuacion, lo que puede pasar desapercibido en produccion.
- Requiere backend de atencion sdpa o eager; los kernels flash descartan silenciosamente la mascara 4D y el motor se niega a ejecutarse sobre ellos.
- Riesgo de alucinacion: no disponible en la informacion proporcionada, aunque al tratarse de una lectura de logits sin generacion el riesgo de texto inventado es estructuralmente bajo; el riesgo se traslada a la calibracion de las probabilidades.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de idioma: no disponible; el modelo no declara idiomas soportados.
- Restricciones de licencia: el modelo base es Apache-2.0 y el campo `license` cubre el codigo y los pesos de los adaptadores del repositorio; la nota de licencia de la model card queda truncada en la informacion disponible.
- Rendimiento bajo en R-Bench-M (accuracy 0,3654) y MMMU-Pro vision (accuracy 0,3867) respecto a otros benchmarks del conjunto, lo que sugiere dificultades en tareas de razonamiento visual complejo y lectura.
- Latencia p95 de 1.577 ms en una A10 para las filas mas costosas, relevante para despliegues con requisitos de tiempo real estricto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sherhom/evo-decision-vision-4b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de evaluacion Decision Index: https://github.com/apolinario/decision-index (commit 25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d)
- Documentacion de inferencia: `inference/README.md` dentro del repositorio del modelo
