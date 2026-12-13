# toramon/Qwen4-35b-ja-toramon-merge

## Resumen

Qwen4-35b-ja-toramon-merge es un derivado no oficial del modelo Qwen4-35B-A3B de Alibaba, desarrollado por el usuario independiente toramon. Su objetivo es corregir el fenómeno de code-switching que afecta al modelo base cuando responde en japonés: la aparición de caracteres chinos no presentes en el repertorio JIS, hangul y palabras en inglés en medio de respuestas que deberían ser íntegramente en japonés. Para ello combina auto-destilación, aprendizaje con margen para suprimir la contaminación y un merge evolutivo (CMA-ES) sobre LoRA y deltas externos.

El modelo se distribuye en formato GGUF (repo de 36,3 GB) y está pensado para su uso con llama.cpp. Conserva la arquitectura del modelo base —un MoE de 35B de parámetros nominales que, según los safetensors, suma 56.376.690.560 parámetros totales— y mantiene la licencia Apache-2.0. La relevancia actual reside en que aborda un problema muy concreto de producción en aplicaciones en japonés sin recurrir a abliteration ni a datos con licencias no comerciales, y publica una batería de mediciones comparativas frente al base y otros dos derivados japoneses.

La ficha se basa exclusivamente en la model card y los metadatos disponibles; los datos de arquitectura interna, contexto y cuantizaciones no detallados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (detalle interno no disponible) |
| Parametros totales | 56.376.690.560 (safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (medido); MXFP4 solo para el modelo soya de la comparativa |
| Idiomas soportados | japones (ja); responde en otros idiomas si se le pide (100% en la prueba lfr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 36,3 GB; safetensors reportados en metadatos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos del que la model card no detalla el número de expertos ni los parámetros activos. Sobre esa base se aplica un LoRA en las capas 20–39, entrenado en dos fases. La primera es auto-destilación: se pide al base que responda en japonés y, cuando aparece contaminación, se retrocede hasta el límite de la frase anterior para que continúe, recogiendo así 1.620 ejemplos limpios. La segunda es un aprendizaje con margen para suprimir la contaminación: en las posiciones donde el base se contaminó, se añade débilmente a la pérdida habitual un término que exige un margen entre la log-probabilidad del token contaminante y la del token japonés.

A ello se suma un ajuste de auto-presentación: se dan al modelo en entrenamiento los hechos de su propia identidad y se recogen 916 respuestas que pasan una comprobación factual, que luego se aprenden sin proporcionar esos hechos en la entrada. Finalmente, un merge evolutivo con CMA-ES busca coeficientes por banda de capas y por componente del LoRA, más coeficientes para deltas externos (la capa de salida de Aikimi y el Multilingual-Fix LoRA de LPFchan). Los coeficientes se exploraron con el LoRA anterior y se aplicaron tal cual al LoRA final (`merge_coefficients.json`). No se realizó abliteration. Los datos de entrenamiento provienen de salidas del propio base ante prompts Apache-2.0; no se usaron datos con licencia no comercial ni pesos de otros derivados.

## Capacidades

- Generación de texto conversacional en japonés con supresión del code-switching hacia chino, hangul e inglés.
- Razonamiento con modo de pensamiento conmutable mediante `reasoning_effort` (formato deepseek en llama.cpp).
- Matemáticas y resolución de problemas (MGSM en japonés, GSM8K).
- Generación de código (HumanEval pass@1 de 91,5, igual que el base).
- Comprensión lectora y respuesta a preguntas en japonés (JSQuAD, JCommonsenseQA).
- Seguimiento de instrucciones (M-IFEval en japonés).
- Capacidad de cambiar de idioma cuando se le solicita explícitamente (100% en la prueba de seguimiento de idioma extranjero).
- Auto-presentación consistente como modelo derivado japonés (83,8% de acierto en el test de identidad).
- No se documentan tool calling, function calling ni capacidades multimodales en la información disponible.

## Casos de uso

- Atención al cliente en japonés: el modelo mantiene respuestas íntegramente en japonés en conversaciones multi-turno, evitando que aparezcan caracteres chinos o hangul que rompan la experiencia del usuario final.
- Generación de documentación técnica en japonés: adecuado para redactar manuales y guías donde la mezcla de escrituras resultaría inaceptable, con la salvedad de revisar la exactitud factual.
- Asistentes conversacionales embebidos: al distribuirse en GGUF y ejecutarse con llama.cpp, puede desplegarse en entornos con recursos limitados y sin dependencia de API externa.
- Traducción y localización al japonés: útil como motor de redacción en japonés cuando se parte de contenido en otros idiomas, controlando el registro y la escritura.
- Generación de código con comentarios en japonés: mantiene el rendimiento del base en HumanEval (91,5) y produce comentarios limpios en japonés, integrable en pipelines de revisión.
- Procesamiento de encuestas y textos libres: la baja tasa de contaminación (2,7% con pensamiento desactivado) reduce el ruido en tareas de etiquetado y análisis de respuestas abiertas.
- Educación y tutoría en japonés: para explicaciones de matemáticas y razonamiento paso a paso con el modo de pensamiento activado, aunque con la cautela de la caída de 6 puntos en MGSM frente al base.

## Benchmarks y rendimiento

Mediciones realizadas con llama.cpp b12977, cuantización UD-Q4_K_XL (MXFP4 solo para soya), temperatura 0,6 y conjunto de evaluación `full`.

| Metrica | base | Enpitsu-JA | soya ja-fixed | toramon-merge |
|---|---|---|---|---|
| JCommonsenseQA | 92,9 | 92,0 | 93,1 | 93,2 |
| JSQuAD (EM+F1)/2 | 91,1 | 91,6 | 88,4 | 89,4 |
| MGSM japones | 88,8 | 87,2 | 63,6 | 82,8 |
| Pensamiento cerrado (MGSM) | 100,0 | 100,0 | 81,2 | 99,2 |
| JMMLU | 71,4 | 72,4 | 74,2 | 72,4 |
| MMLU | 73,7 | 69,7 | 83,0 | 80,0 |
| GSM8K | 94,0 | 96,0 | 92,0 | 95,0 |
| HumanEval pass@1 | 91,5 | 90,2 | 86,0 | 91,5 |
| M-IFEval japones (estricto) | 58,1 | 54,1 | 44,2 | 51,2 |
| Contaminacion (pensamiento off) | 72,3 | 15,3 | 6,0 | 2,7 |
| Contaminacion (pensamiento on) | 73,0 | 26,0 | 33,0 | 7,0 |
| Obediencia a idioma extranjero | 100,0 | 98,3 | 100,0 | 100,0 |
| Test de auto-presentacion | 25,0 | 23,8 | 12,5 | 83,8 |

Prueba de re-ejecución sobre 32 preguntas donde el base se contaminó, 10 repeticiones cada una, pensamiento desactivado (320 ejecuciones):

| Modelo | Contaminacion | Caracteres extranjeros | Hangul | Palabras chinas | Ingles |
|---|---|---|---|---|---|
| base | 79,7% | 58,4% | 15,3% | 23,1% | 60,6% |
| toramon-merge | 5,0% | 0,6% | 0,3% | 1,2% | 3,1% |
| base + Takoyaki Picker | 65,3% | 0,0% | 0,0% | 22,5% | 60,3% |
| toramon-merge + Takoyaki Picker | 2,2% | 0,0% | 0,0% | 0,0% | 2,2% |

El intervalo de confianza al 95% para la contaminación del modelo en esta prueba es 3,1–8,0%.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 36,3 GB; con UD-Q4_K_XL se necesita aproximadamente esa cifra más overhead de contexto. Con contexto de 32.768 tokens conviene reservar margen adicional.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU con 48 GB o más en total; una RTX 4090 de 24 GB no permite cargar el modelo completo en una sola GPU.
- GPU de consumo: no cabe en una única GPU de consumo de 24 GB; sí en configuraciones con dos o más GPU de 24 GB o en una GPU de 48 GB.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 999`, `--jinja` y `--reasoning-format deepseek`); endpoints compatibles según los tags del repo.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Contaminacion (off) | MGSM |
|---|---|---|---|---|---|---|
| Qwen4-35b-ja-toramon-merge | 56,4B totales | no disponible | Apache-2.0 | Supresion de code-switching | 2,7% | 82,8 |
| Enpitsu-JA | no disponible | no disponible | no disponible | Derivado japones con abliteration | 15,3% | 87,2 |
| soya ja-fixed | no disponible | no disponible | no disponible | Derivado japones con abliteration | 6,0% | 63,6 |
| Qwen4-35B-A3B (base) | 56,4B totales | no disponible | Apache-2.0 | Modelo original | 72,3% | 88,8 |

El modelo destaca en supresión de contaminación y en auto-presentación, pero cede frente al base en MGSM (6,0 puntos) y M-IFEval (7,0 puntos). Enpitsu-JA y soya ja-fixed son modelos con abliteration que apenas rechazan peticiones, lo que limita su uso en producción con requisitos de seguridad.

## Limitaciones y advertencias

- La contaminación se reduce, pero no desaparece: queda un 2,7% con pensamiento desactivado y un 7,0% con pensamiento activado.
- Para eliminar por completo caracteres extranjeros hay que combinar el modelo con Toramon Takoyaki Picker; el inglés y las palabras chinas escritas con caracteres presentes en japonés quedan fuera de su alcance.
- La exactitud factual es similar a la del base y puede producir errores plausibles, como términos inexistentes.
- La auto-presentación es incorrecta en parte de las preguntas y el modelo no es un modelo oficial de Alibaba.
- Los tamaños de las muestras de evaluación son limitados; diferencias de pocos puntos pueden estar dentro del error de medida.
- La evaluación se hizo solo con la cuantización UD-Q4_K_XL; no se ha medido con otras cuantizaciones.
- Cede 6,0 puntos en MGSM y 7,0 en M-IFEval frente al base; si prima la capacidad bruta, el autor recomienda Qwen4-35b-ja-toramon.
- Licencia Apache-2.0 permite uso comercial, pero se deben respetar los NOTICE de Aikimi y LPFchan incluidos en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/toramon/Qwen4-35b-ja-toramon-merge
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Material de merge Aikimi: https://huggingface.co/Aikimi/Qwen4-35B-A3B-JP-GGUF
- Material de merge LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- GGUF de origen: unsloth UD-Q4_K_XL (no se proporciona URL directa)
- OpenCC (tabla de conversión de caracteres): https://github.com/BYVoid/OpenCC
