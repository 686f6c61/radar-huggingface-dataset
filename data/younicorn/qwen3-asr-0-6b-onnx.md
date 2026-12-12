# Younicorn/Qwen3-ASR-0.6B-ONNX

## Resumen

Qwen3-ASR-0.6B-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz Qwen3-ASR-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba y empaquetado por el usuario Younicorn. El repositorio no contiene un modelo nuevo, sino los grafos ONNX del modelo base en multiples precisiones (fp16, int8, int16 y variantes propias de cuantizacion dinámica denominadas Youni Dynamic), con los pesos externos almacenados junto a cada grafo en ficheros `*.onnx_data`. El objetivo es permitir la ejecucion del modelo de ASR en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) sin depender de PyTorch.

La relevancia de este repositorio radica en la portabilidad: al ofrecer todas las precisiones en un unico repositorio y con pesos externos, un programa ONNX Runtime puede cargar directamente el grafo que mejor se ajuste al hardware disponible, desde GPU con WebGPU hasta CPU o NPU. El modelo base tiene 0,6 mil millones de parametros y licencia Apache 2.0, lo que facilita su integracion en productos comerciales. El repositorio tiene un tamano de 8,5 GB, coherente con la suma de todos los grafos y sus pesos.

No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base en la informacion proporcionada. La model card se limita a documentar las precisiones, sus tamanos, la fidelidad respecto a float32 y las condiciones de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de ASR Qwen3, arquitectura no detallada en la informacion) |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q8f16, yd-q4mf16 (4,85 bits medios), yd-q4sf16 (4,5 bits medios), yd-q4xf16 (5,3 bits medios), yd-q8mf16 (8,4 bits medios), yd-q8xf16 (9,0 bits medios) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Qwen3-ASR-0.6B-hf ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de conversion y cuantizacion: los grafos float32 son la referencia a partir de la cual se construyen las demas precisiones, y estos grafos de referencia no se publican. Las variantes que perdieron calidad fueron eliminadas y no aparecen listadas.

La innovacion tecnica destacable de este repositorio es el esquema de cuantizacion Youni Dynamic, que asigna un numero medio de bits por peso (entre 4,5 y 9,0 bits) en lugar de una precision fija, manteniendo el computo en float16. La model card reporta la fidelidad de cada grafo respecto a float32 mediante la similitud coseno de sus salidas sobre entradas reales: fp16, int16, q8f16, yd-q8mf16 y yd-q8xf16 alcanzan 0,998-0,999; yd-q4xf16 llega a 0,943; int8 a 0,944; yd-q4mf16 a 0,927; y yd-q4sf16 a 0,917. No se detallan tecnicas de decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades

- Reconocimiento automatico de voz (ASR): el modelo base esta disenado para transcribir audio a texto, segun se deduce del nombre Qwen3-ASR y de la metrica WER citada en la model card.
- Ejecucion multiplataforma: los grafos ONNX se pueden cargar desde Python, C++, C# y transformers.js.
- Compatibilidad con multiples backends: GPU (CUDA, WebGPU), NPU, TensorRT, CPU y wasm segun la precision elegida.
- Seleccion de precision segun hardware: desde fp16 de 1.877 MB para GPU hasta yd-q4sf16 de 730 MB para CPU, GPU y wasm.
- No se dispone de informacion sobre soporte de tool calling, capacidades de agente, razonamiento multi-paso, modo thinking, vision, audio mas alla del ASR ni capacidades multilingues concretas.

## Casos de uso

- Transcripcion de audio en produccion con ONNX Runtime: el grafo fp16 (1.877 MB) se puede cargar en un servidor con GPU CUDA para transcribir flujos de audio con fidelidad 0,999 respecto a float32, sin necesidad de instalar PyTorch.
- Despliegue en navegador con WebGPU: las variantes fp16 y q8f16 estan indicadas para WebGPU, lo que permite transcribir audio directamente en el cliente y evitar enviar grabaciones a un servidor.
- Inferencia en CPU para entornos sin GPU: las variantes yd-q4mf16 (757 MB), yd-q4sf16 (730 MB) y yd-q4xf16 (791 MB) estan indicadas para CPU y wasm, adecuadas para aplicaciones de escritorio o servidores sin acelerador.
- Ejecucion en NPU: las variantes int16 e int8 (824 MB cada una) estan indicadas para NPU, utiles en dispositivos de borde con aceleradores neuronales dedicados.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX con pesos externos, se pueden cargar desde C# o C++ mediante ONNX Runtime sin dependencias de Python, lo que facilita su inclusion en aplicaciones de escritorio empresariales.
- Uso con TensorRT: la variante int8 esta indicada para TensorRT, lo que permite optimizar la inferencia en GPUs NVIDIA dentro de pipelines de servidores de transcripcion.
- Prototipado rapido con transformers.js: la disponibilidad de grafos wasm permite probar el modelo en entornos JavaScript sin infraestructura adicional.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad ASR (WER) sobre datasets concretos. Solo reporta la fidelidad de cada grafo respecto a float32 (similitud coseno de salidas sobre entradas reales) y el tamano de cada precision. No se proporcionan cifras de velocidad ni de VRAM porque, segun el autor, solo se dan donde se midieron en las condiciones propias de cada precision, y en la tabla aparecen vacias.

| Precision | Tamano | Fidelidad a float32 |
|---|---|---|
| fp16 | 1.877 MB | 0,999 |
| int16 | 824 MB | 0,999 |
| int8 | 824 MB | 0,944 |
| q8f16 | 1.312 MB | 0,999 |
| yd-q4mf16 | 757 MB | 0,927 |
| yd-q4sf16 | 730 MB | 0,917 |
| yd-q4xf16 | 791 MB | 0,943 |
| yd-q8mf16 | 1.024 MB | 0,998 |
| yd-q8xf16 | 1.065 MB | 0,998 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se publican cifras de VRAM por precision en la model card; solo se indica el tamano en disco de cada grafo (entre 730 MB y 1.877 MB).
- GPU recomendadas: la model card menciona que las mediciones se realizaron en una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29 y CUDA, lo que confirma que el modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, segun la RTX 4070 Ti citada; los grafos de menor tamano (730-791 MB) son compatibles con GPU, CPU y wasm.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; CUDA, WebGPU, TensorRT, NPU, CPU y wasm segun la precision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base Qwen3-ASR-0.6B-hf es la referencia directa, pero no se aportan sus especificaciones completas ni las de alternativas de la misma categoria. No disponible.

## Limitaciones y advertencias

- El repositorio no contiene el modelo original ni los grafos float32 de referencia, que no se publican; solo incluye las precisiones derivadas.
- Las variantes de cuantizacion agresiva (yd-q4sf16 con fidelidad 0,917 y yd-q4mf16 con 0,927) pueden degradar la calidad de transcripcion en comparacion con fp16; la fidelidad coseno no equivale directamente a WER.
- No se documentan los sesgos del modelo base, el riesgo de alucinacion en transcripcion ni las limitaciones de contexto o idioma.
- No se especifican los idiomas soportados, lo que impide garantizar cobertura multilingue sin consultar la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen/Qwen3-ASR-0.6B-hf y conviene verificar las condiciones de este ultimo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- La fecha de creacion indicada (2026-12-12) es futura respecto a la informacion habitual disponible; conviene verificar la vigencia de los datos.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/Qwen3-ASR-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
