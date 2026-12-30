# Skelletunes/draw-seven-qwen3-4b-smoke

## Resumen

draw-seven-qwen3-4b-smoke es un ajuste fino de Qwen/Qwen3-4B publicado por el usuario Skelletunes, orientado a tareas de Magic: The Gathering dentro del proyecto draw-seven, un simulador de partidas en solitario ("goldfish") de Commander. El modelo recibe cartas o listas de mazo y debe devolverlas en el formato de efectos propio del simulador (descrito en docs/CARD_SCHEMA.md) o un analisis estructurado del mazo: bracket de Commander, lineas de victoria, velocidad de cierre, conteo de roles frente al bracket y consejos.

El modelo se presenta como un "smoke test" (prueba de humo) de un pipeline de ajuste fino: el entrenamiento registrado dura menos de 90 segundos. Las metricas publicadas no mejoran de forma consistente al modelo base: la fidelidad de lectura de cartas (f1, precision y recall) es 0,0 en ambos, y en tareas de mazo el ajuste empeora varios indicadores respecto a Qwen3-4B sin ajustar. Es, por tanto, un artefacto experimental de validacion de infraestructura mas que un modelo listo para produccion.

La relevancia practica es limitada y acotada al nicho de herramientas de analisis de Commander: sirve como referencia de como se estructura un dataset de cartas y mazos en JSON para simuladores, y como ejemplo de hasta donde llega un ajuste de 4B con pocos datos. Solo se distribuye en safetensors, sin pesos cuantizados publicados, y bajo licencia Apache 2.0, con el caveat adicional de la politica de contenido de fans de Wizards of the Coast.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen3-4B; no se detalla arquitectura del ajuste) |
| Parametros totales | No verificado en la informacion disponible (modelo base Qwen3-4B; recuento de parametros no verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (no se indica en la model card) |
| Tipos de cuantizacion | No disponible (solo safetensors; el repo no publica GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de la familia Qwen3, y se ajusta por fine-tuning para dos tareas concretas de draw-seven: convertir el texto de una carta en el esquema JSON de efectos del simulador y emitir un analisis JSON de mazos Commander (bracket, lineas de victoria, velocidad, conteo de roles y consejo textual). La model card indica que los objetivos de entrenamiento fueron verificados a mano o por el simulador, lo que sugiere un dataset pequeno y curado, no un corpus masivo.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni hiperparametros. El unico dato de entrenamiento visible es el bloque de resultados de entrenamiento con "train_runtime": 89.9364 segundos, lo que confirma que se trata de una ejecucion de prueba. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de JSON estructurado a partir de texto de cartas de Magic: The Gathering, siguiendo el esquema de efectos de draw-seven.
- Analisis de mazos Commander con campos bracket, wins, speed, counts, vs_bracket y advice.
- Generacion de texto en ingles dentro de los campos de consejo (advice), con referencias a cartas concretas.
- Capacidad de parsing: en el conjunto de evaluacion, el modelo genera JSON parseable en el 100 % de las cartas y en el 83,3 % de los mazos.
- Clasificacion de propiedades de carta (metrica matters_accuracy): 0,667 en el conjunto de prueba.
- Capacidad limitada de estimacion de velocidad de cierre (turn8_error de 0,122 en mazos).
- Razonamiento general, codigo, matematicas, vision o tool calling: no disponible en la informacion; no se documentan capacidades heredadas de Qwen3-4B en esta model card.

## Casos de uso

- Importacion de cartas para un simulador: el modelo convierte descripciones de cartas en JSON de efectos que el simulador puede ejecutar, aunque con f1 = 0,0 en el conjunto de prueba el campo de efectos practicamente no se puebla; util solo como prototipo de pipeline.
- Analisis automatizado de mazos Commander: dado un fichero de lista de 100 cartas, emitir un informe JSON con bracket estimado, conteos de interaccion, ramp, robo y tierras, y recomendaciones; utilidad limitada porque el bracket_accuracy publicado es 0,0.
- Validacion de listas de mazo: el modelo detecta listas mal formadas y devuelve objetos {"error": ...} explicando el problema (por ejemplo, listas de 52 o 99 cartas), lo que sirve como capa de prechequeo en una web de mazos.
- Generacion de textos de consejo: producir recomendaciones legibles en ingles sobre base de mana y lineas de juego, con menciones a cartas concretas del mazo.
- Banco de pruebas de pipelines de ajuste fino: dado que el entrenamiento dura ~90 s, sirve para validar scripts de entrenamiento, tokenizacion y evaluacion contra un dataset de dominio concreto antes de lanzar entrenamientos mayores.
- Extraccion de propiedades de cartas para bases de datos: clasificar cartas por atributos ("matters") con un 66,7 % de acierto, como etiquetado asistido que un humano revisa despues.
- Prototipo educativo de evaluacion de mazos: mostrar a usuarios principiantes por que un mazo con 36 tierras y 9 interacciones puede estar mal ajustado a su bracket, usando el campo vs_bracket.

## Benchmarks y rendimiento

Datos publicados en la model card sobre un conjunto mantenido fuera del entrenamiento (cartas y mazos):

| Tarea | Metrica | Text readers | Qwen3-4B base | Fine-tuned |
|---|---|---|---|---|
| carta | f1 | 0,0 | 0,0 | 0,0 |
| carta | matters_accuracy | 0,667 | 0,667 | 0,667 |
| carta | parsed | 1,0 | 0,667 | 1,0 |
| carta | precision | 0,0 | 0,0 | 0,0 |
| carta | recall | 0,0 | 0,0 | 0,0 |
| mazo | bracket_accuracy | – | 0,167 | 0,0 |
| mazo | bracket_calls | – | 0,075 | 0,0 |
| mazo | parsed | – | 0,833 | 0,833 |
| mazo | turn8_error | – | 0,154 | 0,122 |
| mazo | win_line_recall | – | 0,5 | 0,0 |

Lectura: el ajuste mejora el porcentaje de JSON parseable en cartas (0,667 a 1,0) y reduce ligeramente el error de turn8 en mazos (0,154 a 0,122), pero empeora bracket_accuracy (0,167 a 0,0) y win_line_recall (0,5 a 0,0). En general, el modelo no supera al base en las tareas sustantivas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia para un modelo de 4B en safetensors, la inferencia en bf16 requiere del orden de 8-9 GB de VRAM; en cuantizaciones de 4 bits, alrededor de 3-4 GB. Son estimaciones genericas, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion. Por tamano del modelo base, cabria en RTX 3090, RTX 4090, A10G, A100 y H100 sin problema en bf16.
- GPU de consumo: si cabe en GPUs consumer de 8 GB o mas en bf16, y en GPUs de 4-6 GB con cuantizacion 4-bit, aunque el repo no publica pesos cuantizados.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama son viables tecnicamente al ser safetensors de un transformer, pero requeririan convertir el modelo a GGUF o aplicar cuantizacion por cuenta del usuario. No hay ficheros GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas MTG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| draw-seven-qwen3-4b-smoke | 4B (base) | no disponible | f1 0,0; parsed carta 1,0; bracket_accuracy 0,0 | Apache 2.0 | Hugging Face, safetensors |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta ficha | f1 0,0; parsed carta 0,667; bracket_accuracy 0,167 | Apache 2.0 | Hugging Face, safetensors |
| Otros ajustes MTG | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El nombre "smoke" y el tiempo de entrenamiento de ~90 s indican que es una prueba de humo, no un modelo final: no debe usarse en produccion.
- f1, precision y recall en lectura de cartas son 0,0: aunque el JSON parsea, el contenido de efectos generado no coincide con el esquema esperado en el conjunto de evaluacion.
- bracket_accuracy es 0,0 en el ajuste, peor que el 0,167 del modelo base; cualquier recomendacion de bracket debe validarse con el simulador o con reglas explicitas.
- win_line_recall cae de 0,5 (base) a 0,0 tras el ajuste: no detecta lineas de victoria en el conjunto de prueba.
- Las muestras de mazos publicadas contienen campos genericos de relleno ("Card A", "Card B", shares y speed identicos entre mazos distintos) en el modelo base, y errores de validacion en el ajustado: riesgo alto de alucinacion estructural.
- Riesgo de alucinacion de cartas, reglas e interacciones: los ejemplos generados inventan combinaciones de efectos que no corresponden al texto real de las cartas.
- Licencia Apache 2.0 para el codigo y pesos, pero el contenido de Magic: The Gathering esta sujeto a la Wizards of the Coast Fan Content Policy: uso no oficial, no aprobado ni respaldado por Wizards; restricciones aplicables al uso comercial de contenido derivado de MTG.
- Idiomas no documentados: el modelo base es multilingue, pero el fine-tuning usa instrucciones y salidas en ingles; no hay garantia de calidad en castellano.
- Contexto no disponible: no se puede asumir la ventana de Qwen3-4B para procesar mazos completos de 100 cartas con facilidad.
- Dataset pequeno y no publicado: imposible evaluar sobreajuste, cobertura de cartas recientes o sesgos del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Skelletunes/draw-seven-qwen3-4b-smoke
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Proyecto draw-seven: https://github.com/AidanPlayfair/draw-seven
- Politica de contenido de fans de Wizards of the Coast: no disponible como enlace en la informacion proporcionada
- Paper, blog y demos: no disponibles en la informacion proporcionada
