# WaveCut/Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all

## Resumen

Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all es una cuantizacion mixta del modelo Tencent Hy4.1-flash, un transformer de tipo MoE con 220.000 millones de parametros totales, publicada por el usuario WaveCut. El paquete comprime el modelo de texto completo hasta 74,6 GB, con los expertos enrutados a 2,4 bits por peso y el conjunto del modelo de texto a 2,7 bits de media, e incluye ademas el modelo borrador DFly2.1 para decodificacion especulativa.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 220B en una unica GPU NVIDIA de 24 GB, apoyandose en memoria host y en lectura desde SSD para la tabla Engram (63.000 millones de parametros). No obstante, el artefacto solo funciona con el runtime NInfer-all, lo que limita su portabilidad frente a formatos como GGUF o safetensors.

Se trata de un repositorio de cuantizacion, no de un modelo base: la arquitectura, el entrenamiento y las capacidades subyacentes son las de tencent/Hy4.1-flash, y esta version no documenta cambios en el comportamiento del modelo mas alla de la perdida introducida por la compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla Engram (herencia de tencent/Hy4.1-flash) |
| Parametros totales | 220B (modelo original); 63B en la tabla Engram |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OrbitQuant STQ (trellis-coded), precision mixta: 2,4 bits en expertos, 2,7 bits de media en el modelo de texto |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (etiquetada como "other") |
| Formato de pesos | .ninfer (formato propietario de NInfer-all); 46,26 GiB el modelo con borrador y 23,26 GiB la tabla Engram |
| Tamano del repo | 149,3 GB |
| Libreria | ninfer |
| Modelo base | tencent/Hy4.1-flash |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE en el que la mayor parte de los 220B parametros reside en expertos enrutados, de los que el modelo selecciona unos pocos por token, mas una tabla Engram de 63B que funciona como mecanismo de busqueda de secuencias cortas de tokens. Esta cuantizacion no reentrena nada: todos los componentes se derivan directamente de los pesos originales, no de otra cuantizacion previa.

La innovacion tecnica del paquete es la combinacion de OrbitQuant (el cuantizador del autor) con STQ, el formato de pesos trellis-coded del proyecto sushi, aplicado en precision mixta. Ademas se incluye DFly2.1 como modelo borrador para decodificacion especulativa: el borrador propone tokens siguientes y el modelo principal verifica cada propuesta, acelerando la generacion con una perdida medida equivalente. El autor advierte que las respuestas pueden diferir de las no especulativas, porque los pasos simples y las propuestas verificadas redondean de forma distinta; en su prueba, cinco de seis respuestas greedy se desviaron en algun punto.

## Capacidades

- Generacion de texto (pipeline text-generation).
- Razonamiento y codigo: capacidades heredadas de tencent/Hy4.1-flash, no documentadas en esta ficha.
- Decodificacion especulativa mediante el modelo borrador DFly2.1 incluido en el repositorio.
- Ejecucion con parte del modelo en memoria host y la tabla Engram en disco.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor solo indica que el paquete es "for text".

## Casos de uso

- Inferencia local de un MoE de 220B en una sola GPU de 24 GB: el caso principal del paquete, pensado para RTX 4090 con 64 GB de RAM y 75 GB de SSD, donde el modelo completo no cabria de otra forma.
- Servidores de generacion de texto en produccion con presupuesto de VRAM ajustado: el runtime NInfer-all expone un servidor (`ninfer-serve`) que carga el modelo y la tabla Engram por separado.
- Despliegue en contenedor: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) permite empaquetar el modelo y el runtime en un entorno reproducible.
- Evaluacion de cuantizacion agresiva: util para investigadores que quieran medir la perdida de un esquema de 2,4 bits frente a alternativas como EXL3 2.25 o Sushi STQ 2.25.
- Experimentos de decodificacion especulativa: el par modelo principal + DFly2.1 permite estudiar el compromiso entre velocidad y fidelidad de las respuestas.
- Prototipado en estaciones de trabajo Linux o Windows con una GPU consumer y RAM abundante, sin necesidad de clusters multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta comparativas de error de cuantizacion:

| Comparativa | Resultado reportado |
|---|---|
| Frente a EXL3 2.25 (mismo tamano) | 1,6 veces menos error |
| Frente a Sushi STQ 2.25 (38 GB mas grande) | Nivel equivalente |
| Frente a la release anterior 2bit del autor | Error 0,58x en respuestas del modelo y 0,81x en texto externo; 6,3 GB mas pequeno |
| GGUF y MLX | No medidos como modelos completos |

## Requisitos de hardware

- VRAM: 24 GB de GPU NVIDIA como minimo; el modelo pesa 46,26 GiB y la tabla Engram 23,26 GiB, que permanece en disco.
- RAM: 64 GB recomendados; el servidor ocupa 51 GiB. Con menos RAM, la tabla Engram se lee del SSD con mas frecuencia y puede ralentizarse.
- Almacenamiento: 75 GB en SSD.
- GPU probadas: solo RTX 4090, en una maquina con 385 GB de RAM. No hay datos de A100, H100 ni otras tarjetas.
- Escalado: funciona en una tarjeta de 24 GB y es mas rapido con dos.
- Despliegue: exclusivamente NInfer-all 2026-12-27.1 o posterior, en Linux o Windows, o via Docker (`cuda13.4`; `cuda12.9` para Pascal y Volta). No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Formato / runtime | Licencia |
|---|---|---|---|---|
| Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all | 220B (MoE) | 74,6 GB (46,26 + 23,26 GiB) | .ninfer / NInfer-all | tencent-hy-license |
| Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all (release anterior) | 220B (MoE) | ~80,9 GB | .ninfer / NInfer-all | tencent-hy-license |
| EXL3 2.25 | no disponible | mismo tamano que esta release | EXL3 | no disponible |
| Sushi STQ 2.25 | no disponible | 38 GB mayor que esta release | STQ | no disponible |
| tencent/Hy4.1-flash (original) | 220B (MoE) | no disponible | safetensors (presumible) | tencent-hy-license |

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el formato .ninfer no es compatible con vLLM, llama.cpp, Ollama ni TGI, y la model card indica explicitamente "Runs only on NInfer-all".
- La decodificacion especulativa altera las respuestas: el autor reporta que cinco de seis respuestas greedy se desviaron de la version sin borrador.
- Perdida de precision por cuantizacion a 2,4 bits en expertos y 2,7 bits de media; el error solo se compara contra otras cuantizaciones, no contra el modelo original en benchmarks.
- Requisitos de sistema estrictos: 24 GB de VRAM, 64 GB de RAM y 75 GB de SSD; con menos RAM el rendimiento puede degradarse por lecturas de disco.
- Solo se ha probado en RTX 4090; no hay validacion en GPUs de datacenter.
- Licencia tencent-hy-license: es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial; la model card no detalla restricciones.
- Sin datos de sesgos, alucinacion, idiomas soportados ni contexto maximo en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.
- El autor solicita patrocinadores para costear las GPU de pruebas, lo que sugiere un proyecto mantenido por una sola persona.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Release anterior 2bit: https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all
- Runtime NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Release 2026-12-27.1: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-27.1
- Guia Hy4-Flash en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/hy4-flash.html
- Cuantizador OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Proyecto sushi (formato STQ): https://github.com/beamivalice/sushi
- Contacto del autor: https://selit.ski/#contact
