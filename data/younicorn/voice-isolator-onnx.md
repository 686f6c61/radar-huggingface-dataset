# Younicorn/voice-isolator-ONNX

## Resumen

voice-isolator-ONNX es la exportación a formato ONNX del modelo inworld/voice-isolator, desarrollado originalmente por Inworld AI y redistribuido por el usuario Younicorn. Su propósito es aislar la voz de una señal de audio, es decir, separar la voz humana del ruido de fondo o de otras fuentes sonoras. La versión publicada en este repositorio ofrece los grafos ONNX en precisión float32, con pesos externos, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin depender de PyTorch.

El repositorio ocupa 0,3 GB e incluye únicamente la precisión fp32, ya que según la model card las variantes cuantizadas que perdían calidad o no aportaban ganancias fueron eliminadas. El modelo se distribuye bajo licencia Apache 2.0, la misma del modelo base. No se especifican parámetros totales, longitud de contexto ni idiomas soportados, dado que se trata de un modelo de procesamiento de audio y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de aislamiento de voz exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | solo fp32 (float32); las variantes cuantizadas fueron descartadas por pérdida de calidad |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base inworld/voice-isolator ni los datos de entrenamiento empleados. Lo único documentado es que se trata de un conjunto de grafos ONNX organizados como `onnx/{component}_{precision}.onnx`, con pesos externos en archivos `*.onnx_data` adyacentes, y que el modelo puede incluir un decodificador fusionado o un par dividido. No se proporciona información sobre número de tokens, composición del dataset, técnicas de entrenamiento ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Aislamiento de voz: separa la voz humana del ruido de fondo u otras fuentes de audio en una señal dada.
- Ejecución multiplataforma mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en GPU (CUDA), CPU, WebGPU y WASM, según la precisión y el entorno.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo, al tratarse de un modelo de audio.

## Casos de uso

- Limpieza de grabaciones de voz para podcasting y videollamadas: el modelo aislaría la voz del hablante eliminando ruido ambiental antes de la publicación o el archivado.
- Preprocesado para sistemas de reconocimiento automático del habla (ASR): aplicar el aislamiento de voz antes de transcribir reduce errores en entornos ruidosos.
- Atención al cliente con audio: mejora la calidad de las grabaciones de llamadas para su posterior análisis o entrenamiento de modelos de diálogo.
- Integración en aplicaciones de escritorio o web mediante ONNX Runtime: al ser grafos ONNX con pesos externos, pueden cargarse desde C++, C# o transformers.js sin dependencias de PyTorch.
- Procesamiento en el borde (edge) o en navegador: la disponibilidad de ejecución en WebGPU y WASM permite desplegar el aislamiento de voz en cliente.
- Pipelines de preprocesado de datasets de audio: limpiar corpus de voz antes de entrenar modelos de habla o de diálogo.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento medida en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno frente al grafo float32 (1 = idéntico) y la memoria como el consumo del proceso en carga ligera.

| precision | tamano | ejecucion | calidad (fidelidad a float32) | velocidad | memoria |
|---|---|---|---|---|---|
| fp32 | 257 MB | GPU, CPU, WebGPU, WASM | referencia | 0,12 runs/s (GPU) | 7.751 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: 7.751 MB de memoria de proceso en carga ligera con fp32 en GPU, según la medición del autor.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) fue la GPU usada para las mediciones; no se documentan otras.
- Cabe en GPU de consumo: sí, al menos en una RTX 4070 Ti de 12 GB; no se especifican requisitos mínimos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con soporte de CUDA, CPU, WebGPU y WASM.
- Latencia y throughput: 0,12 runs/s en GPU con fp32 (una ejecución equivale a una llamada de todos los componentes sobre entradas grabadas).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base inworld/voice-isolator sería el referente natural, pero no se han incluido sus especificaciones ni las de alternativas de aislamiento de voz en la información disponible.

## Limitaciones y advertencias

- Solo se publica la precisión fp32; no hay variantes cuantizadas disponibles, lo que limita el ahorro de memoria y el rendimiento en hardware restringido.
- La memoria de proceso en carga ligera alcanza 7.751 MB, por lo que no es adecuado para entornos con poca RAM/VRAM.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma, al no tratarse de un modelo de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base inworld/voice-isolator.
- No se especifican requisitos mínimos de hardware ni latencias en CPU, WebGPU o WASM.
- El repositorio tiene pocas descargas (38) y ningún like, por lo que su adopción y soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/voice-isolator-ONNX
- Modelo base: https://huggingface.co/inworld/voice-isolator
