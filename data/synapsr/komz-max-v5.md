# Synapsr/komz-max-v5

## Resumen

Komz Max v5 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón y francés, desarrollado por Synapsr dentro de la familia Komz. Se distribuye como un fine-tuning de whisper-large-v3-turbo convertido a CTranslate2 y empaquetado para faster-whisper, lo que lo convierte en un reemplazo directo en infraestructuras que ya usan Whisper con ese runtime. Su objetivo es cubrir el bretón en sus cuatro dialectos —incluido el gwenedeg o vannetais, tradicionalmente mal atendido por los modelos multilingües genéricos— y el bilingüismo bretón-francés típico de la radio y los medios regionales.

La relevancia del modelo está en el salto cuantitativo frente a su predecesor, Komz Max v4: en el conjunto ciego de gwenedeg reduce el WER del 32,77 % al 12,50 % con prompt inicial, y en el conjunto limpio de radio baja de 17,22 % a 14,09 %. Son mejoras de entre 3 y 20 puntos porcentuales que sitúan al modelo en un rango utilizable para transcripción real, algo que hasta ahora era difícil de conseguir en bretón con modelos abiertos.

El repositorio ocupa 2,4 GB e incluye variantes FP16 (1,62 GB) e INT8 (819 MB), con licencia MIT para uso comercial. El modelo se apoya en la arquitectura transformer encoder-decoder de Whisper large-v3-turbo (aproximadamente 809 millones de parámetros) y hereda la ventana de contexto de audio de 30 segundos por segmento propia de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), convertido a CTranslate2 |
| Parametros totales | Aproximadamente 809 M (arquitectura whisper-large-v3-turbo; no confirmado de forma explicita en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (estandar de Whisper); contexto de texto por prompt inicial |
| Tipos de cuantizacion | FP16 (1,62 GB) e INT8 (819 MB) |
| Idiomas soportados | Breton (br, con dialectos gwenedeg/vannetais) y frances (fr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (para faster-whisper); no se distribuyen safetensors ni GGUF en el repo |

## Arquitectura y entrenamiento

El modelo parte de whisper-large-v3-turbo, un transformer encoder-decoder con decodificacion autoregresiva sobre ventanas de audio de 30 segundos. Sobre esa base, Synapsr aplica un fine-tuning orientado al bretón y al frances, y el resultado se convierte a CTranslate2 para su uso con faster-whisper, lo que habilita inferencia en FP16 e INT8 con aceleracion por CPU o GPU. El modelo base declarado del fine-tuning es Synapsr/komz-max-v4, de modo que v5 es una iteracion incremental sobre la version anterior de la familia.

La model card no detalla el volumen de tokens de audio, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el uso de un prompt inicial ("Gwenedeg") para mejorar el reconocimiento del dialecto vannetais, con una ganancia medible: 12,50 % de WER con prompt frente a 13,28 % sin el en el conjunto ciego de gwenedeg. Tambien se menciona la verificacion de ausencia de fuga de hablante, episodio, audio y texto (0/0) en los seis conjuntos de evaluacion, lo que refuerza la validez de las cifras reportadas.

## Capacidades

- Transcripcion de audio a texto en breton y frances, con soporte explicito de los cuatro dialectos del breton, incluido el gwenedeg.
- Reconocimiento bilingue breton-frances en una misma emision o conversacion, segun el conjunto de prueba French Radio 20.
- Decodificacion con beam search configurable (beam=1 y beam=5 documentados) y uso de prompt inicial para condicionar el dialecto o el dominio.
- Inferencia en FP16 e INT8 con perdida minima de precision: la diferencia de WER entre ambas precisiones es de decimas de punto en la mayoria de conjuntos.
- Integracion directa con faster-whisper y CTranslate2, lo que permite ejecucion en CPU y GPU sin cambios de codigo respecto a otros modelos Whisper.
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision ni tool calling; es un modelo estrictamente ASR.

## Casos de uso

- Transcripcion de archivo de radio y television en breton: el modelo esta entrenado y evaluado sobre emisiones de radio (Selaou-Expert-Clean, Selaou-Gold), por lo que es adecuado para digitalizar y buscar contenido audiovisual de medios regionales con un WER en torno al 14 %.
- Subtitulado automatico de contenido en gwenedeg: gracias al prompt inicial "Gwenedeg" y a un WER del 12,50 % en el conjunto ciego de vannetais, permite generar subtitulos utilizables en producciones de esa variante dialectal.
- Herramientas de accesibilidad para hablantes de breton: transcripcion en tiempo casi real de conversaciones y actos publicos con un modelo de 819 MB en INT8 que cabe en hardware modesto.
- Documentacion de patrimonio oral: transcripcion de entrevistas, cuentos y grabaciones dialectales para su catalogacion y consulta textual, con la ventaja de cubrir las cuatro variantes del breton.
- Atencion al ciudadano bilingue: integracion en servicios de transcripcion de llamadas o mensajes de voz en administraciones de Bretaña, donde se mezcla frances y breton en una misma interaccion.
- Investigacion linguistica: generacion de transcripciones anotadas para corpus de bretón con fines de estudio fonetico y lexico, con la posibilidad de comparar salidas FP16 e INT8 para analizar sensibilidad a la cuantizacion.
- Pipeline de subtitulado para plataformas de video: al ser compatible con faster-whisper, puede insertarse en flujos existentes de procesamiento por lotes en CPU o GPU sin reescribir la infraestructura.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Beam=5 salvo indicacion contraria.

| Conjunto de evaluacion | Precision | WER (%) | CER (%) |
|---|---|---|---|
| Selaou-Expert-Clean Breton Radio (365 s) | FP16 | 14,09 | 7,58 |
| Selaou-Expert-Clean Breton Radio (365 s) | INT8 | 14,42 | 7,76 |
| Selaou-Gold v1 Breton Radio (410 s) | FP16 | 14,11 | 7,54 |
| Selaou-Gold v1 Breton Radio (410 s) | INT8 | 14,42 | 7,72 |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 s), prompt "Gwenedeg" | FP16 | 12,50 | 4,42 |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 s), sin prompt | FP16 | 13,28 | 4,64 |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 s), prompt "Gwenedeg" | INT8 | 12,62 | 4,50 |
| Public Gold Breton Dev (2.725 s, completo) | FP16 | 37,40 | 20,09 |
| Public Gold Breton Dev (600 s, paridad v4) | FP16 | 39,15 | no disponible |
| Public Gold Breton Dev (2.725 s, completo) | INT8 | 37,48 | 20,23 |
| Mozilla Common Voice 22.0 Breton (2.865 s) | INT8, beam=1 | 4,75 | 1,19 |
| Mozilla Common Voice 22.0 Breton (2.865 s) | INT8, beam=5 | 5,37 | no disponible |
| Mozilla Common Voice 22.0 Breton (2.865 s) | FP16, beam=5 | 5,55 | no disponible |
| French Radio 20 Blind Bilingual (20 s) | FP16 | 11,28 | 5,32 |
| French Radio 20 Blind Bilingual (20 s) | INT8 | 11,47 | 5,29 |

