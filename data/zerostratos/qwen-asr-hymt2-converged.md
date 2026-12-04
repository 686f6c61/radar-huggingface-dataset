# zerostratos/qwen-asr-hymt2-converged

## Resumen

zerostratos/qwen-asr-hymt2-converged es un ajuste fino de Qwen/Qwen3-ASR-0.6B, el modelo de reconocimiento automatico del habla de la familia Qwen3. El modelo realiza traduccion directa de voz a texto (speech-to-text translation, S2TT): recibe audio en indonesio o tailandes y genera la traduccion correspondiente en vietnamita, sin pasar por una transcripcion intermedia en el idioma origen. El autor del ajuste es el usuario de Hugging Face zerostratos, y el entrenamiento se ejecuto en notebooks de Kaggle.

El modelo parte del checkpoint base Qwen3-ASR-0.6B y se entrena con todos los parametros (full-parameter fine-tuning) sobre etiquetas derivadas de Hy-MT2, un sistema de traduccion automatica, durante aproximadamente 57.000 pasos. El checkpoint publicado corresponde al paso 51.122, seleccionado por parada temprana segun la NLL macro de validacion (0,6564). El resultado es un modelo especializado en una tarea muy concreta (indonesio/tailandes a vietnamita) con un unico prompt de entrenamiento fijo.

Su relevancia es acotada pero clara: demuestra que un ASR multilingue de 0,6B puede reconvertirse en un traductor de voz mediante ajuste fino completo con datos sinteticos de traduccion, y ofrece un artefacto ligero (1,9 GB en BF16) para experimentar con pipelines de traduccion de voz en idiomas del sudeste asiatico. No es un modelo generalista: su comportamiento fuera del prompt y los pares de idiomas entrenados no esta garantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder de audio + decoder transformer), ajuste fino completo |
| Parametros totales | 938.008.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | indonesio (id), tailandes (th) como entrada de audio; vietnamita (vi) como salida |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-ASR-0.6B |
| Tamano del repositorio | 1,9 GB |
| Precision de pesos | BF16 |
| Paso de entrenamiento publicado | 51.122 (de 57.372 totales) |
| Prompt de entrenamiento | "Translate the speech into Vietnamese. Output only the translation." |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-ASR-0.6B: un encoder de audio que procesa la senal de voz y un decoder de lenguaje que genera texto condicionado por la representacion acustica. El ajuste es de parametros completos (no LoRA ni adaptadores), lo que modifica todos los pesos del checkpoint base. Los pesos se publican en BF16 en formato safetensors.

El entrenamiento se realizo en dos fases sobre cuentas de Kaggle distintas: una primera ejecucion de Duy que alcanzo el paso 26.122, y una segunda de Anh que continuo desde ese punto reutilizando el optimizador guardado y aplicando parada temprana basada en validacion. Las etiquetas objetivo se generaron con Hy-MT2, es decir, el modelo aprende a imitar las traducciones de un sistema de traduccion automatica a partir del audio. El criterio de seleccion fue la NLL macro de validacion, minima en el paso 51.122 con 0,6564; el entrenamiento continuo hasta el paso 57.372. Se uso un unico prompt fijo de traduccion al vietnamita, lo que convierte la tarea en una traduccion de voz condicionada por instruccion.

## Capacidades

