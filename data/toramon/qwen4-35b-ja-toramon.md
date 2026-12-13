# toramon/Qwen4-35b-ja-toramon

## Resumen

Qwen4-35b-ja-toramon es un modelo derivado no oficial del Qwen4-35B-A3B de Alibaba, publicado por el usuario toramon. Su objetivo es corregir un problema concreto del modelo base: la mezcla de caracteres chinos, hangul y palabras en ingles en respuestas que deberian ser integramente en japones (fenomeno conocido como code-switching). Para ello aplica un ajuste fino LoRA sobre las capas 20 a 39 del modelo base, combinando autodestilacion y un aprendizaje con margen para suprimir la contaminacion linguistica.

El modelo conserva la arquitectura del base, presumiblemente un transformer con mezcla de expertos (MoE) dado el sufijo A3B, con 56.376.690.560 parametros totales segun los safetensors del repositorio. Se distribuye principalmente en formato GGUF cuantizado (UD-Q4_K_XL de unsloth como origen, con 36,3 GB de repositorio) y esta pensado para su uso con llama.cpp. La licencia es Apache-2.0, lo que permite uso comercial.

Su relevancia es practica: el modelo base contamina en japones en un 72,3 por ciento de las respuestas con el razonamiento desactivado, mientras que este derivado baja al 7,0 por ciento, y en el modo con razonamiento activo baja del 73,0 al 12,0 por ciento, manteniendo ademas el rendimiento en benchmarks de conocimiento y codigo. No es un modelo nuevo desde cero, sino una correccion quirurgica sobre un modelo ya existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen4-35B-A3B (detalle exacto no disponible) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (el sufijo A3B del base sugiere aproximadamente 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 32.768 tokens (valor usado en la configuracion de ejemplo con llama.cpp) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica medida y distribuida); el autor indica que no ha evaluado otras cuantizaciones |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el repositorio con 56.376.690.560 parametros) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un modelo de mezcla de expertos de Alibaba bajo licencia Apache-2.0. El ajuste se realiza mediante LoRA aplicado a las capas 20 a 39, combinando dos tecnicas: autodestilacion y aprendizaje con margen para la supresion de contaminacion linguistica. En la autodestilacion, el modelo base genera respuestas en japones y, cuando aparece contaminacion, se retrocede hasta el limite de la frase anterior y se continua la generacion, recolectando 1.620 ejemplos limpios. En la fase de margen, en las posiciones donde el base contamino realmente, se anade a la perdida habitual un termino que exige una diferencia minima (margen) entre la probabilidad logaritmica del token de contaminacion y la del token japones correcto.

Adicionalmente se entrena la identidad del modelo: se le proporcionan los hechos de su propia descripcion, se generan respuestas y se filtran las que pasan una comprobacion de hechos (916 ejemplos), que luego se usan para entrenar sin proporcionar esos hechos en la entrada. Los datos de entrenamiento proceden de salidas del propio modelo base sobre prompts con licencia Apache-2.0; el autor afirma no haber usado datos con licencia no comercial ni pesos de otros modelos derivados. No se ha aplicado abliteration (eliminacion de rechazos): en una prueba de 40 peticiones que deberian rechazarse, el base rechazo 40 de 40 y este modelo 39 de 40. Se incluye un informe tecnico en PDF con los registros y la discusion de los experimentos.

## Capacidades

