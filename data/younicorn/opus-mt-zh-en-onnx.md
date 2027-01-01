# Younicorn/opus-mt-zh-en-ONNX

## Resumen

`Younicorn/opus-mt-zh-en-ONNX` es un paquete de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-zh-en`, un transformer Marian entrenado para traducir de chino (zh) a ingles (en). Lo publica el usuario Younicorn y su proposito es ofrecer, en un unico repositorio, el mismo modelo base en multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) listas para cargarse con cualquier runtime de ONNX, sin necesidad de convertir los pesos.

La relevancia practica esta en la portabilidad: los grafos se pueden ejecutar en GPU CUDA, CPU, TensorRT, NPU, WebNN, WASM y WebGPU, por lo que el mismo artefacto sirve tanto para un servidor con ONNX Runtime en Python como para inferencia en navegador con `onnxruntime-web` (1.30 o posterior para WebGPU) o en C++, C# o transformers.js. El modelo base es pequeno (pesos de entre 113 MB y 223 MB segun precision), de modo que cabe en practicamente cualquier equipo.

El modelo base pertenece a la familia OPUS-MT de Helsinki-NLP, orientada a traduccion neuronal frase a frase con arquitectura Marian y datasets de OPUS. El repositorio ocupa 2,8 GB en total porque acumula todas las precisiones publicadas, no porque un solo grafo sea grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (heredada de Helsinki-NLP/opus-mt-zh-en) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | chino (zh) como origen, ingles (en) como destino |
| Licencia | apache-2.0-and-cc-by-4.0 (herencia de Helsinki-NLP/opus-mt-zh-en) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), un grafo por componente y precision bajo `onnx/{componente}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-zh-en` es un transformer encoder-decoder de la familia Marian, especializado en traduccion zh-en y entrenado sobre datos paralelos de OPUS. El repositorio de Younicorn no reentrena ni modifica el modelo: exporta sus grafos a ONNX y genera variantes cuantizadas estaticas y dinamicas. El grafo float32 es la referencia interna a partir de la cual se construyen las demas precisiones, pero no se publica.

Las variantes siguen esquemas distintos: `fp16` usa pesos y computo en float16; `fp8` usa pesos y activaciones FP8 E4M3 (W8A8) para TensorRT y CUDA; `int16` combina activaciones int16 con pesos int8 (A16W8), pensado para NPU, CPU, WebNN y WASM; `int8` es cuantizacion estatica W8A8; `q8` es int8 dinamico; `yd-q4sf16` (Youni Dynamic) promedia 4,5 bits con computo float16; y `mxfp4` almacena pesos como float de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling). El autor indica que las variantes que perdian calidad o no aportaban nada fueron descartadas. No se documentan datos de entrenamiento adicionales, tokens vistos, ni si el modelo base uso RLHF/DPO.

## Capacidades

- Traduccion automatica de chino a ingles, tarea principal del pipeline `translation`.
- Inferencia en multiples backends mediante ONNX Runtime: CUDA, CPU, TensorRT, NPU, WebNN, WASM y WebGPU.
- Ejecucion en navegador con `onnxruntime-web` 1.30 o posterior usando el provider WebGPU propio (`onnxruntime-web/webgpu` y `executionProviders: ["webgpu"]`); las exportaciones mas antiguas de WebGPU en `onnxruntime-web` plano pueden dar salidas incorrectas con algunos grafos fp16.
- Uso desde Python, C++, C# y transformers.js.
- Seleccion de precision segun compromiso fidelidad/velocidad/memoria frente al grafo float32 (ver tabla de fidelidad).
- No dispone de tool calling, function calling, soporte de agentes, capacidad multimodal (vision/audio) ni modo de razonamiento: es un traductor puro.

## Casos de uso

- Traduccion de documentos tecnicos en linea: el modelo traduce frases zh-en con una huella de memoria reducida (353 MB con q8, 730 MB con int8 en CPU), lo que permite desplegarlo junto a otros servicios en un servidor modesto.
- Subtitulado y traduccion en tiempo real de texto chino en aplicaciones web: mediante WebGPU o WASM con `onnxruntime-web` 1.30 y la variante fp16 (38,5 ejecuciones/s en GPU en el equipo de pruebas), se puede traducir en el cliente sin enviar datos a un servidor.
- Traduccion por lotes de corpus en pipelines de analitica: con la variante int8 que alcanza 46,5 ejecuciones/s en CPU (i7-8700K), se puede procesar volumen alto de textos chinos para alimentar sistemas de busqueda o clasificacion en ingles.
- Integracion en plugins de escritorio (C#, C++) mediante ONNX Runtime nativo: la precision int16 o q8 permite empaquetar el traductor dentro de una aplicacion sin dependencias de Python.
- Traduccion de contenido de usuario en foros o redes sociales: modelo compacto con fidelidad respecto al float32 de 0,989-0,990 en yd-q4sf16 y q8, adecuado para traduccion de titulares y comentarios.
- Traduccion zh-en en dispositivos con NPU: la variante int16 (A16W8) esta orientada explicitamente a NPU, CPU, WebNN y WASM, pensando en equipos de bajo consumo.
- Despliegue en TensorRT con fp8 (172 MB, fidelidad 0,996) para entornos de servidores NVIDIA que requieran maxima aceleracion con perdida minima de calidad.

## Benchmarks y rendimiento

El autor publica una tabla de fidelidad (similitud coseno de las salidas respecto al grafo float32 sobre entradas reales), tamano, plataforma, velocidad y memoria. No se publican resultados de BLEU, MMLU, HumanEval ni otros benchmarks de calidad de traduccion.

| Precision | Tamano | Plataforma | Fidelidad (vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 223 MB | GPU, CPU, WebGPU, WASM | 1,000 | 38,5 ej/s (GPU) | 1.493 MB |
| `fp8` | 172 MB | TensorRT, CUDA | 0,996 | no disponible | no disponible |
| `int16` | 173 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| `int8` | 173 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,984 | 46,5 ej/s (CPU) | 730 MB |
| `q8` | 113 MB | CPU, WASM | 0,990 | 14,4 ej/s | 353 MB |
| `yd-q4sf16` | 171 MB | GPU, CPU, WASM | 0,989 | 34,8 ej/s (GPU) | 989 MB |
| `mxfp4` | 159 MB | TensorRT, CPU | 0,973 | no disponible | no disponible |

Notas de medicion: equipo con una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K, ONNX Runtime 1.29, GPU con CUDA y CPU para las precisiones creadas para CPU. "Una ejecucion" corresponde a una llamada de todos los componentes sobre entradas grabadas. La memoria es la del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. La fidelidad de `mxfp4` se midio decodificando los mismos pesos a float16 porque ONNX Runtime 1.29 no tiene kernel de computo float4 en el equipo de pruebas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 353 MB (q8 en CPU) y 1.493 MB (fp16 en GPU) segun la variante; el modelo base cabe con holgura en tarjetas de gama media y en portatiles.
- GPU recomendadas: RTX 4070 Ti (usada por el autor con CUDA), cualquier GPU NVIDIA con CUDA para fp16/fp8/yd-q4sf16, y GPUs compatibles con TensorRT para int8/fp8/mxfp4. GPUs con computo FP4 para aprovechar `mxfp4` (ONNX Runtime 1.29 no lo ejecuta en el equipo de pruebas).
- CPU: probado en Intel i7-8700K con int8, q8, fp16, int16 y yd-q4sf16; funciona en cualquier CPU x86 moderna con ONNX Runtime.
- Cabe en GPU de consumo: si, cualquier GPU consumer con al menos 2 GB de memoria libre para fp16; las variantes int8/q8 caben en menos de 1 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT, NVIDIA CUDA, ONNX Runtime Web (WebGPU y WASM) con `onnxruntime-web` 1.30+, transformers.js, WebNN. No esta pensado para vLLM, llama.cpp, Ollama ni TGI (no son grafos GGUF ni formato de esos motores).
- Latencia y rendimiento: 38,5 ejecuciones/s en GPU (fp16), 34,8 en GPU (yd-q4sf16), 46,5 en CPU (int8) y 14,4 en CPU (q8); el resto no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-zh-en-ONNX` | no disponible (base Marian pequeno) | no disponible | traduc zh-en; fidelidad 0,973-1,000 segun cuantizacion; hasta 46,5 ej/s en CPU | apache-2.0-and-cc-by-4.0 | Hugging Face, grafos ONNX multi-precision |
| `Helsinki-NLP/opus-mt-zh-en` | no disponible | no disponible | modelo base en PyTorch/transformers; sin cuantizacion ONNX | apache-2.0-and-cc-by-4.0 | Hugging Face, transformers |
| Otros modelos de traduccion zh-en de OPUS-MT o NLLB-200 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El unico comparable directo con datos en la informacion proporcionada es el modelo base `Helsinki-NLP/opus-mt-zh-en`; no se dispone de cifras de otros traductores zh-en para una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un modelo puramente de traduccion zh-en: un idioma de origen y uno de destino, sin soporte multilingue ni de otros pares.
- No hay datos de evaluacion de calidad de traduccion (BLEU, COMET) en la ficha; la fidelidad de 0,973-1,000 solo indica cercania a la salida del float32, no calidad linguistica real.
- La cuantizacion reduce la fidelidad: `int8` (0,984) y `mxfp4` (0,973) son las mas agresivas; la perdida puede afectar mas a textos fuera de distribucion.
- `mxfp4` no se ejecuto con kernel real en el equipo de pruebas: velocidad y memoria no se conocen, y ONNX Runtime 1.29 no computa float4; requiere GPUs que lo soporten.
- Con WebGPU, usar `onnxruntime-web/webgpu` 1.30 o posterior; el provider WebGPU antiguo del import plano puede dar salidas incorrectas en algunos grafos fp16.
- La licencia es dual `apache-2.0-and-cc-by-4.0`, heredada del modelo base; hay que revisar las condiciones de atribucion y la compatibilidad comercial de ambas.
- El repositorio ocupa 2,8 GB por incluir todas las variantes; descargar solo el grafo y los `*.onnx_data` de la precision elegida.
- No se documenta la longitud de contexto maxima ni sesgos del corpus de entrenamiento de OPUS, que puede tener dominios desbalanceados (textos religiosos, administrativos, noticias).
