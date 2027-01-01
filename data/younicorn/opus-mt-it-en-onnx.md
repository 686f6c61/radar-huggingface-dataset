# Younicorn/opus-mt-it-en-ONNX

## Resumen

Repositorio de grafos ONNX del modelo de traduccion automatica Helsinki-NLP/opus-mt-it-en (italiano a ingles), publicado por el usuario Younicorn. El modelo original es un transformer Marian entrenado por el grupo de Helsinki-NLP (proyecto OPUS), y esta version empaqueta el mismo modelo en multiples precisiones de cuantizacion para su ejecucion con ONNX Runtime tanto en servidor como en navegador.

Frente al repositorio original (pesos PyTorch), esta version ofrece ficheros autoejecutables en cualquier runtime ONNX (Python, C++, C#, transformers.js), con cuantizaciones que van de fp16 a mxfp4 de 4 bits. El foco es el despliegue ligero: ejecucion en CPU sin GPU, WebGPU y WASM en el navegador, y hardware de borde con NPU.

Licencia Apache-2.0 (heredada del modelo base), soporte italiano e ingles, y un tamano total de repositorio de 3,3 GB que contiene todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (seq2seq encoder-decoder) |
| Parametros totales | no disponible (no se indica numero exacto; el fichero fp16 ocupa 255 MB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits promedio, computo fp16), mxfp4 (4 bits, bloques de 32) |
| Idiomas soportados | italiano (it) y ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada por el autor (medida en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Plataformas | Fidelidad (sim. coseno a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 255 MB | GPU, CPU, WebGPU, WASM | 1,000 | 38,9 runs/s (GPU) | 2.137 MB |
| fp8 | 196 MB | TensorRT, CUDA | 0,997 | no medida | no medida |
| int16 | 197 MB | NPU, CPU, WebNN, WASM | 1,000 | no medida | no medida |
| int8 | 197 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,982 | 38,3 runs/s (CPU) | 888 MB |
| q8 | 129 MB | CPU, WASM | 0,988 | 14,3 runs/s | 423 MB |
| yd-q4sf16 | 198 MB | GPU, CPU, WASM | 0,986 | 36,6 runs/s (GPU) | 1.445 MB |
| mxfp4 | 190 MB | TensorRT, CPU | 0,981 | no medida | no medida |

## Arquitectura y entrenamiento

El modelo base Helsinki-NLP/opus-mt-it-en es un transformer de tipo Marian (encoder-decoder) desarrollado por Language Technology Research Group at the University of Helsinki, entrenado con datos paralelos del corpus OPUS. No se proporciona en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO.

Esta version no reentrena el modelo, sino que exporta el grafo a ONNX y aplica distintas cuantizaciones (post-training). Los grafos fp32 se usan como referencia y no se publican. Los componentes se distribuyen por separado (`onnx/{componente}_{precision}.onnx`) junto a sus pesos externos `.onnx_data`. La fidelidad respecto al grafo fp32 se mide por similitud coseno de las salidas en entradas reales; las variantes que perdian calidad o no aportaban ganancia se eliminaron.

Innovaciones destacables: cuantizacion "Youni Dynamic" (yd-q4sf16) de 4,5 bits en media con compute fp16, y soporte de MXFP4 (formato de microescalado de OCP, bloques de 32) orientado a GPUs con computo FP4.

## Capacidades

- Traduccion automatica en la direccion italiano a ingles (pipeline `translation`).
- Inferencia en cualquier runtime compatible con ONNX: Python, C++, C#, transformers.js.
- Ejecucion en GPU (CUDA, TensorRT), CPU, NPU y WebNN.
- Ejecucion en navegador mediante WebGPU y WASM (requiere onnxruntime-web 1.30 o posterior para WebGPU; WASM funciona con cualquiera de las dos importaciones).
- No soporta tool calling, function calling, agentes ni razonamiento multiturno: es un modelo puramente de traduccion.
- Capacidades multilingues limitadas al par it-en.

## Casos de uso

- Traduccion de documentacion tecnica en entorno de servidor: cargando la variante fp16 o int8 con ONNX Runtime en Python se puede montar un microservicio de traduccion con ~38 ejecuciones por segundo sobre GPU y baja huella de memoria.
- Traduccion en navegador sin servidor: mediante onnxruntime-web con WebGPU o WASM se puede integrar traduccion it-en en una aplicacion cliente sin enviar datos a un backend, usando q8 (129 MB) o int16.
- Traduccion en dispositivo de borde con NPU: la variante int16 (A16W8) esta pensada para NPU y mantiene fidelidad 1,000 respecto a fp32, adecuada para dispositivos moviles o embebidos.
- Pipelines de alto rendimiento con TensorRT: las variantes int8 y fp8 aprovechan CUDA y TensorRT para maximizar throughput en infraestructura GPU; fp8 mantiene fidelidad 0,997.
- Procesamiento por lotes de localizacion de contenidos: la combinacion de bajo tamano (129-198 MB) y alta fidelidad permite traducir grandes volumenes de texto en CPU sin GPU dedicada.
- Integracion en aplicaciones .NET o C++ existentes: al distribuirse como ONNX estandar con pesos externos, se puede invocar desde C# o C++ sin dependencias de Python, lo que simplifica el despliegue en entornos corporativos.
- Prototipado rapido multiplataforma: al estar todas las precisiones en un unico repositorio, un equipo puede elegir la cuantizacion adecuada segun el hardware de destino sin buscar ficheros dispersos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (tipo MMLU, BLEU y similares). El autor sí publica una tabla de fidelidad y velocidad por precision (ver especificaciones), medida con ONNX Runtime 1.29 en RTX 4070 Ti e i7-8700K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa, pero la memoria del proceso reportada por el autor es de 2.137 MB (fp16 en GPU), 1.445 MB (yd-q4sf16 en GPU) y 888 MB (int8 en CPU), 423 MB (q8 en CPU). Son consumos a carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el uso.
- GPU recomendadas: la medicion se realiza en una NVIDIA RTX 4070 Ti (12 GB). Cualquier GPU CUDA que contemple los tamanos anteriores es adecuada; GPUs con computo FP4 son el objetivo de la variante mxfp4.
- Cabe en GPU de consumo: si, con holgura; cualquier GPU con 2-3 GB de VRAM libre puede cargar fp16, y tarjetas integradas con suficiente RAM del sistema pueden cargar q8 o int8 en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebNN), onnxruntime-web (WebGPU y WASM), TensorRT, ejecucion en NPU. No se mencionan contenedores tipo vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: 38,9 runs/s (fp16 en GPU), 38,3 runs/s (int8 en CPU), 14,3 runs/s (q8 en CPU), 36,6 runs/s (yd-q4sf16 en GPU). Un "run" se define como una llamada de cada componente sobre entradas registradas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-it-en-ONNX | Marian transformer, cuantizado ONNX | it -> en | ONNX + pesos externos | apache-2.0 | Hugging Face, 35 descargas |
| Helsinki-NLP/opus-mt-it-en (base) | Marian transformer | it -> en | PyTorch (safetensors/bin) | apache-2.0 | Hugging Face |
| Modelos NLLB de Meta | Transformer seq2seq | multilingue (200+) | PyTorch / ONNX / CTranslate2 | CC-BY-NC-4.0 (variantes base) | Hugging Face / GitHub |
| M2M100 de Meta | Transformer seq2seq | multilingue (100) | PyTorch | MIT | Hugging Face |

Comparativa cualitativa: frente al modelo base en PyTorch, esta version anade formatos ONNX y cuantizaciones, permite ejecucion en navegador y reduce el peso hasta 129 MB. Frente a NLLB, es mucho mas ligero pero solo cubre un par de idiomas y carece de la misma cobertura. Frente a M2M100, el alcance de idiomas es mucho menor. No se dispone de datos de benchmarks de calidad comparativa (BLEU) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo mono-proposito: solo traduce italiano a ingles; no admite otras direcciones ni uso como LLM general.
- Alucinacion y errores de traduccion: al ser un modelo seq2seq pequeno, puede producir traducciones inexactas o inventadas en dominios especializados; no se publican metricas de calidad (BLEU) para evaluar su fiabilidad.
- Sesgos: los datos de entrenamiento (corpus OPUS) pueden inducir sesgos de dominio o de genero; no se documentan analisis de sesgo.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones, pero conviene verificar la licencia del modelo base y de las cuantizaciones derivadas.
- Caveats de produccion: en WebGPU, la variante fp16 puede dar salidas incorrectas con el proveedor WebGPU antiguo de onnxruntime-web; es obligatorio importar `onnxruntime-web/webgpu` 1.30 o superior. La cuantizacion mxfp4 no tiene kernel de computo FP4 en ONNX Runtime 1.29: su calidad se midio decodificando los pesos a fp16, sin datos de velocidad ni memoria; solo es recomendable en GPUs con soporte FP4.
- Fidelidad de cuantizaciones: int8 (0,982) y mxfp4 (0,981) tienen la fidelidad mas baja respecto a fp32; en produccion con requisitos de precision estricta, preferir fp16 o int16 (fidelidad 1,000).
- Longitud de contexto no documentada: no se indica la ventana maxima del modelo, por lo que textos muy largos pueden requerir fragmentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt-it-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-it-en
- Perfil del autor: https://huggingface.co/Younicorn
- Documentacion de onnxruntime-web (WebGPU/WASM): https://onnxruntime.ai/docs/tutorials/web/ (referencia inferida a partir de la model card; no se proporciona URL explicita)
