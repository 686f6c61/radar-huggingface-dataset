# thangldw/wav2vec2-large-chinese-pinyin-tone-phoneme-ctc

## Resumen

wav2vec2-large-chinese-pinyin-tone-phoneme-ctc es un modelo de reconocimiento fonético del mandarín desarrollado por el usuario thangldw, concebido para retroalimentación de pronunciación: en lugar de transcribir texto, emite iniciales y finales de pinyin con su tono (por ejemplo `zh`, `ang1`). Se obtiene por ajuste fino con CTC de TencentGameMate/chinese-wav2vec2-large y se distribuye en dos formatos: pesos PyTorch completos en safetensors (315.722.645 parámetros) y una versión cuantizada a 4 bits en ONNX (`model_q4.onnx`) pensada para ejecutarse en el navegador con onnxruntime-web.

El entrenamiento utiliza alrededor de 300 horas de THCHS-30, AISHELL-3 y AISHELL-1, con etiquetas de pinyin y tonos hablados (aplicando sandhi tonal con pypinyin). Es relevante porque separa la evaluación de la pronunciación de la del reconocimiento de palabras: permite señalar qué inicial, final o tono se ha percibido mal, y su variante ONNX reduce los requisitos de despliegue lo suficiente para integrarse en una aplicación web de entrenamiento de pronunciación.

