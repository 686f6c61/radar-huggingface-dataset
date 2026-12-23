# Nori103/Qwen4-35B-A3B-ja-clean-lora-v11

## Resumen

Qwen4-35B-A3B-ja-clean-lora-v11 es un adaptador LoRA (PEFT, rango 16) publicado por Nori103 sobre el modelo base `satost112/Qwen4-35B-A3B-ja-clean`, una variante en japones de Qwen4-35B-A3B. Su proposito concreto es reducir la fuga de palabras en ingles dentro de respuestas en japones, manteniendo las capacidades de razonamiento, traduccion y manipulacion de caracteres del modelo base. No es un modelo completo, sino un adaptador de unos 46 MB que se aplica sobre los pesos de ja-clean.

El modelo base pertenece a la familia Qwen4-35B-A3B, una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos (segun la nomenclatura A3B). El adaptador se ha entrenado con un objetivo combinado de entropia cruzada, destilacion sobre los top-20 tokens del modelo base y un termino de "unlikelihood" aplicado al token exacto donde se cuela una palabra inglesa o un caracter exclusivo del chino.

La relevancia practica es acotada pero clara: en 300 prompts japoneses de evaluacion, el adaptador baja las respuestas con al menos una palabra en alfabeto latino de 40 a 25 sin guard, y de 24 a 8-15 cuando se combina con un guard de decodificacion, sin degradar de forma apreciable la puntuacion de pfgen-bench (0,757 frente a 0,750). La model card advierte explicitamente de que las mediciones se hicieron con un motor local propio (Strata) y no con llama.cpp ni transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un modelo base MoE tipo Qwen4-35B-A3B |
| Parametros totales | No disponible para el adaptador (la model card indica 46 MB de pesos LoRA); el modelo base se denomina 35B-A3B |
| Parametros activos | No disponible (el modelo base es MoE, pero no se detalla el numero exacto de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (adaptador convertido con `convert_lora_to_gguf.py`); el base dispone de variante UD-Q4_K_XL |
| Idiomas soportados | japones (ja), ingles (en), chino (zh), coreano (ko) |
| Licencia | apache-2.0-and-qwen-community-license-1.0 (etiquetada como "other" en el campo license) |
| Formato de pesos | safetensors (PEFT) y GGUF |
| Rango LoRA | r = 16, alpha = 32, dropout = 0.05 |
| Tamano del repositorio | 0,1 GB |
| Modelo base | satost112/Qwen4-35B-A3B-ja-clean |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion y atencion lineal (`q/k/v/o_proj`, `key/value/out_proj`) y sobre el experto compartido (`gate/up/down_proj`) del modelo base. El entrenamiento partio de `Qwen/Qwen4-35B-A3B-FP8` sustituyendo los 15 tensores que ja-clean modifica por los valores de ja-clean, de modo que el adaptador se entrena sobre los pesos efectivos de ja-clean. Los expertos enrutados se mantuvieron congelados en INT4 y las proyecciones densas en BF16, sobre dos GPUs de consumo (RTX 5060 Ti de 16 GB y RTX 3060 de 12 GB).

La LoRA se inicializo a partir de un adaptador previo del autor (s218, entrenado con 870 ejemplos sobre los pesos oficiales) y se entreno durante 12 pasos adicionales; una comprobacion de perdida multilingue sobre un conjunto retenido detuvo el entrenamiento en el paso 24, y se publica el paso 12. La funcion de perdida combina entropia cruzada sobre el objetivo, destilacion hacia los top-20 tokens de ja-clean + s218 y un termino de unlikelihood con peso 0,5 sobre el token exacto donde se produjo la fuga de una palabra inglesa o de un caracter exclusivo del chino. La tasa de aprendizaje fue 5e-5.

El conjunto de entrenamiento se compone de 392 ejemplos de respuestas donde un guard tuvo que revertir una palabra inglesa o un caracter chino, 308 de retencion multilingue (traduccion hacia y desde japones, preguntas en otros idiomas), 119 de tareas de caracteres, 100 respuestas japonesas sin rollback, 91 de copia exacta de texto chino o coreano y 131 de prosa japonesa y habilidades basicas. La model card indica que no hay solapamiento entre prompts de entrenamiento y de evaluacion, comprobado por coincidencia exacta y subcadenas de 20 caracteres.

## Capacidades

- Generacion de texto en japones con menor incidencia de palabras en ingles que el modelo base ja-clean.
- Razonamiento: el modelo base mantiene capacidad de razonamiento segun la evaluacion "hard 10" (puntuacion 10, 9 y 10 en tres ejecuciones con el adaptador frente a 10 del base).
- Traduccion hacia y desde japones, con ejemplos de retencion multilingue en el entrenamiento.
- Manipulacion de caracteres: conteo, caracter n-esimo, kana y tareas similares ("characters 50" sube de 37,3 a 39,3 con el adaptador).
- Escritura en japones: correo comercial, ensayo, explicacion, reescritura de registro, refranes y argumentacion, con bandas de longitud de caracteres y sin palabras latinas ni han fuera de cp932.
- Copia exacta de texto chino y coreano (frases cortas tipo rotulo).
- Capacidad de vision heredada del modelo base: la evaluacion "image /8" obtiene 6 tanto en ja-clean como con el adaptador.
- Modo de pensamiento: la model card indica "thinking off" para las mediciones principales; la evaluacion "hard 10" se realizo con pensamiento activado.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de respuestas en japones en productos de atencion al cliente: el adaptador reduce la aparicion de palabras en ingles en las respuestas, lo que evita mezclas de idioma no deseadas en conversaciones con usuarios japoneses.
- Traduccion y localizacion de contenido hacia japones: el adaptador conserva las capacidades de traduccion del modelo base (308 ejemplos de retencion multilingue en el entrenamiento) y reduce la fuga de terminos en ingles en el texto generado.
- Redaccion de correo comercial y documentos formales en japones: el conjunto de evaluacion "Japanese writing" cubre seis tareas (correo comercial, ensayo, explicacion, reescritura de registro, refranes y argumentacion) con bandas de longitud y restricciones de caracteres latinos y han.
- Tareas de manipulacion de caracteres sobre texto japones: conteo de caracteres, extraccion del caracter n-esimo y conversion de kana, evaluadas en el conjunto "characters 50" con mejora de 37,3 a 39,3.
- Procesamiento de imagenes con texto chino o coreano: el modelo base incluye vision y el adaptador mantiene 6/8 en la evaluacion de imagenes (rotulos, recibos, graficos, tablas, copia de texto chino y coreano, conteo y colores).
- Despliegue en local con llama.cpp: el adaptador se distribuye en GGUF para cargarse con `llama-server -m <ja-clean GGUF> --lora Qwen4-35B-A3B-ja-clean-lora-v11.gguf`, lo que permite aplicar el ajuste sin reentrenar ni redistribuir el modelo base.
- Integracion en pipelines de generacion en japones que ya usen ja-clean: al ser un adaptador PEFT de 46 MB, se puede aplicar sobre el modelo base existente sin cambiar la infraestructura de inferencia.

## Benchmarks y rendimiento

Las mediciones proceden de compilaciones locales del motor Strata (LoRA en tiempo de ejecucion sobre un GGUF UD-Q4_K_XL de ja-clean) en un equipo con RTX 5060 Ti de 16 GB y RTX 3060 de 12 GB. La model card indica que no se ha medido el adaptador con llama.cpp ni con transformers.

Sin guard de decodificacion:

| Modelo | Respuestas con palabra en ingles /300 | Escritura japonesa /60 | pfgen-bench |
|---|---|---|---|
| ja-clean | 40 | 52 | 0,757 ± 0,024 (5 ensayos) |
| + v11 | 25 | 54 | 0,750 ± 0,006 (5 ensayos) |

Con guard de decodificacion (sesgo de logit por token y rollback cuando empieza una palabra extranjera; implementado en la compilacion local del autor, no en Strata publicada):

| Modelo | Respuestas con palabra en ingles /300 | Escritura japonesa /60 | characters 50 (3 ejecuciones) | hard 10 | image /8 | pfgen-bench |
|---|---|---|---|---|---|---|
| ja-clean | 24 | 56 | 37,3 | 10 | 6 | 0,745 ± 0,021 (5 ensayos) |
| + v11 | 8-15 (4 ejecuciones: 8, 15, 11, 12) | 54 | 39,3 | 10 / 9 / 10 | 6 | 0,748 ± 0,014 (15 ensayos) |

Notas de la model card: el recuento de palabras en ingles de la fila v11 proviene de cuatro ejecuciones entre el 12/15 y el 12/22 con compilaciones locales de Strata basadas en 0.2.31, 0.2.32 y 0.2.36; a temperatura 0,7 una sola ejecucion mueve varias respuestas, por lo que el valor 8 fue el mejor de ellos. El resto de columnas de la fila v11 corresponde a la ejecucion del 12/15. La fila de ja-clean uso una version anterior del guard; dos correcciones posteriores solo cambiaron como se juzgan los caracteres exclusivos del chino y el hangul, no las palabras inglesas, por lo que los recuentos de palabras en ingles son comparables, pero los de rollback no.

Definiciones: "Japanese writing" son 6 tareas con banda de longitud de caracteres y sin palabras latinas ni han fuera de cp932, 10 semillas a temperatura 0,3; las abreviaturas en mayuscula como CPU e IT no cuentan como fugas. "Characters 50" es un conjunto de preguntas de conteo y manipulacion de caracteres. "hard 10" son preguntas de razonamiento con pensamiento activado. "image" son 8 preguntas pequenas sobre imagenes (rotulo, recibo, grafico, tabla, copia de texto chino y coreano, conteo, colores).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; el modelo base es un MoE de 35B-A3B y la model card solo indica que las mediciones se hicieron con un GGUF UD-Q4_K_XL en dos GPUs de consumo (16 GB + 12 GB).
- GPU recomendadas: no disponible. Las mediciones se realizaron en una RTX 5060 Ti de 16 GB y una RTX 3060 de 12 GB.
- Cabe en GPU de consumo: si, segun la configuracion usada por el autor (dos GPUs de consumo con cuantizacion GGUF UD-Q4_K_XL).
- Opciones de despliegue: llama.cpp (`llama-server -m <ja-clean GGUF> --lora <adaptador GGUF>`) y PEFT con transformers (`adapter_model.safetensors` + `adapter_config.json` sobre `satost112/Qwen4-35B-A3B-ja-clean`). El autor uso un motor local propio, Strata, con LoRA en tiempo de ejecucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-clean | 35B-A3B (MoE) | No disponible | 40/300 respuestas con palabra inglesa sin guard; pfgen-bench 0,757 | No disponible | Hugging Face (satost112) |
| Qwen4-35B-A3B-ja-clean + LoRA v11 | 35B-A3B + LoRA r16 (46 MB) | No disponible | 25/300 sin guard; 8-15/300 con guard; pfgen-bench 0,750 | apache-2.0-and-qwen-community-license-1.0 | Hugging Face (Nori103) |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B (MoE) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo se ha medido con un motor local propio (Strata) sobre un GGUF UD-Q4_K_XL; la model card indica explicitamente que no se ha medido con llama.cpp ni con transformers, aunque el GGUF se genero con el script oficial de llama.cpp.
- El guard de decodificacion que produce los mejores resultados (8-15 respuestas con palabra inglesa) no esta en la version publica de Strata, solo en la compilacion local del autor.
- A temperatura 0,7 una sola ejecucion mueve varias respuestas: el valor 8 fue el mejor de cuatro ejecuciones (8, 15, 11, 12), por lo que la variabilidad es relevante.
- La licencia es "other" con nombre `apache-2.0-and-qwen-community-license-1.0`; las restricciones comerciales concretas dependen de la licencia comunitaria de Qwen y no se detallan en la informacion disponible.
- El adaptador esta entrenado para reducir fugas de ingles y caracteres exclusivos del chino en respuestas japonesas; no se han publicado evaluaciones de sesgo, alucinacion ni seguridad.
- El modelo base es un MoE de 35B-A3B: los requisitos de VRAM reales dependen de la cuantizacion y del backend, y no se detallan en la model card.
- Las mediciones de "hard 10" con pensamiento activado muestran 10 / 9 / 10 en tres ejecuciones, lo que indica cierta variabilidad en razonamiento.
- El contexto maximo del modelo base no se especifica en la informacion disponible.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Nori103/Qwen4-35B-A3B-ja-clean-lora-v11
- Modelo base: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- GGUF del modelo base: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean-GGUF
- Proyecto qwen4-ja-clean: https://github.com/skill-bridge/qwen4-ja-clean
- Motor Strata: https://github.com/Niko1221/Strata
- Issue de Strata sobre el guard de decodificacion: https://github.com/Niko1221/Strata/issues/8378
