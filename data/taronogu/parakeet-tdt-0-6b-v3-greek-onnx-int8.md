# taronogu/parakeet-tdt-0.6b-v3-greek-onnx-int8

## Resumen

parakeet-tdt-0.6b-v3-greek-onnx-int8 es una exportacion ONNX cuantizada a int8 del modelo de reconocimiento automatico del habla Petrouil/parakeet-tdt-0.6b-v3-greek, un ajuste fino en griego del modelo base nvidia/parakeet-tdt-0.6b-v3 de NVIDIA. Lo publica el usuario taronogu y su proposito es ofrecer una variante ejecutable en ONNX Runtime sobre CPU, en particular en entornos donde la cuantizacion original del repositorio de origen no funcionaba.

El cambio tecnico principal respecto al modelo de partida es que el encoder se ha reconstruido a partir de la exportacion fp32 original aplicando cuantizacion dinamica unicamente a las operaciones MatMul, dejando las convoluciones en coma flotante. Esto evita el operador ConvInteger que el proveedor de CPU de ONNX Runtime 1.19.2 no podia ejecutar en la build usada en iOS. No se ha realizado entrenamiento ni ajuste fino adicional: los pesos subyacentes son los del modelo griego de Petrouil.

Se trata de un modelo especializado en transcripcion de voz en griego (codigo de idioma `el`), con arquitectura Parakeet TDT de aproximadamente 0,6 mil millones de parametros, distribuido bajo licencia CC BY 4.0. Su relevancia es practica: permite desplegar ASR griego en dispositivos y entornos con ONNX Runtime sin GPU, a costa de una precision que el autor documenta con una tasa de error de palabra del 11,1 % en una muestra de FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (token-and-duration transducer) sobre encoder conformer, exportada a ONNX |
| Parametros totales | aproximadamente 0,6 mil millones (segun nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica sobre MatMul en el encoder; decoder-joint y vocabulario en fp32 |
| Idiomas soportados | griego (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder-model.onnx 880 MB, decoder_joint-model.onnx 73 MB, vocab.txt 94 kB) |

## Arquitectura y entrenamiento

El modelo subyacente emplea la arquitectura Parakeet TDT de NVIDIA, un transductor token-and-duration que combina un encoder de tipo conformer con un decoder-joint que predice de forma conjunta tokens y duraciones, lo que permite decodificacion no autorregresiva por bloques y buen rendimiento en velocidad de inferencia. El ajuste fino en griego lo realizo el autor Petrouil sobre el checkpoint nvidia/parakeet-tdt-0.6b-v3; no se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del corpus griego ni si hubo etapas de RLHF o DPO.

La contribucion de esta ficha concreta es exclusivamente de despliegue: el encoder se toma de la exportacion fp32 original y se cuantiza de forma dinamica solo en las capas MatMul, mientras que las convoluciones permanecen en float y el decoder-joint y el vocabulario se mantienen intactos en fp32. El repositorio incluye el script `quantize.py` que genero el encoder. No se realizo ningun reentrenamiento ni modificacion de pesos mas alla de la cuantizacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) en griego, con salida de transcripcion de texto.
- Decodificacion greedy TDT, adecuada para inferencia por streaming o por lotes.
- Ejecucion en ONNX Runtime sobre CPU, sin necesidad de GPU.
- Compatibilidad con el ecosistema ONNX, lo que facilita su integracion en aplicaciones moviles y de escritorio.
- No se documentan capacidades de tool calling, agentes, vision, audio mas alla de ASR ni modo de razonamiento extendido.
- Capacidad multilingue limitada al griego; no se indica soporte de otros idiomas.

## Casos de uso