El modelo forma parte del proyecto Kowairo, un entrenador gratuito de pronunciación para hablantes de vietnamita, y su licencia Apache-2.0 permite uso comercial, aunque existen advertencias sobre las condiciones de WenetSpeech en los pesos de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (Transformer codificador con CTC) |
| Parametros totales | 315.722.645 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada limitada por la ventana de wav2vec2; el modelo se evalua con segmentos de audio de 16 kHz mono; no se declara un maximo explicito) |
| Tipos de cuantizacion | FP (safetensors) y 4 bits en MatMul (ONNX `model_q4.onnx`) |
| Idiomas soportados | chino (mandarin, `zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (`model_q4.onnx`), con `vocab.json`, `config.json`, `preprocessor_config.json` y tokenizer |

## Arquitectura y entrenamiento

Es un Wav2Vec2ForCTC ajustado desde `TencentGameMate/chinese-wav2vec2-large` (licencia MIT, preentrenado sobre WenetSpeech). La salida no es texto sino tokens fonéticos: una inicial o una final con tono, con marcos de aproximadamente 20 ms y cinco tonos (1-5, donde 5 es el neutro). La entrada esperada es audio de 16 kHz, mono, normalizado a media cero y varianza unitaria, con 0,2 s de silencio añadido a ambos lados.

Los datos de ajuste son THCHS-30 (OpenSLR 18), AISHELL-3 (OpenSLR 93) y AISHELL-1 (OpenSLR 33), con licencia Apache-2.0 y unas 300 horas en total. Las etiquetas provienen del pinyin de los corpus con los tonos tal como se pronuncian, aplicando sandhi tonal mediante pypinyin. No se indica el uso de RLHF ni DPO, algo esperable en un modelo CTC supervisado. El código de entrenamiento se encuentra en `tools/zh-train/` del repositorio de Kowairo.

## Capacidades

- Reconocimiento de fonemas del mandarín expresados como iniciales y finales de pinyin con marca de tono (1-5, con 5 para el neutro).
- Detección de errores de pronunciación: identifica qué inicial, final o tono se ha percibido con respecto a lo esperado, orientado a retroalimentación al aprendiente.
- Salida CTC a nivel de fotograma (20 ms), utilizable para alineamiento temporal de los fonemas.
- Inferencia en PyTorch con `transformers` (`Wav2Vec2ForCTC` y `Wav2Vec2Processor`).
- Inferencia cuantizada a 4 bits con `onnxruntime` y `onnxruntime-web`, apta para ejecución en navegador.
- No dispone de reconocimiento de texto, traducción, visión, audio, tool calling ni capacidades de agente.

## Casos de uso

- Retroalimentación de pronunciación en aplicaciones de idiomas: el modelo devuelve la secuencia de iniciales, finales y tonos percibidos, que la aplicación compara con la esperada para señalar errores concretos (por ejemplo, un tono intercambiado o una inicial mal articulada). Es el uso para el que fue diseñado en Kowairo.
- Detección de errores de tono en prácticas de lectura: con una precisión declarada del 98,8 % para marcar un tono objetivo intercambiado en FLEURS dev, se puede usar para señalar tonos incorrectos en ejercicios de lectura.
- Ejercicios de percepción y repetición en el navegador: la versión `model_q4.onnx` permite ejecutar la evaluación en el cliente con onnxruntime-web, sin enviar audio a un servidor.
- Evaluación automática de grabaciones de estudiantes en lote: procesando audio de 16 kHz mono con 0,2 s de silencio en los extremos, se obtiene la secuencia fonética por utterance para construir informes de progreso.
- Investigación en adquisición fonética de segunda lengua: la model card documenta evaluaciones con el corpus OMPAL de 46 aprendientes franceses (1749 emisiones), lo que facilita reproducir y comparar experimentos con datos de aprendientes.
- Alineamiento y análisis fonético de corpus de mandarín: los tokens por fotograma con marcos de 20 ms sirven para localizar en el tiempo cada inicial, final o tono dentro del audio.
- Filtrado de calidad de grabaciones: medir la proporción de iniciales y finales por debajo del umbral permite descartar muestras mal articuladas antes de incorporarlas a un corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre FLEURS mandarín (`cmn_hans_cn`), con umbrales ajustados en la mitad de un split y medidos en la otra, tal como ejecuta la aplicación:

| Medida | dev este modelo | dev modelo anterior | test este modelo | test modelo anterior |
|---|---|---|---|---|
| Tono reconocido en habla nativa | 97,4 % | 85,8 % | 96,6 % | 85,3 % |
| Nativos marcados erróneamente | 2,1 % | 10,2 % | 2,6 % | 10,0 % |
| Tono incorrecto marcado (tono objetivo intercambiado) | 98,8 % | 91,4 % | 98,4 % | 90,7 % |
| Iniciales y finales nativas por debajo del umbral | 1,5 % | 4,2 % | 1,5 % | 3,7 % |

FLEURS es exclusivamente habla leída de nativos. Sobre habla de aprendientes, con el corpus OMPAL (46 aprendientes franceses, 1749 emisiones, CC BY 4.0) y comparando el veredicto de "incorrecto" del modelo con la mayoría de tres evaluadores humanos:

| Sonido | F1 este modelo | F1 modelo anterior | Falsas alarmas este modelo | Falsas alarmas anterior | Errores detectados este modelo | Errores detectados anterior |
|---|---|---|---|---|---|---|
| Tono | 47,8 % | 45,3 % | 11,1 % | 18,6 % | 55 % | 65 % |
| Consonante | 29,9 % | 26,4 % | 5,0 % | 6,9 % | 62 % | 68 % |
| Vocal | 25,1 % | 19,0 % | 5,1 % | 7,9 % | 55 % | 56 % |

El autor advierte que los intervalos de confianza al 95 % de los F1 se solapan, por lo que la mejora en F1 es pequeña; un evaluador humano frente a los otros dos alcanza un F1 de tono del 55,6 % con un 4,4 % de falsas alarmas. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: no disponible en la información proporcionada. Como referencia de tamaño del repositorio, 1,5 GB, y los pesos completos suman 315.722.645 parámetros; la variante ONNX a 4 bits reduce de forma significativa el espacio necesario, pero no se indica la cifra exacta.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; la variante `model_q4.onnx` está pensada para onnxruntime-web, lo que sugiere ejecución en cliente (navegador), pero no se detalla el hardware probado.
- Opciones de despliegue: `transformers` (PyTorch, safetensors) y `onnxruntime` / `onnxruntime-web` (ONNX 4 bits). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Preprocesado obligatorio: 16 kHz mono, normalización a media cero y varianza unitaria, y 0,2 s de silencio a ambos lados.

## Comparativa con modelos similares

No se dispone de datos comparativos de terceros en la información proporcionada. La única comparación documentada es contra el "modelo anterior" del propio proyecto, con los resultados recogidos en la sección de benchmarks (por ejemplo, tono reconocido en FLEURS dev: 97,4 % frente a 85,8 %; nativos marcados erróneamente: 2,1 % frente a 10,2 %).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-large-chinese-pinyin-tone-phoneme-ctc | 315.722.645 | no disponible | FLEURS dev: 97,4 % tono; 2,1 % falsas alarmas en nativos | Apache-2.0 | Hugging Face (safetensors y ONNX) |
| Modelo anterior del proyecto | no disponible | no disponible | FLEURS dev: 85,8 % tono; 10,2 % falsas alarmas en nativos | no disponible | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluación en habla de aprendientes limitada: solo se midió con 46 hablantes franceses del corpus OMPAL; aprendientes con otras lenguas maternas pueden comportarse de forma distinta.
- F1 bajo en habla no nativa: 47,8 % en tono, 29,9 % en consonante y 25,1 % en vocal, con intervalos de confianza solapados respecto al modelo anterior. El autor recomienda explícitamente no usar el modelo como único juez de un aprendiente.
- El modelo emite fonemas, no texto: no sirve como sistema de transcripción de mandarín sin un componente adicional que reconstruya caracteres.
- Solo mandarín (`zh`); no se declara soporte de otras lenguas ni de variedades dialectales.
- FLEURS es habla leída nativa; el rendimiento en habla espontánea, ruido o canales telefónicos no está documentado.
- Licencia: los pesos se publican con Apache-2.0, pero el modelo base de Tencent se preentrenó con WenetSpeech, cuyos términos, según el autor, son de uso no comercial, mientras que los pesos publicados del base llevan MIT. Conviene revisar esta discrepancia antes de un despliegue comercial.
- Riesgo de alucinación en sentido estricto no aplica (es un modelo CTC), pero sí existe riesgo de etiquetar incorrectamente una pronunciación correcta (2,1-2,6 % de falsas alarmas en nativos) o de no detectar errores reales (los errores detectados oscilan entre el 55 % y el 62 % en aprendientes).
- Requisitos de preprocesado estrictos (16 kHz mono, normalización, 0,2 s de silencio añadido); desviaciones pueden degradar la salida sin aviso.
- Los resultados de benchmarks están marcados como no verificados por el autor en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thangldw/wav2vec2-large-chinese-pinyin-tone-phoneme-ctc
- Repositorio Kowairo: https://github.com/thangldw/kowairo
- Modelo base: `TencentGameMate/chinese-wav2vec2-large`
- Corpus OMPAL: https://github.com/phantomhsieh/OMPAL-corpus
- Datasets citados: AISHELL-1 y AISHELL-3 (OpenSLR 33 y 93), THCHS-30 (OpenSLR 18), FLEURS (google/fleurs, configuración `cmn_hans_cn`)
- Código de entrenamiento y calibración: `tools/zh-train/` y `tools/phoneme-calibrate-zh.py` en el repositorio de Kowairo; detalles de la evaluación en `tools/zh-train/l2/README.md`
