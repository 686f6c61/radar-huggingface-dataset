# Younicorn/yolo26n-seg-ONNX

## Resumen

yolo26n-seg-ONNX es un repositorio de grafos ONNX derivados del modelo de segmentacion de instancias yolo26n-seg de Ultralytics. Lo publica el usuario Younicorn en Hugging Face y su proposito es ofrecer el modelo en formato ONNX listo para ejecutarse en cualquier runtime compatible (Python, C++, C#, transformers.js, etc.), sin depender del ecosistema de PyTorch. El modelo base es un detector-segmentador de la familia YOLO en su variante "n" (nano), pensada para inferencia en tiempo real con muy bajo coste computacional.

El repositorio incluye dos precisiones: `fp16` (pesos y computo en float16) y `fp32` (referencia float32). Segun la model card, el grafo fp16 ocupa unos 6 MB, alcanza una fidelidad del 91,73 % (similitud coseno frente al grafo float32 sobre entradas reales) y rinde 33,6 imagenes/s en una RTX 4070 Ti; el grafo fp32 ocupa 11 MB y rinde 38,0 imagenes/s en la misma GPU. Es relevante para desarrolladores que necesitan desplegar segmentacion de instancias en entornos ligeros, edge o navegador con ONNX Runtime, y que quieren una version cuantizada sin perder demasiada calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia Ultralytics, variante nano de segmentacion de instancias); grafo exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 (no se publican variantes int8 ni otras) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un detector-segmentador de la familia YOLO de Ultralytics en su variante nano, exportado a ONNX. La arquitectura interna concreta (backbone, neck y cabezas de deteccion/segmentacion) no se detalla en la model card; el autor remite al checkpoint original `yolo26n-seg.pt` publicado en los assets de Ultralytics. El grafo ONNX se organiza por componente y precision en rutas del tipo `onnx/{component}_{precision}.onnx`, con los pesos externos en archivos `*.onnx_data` adyacentes.

No se proporcionan datos sobre el conjunto de entrenamiento, numero de tokens o imagenes, ni sobre tecnicas de ajuste (RLHF, DPO u otras). La model card indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que el grafo fp32 se publica como referencia a partir del cual se construyen las demas precisiones. Las mediciones de fidelidad, velocidad y memoria se realizaron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K.

## Capacidades

- Segmentacion de instancias en imagenes: el modelo produce mascaras por instancia ademas de las detecciones, propio de la variante `-seg` de YOLO.
- Deteccion de objetos en tiempo real, orientada a inferencia de baja latencia gracias al tamano nano.
- Ejecucion en ONNX Runtime en multiples lenguajes y plataformas: Python, C++, C#, transformers.js y otros programas compatibles con ONNX.
- Ejecucion en GPU (CUDA), CPU, WebGPU y WASM segun la precision (la model card indica que fp16 y fp32 corren en GPU, CPU, WebGPU y WASM).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues: es un modelo de vision por computador.

## Casos de uso

- Segmentacion de instancias en edge: el grafo fp16 de 6 MB cabe en dispositivos con recursos limitados y se ejecuta via ONNX Runtime en CPU o WebGPU, adecuado para camaras inteligentes o sistemas embebidos con presupuesto de memoria reducido.
- Procesamiento en navegador: al soportar WebGPU y WASM, puede integrarse en aplicaciones web con transformers.js para segmentar imagenes en cliente sin enviar datos a un servidor.
- Pipelines de vision en produccion con ONNX Runtime: al ser un grafo ONNX estandar, se integra en servicios C++, C# o Python ya existentes que usen ONNX Runtime, sin necesidad de instalar PyTorch.
- Analisis de video a 30+ FPS: con 33,6 imagenes/s en una RTX 4070 Ti, es viable para conteo de objetos, seguimiento o control de calidad en lineas de produccion en tiempo real.
- Prototipado rapido de aplicaciones de segmentacion: el grafo fp32 de referencia (11 MB) permite validar resultados y comparar fidelidad antes de pasar a fp16.
- Despliegue en entornos con requisitos de licencia copyleft: al heredar AGPL-3.0, encaja en proyectos que ya aceptan esa licencia o que necesitan liberar el codigo derivado.

## Benchmarks y rendimiento

La model card proporciona mediciones de fidelidad, velocidad y memoria, no benchmarks academicos tipo COCO mAP. Los datos disponibles son:

| Precision | Tamano | Plataformas | Calidad (fidelidad) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 6 MB | GPU, CPU, WebGPU, WASM | 91,73 % (similitud coseno frente a float32, coco-seg) | 33,6 imagenes/s (GPU) | 329 MB |
| fp32 | 11 MB | GPU, CPU, WebGPU, WASM | referencia (float32) | 38,0 imagenes/s (GPU) | 307 MB |

Medido en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y un Intel i7-8700K. La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. No se han publicado resultados de benchmarks academicos (mAP, mask mAP) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la model card reporta 329 MB (fp16) y 307 MB (fp32) de memoria de proceso en carga ligera, lo que sugiere un consumo muy bajo.
- GPU recomendadas: la medicion se realizo en una NVIDIA RTX 4070 Ti (12 GB); por el tamano del modelo (6-11 MB) cabe en practicamente cualquier GPU consumer con CUDA.
- Cabe en GPU consumer: si, en cualquier GPU con soporte CUDA, WebGPU o incluso CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision ONNX).
- Latencia y throughput: 33,6 imagenes/s (fp16) y 38,0 imagenes/s (fp32) en RTX 4070 Ti con ONNX Runtime 1.29; no se reportan latencias en CPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el modelo base es `yolo26n-seg.pt` de Ultralytics (misma licencia AGPL-3.0), y las alternativas tipicas de segmentacion de instancias ligeras serian variantes nano de YOLO de otras generaciones o modelos como YOLOv8n-seg, pero no hay datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones copyleft; el uso comercial en productos distribuidos requiere liberar el codigo derivado o negociar una licencia alternativa con Ultralytics.
- Fidelidad reducida en fp16: 91,73 % de similitud coseno frente a float32, lo que implica una perdida de calidad no despreciable en las mascaras; para aplicaciones sensibles conviene validar con fp32.
- Sin datos de entrenamiento ni de evaluacion academica: no se reportan mAP ni mask mAP, por lo que el rendimiento real en tareas concretas debe medirse localmente.
- Modelo de vision: no soporta texto, razonamiento, tool calling ni agentes; no debe usarse para tareas de lenguaje.
- Riesgo de alucinacion en deteccion: como todo detector, puede producir falsos positivos y mascaras imprecisas en escenas complejas u objetos ocluidos; no se documentan sesgos especificos.
- Memoria dependiente de la configuracion: los 329/307 MB reportados son en carga ligera; lotes mayores o el pool por defecto de ONNX Runtime incrementan el consumo.
- Repositorio con muy poca traccion (51 descargas, 1 like) y creado en diciembre de 2026: conviene verificar la integridad de los grafos y pesos externos antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-seg-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-seg.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
