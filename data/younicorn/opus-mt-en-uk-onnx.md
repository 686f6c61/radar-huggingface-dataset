# Younicorn/opus-mt-en-uk-ONNX

## Resumen

`Younicorn/opus-mt-en-uk-ONNX` es un paquete de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-uk`, desarrollado por el usuario Younicorn a partir del modelo original de Helsinki-NLP. Su proposito es ofrecer una version lista para inferencia en ONNX Runtime con multiples precisiones (de `fp16` a 4 bits) en un unico repositorio de 2,3 GB, cubriendo traduccion de ingles a ucraniano en entornos donde no hay acceso a PyTorch o donde se necesita despliegue en CPU, GPU, WebGPU, WASM o NPU.

El modelo base es una red Marian (transformer encoder-decoder secuencia-a-secuencia) especializada en traduccion, con licencia Apache 2.0. La aportacion concreta de este repositorio es la coleccion de grafos precompilados y calibrados (`fp16`, `fp8`, `int16`, `int8`, `q8`, `yd-q4sf16` y `mxfp4`) junto con mediciones de fidelidad, velocidad y memoria hechas por el autor en una RTX 4070 Ti y un Intel i7-8700K con ONNX Runtime 1.29.

Es relevante ahora porque permite integrar traduccion neural de calidad en aplicaciones cliente (navegador, escritorio, edge) sin framework pesado: el grafo `q8` ocupa 109 MB y funciona en WASM, y el `fp16` alcanza 37,1 ejecuciones por segundo en GPU con memoria de proceso de 1.229 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), segun la familia del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8, FP8 E4M3), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | ingles y ucraniano (en, uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-uk` pertenece a la familia Marian, un transformer encoder-decoder entrenado para traduccion automatica neuronal. El repositorio de Younicorn no reentrena ni modifica los pesos: exporta el modelo original a grafos ONNX por precision, separando encoder y decoder (o decodificador fusionado) en ficheros independientes con pesos externos.

El proceso de cuantizacion incluye versiones estaticas (`int8`, `fp8`), dinamicas (`q8`), de activaciones de 16 bits (`int16`) y un esquema propio del autor denominado "Youni Dynamic" (`q4sf16`, 4,5 bits de media con computo en float16), ademas de `mxfp4` basado en bloques de 32 elementos con una escala compartida (OCP Microscaling). El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas del repositorio. Los grafos float32 de referencia se usaron como patron de calidad pero no se publican. No se detallan datos sobre tokens de entrenamiento ni sobre composicion del dataset en la informacion disponible.

## Capacidades

- Traduccion automatica de texto de ingles a ucraniano.
- Inferencia en ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o superior con proveedores WebGPU y WASM.
- Multiples precisiones seleccionables segun el hardware destino (GPU, CPU, NPU, TensorRT).
- Fidelidad numerica medida frente al grafo float32: `fp16` e `int16` con 1,000; `fp8` y `yd-q4sf16` con 0,993; `q8` con 0,993; `int8` con 0,982; `mxfp4` con 0,981.
- Soporte de perfiles de despliegue mixto: `fp8` y `mxfp4` orientados a TensorRT, `int8` a TensorRT/NPU/CPU, `q8` a CPU/WASM.
- No dispone de tool calling, agentes, razonamiento multi-paso ni modalidades distintas de texto, ya que es un modelo dedicado a traduccion.

## Casos de uso

- Traduccion en el navegador sin backend: con el grafo `q8` (109 MB) y onnxruntime-web 1.30 en WASM o WebGPU, se puede ofrecer traduccion en cliente de textos y formularios hacia ucraniano sin enviar datos a un servidor.
- Localizacion de interfaces de usuario: la precision `fp16` (216 MB) cabe en cualquier GPU consumer y alcanza 37,1 ejecuciones por segundo, adecuada para traducir cadenas de UI o contenidos de aplicaciones de escritorio en tiempo real.
- Servicio de traduccion en CPU en servidores modestos: el grafo `int8` (450 MB) rinde 16,7 ejecuciones por segundo en un Intel i7-8700K con 782 MB de proceso, suficiente para colas de moderacion de contenido.
- Despliegue en edge/NPU: la variante `int16` (A16W8) esta pensada para NPU, WebNN y WASM, por lo que encaja en dispositivos de bajo consumo con acelerador neuronal.
- Traduccion de documentacion tecnica para desarrolladores: al estar disponible en ONNX, se integra en pipelines CI/CD que traduzcan READMEs o comentarios de codigo sin dependencias de PyTorch.
- Prototipado rapido de producto: entre las siete precisiones publicadas se puede medir fidelidad frente a rendimiento y elegir la concesion adecuada antes de fijar la configuracion de produccion.
- Inferencia en C# o aplicaciones de escritorio .NET: al soportar ONNX Runtime en C#, se puede incorporar en herramientas empresariales Windows sin servidores dedicados.
- Uso en entornos GPU con TensorRT: `fp8` y `mxfp4` estan orientados a GPUs que computan FP8/FP4, permitiendo menor huella de memoria en lotes grandes.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad, velocidad y memoria de proceso para un solo "run" (una llamada de cada componente con entradas grabadas), realizadas con ONNX Runtime 1.29 en una RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K:

| Precision | Tamano | Fidelidad (cos sim con fp32) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 216 MB | 1,000 | 37,1 runs/s (GPU) | 1.229 MB |
| fp8 | 167 MB | 0,998 | no disponible | no disponible |
| int16 | 451 MB | 1,000 | no disponible | no disponible |
| int8 | 450 MB | 0,982 | 16,7 runs/s (CPU) | 782 MB |
| q8 | 109 MB | 0,993 | 15,3 runs/s | 362 MB |
| yd-q4sf16 | 167 MB | 0,993 | 37,1 runs/s (GPU) | 985 MB |
| mxfp4 | 152 MB | 0,981 | no disponible | no disponible |

Para `mxfp4`, ONNX Runtime 1.29 no dispone de kernel que compute floats de 4 bits en la maquina de prueba; la fidelidad se midio decodificando esos mismos pesos a float16, por lo que no se ofrecen velocidad ni memoria. No se han publicado resultados en benchmarks estandar de traduccion (BLEU, chrF, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria de proceso medida por el autor: 362 MB con `q8`, 782 MB con `int8`, 985 MB con `yd-q4sf16` y 1.229 MB con `fp16` en carga ligera.
- GPU: el autor verifico el rendimiento en una NVIDIA RTX 4070 Ti con 12 GB; no se publican mediciones en A100, H100 ni otras GPU.
- CPU: `q8` e `int8` funcionan en CPU (i7-8700K medido); `fp16`, `int16`, `yd-q4sf16` y `mxfp4` tambien listados como compatibles con CPU segun la tabla del autor.
- Navegador: soporte WebGPU y WASM con onnxruntime-web 1.30 o superior; el import `onnxruntime-web/webgpu` es obligatorio para WebGPU, porque el import plano conserva un proveedor antiguo que produce salidas incorrectas en algunos grafos `fp16`.
- NPU: las precisiones `int16` e `int8` estan indicadas para NPU; `int8` tambien para WebNN.
- Aceleradores y runtimes: TensorRT con `fp8`, `int8` y `mxfp4`; WebNN con `int16` e `int8`; WASM con `fp16`, `int16`, `int8`, `q8` y `yd-q4sf16`.
- Throughput observado: 37,1 runs/s en GPU (`fp16`, `yd-q4sf16`), 16,7 runs/s en CPU (`int8`) y 15,3 runs/s (`q8`).
- Opciones de despliegue: cualquier runtime ONNX (Python, C++, C#, onnxruntime-web), con ejecucion local en CPU, GPU CUDA o navegador.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-en-uk-ONNX | ONNX (multiples precisiones) | no disponible | no disponible | en -> uk | Apache 2.0 | Paquete ONNX cuantizado, 7 precisiones, mediciones en RTX 4070 Ti e i7-8700K |
| Helsinki-NLP/opus-mt-en-uk | PyTorch (pesos Marian) | no disponible | no disponible | en -> uk | Apache 2.0 | Modelo base original, sin cuantizaciones ONNX publicadas |
| Otros Marian OPUS-MT en-uk | PyTorch | no disponible | no disponible | en -> uk | Apache 2.0 | No se dispone de datos comparativos concretos |

No se han encontrado comparativas publicadas con estos modelos en la informacion proporcionada, por lo que no se detallan metricas cruzadas.

## Limitaciones y advertencias

- Solo cubre traduccion ingles a ucraniano; no es multilingue ni traduce en sentido inverso.
- No dispone de ventana de contexto documentada ni de datos de parametros; no es adecuado para tareas generativas fuera de la traduccion.
- El par de idiomas y el dominio del modelo base determinan sesgos linguisticos y de estilo no evaluados en el repositorio.
- Riesgo de alucinacion en entradas fuera de dominio o con ruido; no hay metricas publicadas de calidad BLEU/chrF que permitan fijar expectativas.
- La precision `mxfp4` no tiene velocidad ni memoria medidas; su rendimiento real depende de disponer de kernel FP4 en la GPU.
- Con `onnxruntime-web` plano, ciertos grafos `fp16` dan salidas incorrectas en WebGPU; es obligatorio onnxruntime-web 1.30 o superior y el import `onnxruntime-web/webgpu`.
- Las mediciones de memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Licencia Apache 2.0 con las condiciones del modelo base; comprobar la atribucion requerida en los pesos derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-uk-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-uk
- Paper de Marian/OPUS-MT: no disponible en la informacion proporcionada
- Demo, blog o repositorio adicional del autor: no disponible en la informacion proporcionada
