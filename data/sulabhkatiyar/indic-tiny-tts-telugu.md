# sulabhkatiyar/indic-tiny-tts-telugu

## Resumen

Indic Tiny TTS: Telugu es un modelo de sintesis de voz (text-to-speech) especifico para el idioma telugu, desarrollado por el usuario independiente sulabhkatiyar dentro de la coleccion Indic Tiny TTS Models, que agrupa doce modelos pequenos, uno por idioma, para once lenguas indias y el ingles indio. El modelo convierte texto en escritura telugu en audio de 24 kHz con dos voces disponibles, femenina y masculina, y esta disenado explicitamente para inferencia en CPU y dispositivos sin GPU.

La propuesta de valor del modelo es la relacion entre calidad y coste computacional: con un tamano declarado en la model card de 22,5 millones de parametros (el fichero safetensors real contiene 8.932.745 parametros) obtiene una tasa de error de caracteres (CER) de 1,99 % en 100 frases de noticias de FLORES-200, inferior a la de otros tres modelos abiertos de telugu y estadisticamente equivalente a la de modelos hasta 40 veces mas grandes como indic-parler-tts (937,8 M). En frases de test reservadas (300) alcanza un CER de 4,66 %.

Es relevante ahora porque demuestra que un modelo de menos de 10 MB de pesos puede igualar en inteligibilidad a sistemas de cientos de millones de parametros para una lengua de bajos recursos como el telugu, y porque se distribuye en formatos ONNX y safetensors con licencia CC-BY-4.0, lo que facilita su integracion en aplicaciones moviles, sistemas embebidos y pipelines de sintesis por lotes sin infraestructura de aceleracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS neuronal; la model card no detalla la topologia) |
| Parametros totales | 8.932.745 segun safetensors; la model card declara 22,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-voz, no generativo de texto) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors y ONNX |
| Idiomas soportados | telugu (te) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La model card no especifica la topologia interna del modelo (si es un VITS, un FastSpeech, un modelo basado en difusion o un transformer acustico). Lo que si documenta es el pipeline de entrenamiento: el modelo se entrena sobre sulabhkatiyar/indic-tts-mini-24k, un subconjunto derivado de sulabhkatiyar/indic-tts-multilingual-prepared que contiene las voces femenina y masculina de telugu del corpus AI4Bharat Rasa a 24 kHz. Es decir, el modelo aprende dos identidades de voz a partir de un dataset de un solo corpus de referencia, lo que explica que su evaluacion comparativa incluya como control a ai4bharat/vits_rasa_13, entrenado sobre las mismas voces.

El dato mas llamativo del entrenamiento es la eficiencia: la model card reporta 22,5 M de parametros y un repositorio de 0,2 GB, con pesos reales de 8,9 M de parametros en safetensors. No se documentan el numero de tokens de audio, las horas de entrenamiento, ni si hubo ajuste por RLHF (no aplicable en TTS) o decodificacion especulativa. La innovacion tecnica declarada es la relacion calidad/tamano y la velocidad: factor de tiempo real de 0,136 en un hilo de CPU x86, 0,026 en un hilo de CPU Apple M1 y 0,016 en GPU T4, es decir, entre 7 y 62 veces mas rapido que el tiempo real segun hardware.

## Capacidades

- Sintesis de voz a partir de texto en escritura telugu, con salida de audio a 24 kHz.
- Dos voces seleccionables, femenina y masculina, mediante el parametro `voice`.
- Inferencia en CPU sin GPU, con soporte para PyTorch y ONNX Runtime.
- Ejecucion en un solo hilo de CPU, lo que permite despliegue en dispositivos de bajos recursos.
- Generacion de audio mas rapida que el tiempo real en todos los entornos medidos (7x en Xeon, 38x en M1, 62x en T4).
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo texto-a-voz.
- Capacidad multilingue limitada al telugu; no traduce ni procesa otros idiomas.

## Casos de uso

