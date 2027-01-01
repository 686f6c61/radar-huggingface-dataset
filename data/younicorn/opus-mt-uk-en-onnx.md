# Younicorn/opus-mt-uk-en-ONNX

## Resumen

`Younicorn/opus-mt-uk-en-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-uk-en` (Marian), que traduce de ucraniano a ingles. Lo publica el usuario Younicorn (variante del ecosistema de conversiones ONNX de modelos OPUS-MT) y su proposito es ofrecer, en un unico repositorio, todas las precisiones disponibles del modelo base para su despliegue directo con ONNX Runtime en Python, C++, C#, en el navegador (WASM y WebGPU) o en hardware especifico (NPU, TensorRT).

La relevancia practica del modelo reside en que permite ejecutar traduccion ucraniano-ingles en entornos donde no es viable cargar el modelo original en PyTorch: navegadores, CPUs sin GPU y dispositivos de borde, con grafos de entre 109 MB y 216 MB segun la precision. El modelo base es un transformer encoder-decoder de Marian, con licencia Apache 2.0 y soporte exclusivo de los pares ucraniano e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) convertido a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (FP8 E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatica), q8 (int8 dinamica), yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | ucraniano (uk) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (pesos externos en ficheros `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una conversion a ONNX del modelo `Helsinki-NLP/opus-mt-uk-en`, que forma parte de la familia OPUS-MT de Helsinki-NLP. Se trata de un transformer encoder-decoder de la familia Marian, entrenado para traduccion automatica neuronal del par ucraniano-ingles. El repositorio no documenta datos de entrenamiento, numero de tokens, composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en la model card.

Las precisiones se generan a partir de grafos de referencia en float32 (no publicados). El autor indica que las variantes que perdian calidad o no aportaban mejoria fueron descartadas. En la tabla de precisiones se documenta la fidelidad frente al grafo float32 medida como similitud coseno de las salidas sobre entradas reales; el resto de mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

## Capacidades

- Traduccion automatica de texto de ucraniano a ingles.
- Ejecucion via ONNX Runtime en Python, C++, C# y mediante transformers.js en el navegador.
- Soporte de WebGPU y WASM en navegador con onnxruntime-web 1.30 o posterior (se advierte de que la importacion antigua de WebGPU en `onnxruntime-web` puede dar salidas incorrectas con algunos grafos fp16).
- Despliegue en NPU, CPU y TensorRT segun la precision elegida.
- Capacidades multilingues limitadas a los dos idiomas del par (uk y en).
- Soporte de tool calling, function calling y razonamiento en varios pasos: no disponible para este modelo, al tratarse de un modelo de traduccion.

## Casos de uso

- Traduccion en navegador: los grafos ONNX (por ejemplo `q8`, 109 MB) pueden cargarse via onnxruntime-web en WASM o WebGPU para traducir texto localmente sin servidor, adecuado para aplicaciones web de mensajeria o lectura que no pueden enviar contenido a un backend.
- Traduccion en dispositivos de borde sin GPU: la precision `int8` (167 MB, 49,2 runs/s en CPU i7-8700K, 689 MB de memoria) permite servicio de traduccion en CPU para portales de noticias ucranianas o sistemas de gestion documental.
- Traduccion en aplicaciones moviles o escritorio: al ser ficheros ONNX con pesos externos, se integra directamente en aplicaciones C# o C++ mediante ONNX Runtime, siendo `q8` o `int16` las opciones mas ligeras.
- Procesamiento por lotes de corpus ucranianos: con `fp16` en GPU (37,6 runs/s, 1.445 MB de memoria en RTX 4070 Ti) se puede traducir grandes volumenes de documentos o articulos hacia ingles para indexacion en buscadores.
- Integracion en pipelines de atencion al cliente: traduccion automatica de tickets en ucraniano para agentes que trabajen en ingles, ejecutada en CPU con `int8` o `q8` sin necesidad de instalar frameworks de aprendizaje profundo.
- Entornos con NPU o aceleradores dedicados: las variantes `int16` (A16W8) e `int8` (W8A8) estan orientadas a NPU y WebNN, utiles en portatiles con NPU o en despliegues de baja latencia.
- Despliegue con TensorRT en servidores GPU: las variantes `fp8` y `mxfp4` estan pensadas para GPUs que computan formato FP8 o FP4, permitiendo reducir peso e incrementar densidad de servicio.
- Aplicaciones de traduccion integrada con exportacion a tensores: la variante `yd-q4sf16` (159 MB, 33,3 runs/s en GPU, 989 MB de memoria) ofrece un equilibrio entre tamano y fidelidad (0,993) para servicios GPU de un solo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta mediciones internas de fidelidad y velocidad entre precisiones, recogidas en la siguiente tabla:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 216 MB | GPU, CPU, WebGPU, WASM | 1,000 | 37,6 runs/s (GPU) | 1.445 MB |
| fp8 | 167 MB | TensorRT, CUDA | 0,998 | no disponible | no disponible |
| int16 | 168 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 167 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,989 | 49,2 runs/s (CPU) | 689 MB |
| q8 | 109 MB | CPU, WASM | 0,995 | 8,9 runs/s | 336 MB |
| yd-q4sf16 | 159 MB | GPU, CPU, WASM | 0,993 | 33,3 runs/s (GPU) | 989 MB |
| mxfp4 | 152 MB | TensorRT, CPU | 0,980 | no disponible | no disponible |

Nota del autor: una ejecucion es una llamada a todos los componentes sobre entradas registradas. La calidad de `mxfp4` se midio decodificando los pesos a float16, porque ONNX Runtime 1.29 no tiene kernel de 4-bit float en la maquina de pruebas; por eso no se ofrecen datos de velocidad ni memoria para esa variante.

## Requisitos de hardware

- Memoria estimada en inferencia: de 336 MB (q8) a 1.445 MB (fp16) segun la tabla del autor, medida en regimen de baja carga; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la GPU de referencia donde se midieron `fp16` y `yd-q4sf16`; `fp8` y `mxfp4` requieren GPUs con soporte de FP8/FP4 o ejecucion via TensorRT.
- CPU: i7-8700K es el equipo de referencia para `int8` (49,2 runs/s) y `q8` (8,9 runs/s). `int16` esta orientado a NPU, CPU y WebNN.
- Cabe en GPU de consumo: si, las variantes `fp16`, `yd-q4sf16` y `int8` consumen menos de 1,5 GB en inferencia ligera, por lo que caben en cualquier GPU moderna de 8 GB o mas (RTX 3060, RTX 4070, etc.).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ con `executionProviders: ["webgpu"]` para WebGPU, y WASM; TensorRT para `fp8`, `int8` y `mxfp4`; WebNN para `int16` e `int8`.
- Latencia y throughput: los valores publicados son los runs/s de la tabla anterior (37,6 en GPU para fp16; 49,2 en CPU para int8; 8,9 en CPU para q8; 33,3 en GPU para yd-q4sf16). No se detalla latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-uk-en-ONNX | no disponible | no disponible | Apache 2.0 | ONNX (7 precisiones) | Repo 2,7 GB, 31 descargas, 0 likes |
| Helsinki-NLP/opus-mt-uk-en | no disponible | no disponible | Apache 2.0 | PyTorch / safetensors | Modelo base en Hugging Face |
| Otras conversiones ONNX de modelos OPUS-MT | no disponible | no disponible | Apache 2.0 (heredada) | ONNX | No disponible |

## Limitaciones y advertencias

- Modelo limitado a la direccion ucraniano a ingles; no soporta traduccion inversa ni otros idiomas.
- La model card no documenta sesgos del modelo base; al tratarse de un modelo de traduccion entrenado sobre corpus OPUS, pueden persistir sesgos propios de los datos de origen.
- Riesgo de alucinacion o traducciones incorrectas en textos fuera de dominio (jerga, nombres propios, texto tecnico); no hay evaluaciones publicadas de calidad BLEU/COMET en el repositorio.
- La importacion antigua de WebGPU en `onnxruntime-web` produce salidas incorrectas con algunos grafos `fp16`; es necesario usar `onnxruntime-web/webgpu` en version 1.30 o superior.
- `mxfp4` no tiene kernel de computo 4-bit float en ONNX Runtime 1.29; su calidad se midio decodificando a float16, por lo que el rendimiento real en produccion depende de que el backend soporte FP4.
- Los grafos float32 de referencia no se publican; si se necesita maxima fidelidad, la variante `fp16` o `int16` (fidelidad 1,000) es la recomendada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- Tamano del repositorio: 2,7 GB, ya que incluye todas las precisiones (con pesos externos `*.onnx_data`).

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-uk-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-uk-en
