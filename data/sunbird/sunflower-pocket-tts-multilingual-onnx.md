# Sunbird/sunflower-pocket-tts-multilingual-onnx

## Resumen

Sunflower Pocket TTS Multilingual ONNX es un modelo de sintesis de voz (text-to-speech) desarrollado por Sunbird, una organizacion centrada en tecnologias de lenguaje para idiomas africanos. Se trata de la version exportada a ONNX del modelo base Sunbird/sunflower-pocket-tts-multilingual-6l, pensada para su despliegue en entornos de borde (edge) mediante el runtime sherpa-onnx. El modelo cubre veinte idiomas, con un fuerte enfasis en lenguas africanas como el suajili, el yoruba, el hausa, el igbo, el amharico, el afrikans o el xhosa, ademas del ingles.

La relevancia del modelo reside en su enfoque: la mayoria de los sistemas TTS comerciales apenas cubren lenguas africanas de bajos recursos, y este modelo ofrece una alternativa abierta bajo licencia CC-BY-4.0 que puede ejecutarse localmente sin depender de servicios en la nube. El sufijo "pocket" y el sufijo "6l" del modelo base sugieren un diseno compacto orientado a dispositivos con recursos limitados, aunque no se han publicado especificaciones detalladas de arquitectura en la informacion disponible.

El repositorio ocupa aproximadamente 0,7 GB y esta disponible en formato ONNX, lo que facilita su integracion en aplicaciones moviles, navegadores y sistemas embebidos a traves de sherpa-onnx. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; el nombre del modelo base sugiere 6 capas, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion ONNX; el modelo base aparece como quantized) |
| Idiomas soportados | ach, af, en, ee, ff, ha, ig, ki, rw, lgg, ln, lg, luo, nyn, st, sw, teo, tn, xh, yo (20 idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (runtime sherpa-onnx) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. El identificador del modelo base (sunflower-pocket-tts-multilingual-6l) sugiere una red de seis capas, lo que encajaria con un diseno compacto orientado a inferencia en dispositivo, pero este dato no esta confirmado en la documentacion disponible. El modelo es un sistema de sintesis de voz, no un modelo de lenguaje generativo de texto, por lo que su pipeline es text-to-speech.

Tampoco se han publicado datos sobre el volumen de entrenamiento, la composicion del corpus multilingue, el uso de tecnicas de alineamiento o prosodia, ni sobre posibles fases de ajuste fino. La unica informacion tecnica contrastable es que se distribuye como exportacion ONNX compatible con sherpa-onnx, lo que implica que el grafo computacional ha sido optimizado para ejecucion en CPU y en dispositivos de borde.

## Capacidades

- Sintesis de voz multilingue en 20 idiomas, con cobertura destacada de lenguas africanas (suajili, yoruba, hausa, igbo, amharico, xhosa, afrikans, entre otras) y del ingles.
- Conversion de texto a audio en formato ONNX, ejecutable mediante el runtime sherpa-onnx.
- Despliegue en entornos de borde: el formato y el tamano del repositorio (0,7 GB) apuntan a inferencia local en dispositivos con recursos limitados.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso, ya que no es un modelo de lenguaje.
- No se ha documentado soporte de clonacion de voz, control de emocion, vision ni audio de entrada.
- Capacidad multilingue limitada a los 20 idiomas listados; no se indica cobertura de otros idiomas.

## Casos de uso

- Accesibilidad en lenguas africanas: lectura de texto en voz alta para personas con discapacidad visual en suajili, yoruba o hausa, ejecutando el modelo localmente en un dispositivo movil mediante sherpa-onnx, sin conexion a internet.
- Asistentes de voz embebidos: integracion en aplicaciones de kiosco o dispositivos IoT que necesiten responder en lenguas locales, aprovechando el formato ONNX para inferencia en CPU.
- Educacion y alfabetizacion: generacion de material audio para aprendizaje de idiomas africanos de bajos recursos, donde los sistemas TTS comerciales no ofrecen cobertura.
- Contenido audiovisual localizado: doblaje o narracion automatizada de videos y podcasts en idiomas como el amharico o el xhosa, con licencia CC-BY-4.0 que permite uso comercial con atribucion.
- Sistemas de atencion telefonica en regiones multilingues: sintesis de respuestas en el idioma del usuario dentro de un IVR desplegado en servidores modestos.
- Investigacion en TTS de bajos recursos: uso como linea base reproducible y abierta para comparar tecnicas de sintesis en lenguas africanas, dado que los pesos estan disponibles en Hugging Face.
- Aplicaciones offline en zonas con conectividad limitada: el despliegue local elimina la dependencia de APIs en la nube, relevante en areas rurales donde el acceso a internet es intermitente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un modelo ONNX orientado a edge, es probable que la inferencia se realice en CPU; no se ha confirmado el uso de GPU.
- GPU recomendadas: no disponible. No se indica que el modelo requiera GPU.
- Compatibilidad con GPU de consumo: no confirmada; el enfoque sherpa-onnx sugiere ejecucion en CPU de portatiles y dispositivos moviles.
- Opciones de despliegue: sherpa-onnx (runtime principal indicado por los tags), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Sunbird/sunflower-pocket-tts-multilingual-onnx | no disponible | no disponible | 20 (enfasis africano) | CC-BY-4.0 | ONNX |
| Alternativas TTS multilingues de codigo abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoria. No se han identificado en la informacion proporcionada modelos TTS comparables con cobertura equiparable de lenguas africanas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar la automatizacion de pipelines.
- Documentacion tecnica escasa: no se publican detalles de arquitectura, parametros, datos de entrenamiento ni evaluaciones, lo que dificulta estimar calidad y riesgos.
- Idiomas limitados: solo cubre los 20 idiomas listados; no hay soporte documentado para castellano ni para la mayoria de lenguas europeas.
- Sesgos potenciales: al no documentarse la composicion del corpus, no puede evaluarse el equilibrio entre idiomas ni posibles sesgos de pronunciacion o prosodia.
- Riesgo de errores de sintesis: en lenguas de bajos recursos es habitual encontrar imprecisiones en tonos, diacriticos y palabras poco frecuentes; no se han publicado metricas de calidad (MOS, WER) que lo cuantifiquen.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero exige citar adecuadamente el modelo y no impone restricciones adicionales documentadas.
- Sin garantias de produccion: la ausencia de benchmarks y de informacion sobre latencia impide validar el modelo para cargas de trabajo criticas sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Sunbird/sunflower-pocket-tts-multilingual-onnx
- Modelo base: https://huggingface.co/Sunbird/sunflower-pocket-tts-multilingual-6l
- sherpa-onnx (runtime indicado en los tags): no se ha proporcionado enlace directo en la informacion disponible.
