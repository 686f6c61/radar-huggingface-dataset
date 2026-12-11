# Odeyfox/quivra-cohere-transcribe-arabic-int8

## Resumen

Quivra 1.1 es un modelo de reconocimiento automatico del habla (ASR) especializado en arabe con cambios de codigo arabe-ingles, distribuido como conversion ONNX int8 para el runtime sherpa-onnx. Lo publica Odeyfox (Fox Labs) como parte de la aplicacion de dictado Quivra, y deriva del modelo base CohereLabs/cohere-transcribe-arabic-07-2026 de Cohere, sobre el que se aplica un ajuste fino con LoRA. El objetivo es transcribir habla arabe dialectal (levantino, emirati y egipcio) en la que se intercalan palabras en ingles, un escenario habitual en entornos profesionales del Golfo y Levante que los modelos genericos tienden a normalizar mal.

La version 1.1 (13 de noviembre de 2026) parte de Quivra 1.0 y anade un segundo ciclo de LoRA sobre el encoder y el decoder (rango 16, 4 epocas) con aproximadamente 5 horas del split de entrenamiento de Mixat (arabe emirati-ingles), 5,5 horas del split de entrenamiento de ArzEn (arabe egipcio-ingles), grabaciones del hablante original y 170 clips de silencio y ruido con transcripcion vacia. El resultado es una mejora medible en WER normalizado sobre las grabaciones del propietario (26,5 % a 18,3 %) y sobre el test de Mixat (19,8 % a 14,8 %), con un aumento notable de la tasa de palabras inglesas conservadas en alfabeto latino.

La relevancia actual del modelo es practica: ofrece una ruta de despliegue ligera y sin dependencias de Python para ASR bilingue arabe-ingles en sherpa-onnx, con pesos int8 de 8,9 GB en el repositorio y una interfaz identica a la conversion oficial de sherpa-onnx del modelo base de 14 idiomas. No es un modelo de proposito general ni compite en benchmarks publicos de ASR multilingue; es una pieza de ingenieria orientada a produccion en una app concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + decoder autorregresivo con atencion cruzada y cache KV de autoatencion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico de ONNX Runtime (pesos de MatMul) |
| Idiomas soportados | ar (arabe, con dialectos levantino, emirati y egipcio), en (palabras intercaladas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx + encoder.int8.onnx.data, decoder.int8.onnx, tokens.txt) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cohere Transcribe: un encoder Conformer que produce las claves y valores de atencion cruzada para un decoder autorregresivo con cache KV de autoatencion. La conversion a ONNX preserva el mismo esquema de ficheros y la misma interfaz que la conversion oficial de sherpa-onnx del modelo base de 14 idiomas, lo que permite sustituir un modelo por otro sin cambiar el codigo de integracion. La cuantizacion es int8 dinamica sobre los pesos de las multiplicaciones matriciales, aplicada tras el ajuste fino y la fusion de los adaptadores LoRA.

El entrenamiento se estructura en dos fases. Quivra 1.0 aplica LoRA solo al decoder (rango 16) sobre unos 32 minutos de habla levantina con cambio de codigo arabe-ingles leida por un unico hablante, mas datos de replay en ingles y arabe estandar moderno (MSA). Quivra 1.1 amplia el ajuste a encoder y decoder (rango 16, 4 epocas) con aproximadamente 10,5 horas de datos bilingues de Mixat y ArzEn, grabaciones del mismo hablante y 170 clips de silencio o ruido con transcripcion vacia para reducir alucinaciones en ausencia de habla. La model card no documenta el numero de tokens de entrenamiento del modelo base ni la composicion completa de su dataset; solo indica que el vocabulario de tokens es identico al del modelo base.

## Capacidades

- Transcripcion de voz a texto en arabe dialectal (levantino, emirati, egipcio) con inserciones de palabras en ingles.
- Conservacion de palabras inglesas en alfabeto latino: 94 % en el test de Mixat y 84 % en la validacion de ArzEn tras la version 1.1 (frente a 62 % y 40 % en 1.0).
- Supresion de texto inventado en silencio o ruido: 0 de 18 clips con alucinacion en 1.1 frente a 5 en 1.0.
- Manejo de cambios de codigo intra-frase (code-switching) sin normalizar forzosamente los prestamos al arabe.
- Inferencia via sherpa-onnx con el tipo de modelo Cohere Transcribe, sin dependencia de PyTorch en tiempo de ejecucion.
- No soporta tool calling, function calling, agentes, vision ni audio mas alla de la propia transcripcion; es un modelo puramente ASR.
- Capacidad multilingue limitada a arabe e ingles; no cubre los 14 idiomas del modelo base.

## Casos de uso