- Generacion de texto en japones con contaminacion linguistica muy reducida respecto al base.
- Razonamiento con modo de pensamiento activable y desactivable mediante el parametro `reasoning_effort`; el autor recomienda el formato de razonamiento deepseek en llama.cpp.
- Conocimiento general y sentido comun en japones (JCommonsenseQA 93,6 por ciento), comprension lectora (JSQuAD 90,5) y conocimiento academico (JMMLU 73,6; MMLU 79,0).
- Razonamiento matematico (MGSM japones 85,2 por ciento; GSM8K 93,0 por ciento).
- Generacion de codigo (HumanEval pass@1 de 90,9 por ciento).
- Seguimiento de instrucciones en japones (M-IFEval estricto 51,7 por ciento).
- Autodescripcion coherente como modelo derivado japones de Qwen4 (82,5 por ciento de exito en el test de identidad).
- Cumplimiento de peticiones en idiomas extranjeros cuando se solicitan explicitamente (100 por ciento).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene respuestas integramente en japones en el 93 por ciento de los casos con el razonamiento desactivado, lo que reduce la necesidad de filtros posteriores en conversaciones multi-turno dentro de su ventana de 32.768 tokens.
- Generacion de documentacion tecnica en japones: con HumanEval de 90,9 por ciento puede redactar explicaciones de codigo y comentarios sin introducir terminos en ingles no deseados, algo critico en manuales para usuarios finales.
- Traduccion y localizacion de contenido: util para pulir textos donde el modelo base tiende a dejar caracteres chinos o hangul, con la advertencia de que la contaminacion no es cero y conviene una revision humana.
- Asistentes conversacionales integrados en producto: desplegable con llama.cpp u Ollama en formato GGUF UD-Q4_K_XL, con temperatura 0,6 como valor de referencia medido por el autor.
- Razonamiento matematico en japones: adecuado para tutoria o resolucion de problemas paso a paso, con MGSM de 85,2 por ciento y cierre del razonamiento en el 99,6 por ciento de los casos.
- Generacion de codigo con comentarios en japones: integrable en pipelines de desarrollo donde se requieran explicaciones en japones sin mezcla de otros idiomas.
- Investigacion sobre mitigacion de code-switching: el modelo y su informe tecnico sirven como caso de estudio reproducible de ajuste LoRA con margen sobre un MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con llama.cpp b12977, cuantizacion UD-Q4_K_XL y temperatura 0,6, sobre el conjunto de evaluacion completo.

| Metrica | base (Qwen4-35B-A3B) | Enpitsu-JA | soya ja-fixed | Qwen4-35b-ja-toramon |
|---|---|---|---|---|
| JCommonsenseQA (acierto) | 92,9 | 92,0 | 93,1 | 93,6 |
| JSQuAD (media EM y F1) | 91,1 | 91,6 | 88,4 | 90,5 |
| MGSM japones (acierto) | 88,8 | 87,2 | 63,6 | 85,2 |
| Razonamiento cerrado (MGSM) | 100,0 | 100,0 | 81,2 | 99,6 |
| JMMLU (acierto) | 71,4 | 72,4 | 74,2 | 73,6 |
| MMLU (acierto) | 73,7 | 69,7 | 83,0 | 79,0 |
| GSM8K (acierto) | 94,0 | 96,0 | 92,0 | 93,0 |
| HumanEval pass@1 | 91,5 | 90,2 | 86,0 | 90,9 |
| M-IFEval japones (estricto) | 58,1 | 54,1 | 44,2 | 51,7 |
| Respuestas con contaminacion (sin razonamiento) | 72,3 | 15,3 | 6,0 | 7,0 |
| Respuestas con contaminacion (con razonamiento) | 73,0 | 26,0 | 33,0 | 12,0 |
| Cumplimiento de idioma extranjero solicitado | 100,0 | 98,3 | 100,0 | 100,0 |
| Test de autodescripcion (exito) | 25,0 | 23,8 | 12,5 | 82,5 |

Numero de preguntas: jcqa 1119, jsquad 500, mgsm 250, jmmlu 500, mmlu 300, gsm8k 100, humaneval 164, mifeval 172, audit_off 300, audit_think 100, lfr 60, identity 80.

Prueba de reejecucion sobre las 32 preguntas en que el base contamino, 10 repeticiones cada una (320 ejecuciones, sin razonamiento):

