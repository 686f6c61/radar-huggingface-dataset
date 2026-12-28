# WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all

## Resumen

Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all es una cuantizacion de precision mixta de 3 bits del modelo Qwen4-35B-A3B de Qwen, publicada por WaveCut. El paquete empaqueta en un unico archivo de 14,30 GiB (15,4 GB) el modelo de texto, la torre de vision, el modulo de prediccion multi-token (MTP) y el modelo borrador DFlash2 para decodificacion especulativa, todo en formato propietario `.ninfer` consumido por el motor NInfer-all.

La cuantizacion combina el cuantizador OrbitQuant de WaveCut con el formato de pesos con codificacion trellis STQ del proyecto sushi. Los expertos enrutados del MoE promedian 3 bits por peso (rango de 1,5 a 4 bits segun importancia), mientras que el resto de matrices mantienen 5 bits. Fue calibrado sobre la version BF16 de Qwen.

Su relevancia practica es la eficiencia: con 14,1 GB de pesos de texto permite mantener 262.144 tokens de contexto junto con imagenes y borradores en una RTX 4090 de 24 GB, y con la opcion `--expert-residency host` funciona tambien en tarjetas con menos VRAM delegando expertos en RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP y torre de vision (heredada de Qwen4-35B-A3B) |
| Parametros totales | 35B (modelo base); no disponible desglose exacto del checkpoint cuantizado |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 262.144 tokens en RTX 4090 con imagenes y borradores; ejemplo de ejecucion con `--max-context 65536`; no disponible limite maximo absoluto del modelo base |
| Tipos de cuantizacion | Precision mixta 3 bits (STQ trellis-coded, expertos 1,5-4 bits) y 5 bits para el resto de matrices; calibrado sobre BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propio de NInfer-all) |
| Tamano del paquete principal | 14,30 GiB (15,4 GB) |
| Tamano del modelo de texto | 14,1 GB sin la tabla de n-gramas |
| Tamano del repositorio | 30,3 GB |
| Pipeline | image-text-to-text |
| MTP | Si (extraccion multi-token) |
| Decodificacion especulativa | Si (modelo borrador DFlash2 incluido) |
| Tabla de n-gramas | Requerida, archivo separado de 38,15 GiB en BF16 |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen4-35B-A3B: un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, al que se anaden tres componentes propios de inferencia: una torre de vision para entrada de imagen y video, un modulo MTP (multi-token prediction) y un modelo borrador DFlash2 para decodificacion especulativa. Todo ello se distribuye en un unico archivo `.ninfer`.

El entrenamiento de la cuantizacion consistio en calibracion sobre los pesos BF16 del modelo original de Qwen, aplicando OrbitQuant para determinar la asignacion de precision por importancia (expertos enrutados de 1,5 a 4 bits, media de 3 bits; resto de matrices a 5 bits) y codificacion trellis STQ del proyecto sushi para almacenar los pesos de 3 bits. No se informa de datos de entrenamiento del modelo base, volumen de tokens ni si hubo RLHF o DPO. La precision del cuantizado se compara internamente: entre ocho versiones alternativas de hasta 16,1 GB medidas por el autor, ninguna queda tan cerca del original, y la version de 4,5 bits (6 GB mayor) reduce a la mitad el error.

## Capacidades