Mejoras declaradas frente a Komz Max v4: -3,13 puntos de WER en Selaou-Expert-Clean, -20,27 puntos en el conjunto ciego de gwenedeg, -6,88 puntos en Public Gold Dev y -15,49 puntos en French Radio 20.

## Requisitos de hardware

- VRAM estimada: en FP16, alrededor de 1,8-2,2 GB incluyendo overhead de runtime; en INT8, en torno a 1,0-1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM funciona; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas. Para lotes grandes o muchas peticiones concurrentes conviene RTX 4090 o superior.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de escritorio o portatil con 4 GB o mas, e incluso en iGPU con suficiente memoria compartida.
- Despliegue: faster-whisper (runtime nativo), CTranslate2; tambien puede servirse mediante wrappers compatibles con la API de Whisper. No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas con este repo.
- Latencia y throughput: no se publican datos de latencia ni de throughput en la informacion disponible. La diferencia de calidad entre beam=1 y beam=5 en Common Voice (4,75 % frente a 5,37 % de WER en INT8) permite elegir beam=1 en escenarios de baja latencia con coste de precision moderado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER bretón reportado |
|---|---|---|---|---|---|
| Komz Max v5 | Aprox. 809 M (turbo) | 30 s por segmento | br, fr | MIT | 14,09 % (radio limpia), 4,75 % (Common Voice, INT8 beam=1) |
| Komz Max v4 | Aprox. 809 M (turbo) | 30 s por segmento | br, fr | MIT | 17,22 % (radio limpia), 32,77 % (gwenedeg ciego) |
| Whisper large-v3-turbo (original) | Aprox. 809 M | 30 s por segmento | Multilingue (99 idiomas) | MIT | No disponible en la informacion proporcionada |
| Whisper large-v3 (original) | Aprox. 1.550 M | 30 s por segmento | Multilingue (99 idiomas) | MIT | No disponible en la informacion proporcionada |

La comparacion con los Whisper originales es relevante porque Komz Max v5 hereda su arquitectura y su licencia, pero no se dispone de cifras de WER en bretón para esos modelos en la informacion consultada. El principal competidor directo documentado es la version anterior de la propia familia.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente (campo "verified: false" en el model-index).
- El WER en el conjunto Public Gold Dev completo es alto (37,40 %), lo que indica que el rendimiento varia mucho segun el dominio y la calidad del audio; no debe extrapolarse el 14 % de radio limpia a cualquier material.
- El modelo cubre unicamente breton y frances; no es un ASR multilingue general y no debe usarse para otros idiomas.
- El rendimiento en gwenedeg depende en parte del prompt inicial "Gwenedeg"; sin el, el WER sube de 12,50 % a 13,28 % en el conjunto ciego.
- No se documentan sesgos especificos, pero al entrenarse sobre radio y corpus publicos puede presentar peor rendimiento con hablantes de registros no representados (infantil, ancianos, audio telefonico ruidoso).
- Riesgo de alucinacion y bucles en pasajes musicales, ruido o silencios, comun en la familia Whisper; la model card destaca "0 loops" en sus conjuntos de prueba, pero no hay garantia fuera de ellos.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento originales de Whisper y de los corpus utilizados, no detalladas en la model card.
- No se distribuyen pesos en safetensors ni GGUF; la integracion esta pensada para faster-whisper y CTranslate2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-max-v5
- Modelo base: https://huggingface.co/Synapsr/komz-max-v4
- Sitio del proyecto Komz: https://komz.synapsr.io
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
- Mozilla Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
