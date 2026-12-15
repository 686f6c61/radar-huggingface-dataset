# Younicorn/yolo26s-obb-ONNX

## Resumen

yolo26s-obb-ONNX es un repositorio de grafos ONNX exportados a partir del modelo Ultralytics yolo26s-obb, una red de deteccion de objetos orientados (oriented bounding boxes, OBB) pensada para imagenes aereas y de satelite. Lo publica el usuario Younicorn y distribuye en un unico repositorio todas las precisiones disponibles (`fp16` y `fp32`), con los pesos externos junto a cada grafo (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo resuelve la deteccion de objetos con cajas delimitadoras rotadas, una tarea habitual en teledeteccion donde las cajas alineadas a los ejes no representan bien vehiculos, barcos o edificios. Al estar en ONNX y cuantizado a `fp16`, ocupa unos 20 MB y alcanza 41,3 imagenes por segundo en una RTX 4070 Ti, lo que lo hace adecuado para despliegues de borde y pipelines de vision en produccion. La licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion de objetos orientados (OBB), exportada a ONNX; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16, fp32 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de un export a ONNX del checkpoint `yolo26s-obb.pt` publicado en los assets de Ultralytics. El repositorio organiza los grafos como `onnx/{component}_{precision}.onnx`, con los ficheros de pesos externos adyacentes. La model card no detalla la arquitectura interna de la red (backbone, neck, cabeza OBB), ni el numero de parametros, ni el dataset de entrenamiento, ni si hubo tecnicas de aumento de datos o destilacion. Tampoco se documenta el proceso de cuantizacion mas alla de indicar que las variantes que perdian calidad o no aportaban nada fueron eliminadas del repositorio.

La unica innovacion tecnica documentada es la propia exportacion multprecision: el grafo `fp32` actua como referencia y el `fp16` se construye a partir de el, con una fidelidad del 100,00 % medida como similitud coseno de las salidas frente al `fp32` sobre entradas reales. Las mediciones se realizaron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (OBB) en imagenes, orientada a escenas aereas y de satelite.
- Inferencia en GPU (CUDA), CPU, WebGPU y WASM segun la precision.
- Ejecucion directa desde cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js).
- Dos precisiones intercambiables: `fp16` (20 MB, 41,3 imagenes/s en GPU) y `fp32` (40 MB, 45,5 imagenes/s en GPU).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Deteccion de vehiculos y barcos en imagenes de satelite: las cajas orientadas permiten ajustar la orientacion real de cada objeto, algo que las cajas alineadas a los ejes no capturan; el modelo procesa 41,3 imagenes/s en GPU, suficiente para barridos periodicos de tiles.
- Analisis de imagenes aereas de dron: con 20 MB en `fp16` y soporte WebGPU/WASM, puede ejecutarse en el navegador o en dispositivos de borde sin servidor GPU.
- Inventario de infraestructura en teledeteccion: deteccion de edificios, naves industriales o paneles solares con orientacion, integrable en pipelines de ONNX Runtime en Python o C++.
- Procesamiento por lotes en CPU: la variante `fp16` funciona tambien en CPU, lo que permite desplegar en servidores sin GPU para cargas no criticas en latencia.
- Integracion en aplicaciones web mediante transformers.js: el grafo ONNX con pesos externos se carga directamente en el navegador para previsualizacion o analisis local de imagenes.
- Monitorizacion agricola: deteccion de parcelas, maquinaria o cultivos en ortomosaicas, donde la orientacion de los objetos es relevante para el conteo y la medida.
- Pipeline de vision en produccion con ONNX Runtime: su formato estandar y su tamano reducido facilitan el empaquetado en contenedores y el versionado junto al resto del codigo.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad y rendimiento de inferencia, no resultados de benchmarks de deteccion (mAP u similares).

| Precision | Tamano | Fidelidad frente a fp32 | Velocidad (GPU) | Memoria | Plataformas |
|---|---|---|---|---|---|
| fp16 | 20 MB | 100,00 % (similitud coseno) | 41,3 imagenes/s | 297 MB | GPU, CPU, WebGPU, WASM |
| fp32 | 40 MB | referencia | 45,5 imagenes/s | 381 MB | GPU, CPU, WebGPU, WASM |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria indicada corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: unos 297 MB de memoria de proceso en `fp16` y 381 MB en `fp32` en carga ligera; el consumo real crece con el tamano de lote y el pool de memoria de ONNX Runtime.
- GPU recomendadas: cualquier GPU con soporte CUDA; las mediciones se hicieron en una RTX 4070 Ti (12 GB).
- Cabe holgadamente en GPU de consumo: si, en cualquier GPU consumer con al menos ~1 GB de VRAM libre, y tambien en CPU, WebGPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput: 41,3 imagenes/s en `fp16` y 45,5 imagenes/s en `fp32` sobre RTX 4070 Ti con ONNX Runtime 1.29; no se publican cifras para CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo pertenece a la familia Ultralytics YOLO en su variante OBB para deteccion orientada, pero no se aportan parametros, contexto ni metricas de mAP de alternativas como para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos o en servicios en red requiere evaluar el cumplimiento legal con cuidado.
- No se documentan sesgos, dominio exacto de entrenamiento ni clases detectadas; el rendimiento fuera de imagenes aereas o de satelite no esta garantizado.
- No hay resultados de benchmarks de deteccion (mAP) publicados, solo fidelidad frente al grafo `fp32`; la calidad real de deteccion depende del checkpoint original de Ultralytics.
- La fidelidad del 100,00 % es una similitud coseno sobre entradas reales, no una garantia de equivalencia exacta en todas las condiciones.
- El consumo de memoria puede crecer significativamente con lotes grandes o con el pool de memoria por defecto de ONNX Runtime.
- No se especifican versiones minimas de ONNX Runtime ni requisitos de opset; las mediciones se hicieron con la version 1.29.
- El repositorio tiene muy pocas descargas (52) y ningun like, por lo que no cuenta con validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-obb-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26s-obb.pt