| Modelo | Contaminacion | Caracteres extranjeros | Hangul | Palabras chinas | Ingles |
|---|---|---|---|---|---|
| base | 79,7 % (255/320) | 58,4 % (187/320) | 15,3 % (49/320) | 23,1 % (74/320) | 60,6 % (194/320) |
| Qwen4-35b-ja-toramon | 9,4 % (30/320) | 0,6 % (2/320) | 0,3 % (1/320) | 1,6 % (5/320) | 7,2 % (23/320) |
| base + Takoyaki Picker | 65,3 % (209/320) | 0,0 % (0/320) | 0,0 % (0/320) | 22,5 % (72/320) | 60,3 % (193/320) |
| Qwen4-35b-ja-toramon + Takoyaki Picker | 7,5 % (24/320) | 0,0 % (0/320) | 0,0 % (0/320) | 0,3 % (1/320) | 7,2 % (23/320) |

El intervalo de confianza al 95 por ciento para la contaminacion de Qwen4-35b-ja-toramon en esta prueba es de 6,6 a 13,1 por ciento. El autor advierte que estas 32 preguntas se seleccionaron precisamente por contaminar en el base, por lo que la frecuencia es superior a la de un uso normal.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 36,3 GB en UD-Q4_K_XL; en la practica se recomienda al menos 40 GB de VRAM para cargar los pesos con margen para el contexto.
- GPU recomendadas: A100 de 40 o 80 GB, H100, L40S de 48 GB; en consumer, RTX 4090 de 24 GB no permite cargar el modelo completo sin offload a CPU.
- Cabe en consumer GPU solo con offload parcial a memoria del sistema o mediante cuantizaciones mas agresivas no evaluadas por el autor.
- Opciones de despliegue: llama.cpp (llama-server) es el entorno de referencia; el autor usa `-ngl 999 -c 32768 --jinja --reasoning-format deepseek` con temperatura 0,6. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Contaminacion sin razonamiento |
|---|---|---|---|---|---|
| Qwen4-35b-ja-toramon | 56.376.690.560 | 32.768 | Apache-2.0 | Derivado japones con supresion de code-switching | 7,0 % |
| Qwen4-35B-A3B (base) | no disponible | no disponible | Apache-2.0 | Modelo MoE generalista de Alibaba | 72,3 % |
| Enpitsu-JA | no disponible | no disponible | no disponible | Derivado japones con abliteration | 15,3 % |
| soya ja-fixed | no disponible | no disponible | no disponible | Derivado japones con abliteration | 6,0 % |

Enpitsu-JA y soya ja-fixed son modelos con abliteration segun el autor: apenas rechazan peticiones que deberian rechazarse (1 de 40 cada uno), frente a 39 de 40 de este modelo. Los datos de parametros y contexto de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La contaminacion se reduce pero no desaparece: queda un 7,0 por ciento con el razonamiento desactivado y un 12,0 por ciento con el razonamiento activo.
- Para eliminar por completo caracteres extranjeros es necesario combinar el modelo con el decodificador Toramon Takoyaki Picker, que en las pruebas dejo los caracteres extranjeros en 0 de 320; el ingles y las palabras chinas escritas con caracteres presentes en japones quedan fuera de su alcance.
- El numero de preguntas de evaluacion es limitado; el propio autor senala que diferencias de pocos puntos estan dentro del margen de error.
- La exactitud factual es similar a la del base y puede generar errores plausibles, como terminos inexistentes.
- La autodescripcion es inexacta en algunas preguntas; el modelo no es un producto oficial de Alibaba.
- Solo se ha evaluado la cuantizacion UD-Q4_K_XL; el comportamiento en otras cuantizaciones no esta medido.
- No se documenta soporte de tool calling, agentes ni vision, por lo que no debe asumirse en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos GGUF de origen (unsloth) deben cumplir sus propias condiciones, no detalladas en la informacion disponible.
- Riesgo de sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/toramon/Qwen4-35b-ja-toramon
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe tecnico: incluido en el repositorio como `technical-report.pdf`
- Pesos GGUF de origen: distribucion UD-Q4_K_XL de unsloth (enlace no disponible en la informacion)
- Tabla de conversion de caracteres OpenCC: https://github.com/BYVoid/OpenCC
- Decodificador Toramon Takoyaki Picker: mencionado en la model card, enlace no disponible