- Transcripcion de reuniones y entrevistas en griego: el modelo convierte audio en texto sobre CPU, lo que permite procesar grabaciones en servidores sin GPU o en portatiles de desarrollo.
- Subtitulado de contenido audiovisual griego: al ser un modelo ONNX ligero (menos de 1 GB en total), puede integrarse en pipelines de generacion de subtitulos por lotes.
- Aplicaciones moviles de dictado en griego: la motivacion original del autor fue ejecutar en iOS con ONNX Runtime 1.19.2, por lo que encaja en apps nativas que requieran ASR local sin conexion.
- Atencion al cliente con transcripcion de llamadas: permite convertir grabaciones de soporte telefonico en griego a texto para analisis posterior o busqueda.
- Archivado y busqueda de material audiovisual: transcripcion de archivos historicos en griego para indexacion y recuperacion por texto.
- Prototipado e investigacion en ASR griego: sirve como baseline cuantizado para comparar frente a modelos fp32 o para experimentar con decodificacion TDT en ONNX Runtime.
- Sistemas de accesibilidad: conversion de voz a texto en tiempo casi real en dispositivos de gama media sin acelerador dedicado.

## Benchmarks y rendimiento

El autor documenta una unica evaluacion en la model card:

| Conjunto | Muestra | Entorno | WER | CER |
|---|---|---|---|---|
| FLEURS el_gr dev | primeras 60 utterances | ONNX Runtime 1.19.2, CPU, decodificacion greedy TDT | 11,1 % | 3,0 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, comparativas con el modelo fp32 de origen ni con otros sistemas ASR griegos).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso CPU; en GPU, el encoder int8 de 880 MB mas el decoder-joint de 73 MB requieren del orden de 1 GB de memoria, aunque no se documenta un perfil GPU oficial.
- GPU recomendadas: no disponible; el modelo esta pensado para CPU via ONNX Runtime.
- Cabe en GPU de consumo: si, por tamano, aunque no se han publicado pruebas en RTX 4090 u otras.
- Opciones de despliegue: ONNX Runtime (CPU y, potencialmente, otros proveedores de ejecucion); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo ASR.
- Latencia y throughput: no disponibles; el autor solo reporta el entorno de evaluacion (ONNX Runtime 1.19.2 en CPU) sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| taronogu/parakeet-tdt-0.6b-v3-greek-onnx-int8 | ~0,6 B | no disponible | griego | CC BY 4.0 | ONNX int8 |
| Petrouil/parakeet-tdt-0.6b-v3-greek | ~0,6 B | no disponible | griego | CC BY 4.0 | no disponible en la informacion |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | no disponible | multilingue (segun modelo base) | CC BY 4.0 | no disponible en la informacion |

La comparativa se limita a la familia Parakeet porque la informacion proporcionada no incluye datos de rendimiento de alternativas ASR griegas (por ejemplo, Whisper u otros sistemas). No se dispone de cifras comparativas de WER entre estas variantes.

## Limitaciones y advertencias

- El modelo solo soporta griego; no debe usarse para otros idiomas sin un ajuste previo.
- La cuantizacion int8 sobre MatMul puede degradar ligeramente la precision frente al modelo fp32 de origen; el unico dato disponible es el WER del 11,1 % en 60 utterances de FLEURS, una muestra pequena.
- No se documentan sesgos conocidos, pero al derivar de un corpus de entrenamiento no especificado pueden aparecer sesgos dialectales o de dominio.
- Riesgo de alucinacion en ASR: en audio ruidoso o con solapamiento de hablantes puede generar transcripciones plausibles pero incorrectas.
- La licencia CC BY 4.0 permite uso comercial con atribucion a NVIDIA Corporation y a Petrouil, segun indica la model card; es obligatorio conservar la atribucion.
- No se especifican limitaciones de longitud de contexto ni de duracion maxima de audio.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria adicional.
- La build de ONNX Runtime empleada en la evaluacion es la 1.19.2; otras versiones pueden comportarse de forma distinta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taronogu/parakeet-tdt-0.6b-v3-greek-onnx-int8
- Modelo base griego: https://huggingface.co/Petrouil/parakeet-tdt-0.6b-v3-greek
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