- Lectura de noticias y articulos en telugu: el modelo obtiene su mejor CER (1,99 %) precisamente en frases de noticias de FLORES-200, por lo que es adecuado para sistemas de lectura automatica de prensa digital o boletines.
- Asistentes de voz para personas con discapacidad visual: al ejecutarse en CPU a 7x tiempo real en un Xeon y 38x en un M1, puede integrarse en lectores de pantalla sin depender de servicios en la nube.
- Audiolibros y contenido educativo: las dos voces permiten alternar narradores en materiales didacticos o cuentos, con sintesis por lotes a 62x tiempo real en una T4.
- Sistemas de anuncios y megafonia en transporte publico: la baja latencia en CPU y el formato ONNX permiten desplegar el modelo en dispositivos empotrados junto a los altavoces, sin conexion a internet.
- Integracion en aplicaciones moviles offline: el repositorio de 0,2 GB y los 8,9 M de parametros reales hacen viable empaquetar el modelo en una app Android o iOS para sintesis local.
- Generacion de voz para contenidos de accesibilidad web: convertir articulos y formularios administrativos en telugu a audio en el servidor con un solo hilo de CPU, reduciendo costes frente a APIs comerciales.
- Prototipado e investigacion en TTS para lenguas indias: sirve como linea base ligera y reproducible para comparar con modelos mayores en experimentos academicos.

## Benchmarks y rendimiento

Resultados de CER (menor es mejor) en 100 frases de noticias de FLORES-200, segun la model card:

| Modelo | Tamano | CER, % | Diferencia frente a este modelo (IC 95 %) | Resultado |
|---|---:|---:|---:|---|
| Este modelo | 22,5 M | 1,99 | | |
| ai4bharat/IndicF5 | 350,6 M | 1,29 | -0,70 [-1,10, -0,22] | mejor el suyo |
| AI4Bharat/Indic-TTS (te.zip) | 65,6 M | 2,00 | +0,01 [-0,37, +0,40] | equivalente |
| ai4bharat/indic-parler-tts | 937,8 M | 2,12 | +0,13 [-0,29, +0,54] | equivalente |
| SYSPIN/vits_Telugu_Female + Male | 29,1 M | 2,39 | +0,41 [-0,01, +0,83] | equivalente |
| rhasspy/piper-voices (te_IN) | 15,9 M | 2,97 | +0,98 [+0,43, +1,58] | mejor el nuestro |
| ai4bharat/vits_rasa_13 | 31,3 M | 3,56 | +1,57 [+0,91, +2,24] | mejor el nuestro |
| facebook/mms-tts-tel | 29,1 M | 4,59 | +2,60 [+1,97, +3,25] | mejor el nuestro |

Resultados en 300 frases de test reservadas:

| Modelo | Tamano | CER, % | Diferencia frente a este modelo (IC 95 %) | Resultado |
|---|---:|---:|---:|---|
| Este modelo | 22,5 M | 4,66 | | |
| AI4Bharat/Indic-TTS (te.zip) | 65,6 M | 5,20 | +0,53 [-0,48, +1,66] | equivalente |
| rhasspy/piper-voices (te_IN) | 15,9 M | 6,67 | +2,00 [+0,81, +3,17] | mejor el nuestro |
| SYSPIN/vits_Telugu_Female + Male | 29,1 M | 8,82 | +4,16 [+2,15, +6,33] | mejor el nuestro |
| facebook/mms-tts-tel | 29,1 M | 10,02 | +5,36 [+3,87, +7,09] | mejor el nuestro |
| ai4bharat/vits_rasa_13 (mismas voces) | 31,3 M | 6,78 | +2,12 [+1,17, +3,08] | mejor el nuestro |

Comparacion con modelos mayores en las mismas frases reservadas:

| Modelo | Tamano | Frases | CER, % | Este modelo, mismas frases, % | Diferencia (IC 95 %) | Resultado |
|---|---:|---:|---:|---:|---:|---|
| ai4bharat/IndicF5 | 350,6 M | 40 | 2,64 | 4,69 | -2,04 [-4,13, +0,14] | equivalente |
| ai4bharat/indic-parler-tts | 937,8 M | 40 | 3,15 | 4,69 | -1,53 [-2,94, -0,45] | mejor el suyo |

Velocidad medida (factor de tiempo real, menor es mas rapido):

| Hardware | Configuracion | Veces mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU, Kaggle) | PyTorch, 1 hilo | 7x | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38x | 0,026 |
| NVIDIA T4, GPU | PyTorch | 62x | 0,016 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; el modelo cabe en memoria RAM de cualquier dispositivo moderno. Los pesos safetensors ocupan del orden de decenas de MB (8,9 M de parametros).
- GPU recomendadas: no requiere GPU. Funciona en CPU x86 y Apple Silicon. En GPU, una NVIDIA T4 es suficiente y ofrece 62x tiempo real.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque no es necesario usarla.
- Opciones de despliegue: PyTorch nativo y ONNX Runtime, ambos documentados en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput: factor de tiempo real de 0,136 en un hilo de CPU Xeon, 0,026 en un hilo de M1 y 0,016 en T4. En la comparacion con modelos mayores, la model card afirma que es aproximadamente 120 veces mas rapido que indic-parler-tts en T4 y unas 169 veces mas rapido que IndicF5 en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | CER FLORES-200, % | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Indic Tiny TTS: Telugu (este) | 22,5 M (8,9 M reales) | Telugu | 1,99 | CC-BY-4.0 | Hugging Face, ONNX + safetensors |
| ai4bharat/IndicF5 | 350,6 M | Multiples idiomas indios | 1,29 | no disponible en la informacion | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | Multiples idiomas indios | 2,12 | no disponible en la informacion | Hugging Face |
| AI4Bharat/Indic-TTS (te.zip) | 65,6 M | Telugu | 2,00 | no disponible en la informacion | GitHub |
| rhasspy/piper-voices (te_IN) | 15,9 M | Telugu | 2,97 | no disponible en la informacion | Hugging Face / GitHub |

El modelo se posiciona como la opcion mas ligera con calidad equivalente a modelos 15-40 veces mayores, superando a Piper y a mms-tts-tel en inteligibilidad. Solo IndicF5 lo supera de forma estadisticamente significativa en FLORES-200, a costa de 15 veces mas parametros y una velocidad mucho menor.

## Limitaciones y advertencias

- Solo soporta telugu; no procesa otros idiomas ni transliteraciones de forma fiable.
- El CER en frases reservadas (4,66 %) es mas del doble que en noticias (1,99 %), lo que indica degradacion fuera del dominio periodistico.
- Entrenado unicamente con las voces de AI4Bharat Rasa; la variedad de hablantes, acentos regionales y estilos es limitada a dos voces.
- No se documentan sesgos especificos, pero al derivar de un corpus unico puede reproducir caracteristicas prosodicas y de pronunciacion de esos hablantes.
- Riesgo de alucinacion acustica: como todo TTS, puede generar pronunciaciones erroneas en palabras poco frecuentes, nombres propios y numeros.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero obliga a citar al autor y no permite imponer restricciones adicionales.
- La model card declara 22,5 M de parametros mientras que el safetensors contiene 8,932,745; conviene verificar el conteo real antes de dimensionar infraestructura.
- No se documenta la arquitectura interna ni el proceso de entrenamiento, lo que dificulta la reproducibilidad y la auditoria tecnica.
- El campo `inference: false` en los metadatos de Hugging Face sugiere que el widget de inferencia no esta habilitado, aunque el modelo es ejecutable localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-telugu
- Coleccion Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset multilingue preparado: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Corpus AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
- Modelo ai4bharat/IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo ai4bharat/indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Voces Piper para telugu: https://huggingface.co/rhasspy/piper-voices
- Modelo facebook/mms-tts-tel: https://huggingface.co/facebook/mms-tts-tel