- Traduccion de voz a texto de indonesio a vietnamita.
- Traduccion de voz a texto de tailandes a vietnamita.
- Generacion directa de la traduccion sin transcripcion intermedia en el idioma origen.
- Condicionamiento por prompt de instruccion (entrenado con un prompt fijo de traduccion al vietnamita).
- Procesamiento de audio de entrada mediante el encoder de Qwen3-ASR.
- No se documentan capacidades de tool calling, agentes, vision, audio de salida ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de reuniones con hablantes de indonesio: el modelo puede recibir segmentos de audio de una reunion y emitir la traduccion al vietnamita para actas o subtitulos, aprovechando que evita el paso intermedio de transcripcion.
- Subtitulado de contenido audiovisual indonesio o tailandes para audiencias vietnamitas: integrado en un pipeline que segmenta el audio en fragmentos y llama al modelo por segmento, genera subtitulos traducidos sin necesidad de un traductor de texto separado.
- Atencion al cliente en centros de contacto del sudeste asiatico: traduccion en tiempo casi real de llamadas de clientes indonesios o tailandeses a agentes vietnamitas, con un modelo de 0,6B lo bastante ligero para desplegarse en infraestructura modesta.
- Investigacion en traduccion de voz de bajos recursos: punto de partida reproducible (notebook de Kaggle incluido) para estudiar ajuste fino completo con etiquetas sinteticas de un sistema MT.
- Prototipado de asistentes de viaje: traduccion de indicaciones habladas de un guia indonesio o tailandes a vietnamita en aplicaciones moviles, donde el tamano reducido del modelo permite inferencia en el dispositivo o en servidores pequenos.
- Evaluacion comparativa de S2TT: referencia para medir la calidad de traduccion de voz frente a pipelines en cascada (ASR mas MT) en el par indonesio/tailandes a vietnamita.
- Generacion de datos de entrenamiento: uso del modelo para producir traducciones al vietnamita de corpus de audio en indonesio y tailandes, que luego pueden filtrarse y reutilizarse en otros ajustes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la NLL macro de validacion en el paso seleccionado (0,6564), que no es directamente comparable con metricas estandar como BLEU, COMET o WER.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 2 GB solo para pesos (938 millones de parametros), mas el coste de activaciones y del encoder de audio; un presupuesto practico de 4-6 GB cubre la mayoria de escenarios.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, entre otras, con margen amplio.
- GPU de datacenter recomendadas para alto throughput: A100, H100 o L40S, aunque el modelo es pequeno y no las requiere para uso individual.
- Despliegue: al ser un modelo de la familia Qwen3-ASR, requiere un runtime que soporte la arquitectura qwen3_asr (por ejemplo, la implementacion de referencia de Qwen o transformers con soporte para dicho modelo). No se confirma soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Por el tamano, se espera una latencia baja por segmento de audio en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zerostratos/qwen-asr-hymt2-converged | 938 M | Traduccion voz a texto | id, th a vi | no disponible | Hugging Face |
| Qwen/Qwen3-ASR-0.6B | 0,6 B (clase) | Reconocimiento de voz | multilingue | no disponible en la informacion | Hugging Face |
| Whisper large-v3 | 1,55 B | Reconocimiento de voz | multilingue | MIT (segun informacion publica del modelo) | Hugging Face, OpenAI |

La comparacion con Whisper es solo orientativa: Whisper transcribe, no traduce voz directamente, por lo que un pipeline equivalente requeriria un modelo MT adicional. No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo se entreno para indonesio y tailandes como entrada y vietnamita como salida; otros idiomas o direcciones de traduccion no estan soportados de forma fiable.
- Dependencia del prompt: el entrenamiento uso un unico prompt fijo; desviarse de el puede degradar la calidad de forma impredecible.
- Etiquetas sinteticas: las traducciones objetivo provienen de Hy-MT2, por lo que el modelo hereda los sesgos y errores de ese sistema de traduccion.
- Riesgo de alucinacion: como modelo generativo, puede producir traducciones plausibles pero incorrectas, especialmente con audio ruidoso, acentos no vistos o solapamiento de hablantes.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (BLEU, COMET) frente a alternativas, lo que dificulta justificar su adopcion en produccion.
- Repositorio sin descargas ni likes y creado recientemente: no hay senales de validacion por parte de la comunidad.
- Contexto maximo de audio no documentado: se desconoce la duracion maxima de audio que el modelo procesa correctamente.
- Al derivar de Qwen3-ASR, pueden aplicar las restricciones de la licencia del modelo base, no confirmadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerostratos/qwen-asr-hymt2-converged
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Notebook de entrenamiento en Kaggle: https://www.kaggle.com/code/ngda3579/qwen-s2tt-hymt2-packed-convergence
