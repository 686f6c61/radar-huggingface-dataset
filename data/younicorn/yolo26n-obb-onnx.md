# Younicorn/yolo26n-obb-ONNX

## Resumen

`yolo26n-obb-ONNX` es un repositorio de grafos ONNX derivados del modelo Ultralytics `yolo26n-obb.pt`, orientado a deteccion de objetos con cajas orientadas (OBB, *oriented bounding boxes*). Lo publica el usuario Younicorn y su proposito es ofrecer el modelo en formatos portables listos para consumir desde cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM), evitando tener que exportar el `.pt` manualmente.

El repositorio agrupa varias precisiones en un mismo lugar, con pesos externos adyacentes (`*.onnx_data`), e incluye el grafo en `fp32` como referencia y una version `fp16` cuantizada. Segun la model card, las variantes que perdian calidad o no aportaban nada fueron eliminadas. El modelo base es de la familia YOLO26 en su variante `n` (nano) con cabeza OBB, pensada para deteccion en imagenes aereas o con objetos rotados.

Es relevante porque simplifica el despliegue de deteccion orientada en entornos heterogeneos, con tamanos de 6-10 MB por grafo y buen rendimiento en GPU y CPU, bajo licencia AGPL-3.0 heredada de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 nano con cabeza OBB (oriented bounding boxes), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32, fp16 |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del grafo | 6 MB (fp16), 10 MB (fp32) |
| Libreria | onnx |

## Arquitectura y entrenamiento

Se trata de una red de deteccion de objetos de la familia YOLO26 de Ultralytics en su variante nano (`n`), con cabeza de deteccion orientada (OBB). El repositorio no documenta detalles del entrenamiento original (numero de tokens, dataset, tecnicas de aumento o ajuste fino); esos datos pertenecen al modelo base `yolo26n-obb.pt` publicado por Ultralytics y no se reproducen en la model card.

La innovacion tecnica del repositorio es el empaquetado de grafos ONNX en multiples precisiones con pesos externos, lo que permite cargar el modelo desde ONNX Runtime en distintos lenguajes y plataformas. La model card reporta fidelidad medida como similitud coseno frente al grafo float32 de referencia sobre entradas reales: 92.63 % para `fp16`. No se documentan tecnicas de decodificacion especulativa ni atencion lineal, al no ser un modelo de lenguaje.

## Capacidades

- Deteccion de objetos con cajas orientadas (OBB) en imagenes, adecuada para escenas aereas o donde los objetos aparecen rotados.
- Inferencia en GPU (CUDA), CPU, WebGPU y WASM a traves de ONNX Runtime.
- Ejecucion portable desde Python, C++, C# y transformers.js.
- Dos precisiones disponibles: `fp32` (referencia) y `fp16` (cuantizada, menor tamano).
- No es un modelo multimodal de texto: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Deteccion aerea de vehiculos y embarcaciones: el modelo devuelve cajas orientadas, lo que permite estimar la orientacion de objetos en imagenes de dron o satelite, un escenario donde las cajas alineadas a los ejes pierden precision.
- Analisis de imagenes de satelite en pipelines de teledeteccion: al cargarse en ONNX Runtime desde Python o C++, se integra en procesos batch de clasificacion y conteo de objetos rotados.
- Despliegue en navegador con WebGPU o WASM: el grafo `fp16` de 6 MB se puede ejecutar en el cliente via transformers.js para aplicaciones web que requieran deteccion orientada sin backend.
- Aplicaciones de escritorio en C# o C++: ONNX Runtime permite incrustar el grafo en herramientas nativas con CUDA o CPU, sin dependencias de PyTorch.
- Prototipado rapido en entornos con recursos limitados: el grafo `fp16` ocupa 313 MB de memoria en carga ligera y corre a 45.6 imagenes/s en una RTX 4070 Ti, adecuado para pruebas en portatiles con GPU consumer.
- Vision industrial con objetos rotados: la cabeza OBB permite localizar piezas en cintas transportadoras o bandejas donde la orientacion es relevante, ejecutando el modelo en CPU o GPU segun la latencia requerida.

## Benchmarks y rendimiento

La model card reporta mediciones propias sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 6 MB | GPU, CPU, WebGPU, WASM | 92.63 % (similitud coseno) | 45.6 imagenes/s (GPU) | 313 MB |
| fp32 | 10 MB | GPU, CPU, WebGPU, WASM | referencia | 46.0 imagenes/s (GPU) | 283 MB |

No se publican resultados de benchmarks estandar (mAP, COCO, DOTA) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el grafo `fp16` consume 313 MB y el `fp32` 283 MB en carga ligera segun la model card; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: la model card mide sobre RTX 4070 Ti; por tamano del grafo cabe en cualquier GPU consumer moderna (RTX 3060 o superior) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, con margen amplio, dado que el grafo es de 6-10 MB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM) y transformers.js; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 45.6 imagenes/s (fp16) y 46.0 imagenes/s (fp32) en RTX 4070 Ti con CUDA; no se reportan cifras para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26n-obb-ONNX (este) | no disponible | no aplica | 45.6 img/s en RTX 4070 Ti (fp16) | AGPL-3.0 | Hugging Face (ONNX) |
| yolo26n-obb.pt (Ultralytics) | no disponible | no aplica | no disponible en la info | AGPL-3.0 | GitHub Ultralytics |
| Otras variantes YOLO OBB (YOLOv8-OBB, YOLO11-OBB) | no disponible | no aplica | no disponible en la info | AGPL-3.0 | Ultralytics |

La comparativa se limita a la familia YOLO OBB de Ultralytics, ya que no se dispone de datos de benchmarks de alternativas en la informacion proporcionada. La ventaja concreta de este repositorio frente al `.pt` original es la disponibilidad directa de grafos ONNX en dos precisiones con pesos externos.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; revisar compatibilidad antes de uso comercial cerrado.
- La fidelidad del grafo `fp16` es del 92.63 % respecto al `fp32`, por lo que puede haber perdida de precision en detecciones marginales.
- No se documentan sesgos, dominio de entrenamiento ni clases del modelo base en la model card; no se puede asumir su comportamiento fuera de escenas aereas o con objetos rotados.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues.
- No se publican metricas de mAP ni evaluaciones sobre datasets estandar, lo que dificulta comparar su calidad frente a otras variantes OBB.
- El repositorio tiene 52 descargas y 0 likes; es un artefacto reciente (creado en diciembre de 2026) sin validacion comunitaria amplia.
- Los pesos externos (`*.onnx_data`) deben acompanar al grafo; cargar solo el `.onnx` sin los datos fallara.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-obb-ONNX
- Modelo base Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-obb.pt
- Repositorio Ultralytics: https://github.com/ultralytics
