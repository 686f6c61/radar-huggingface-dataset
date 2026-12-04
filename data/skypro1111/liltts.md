# skypro1111/liltts

## Resumen

liltts es un modelo de síntesis de voz (text-to-speech) para ucraniano desarrollado por el autor independiente skypro1111. Su particularidad es el tamano: aproximadamente 14 millones de parametros incluyendo el vocoder, lo que lo convierte en un TTS extremadamente ligero capaz de sintetizar mas rapido que el tiempo real en CPU y de ejecutarse integramente en el navegador mediante ONNX. Resuelve el problema de la sintesis de voz ucraniana con control emocional sin necesidad de infraestructura GPU.

El modelo ofrece dos voces (Siren, femenina; Boyd, masculina), doce etiquetas de estilo emocional (excited, angry, happy, annoyed, sad, surprised, thoughtful, curious, whispers, shouting, sarcastic, laughing) y risa escrita directamente en el texto. La salida es mono a 24 kHz.

Es relevante por su enfoque de eficiencia: demuestra que un pipeline TTS completo (modelo acustico, etapa mel y etapa de onda) puede caber en un checkpoint de 1 GB de repositorio y ejecutarse en hardware modesto, con exportacion a ONNX y despliegue web. Se publica bajo licencia MIT para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico tipo FastSpeech/FastSpeech 2 (prediccion de duracion, pitch, voicing y loudness) + etapa mel + vocoder tipo Vocos con STFT inversa |
| Parametros totales | Aproximadamente 14 millones (incluyendo vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (sintesis por enunciado; el ONNX exportado sintetiza una utterance) |
| Tipos de cuantizacion | No disponible (se distribuye ONNX; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ucraniano (uk) unicamente |
| Licencia | MIT (pesos); codigo Apache-2.0; dataset CC BY 4.0 |
| Formato de pesos | PyTorch (`liltts.pt`) y ONNX (`onnx/model.onnx`, `web/model.onnx`) |
| Frecuencia de muestreo | 24 kHz, mono |
| Voces | 2 (Siren femenina, Boyd masculina) |
| Estilos | 12 etiquetas emocionales + neutro |
| Tamano del repo | 1.0 GB |

## Arquitectura y entrenamiento

El pipeline convierte texto en simbolos mediante reglas (conversion grafema-fonema con acentuacion automatica; las reglas de pronunciacion siguen el modulo uk-pron de Wiktionary y el acento proviene de ukrainian-word-stress). El modelo acustico predice primero la duracion de cada simbolo, despues pitch, voicing y loudness, y finalmente estados ocultos. Una etapa mel transforma esos estados en un espectrograma mel y una etapa de onda tipo Vocos genera el audio mediante STFT inversa.

El entrenamiento se realizo en fases: primero el modelo acustico base sobre habla leida de cinco voces (104.000 pasos); despues se anadieron las dos voces etiquetadas a partir del dataset `skypro1111/ukrainian_emotional_dataset` (unas 20 horas de grabaciones sinteticas, 208.000 pasos, siete voces antes de retirar las voces base), con etiquetas de estilo a la intensidad medida en cada grabacion y una palabra de foco marcada. La etapa de onda se entreno por separado sobre grabaciones (1.000.000 pasos) y despues mel y onda se afinaron conjuntamente sobre el modelo acustico congelado. El modelo se inspira en tiny-voca, FastSpeech/FastSpeech 2, Vocos, GrainSpeech, HiFi-GAN, UnivNet y Neural Homomorphic Vocoder.

## Capacidades

- Sintesis de voz en ucraniano con dos voces seleccionables (Siren, Boyd).
- Control emocional mediante doce etiquetas de estilo: excited, angry, happy, annoyed, sad, surprised, thoughtful, curious, whispers, shouting, sarcastic y laughing; sin etiqueta la voz es neutra.
- Parametro `style_strength` para graduar la intensidad del estilo (1 = intensidad de las grabaciones; por encima de ~1.5 puede aparecer un timbre metalico).
- Risa integrada en el texto (`ха-ха-ха`, `хе-хе`, `х-х`).
- Acentuacion automatica, con posibilidad de fijar el acento manualmente mediante `ˈ` o acento combinado tras vocal.
- Control de velocidad dentro del texto con marcas `[speed=0.7]...[/speed]`.
- Exportacion a ONNX para inferencia en servidor y en navegador.
- No se documenta soporte de tool calling, agentes ni otras modalidades.

## Casos de uso

- Lectura por voz de articulos y contenido web en ucraniano: el modelo sintetiza mas rapido que tiempo real en CPU, lo que permite generar audio bajo demanda en un servidor modesto sin GPU.
- Asistentes de voz embebidos en el navegador: la exportacion web (`web/`) carga el modelo ONNX directamente en la pagina, de modo que la sintesis ocurre en el cliente sin enviar texto a un servidor.
- Audiolibros y narracion con matices emocionales: las doce etiquetas de estilo y el control de velocidad permiten alternar tono neutro, sorpresa o susurro segun el pasaje.
- Contenido para redes y doblaje ligero: dos voces y estilos como `excited` o `sarcastic` cubren narraciones cortas y clips con intencion expresiva.
- Accesibilidad: lectura de pantalla para usuarios ucranianos con una huella de recursos minima, apta para dispositivos de gama baja.
- Prototipado e investigacion en TTS: los checkpoints de entrenamiento publicados (`training/`) y los scripts del repositorio permiten reproducir o continuar el entrenamiento con nuevas voces o estilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que el modelo habla mas rapido que el tiempo real en CPU, sin cifras concretas de latencia ni de calidad (MOS u otras metricas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano (~14 M de parametros) el modelo es apto para CPU y cabria holgadamente en cualquier GPU consumer.
- GPU recomendadas: no necesarias; cualquier GPU consumer (por ejemplo, serie RTX 4090 o inferior) puede ejecutarlo, pero el caso de uso declarado es CPU.
- Cabe en GPU consumer: si, sin restricciones practicas dado el tamano.
- Opciones de despliegue: paquete propio `liltts` (CLI `liltts speak` y API Python), ONNX Runtime (servidor y navegador). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mas rapido que tiempo real en CPU segun el autor; sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/entrada | Licencia | Notas |
|---|---|---|---|---|---|
| liltts | ~14 M (con vocoder) | Ucraniano | Texto por enunciado | MIT (pesos) | Estilos emocionales, ONNX y navegador |
| Piper | No disponible en la informacion | Multiples (incluye varios idiomas) | Texto por enunciado | MIT (tipicamente) | TTS ligero para CPU; comparacion no verificada en esta ficha |
| Coqui TTS (modelos ligeros) | No disponible en la informacion | Multiples | Texto por enunciado | Varía por modelo | Framework generalista; comparacion no verificada |

No se dispone de datos verificados de rendimiento comparado con alternativas en la informacion proporcionada; la tabla solo situa categorias, no resultados medidos.

## Limitaciones y advertencias

- El modelo es pequeno y se entreno sobre grabaciones sinteticas: puede leer mal palabras raras y nombres propios.
- Confunde el acento en palabras escritas igual pero acentuadas de forma distinta.
- Habla unicamente ucraniano; no admite otros idiomas.
- Por encima de `style_strength` ~1.5 la voz puede adquirir un timbre metalico.
- Riesgo de alucinacion acustica y de pronunciacion incorrecta en entradas fuera de dominio.
- El ONNX exportado sintetiza un enunciado por grafo, lo que limita el procesamiento por lotes o de textos muy largos sin troceado previo.
- La licencia MIT de los pesos permite uso comercial, pero el codigo es Apache-2.0 y el dataset CC BY 4.0; conviene revisar las condiciones de cada componente.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica del rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/liltts
- Codigo (inferencia, ONNX, exportacion web, preparacion de datos y entrenamiento): https://github.com/skypro1111/liltts
- Demo en navegador: https://tts.skravchenko.dev
- Dataset: https://huggingface.co/datasets/skypro1111/ukrainian_emotional_dataset
