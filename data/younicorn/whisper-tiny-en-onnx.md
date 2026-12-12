# Younicorn/whisper-tiny.en-ONNX

## Resumen

whisper-tiny.en-ONNX es una redistribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) openai/whisper-tiny.en, publicada por el usuario Younicorn. El repositorio empaqueta los grafos del modelo original convertidos a ONNX Runtime en varias precisiones numericas, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente sin necesidad de conversion previa. El modelo base es la variante tiny en ingles de la familia Whisper de OpenAI, una arquitectura encoder-decoder transformer entrenada para transcripcion de audio.

La relevancia de esta publicacion es practica: elimina el paso de exportacion a ONNX y ofrece artefactos listos para desplegar en entornos donde no se dispone de PyTorch, incluyendo GPUs, WebGPU y NPUs. El repositorio ocupa 0,4 GB e incluye pesos externos junto a cada grafo (ficheros `*.onnx_data`). Solo se publican las precisiones que conservaron la calidad del modelo original; las variantes que perdieron calidad fueron descartadas por el autor.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, sin model card extendida ni datos de benchmarks propios mas alla de una medicion de WER en fleurs-en para la variante fp16. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny, base openai/whisper-tiny.en) |
| Parametros totales | no disponible (el modelo base Whisper tiny ronda los 39 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper, no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | fp16 (float16 en pesos y computo); int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | ingles (sufijo `.en` del modelo base); no se detalla lista adicional |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es openai/whisper-tiny.en, un transformer encoder-decoder para ASR entrenado por OpenAI sobre audio y texto paired, con el objetivo de transcripcion multilingue (en esta variante, solo ingles). Esta publicacion no reentrena ni modifica los pesos: se limita a exportar los grafos a ONNX Runtime y a generar variantes de precision. No se documentan en la informacion proporcionada detalles sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO.

La innovacion tecnica de este repositorio es el empaquetado multi-precision en un unico artefacto: cada componente del modelo se publica como `onnx/{componente}_{precision}.onnx` con sus pesos externos al lado. El autor indica que los grafos float32 son la referencia a partir de la cual se construyen las demas precisiones y que no se publican. La variante int16 usa activaciones int16 con pesos int8 (A16W8), orientada a NPUs. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles: transcripcion de audio a texto.
- Ejecucion via ONNX Runtime en Python, C++, C# y transformers.js.
- Despliegue en GPU (CUDA), WebGPU y NPU segun la precision elegida.
- Precision fp16 con pesos y computo en float16; precision int16 con activaciones int16 y pesos int8.
- No se documentan capacidades de traduccion, diarizacion, tool calling, agentes ni razonamiento multi-paso en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ingles: el modelo tiny permite procesar audio en tiempo real o casi real (67 veces tiempo real en fp16 sobre RTX 4070 Ti) con un consumo de VRAM de 454 MB, adecuado para portatiles con GPU discreta.
- Subtitulado automatico de videos en ingles: la variante fp16 puede integrarse en pipelines de postproduccion que ya usan ONNX Runtime, evitando dependencias de PyTorch.
- Asistentes de voz embebidos: la variante int16 (A16W8) esta pensada para NPUs, lo que facilita su inclusion en dispositivos de borde con aceleradores neuronales.
- Aplicaciones web en el navegador: la variante fp16 corre sobre WebGPU, permitiendo transcripcion local en el cliente sin enviar audio a un servidor.
- Prototipado rapido de pipelines ASR: al estar los grafos ya exportados, un equipo puede validar la latencia y el WER de Whisper tiny en su infraestructura sin pasar por el proceso de conversion.
- Educacion e investigacion: util como referencia para comparar precisiones (fp16 frente a int16) en terminos de fidelidad respecto a float32 y coste computacional.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los de la variante fp16, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 192 MB | WER 12,64 % en fleurs-en | 67,0x tiempo real | 454 MB |
| int16 | 191 MB | Fidelidad a float32: 1,000 (coseno) | no medida | no medida |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, ya que el modelo es exclusivamente ASR. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 454 MB para fp16 en GPU (medido en RTX 4070 Ti); int16 no tiene medicion de VRAM publicada.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida oficial); cualquier GPU con soporte CUDA y al menos 1 GB de VRAM libre deberia bastar para fp16, aunque no se confirma en la informacion proporcionada.
- Cabe en GPU de consumo: si, la variante fp16 con 454 MB de VRAM es apta para GPUs de gama media y baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js (WebGPU), y ejecucion en NPU para int16.
- Latencia y throughput: 67,0x tiempo real en fp16 sobre RTX 4070 Ti; sin datos para int16 ni para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny.en-ONNX (este) | no disponible | no disponible | WER 12,64 % en fleurs-en (fp16) | apache-2.0 | ONNX en HF |
| openai/whisper-tiny.en | no disponible | no disponible | no disponible en esta ficha | apache-2.0 | PyTorch en HF |
| Otras variantes ONNX de Whisper tiny | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Solo transcribe ingles: el sufijo `.en` del modelo base excluye otros idiomas, y la model card no documenta capacidades multilingues.
- Repositorio sin traccion: cero descargas y cero likes, sin validacion de la comunidad; conviene verificar los artefactos antes de usarlos en produccion.
- Sin model card extendida: no se documentan sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez.
- Riesgo de alucinacion: como todo modelo ASR generativo, puede producir texto plausible que no corresponde al audio, especialmente con ruido o acentos no vistos.
- Precision int16 sin mediciones de velocidad ni VRAM: su idoneidad para NPU concretas no esta verificada en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe conservar los avisos de licencia y atribucion correspondientes.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las conversiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-tiny.en-ONNX
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