- Generacion de texto en modalidad image-text-to-text: entrada de texto, imagen y video, segun indica la model card y el tag `image-text-to-text`.
- Razonamiento y codigo: capacidades del modelo base Qwen4-35B-A3B; no se detallan benchmarks en la informacion disponible.
- Decodificacion especulativa con el borrador DFlash2 y MTP para acelerar la generacion.
- Gestion de contexto muy largo: 262.144 tokens en RTX 4090, con opcion de 65.536 tokens en el ejemplo de despliegue.
- Tabla de n-gramas como componente obligatorio del runtime, no una capacidad del modelo en si.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no se documenta en esta model card).
- Capacidades multilingues: no disponible (idiomas listados como "no disponibles").
- Modo thinking y etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos con imagenes: aprovechando los 262.144 tokens de contexto en 24 GB de VRAM, se pueden pasar libros, informes o expedientes con figuras incrustadas y hacer preguntas sobre ellos en una sola pasada.
- Analisis de video en local: la torre de vision admitida junto al modelo permite extraer y razonar sobre fotogramas de video en un equipo con RTX 4090, sin enviar contenido a servicios externos.
- Asistente de codigo/razonamiento en estacion de trabajo: la cuantizacion de 3 bits con MTP y decodificacion especulativa reduce el coste de memoria del modelo de 35B/3B activos lo suficiente para ejecutarlo en GPUs de gama alta de consumo, adecuado para tareas interactivas de generacion de codigo y analisis.
- Despliegue en GPU con VRAM reducida: con `--expert-residency host` los expertos permanecen en RAM y la GPU guarda los mas usados, lo que permite ofrecer el modelo en tarjetas de menos de 24 GB con mayor latencia pero sin cambiar de checkpoint.
- Inferencia por lotes o servicio local en contenedor: el ejemplo Docker con `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y puerto 8080 sirve como base para un endpoint interno de inferencia multimodad.
- Evaluacion comparativa de cuantizaciones: el autor proporciona mediciones frente a ocho versiones alternativas y a la version 4,5 bits, util para equipos que necesitan elegir el punto de equilibrio entre tamano y fidelidad al modelo original.
- Experimentacion con decodificacion especulativa: al incluir el borrador DFlash2 y MTP, es un banco de pruebas realista para medir el impacto de la decodificacion especulativa en throughput sobre un modelo MoE cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no aparecen cifras de MMLU, HumanEval, GSM8K ni similares). El autor solo reporta comparaciones relativas de fidelidad al modelo original frente a otras cuantizaciones y el resultado de la version 4,5 bits (la mitad de error, 6 GB mas grande).

## Requisitos de hardware

- Consumo de memoria: archivo `.ninfer` de 14,30 GiB, con 14,1 GB de pesos de texto sin la tabla de n-gramas.
- GPU recomendada: RTX 4090 de 24 GB, donde el autor indica que caben 262.144 tokens de contexto con imagenes y borradores.
- Consumer GPU: si cabe en una RTX 4090; con tarjetas de menos memoria se puede usar `--expert-residency host` para dejar los expertos en RAM.
- RAM: opcionalmente 41 GB para `--ngram-residency ram` (tabla de n-gramas residente en memoria); si no, la tabla de 38,15 GiB en BF16 se lee del disco a 4 KiB por token.
- Almacenamiento: repositorio de 30,3 GB mas la tabla de n-gramas en otro repositorio (38,15 GiB en BF16).
- Runtime: exclusivamente NInfer-all, version posterior a 2026-12-27.17 o rama master; compilaciones Linux y Windows, o imagenes Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9` para Pascal y Volta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles; el formato `.ninfer` es especifico de NInfer-all segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all (este) | 35B totales / 3B activos (MoE) | hasta 262.144 tokens en 24 GB | Apache 2.0 | Descarga en HF, solo runtime NInfer-all | Precision mixta 3 bits, 14,30 GiB, con vision, MTP y borrador DFlash2 |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen) | Pesos originales BF16; mayor consumo de memoria |
| Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (WaveCut) | 6 GB mas grande que la version 3 bits, mitad de error |
| Otras cuantizaciones de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | El autor menciona ocho versiones alternativas de hasta 16,1 GB medidas, sin citarlas ni publicar cifras |

## Limitaciones y advertencias

- Requiere exclusivamente el runtime NInfer-all: la model card indica que solo funciona en la version posterior a 2026-12-27.17 (o rama master). No hay garantia de compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Necesita la tabla de n-gramas como segundo archivo (38,15 GiB en BF16) ademas del archivo principal; el servidor lee 4 KiB por token del disco salvo que se dispongan 41 GB de RAM.
- El cuantizado es de 3 bits, con expertos tan bajos como 1,5 bits: hay perdida de fidelidad frente al BF16 original; el autor recomienda la version 4,5 bits si se necesita mas precision.
- Sesgos conocidos: no disponibles; al ser una cuantizacion del modelo base, arrastra los del modelo original, que no se documentan aqui.
- Riesgo de alucinacion: no se reporta informacion especifica; es un modelo generativo y debe validarse en aplicaciones criticas.
- Idiomas soportados: no disponibles; no se especifica cobertura multilingue ni rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones aplicables provienen del modelo base y del runtime, que no se detallan en la informacion proporcionada.
- Hardware especifico: maximo contexto documentado en RTX 4090 de 24 GB; no hay cifras publicadas de latencia, throughput ni consumo de VRAM en otras GPUs.
- El repositorio no tiene descargas ni likes, es una publicacion reciente (27 de diciembre de 2026) y el mantenimiento depende de un desarrollador individual que solicita patrocinio para seguir costeando las pruebas en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all
- Archivo principal `.ninfer` (14,30 GiB): https://huggingface.co/WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all/blob/main/Qwen4-35B-A3B-OrbitQuant-STQ-3bit-ninferall-v4.ninfer
- Tabla de n-gramas (38,15 GiB): https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Repositorio de la tabla de n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version de 4,5 bits: https://huggingface.co/WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all
- Runtime NInfer-all (releases): https://github.com/iamwavecut/ninfer-all/releases/latest
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Guia de Qwen4-35B-A3B en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/qwen4-35b-a3b.html
- Mediciones (OrbitQuant STQ): https://iamwavecut.github.io/ninfer-all/docs/qwen4-validation.html#orbitquant-stq
- Proyecto sushi (formato STQ): https://github.com/beamivalice/sushi
- OrbitQuant (cuantizador): https://github.com/iamwavecut/OrbitQuant
- Contacto para patrocinio: https://selit.ski/#contact