- Dictado profesional bilingue: la aplicacion Quivra usa el modelo para transcribir notas de voz de usuarios que hablan arabe dialectal con terminos tecnicos en ingles; el ajuste sobre un unico hablante y su ampliacion a Mixat y ArzEn lo hacen adecuado para este perfil concreto.
- Actas de reuniones en el Golfo y Levante: con 10,5 horas de datos emiraties y egipcios, el modelo transcribe conversaciones donde se alternan frases en arabe y terminos de negocio en ingles, manteniendo estos ultimos en alfabeto latino para su posterior busqueda.
- Subtitulado de contenido audiovisual dialectal: integrado en un pipeline sherpa-onnx, permite generar subtitulos de videos con habla emirati o egipcia sin depender de servicios en la nube.
- Atencion al cliente en centros de contacto: el modelo puede transcribir llamadas grabadas de agentes y clientes que mezclan arabe e ingles, con la ventaja de que la cuantizacion int8 reduce el coste de inferencia en CPU.
- Investigacion en sociolinguistica y code-switching: los corpus Mixat y ArzEn son referencias academicas, y este ajuste permite reproducir experimentos de transcripcion sobre ellos con un runtime ligero.
- Despliegue en dispositivos sin GPU: al ser ONNX int8 y funcionar en sherpa-onnx, encaja en aplicaciones de escritorio y moviles donde no hay acelerador dedicado, con el mismo rendimiento que la version 1.0 segun la model card.
- Preprocesado de audio para pipelines de NLP: transcripcion previa a tareas de resumen o extraccion de entidades en entornos bilingues arabe-ingles.

## Benchmarks y rendimiento

Los unicos datos publicados son evaluaciones internas del autor sobre conjuntos propios y splits de Mixat y ArzEn, con WER normalizado y salida del modelo unicamente. No hay resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

| Conjunto de evaluacion | Quivra 1.0 | Quivra 1.1 |
|---|---|---|
| Grabaciones del propietario (WER normalizado) | 26,5 % | 18,3 % |
| Mixat test, 200 clips (WER normalizado) | 19,8 % | 14,8 % |
| ArzEn validation (WER normalizado) | 6,2 % | 6,4 % |
| Palabras inglesas en alfabeto latino, Mixat | 62 % | 94 % |
| Palabras inglesas en alfabeto latino, ArzEn | 40 % | 84 % |
| Clips de silencio/ruido con texto inventado | 5 de 18 | 0 de 18 |

La model card indica que la velocidad de inferencia se mantiene igual entre 1.0 y 1.1. No se publican cifras de latencia absoluta ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 8,9 GB, pero el modelo se ejecuta en CPU mediante sherpa-onnx y la cuantizacion int8 reduce la huella frente a los pesos en punto flotante.
- GPU recomendadas: no disponibles; el runtime objetivo es CPU. Cualquier GPU compatible con ONNX Runtime serviria, pero no se documentan configuraciones.
- Cabe en GPU de consumo: previsiblemente si, dado el formato int8 y el runtime sherpa-onnx, aunque no se especifican requisitos minimos de memoria.
- Opciones de despliegue: sherpa-onnx (unica via documentada), con los ficheros encoder.int8.onnx, encoder.int8.onnx.data, decoder.int8.onnx y tokens.txt.
- Latencia y throughput: la model card solo afirma que la velocidad es la misma que en 1.0; no se aportan valores numericos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Quivra 1.1 (este modelo) | no disponible | no disponible | ar, en | Apache 2.0 | ONNX int8 para sherpa-onnx |
| CohereLabs/cohere-transcribe-arabic-07-2026 (base) | no disponible | no disponible | ar, en | Apache 2.0 | pesos originales (no ONNX) |
| Conversion oficial sherpa-onnx del base de 14 idiomas | no disponible | no disponible | 14 idiomas | Apache 2.0 | ONNX int8 para sherpa-onnx |
| Whisper large-v3 | 1.550 M | 30 s de audio | multilingue | MIT | safetensors, GGUF, ONNX |

La comparacion con Whisper es orientativa: Whisper es un modelo generico multilingue sin ajuste especifico a dialectos arabes ni a code-switching, mientras que Quivra 1.1 esta especializado en arabe dialectal con inserciones de ingles. No se dispone de una evaluacion comun que permita comparar WER entre ambos.

## Limitaciones y advertencias

- El ajuste de Quivra 1.0 se realizo sobre la voz de un unico hablante; la model card advierte que otras voces pueden obtener mejoras menores. La version 1.1 amplia los datos, pero sigue sin evaluacion sobre hablantes no vistos.
- En la validacion de ArzEn el WER empeoro ligeramente (6,2 % a 6,4 %) entre 1.0 y 1.1, lo que indica que las mejoras no son uniformes entre dialectos.
- Las palabras inglesas dentro de arabe pueden escribirse en alfabeto arabe; la model card recomienda un paso de posprocesado para corregirlo.
- El modelo solo cubre arabe e ingles; no hereda los 14 idiomas del base de sherpa-onnx.
- Riesgo de alucinacion reducido pero no eliminado: la version 1.1 elimino las invenciones en los 18 clips de silencio/ruido evaluados, pero no hay garantia en dominios acusticos distintos.
- Los datos de entrenamiento de Mixat (CC BY-NC-SA 4.0) y ArzEn (liberado para investigacion) imponen sus propios terminos al uso de este ajuste, aunque el modelo se distribuya como Apache 2.0; es necesario revisar la compatibilidad para uso comercial.
- No se documentan sesgos demograficos, de genero ni de dialecto mas alla de la cobertura dialectal citada.
- El repositorio contiene los ficheros sueltos de Quivra 1.0 y el archivo comprimido de 1.1; hay que verificar que se descarga la version correcta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Odeyfox/quivra-cohere-transcribe-arabic-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Corpus Mixat (Al Ali et al., MBZUAI): no disponible en la informacion proporcionada
- Corpus ArzEn (Hamed et al.): no disponible en la informacion proporcionada
