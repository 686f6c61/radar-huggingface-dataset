# Younicorn/opus-mt-ja-en-ONNX

## Resumen

`opus-mt-ja-en-ONNX` es una colección de grafos ONNX cuantizados del modelo de traducción japonés-inglés `Helsinki-NLP/opus-mt-ja-en`, publicado por el usuario Younicorn. El modelo base es un transformer encoder-decoder de la familia Marian, entrenado por el grupo Language Technology de la Universidad de Helsinki con los datos de OPUS, y esta versión empaqueta el modelo en multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) dentro de un unico repositorio.

La relevancia de esta ficha esta en el enfoque de despliegue: en lugar de un unico checkpoint de PyTorch, ofrece grafos ONNX ejecutables directamente en ONNX Runtime (Python, C++, C#, transformers.js) con distintas relaciones calidad/tamano/latencia, incluido soporte para navegador via WebGPU y WASM con onnxruntime-web 1.30 o superior. El repositorio ocupa 2,3 GB y cada precision individual va desde 108 MB (`q8`) hasta 445 MB (`int16` e `int8`).

Es un modelo pequeno y especializado (traduccion ja-en unidireccional) cuyo valor practico es la inferencia ligera en CPU o en GPUs de consumo, con fidelidad medida frente al grafo float32 de referencia (coseno entre 0,969 y 1,000 segun precision). No hay datos de parametros, contexto ni benchmarks de traduccion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian (modelo base Helsinki-NLP/opus-mt-ja-en) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (dinamico, 4,5 bits de media), mxfp4 (4-bit float, bloques de 32) |
| Idiomas soportados | japones (ja) y ingles (en); traduccion ja -> en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Componente/estructura | `onnx/{component}_{precision}.onnx`; decoder fusionado o par dividido |
| Tamano individual por precision | 108 MB (q8) a 445 MB (int16/int8) |
| Tamano del repositorio | 2,3 GB |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo base, `Helsinki-NLP/opus-mt-ja-en`, pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian: transformer encoder-decoder con normalizacion y atencion multi-cabeza, orientada a traduccion automatica neuronal. No se le aplica ni se menciona en la informacion disponible ningun proceso de RLHF o DPO, ni datos concretos sobre numero de tokens o composicion del corpus de entrenamiento (mas alla de la procedencia OPUS habitual de la familia).

La contribucion de `Younicorn/opus-mt-ja-en-ONNX` es la exportacion y cuantizacion del modelo. Las precisones se generan a partir de un grafo float32 de referencia (no publicado) y se seleccionan solo aquellas que no degradan la calidad o no aportan ventaja. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales. Destaca `yd-q4sf16` ("Youni Dynamic"), una cuantizacion dinamica propia de ~4,5 bits de media con computo en float16, y `mxfp4` con pesos en float de 4 bits en bloques de 32 con escala compartida (OCP Microscaling), destinado a GPUs con unidades FP4.

## Capacidades

- Traduccion automatica unidireccional de japones a ingles.
- Ejecucion en ONNX Runtime en Python, C++, C# y transformers.js (entorno navegador).
- Soporte de WebGPU (via `onnxruntime-web/webgpu` 1.30 o superior) y WASM para inferencia en navegador.
- Soporte de aceleracion en GPU (CUDA, TensorRT) y CPU (NPU, WebNN, WASM segun precision).
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes; es un modelo de traduccion puro.
- Capacidad multilingue limitada al par ja -> en; no se soportan otros idiomas.

## Casos de uso

- Traduccion de documentacion tecnica japonasa a ingles: el modelo traduce articulos, manuales y comentarios de codigo en japonés a inglés de forma ligera, sin necesidad de GPU dedicada en cuantizacion q8.
- Localizacion de contenido web en el navegador: integrando el grafo fp16 o yd-q4sf16 con onnxruntime-web y WebGPU/WASM, se puede traducir texto japonés del lado del cliente sin enviar datos a un servidor.
- Preprocesamiento de corpus en pipelines de investigacion NLP: traduccion masiva de grandes colecciones de texto japonés a inglés en CPU con q8 o int8, donde la fidelidad ~0,99 frente a float32 es suficiente.
- Moderacion o analisis de texto japonés (reseñas, redes sociales): traduccion previa a inglés para aplicar modelos de sentimiento o clasificacion ya entrenados en inglés.
- Traduccion de subtitulos o transcripciones de audio en japonés en entornos con recursos limitados, debido al bajo tamano (108-214 MB) y a la latencia medida.
- Despliegue en dispositivos edge o sin GPU: el modelo int8/int16/q8 funciona en CPU, NPU, WebNN y WASM, lo que permite integrarlo en aplicaciones de escritorio o moviles con ONNX Runtime.
- Servicio de traduccion de bajo coste en un microservicio C# o C++: al cargar grafos ONNX directamente, se evita la dependencia de PyTorch y se reduce la huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, BLEU u otras metricas de traduccion). Los unicos datos de rendimiento medidos son los de la inferencia en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno a float32) | Velocidad | Memoria (proceso) |
|---|---|---|---|---|---|
| fp16 | 214 MB | GPU, CPU, WebGPU, WASM | 1,000 | 37,2 runs/s (GPU) | 1.465 MB |
| fp8 | 165 MB | TensorRT, CUDA | 0,996 | no disponible | no disponible |
| int16 | 445 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 445 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,990 | 18,9 runs/s (CPU) | 751 MB |
| q8 | 108 MB | CPU, WASM | 0,993 | 16,8 runs/s | 338 MB |
| yd-q4sf16 | 163 MB | GPU, CPU, WASM | 0,989 | 36,6 runs/s (GPU) | 989 MB |
| mxfp4 | 150 MB | TensorRT, CPU | 0,969 | no disponible | no disponible |

Notas: "run" es una llamada a cada componente sobre entradas grabadas. La memoria corresponde a una carga ligera; con lotes mayores o el pool de memoria por defecto de ONNX Runtime aumenta. La velocidad de mxfp4 no se midio porque ONNX Runtime 1.29 no dispone de kernel para computar floats de 4 bits en la maquina de pruebas (la calidad se midio decodificando los pesos a float16).

## Requisitos de hardware

- VRAM/memoria de proceso estimada (GPU): 1.465 MB para fp16; 989 MB para yd-q4sf16. En CPU, 751 MB para int8 y 338 MB para q8. En mxfp4 y fp8 no se reporta memoria medida.
- GPU recomendadas: se han medido resultados en una RTX 4070 Ti (12 GB); fp8 y mxfp4 apuntan a TensorRT/CUDA y a GPUs con unidades FP4 respectivamente, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: si, al menos en una RTX 4070 Ti con amplio margen; por tamano (108-445 MB de pesos) es compatible con GPUs de gama media y baja con suficiente memoria para el runtime (del orden de 1,5 GB en fp16).
- Despliegue: ONNX Runtime en Python, C++, C#, transformers.js; WebGPU y WASM en navegador (onnxruntime-web 1.30 o superior, importando `onnxruntime-web/webgpu`).
- Latencia/throughput: 37,2 runs/s en GPU (fp16), 36,6 runs/s en GPU (yd-q4sf16), 18,9 runs/s en CPU (int8) y 16,8 runs/s en CPU (q8), medidos con ONNX Runtime 1.29 en una RTX 4070 Ti / i7-8700K. No se reportan latencias por token ni por secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-ja-en-ONNX | no disponible (base Marian) | no disponible | ja -> en | apache-2.0 | ONNX, 7 precisiones |

Como alternativas de la misma categoria (traduccion ja-en de la familia OPUS-MT) cabe citar `Helsinki-NLP/opus-mt-ja-en` (PyTorch/safetensors, misma licencia apache-2.0, sin cuantizaciones precalculadas) y otros pares OPUS-MT (por ejemplo de en a ja), aunque no se dispone en la informacion proporcionada de datos de parametros, contexto ni benchmarks comparativos para tabularlos. Para una comparativa cuantitativa frente a esos modelos, indicar "no disponible": no hay BLEU ni otras metricas publicadas en esta ficha.

## Limitaciones y advertencias

- Traduccion unidireccional: solo ja -> en; no sirve para en -> ja.
- Puede heredar sesgos y errores del corpus OPUS y del modelo base; no se documenta analisis de sesgos.
- Riesgo de alucinacion en traduccion de nombres propios, terminologia tecnica o frases ambiguas, no medido.
- Los grafos float32 de referencia no estan publicados, por lo que no se puede comparar el modelo original sin recomprimir.
- `mxfp4` no tiene rendimiento medido: requiere GPUs que computen FP4; su calidad (0,969) es la mas baja de la coleccion, medida decodificando pesos a float16.
- `fp8` y `mxfp4` dependen de TensorRT/CUDA; `int16`, `int8`, `q8` y `cp16/q8` se han validado en CPU, NPU, WebNN o WASM, pero las condiciones exactas varian por backend.
- En navegador, usar `onnxruntime-web/webgpu` 1.30 o superior: la version WebGPU del import `onnxruntime-web` ordinario puede dar salidas incorrectas en algunos grafos fp16.
- Licencia apache-2.0 de Helsinki-NLP/opus-mt-ja-en; es compatible con uso comercial, pero conviene revisar las condiciones de los datos OPUS subyacentes si se usa en produccion.
- No se dispone de longitud de contexto ni de requisitos de pista/secuencia para entradas largas; el modelo base Marian tiene limites de contexto propios que no se han documentado aqui.
- Repositorio sin descargas ni likes en el momento de la consulta (0 y 0), lo que refleja una validacion de la comunidad muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-ja-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ja-en
- ONNX Runtime: no disponible en la informacion proporcionada (no se enlaza URL concreta)
- Paper, blog, demo o repositorio adicionales: no disponible en la informacion proporcionada.
