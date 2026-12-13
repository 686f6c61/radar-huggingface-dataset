# unfold-labs/unfold-whistle-fr

## Resumen

unfold-whistle-fr es un ajuste fino (fine-tune) en francés del modelo de reconocimiento automático del habla (ASR) Whistle, desarrollado por Cactus Compute para ejecución en dispositivo (on-device). Lo publica unfold-labs, el equipo detrás de la aplicación Unfold Note, y es el modelo que dicha aplicación carga en el ordenador cuando el idioma hablado seleccionado es el francés. No es un modelo Whisper pese a la similitud de nombre: se trata de un decodificador propio de Cactus Compute, adaptado aquí mediante un adaptador LoRA sobre el checkpoint base.

La versión documentada es la `2026.11.10`, segunda entrega del ajuste, entrenada con casi el triple de audio de reuniones que la `2026.11.06` y con la misma receta. El objetivo declarado es mejorar la transcripción de reuniones de negocios en francés manteniendo un tamaño muy reducido (29,3 MB, 8 capas de decodificador, cuantización W4A8) que permita su despliegue local en el motor Cactus, incluso compilado a WASM.

Su relevancia práctica radica en que demuestra un flujo de especialización de un modelo ASR pequeño y on-device con datos privados de dominio (reuniones), a costa de un ligero deterioro en habla leída general. Es un caso útil para evaluar compromisos entre precisión de dominio, tamaño y latencia en entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador ASR propio de Cactus Compute (Whistle), 8 capas de decodificador; no es Whisper |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los clips de entrenamiento tienen como máximo 28 s; el pipeline corta pausas en piezas de hasta 25 s) |
| Tipos de cuantizacion | W4A8 (pesos de 4 bits, activaciones de 8 bits); el base dispone de variante de 2 bits |
| Idiomas soportados | Francés únicamente (uso previsto); el autor advierte de que la detección automática de idioma falla y lee inglés como francés |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cact` (motor Cactus); el checkpoint base se distribuye en safetensors |
| Tamano del fichero | 29,3 MB (`whistle-fr.cact`) |
| Modelo base | Cactus-Compute/whistle (checkpoint `checkpoints/whistle.safetensors`, revisión `741118687e1f`) |
| Metodo de ajuste | LoRA rango 16, alpha 32, fusión del 85 % del adaptador antes de la exportación a 4 bits |
| Version | 2026.11.10 (segunda release) |

## Arquitectura y entrenamiento

El modelo parte de Whistle, un sistema ASR de Cactus Compute pensado para inferencia en dispositivo, con un decodificador de 8 capas. Sobre ese checkpoint se entrena un adaptador LoRA de rango 16 y alpha 32 con la herramienta `cactus whistle finetune` (cactus-compute 4.0.1) en modo quantization-aware, es decir, con pesos de 4 bits durante el propio entrenamiento. La configuración usada fue tasa de aprendizaje 1e-3, 3 épocas y tamaño de lote 16. Antes de exportar a 4 bits, el 85 % del adaptador se fusiona en el modelo base (actualización escalada por 0,85).

Los datos de entrenamiento combinan tres fuentes. La principal son aproximadamente 62,9 horas de grabaciones de reuniones de negocios en francés de los dos fundadores de Unfold Note, segmentadas en 29.543 clips de hasta 28 segundos; ambos fundadores dieron su consentimiento y las grabaciones no se publican. Las etiquetas de destino no son transcripciones humanas, sino salidas de ASR: para 22,75 horas provienen de un reconocedor de servidor y para 40,2 horas de faster-whisper large-v3 ejecutado en local, con los tiempos de clip alineados mediante un alineador CTC francés. Además se incorporan 3.193 clips (10,3 horas) del split de entrenamiento francés de FLEURS (CC BY 4.0) para preservar francés general.

## Capacidades

- Reconocimiento automático del habla en francés, orientado a audio de reuniones y conversaciones de negocios.
- Funcionamiento on-device: el fichero `.cact` se carga en el motor Cactus, con soporte probado en WASM mediante `cactus-needle` 0.3.0.
- Segmentación implícita del pipeline: corte por pausas en piezas de hasta 25 segundos antes de la decodificación.
- Inferencia con cuantización W4A8, lo que reduce el coste de memoria y cómputo en CPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo, traducción ni diálogo; su salida es texto transcrito.
- Multilingüismo: no. Solo francés; el autor desaconseja explícitamente el modo de detección automática de idioma.

## Casos de uso

- Transcripción de reuniones de negocios en francés en local: es el caso de uso principal y para el que se entrenó; el modelo logra un WER del 33,2 % en reuniones reservadas del mismo dominio, frente al 41,2 % del base.
- Notas automáticas en aplicaciones de escritorio: Unfold Note lo emplea cuando el idioma elegido es francés, con un factor de tiempo real de 0,16 en un Intel i7-14700F, lo que permite transcribir en segundo plano sin GPU.
- Despliegue en navegador o entornos WASM: al compilarse con `cactus-needle` 0.3.0, encaja en aplicaciones web que necesitan ASR sin enviar audio a servidores.
- Procesamiento por lotes de grabaciones internas: con 29,3 MB y unos 120 MB por motor cargado, se pueden ejecutar varias instancias en una máquina modesta para transcribir archivos de reuniones almacenados.
- Transcripción de voz sintética francesa: obtiene un WER del 5,3 % en el conjunto de prueba de habla sintética del autor, útil para validar locuciones generadas o asistentes de voz.
- Prototipado de ASR especializado en dominio: sirve como referencia para equipos que quieran replicar el flujo de fine-tune LoRA quantization-aware de Cactus sobre datos propios.
- Evaluación comparativa de ASR en conversaciones reales: los resultados sobre SUMM-RE (WER del 44,9 % en conversaciones completas y 33,6 % en clips) permiten situarlo frente a otros sistemas en ese corpus.

## Benchmarks y rendimiento

Datos publicados por el autor. WER, menor es mejor. Decodificación con el pipeline propio de Unfold Note: corte por pausas en piezas de hasta 25 s e idioma forzado a francés.

| Conjunto de prueba | Base `whistle.cact` (`b358ddad`) | `2026.11.06` | `2026.11.10` |
|---|---|---|---|
| Reuniones reservadas: 13.414 clips de un fundador, frente a etiquetas ASR | 41,2 % | 36,2 % | **33,2 %** |
| SUMM-RE dev, 16 conversaciones completas, transcripciones humanas | 46,3 % | 45,4 % | **44,9 %** |
| SUMM-RE dev, 2.105 clips, transcripciones humanas | 35,8 % | 34,6 % | **33,6 %** |
| FLEURS francés test, 676 clips (habla leída) | **22,6 %** | 23,6 % | 24,1 % |
| Habla sintética francesa, 205 s | 7,3 % | 5,9 % | **5,3 %** |

En reuniones reservadas, los errores bajan un 19,6 % respecto al base y un 8,5 % respecto a `2026.11.06`. En FLEURS, el habla leída general empeora 1,6 puntos frente al base, lo que incumple la puerta de calidad de +1 punto fijada por el autor; la release se aprobó por decisión del propietario atendiendo a los resultados en reuniones.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. El motor Cactus consume unos 120 MB por instancia cargada, 17 MB más que el base de 2 bits.
- GPU recomendadas: no disponibles ni necesarias para el caso de uso previsto; el autor reporta medidas en un Intel i7-14700F.
- GPU de consumo: irrelevante para el despliegue objetivo; si se ejecuta en GPU, no hay datos publicados de rendimiento.
- Despliegue: motor Cactus (formato `.cact`), con `cactus-needle` 0.3.0 probado en WASM. No se distribuyen pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: factor de tiempo real de 0,16 en el Intel i7-14700F citado, es decir, aproximadamente 6,25 veces más rápido que el tiempo real.
- Almacenamiento: 29,3 MB para el fichero del modelo; el repositorio completo ocupa 0,1 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / segmento | WER francés de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| unfold-whistle-fr `2026.11.10` | ASR on-device especializado en reuniones | 29,3 MB (W4A8) | clips de hasta 25 s en el pipeline | 33,2 % en reuniones reservadas; 44,9 % en SUMM-RE completas | Apache 2.0 | Hugging Face, formato `.cact` |
| Cactus-Compute/whistle (base) | ASR on-device general | no disponible (variantes de 2 y 4 bits) | clips de hasta 25 s | 41,2 % en reuniones reservadas; 46,3 % en SUMM-RE completas; 22,6 % en FLEURS | no disponible en la información proporcionada | Hugging Face, safetensors y `.cact` |
| faster-whisper large-v3 | ASR generalista, usado aquí como generador de etiquetas | large-v3 (tamano no indicado en la información) | no disponible | no disponible como resultado propio en esta ficha | no disponible en la información proporcionada | no disponible en la información proporcionada |

No se dispone de datos de benchmarks de otros sistemas ASR franceses en la información proporcionada, por lo que la comparación cuantitativa se limita al modelo base y a las variantes del propio ajuste.

## Limitaciones y advertencias

- Sesgo de dominio y de hablantes: entrenado con reuniones de dos personas de una pequeña empresa, por lo que nombres y términos frecuentes en ese contexto son salidas más probables.
- Habla leída y francés no conversacional empeoran respecto al base: FLEURS sube de 22,6 % a 24,1 % de WER, 1,6 puntos por encima del base.
- Las referencias de las reuniones son a su vez salidas de ASR, no transcripciones humanas; los números de reuniones miden concordancia con esas etiquetas, no exactitud absoluta.
- Bucles de repetición: en conversaciones completas colapsa en un bucle de repetición algo más a menudo que el base (21 frente a 14 en las 16 conversaciones de SUMM-RE); el pipeline elimina el texto repetido, pero un uso sin ese postprocesado puede heredar el problema.
- Idioma: solo francés. Con detección automática de idioma lee inglés como francés; hay que forzar `fr`.
- Dependencia de formato: los pesos solo se distribuyen como `.cact`, lo que obliga a usar el motor Cactus y limita la integración con otras pilas de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de evaluación (FLEURS CC BY 4.0; SUMM-RE CC BY-SA 4.0, usado solo para evaluación).
- Datos privados no reproducibles: el corpus principal de entrenamiento no se publica, por lo que el ajuste no es replicable tal cual.
- Riesgo de alucinación en ASR: como todo sistema de reconocimiento, puede generar texto plausible donde el audio es ambiguo o ruidoso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unfold-labs/unfold-whistle-fr
- Modelo base: https://huggingface.co/Cactus-Compute/whistle
- Aplicación Unfold Note: https://unfoldnote.app
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset SUMM-RE: https://huggingface.co/datasets/linagora/SUMM-RE
- Web de Unfold: https://unfold.com/
