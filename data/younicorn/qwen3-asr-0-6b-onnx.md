# Younicorn/Qwen3-ASR-0.6B-ONNX

## Resumen

Qwen3-ASR-0.6B-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B, publicado originalmente por el equipo Qwen (Alibaba) bajo el identificador Qwen/Qwen3-ASR-0.6B-hf. El repositorio, mantenido por el usuario Younicorn, empaqueta en un único espacio los grafos ONNX del modelo en cuatro precisiones distintas (fp16, q8f16, int16 e int8), junto con los pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime compatible con ONNX Runtime pueda cargarlos directamente.

El modelo resuelve la transcripción de voz a texto en 30 idiomas, incluidos chino, inglés, cantonés, español, árabe, alemán, francés, portugués, japonés, coreano, hindi y ruso, entre otros. Con 0,6 mil millones de parámetros, está pensado para despliegues ligeros en GPU de consumo, CPU, NPU y navegador (WebGPU y WASM), lo que lo hace relevante para aplicaciones de transcripción en tiempo real, subtitulado y pipelines de audio en producción donde el coste por inferencia y la portabilidad son críticos.

La licencia Apache 2.0 del modelo base se mantiene en esta conversión, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-0.6B; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | 0,6 mil millones (según el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (pesos 8 bits, cómputo fp16), int16 (activaciones int16, pesos int8, A16W8), int8 estático (W8A8) |
| Idiomas soportados | 30: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base Qwen3-ASR-0.6B-hf (tipo de transformer, mecanismo de atención, capas, etc.). Se sabe que es un modelo de reconocimiento automático del habla con 0,6 mil millones de parámetros y que el repositorio publica los grafos ONNX por componente (`onnx/{component}_{precision}.onnx`), lo que sugiere una separación en encoder y decoder propia de los modelos ASR encoder-decoder. Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de este repositorio no está en el modelo en sí, sino en el empaquetado multi-precisión: se ofrecen cuatro variantes con distintos compromisos de tamaño, precisión y plataforma de ejecución. Según las mediciones del autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, las variantes fp16 y q8f16 alcanzan una fidelidad de 0,999 (similitud coseno frente al grafo float32 de referencia) y unas 18,7-18,8 ejecuciones por segundo en GPU, mientras que int8 baja a 0,944 de fidelidad y 2,9 ejecuciones por segundo en CPU. La variante int16 no incluye el `decoder_model_merged`, por lo que debe tomarse el de fp16. Los grafos float32 de referencia no se publican.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en 30 idiomas, con etiqueta de pipeline `automatic-speech-recognition`.
- Soporte multilingüe amplio: chino, inglés, cantonés, árabe, alemán, francés, español, portugués, indonesio, italiano, coreano, ruso, tailandés, vietnamita, japonés, turco, hindi, malayo, neerlandés, sueco, danés, finés, polaco, checo, filipino, persa, griego, húngaro, macedonio y rumano.
- Ejecución en múltiples plataformas mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM en navegador.
- En navegador, WebGPU requiere onnxruntime-web 1.30 o superior con el import `onnxruntime-web/webgpu` y `executionProviders: ["webgpu"]`; el import plano `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` producen salidas incorrectas. WASM funciona desde cualquiera de los dos imports.
- No se mencionan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento (thinking).

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo convierte audio en texto en 30 idiomas con un tamaño de 0,6B parámetros, lo que permite desplegarlo en una GPU de consumo o incluso en CPU para procesar grabaciones por lotes sin depender de servicios en la nube.
- Subtitulado y transcripción en tiempo real: con 18,7-18,8 ejecuciones por segundo en GPU (RTX 4070 Ti) en las variantes fp16 y q8f16, es viable generar subtítulos casi en directo para vídeo o streaming.
- Aplicaciones web en el navegador: la disponibilidad de grafos WebGPU y WASM permite integrar transcripción local en una página sin enviar audio a un servidor, útil para herramientas de accesibilidad o edición de audio en cliente.
- Atención al cliente y asistentes de voz: la cobertura de 30 idiomas, incluidos español, inglés, chino, árabe y hindi, lo hace adecuado para sistemas de voz multilingües que transcriben la entrada del usuario antes de pasarla a un LLM.
- Pipelines de audio en producción con requisitos de privacidad: al ejecutarse localmente con ONNX Runtime en Python, C++ o C#, se puede integrar en sistemas on-premise donde el audio no puede salir de la infraestructura.
- Despliegue en dispositivos con NPU o aceleradores específicos: las variantes int16 e int8 están orientadas a NPU, WebNN, TensorRT y WASM, lo que facilita la inferencia en hardware de bajo consumo o edge.
- Investigación y evaluación de modelos ASR: las cuatro precisiones publicadas con métricas de fidelidad frente a float32 permiten comparar el impacto de la cuantización en la calidad de transcripción en distintos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión ASR (WER, CER, MMLU, etc.) en la información disponible. El autor sí publica métricas de fidelidad y rendimiento de las variantes cuantizadas frente al grafo float32 de referencia:

| Precision | Tamano | Plataformas | Fidelidad (sim. coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.877 MB | GPU, CPU, WebGPU, WASM | 0,999 | 18,7 runs/s (GPU) | 2.551 MB |
| q8f16 | 1.312 MB | GPU, CPU, WebGPU, WASM | 0,999 | 18,8 runs/s (GPU) | 2.153 MB |
| int16 | 824 MB | NPU, CPU, WebNN, WASM | 0,999 | no disponible | no disponible |
| int8 | 824 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,944 | 2,9 runs/s (CPU) | 3.663 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una ejecución equivale a una llamada de cada componente sobre entradas grabadas. La memoria indicada es la del proceso con carga ligera.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 2,1 GB (q8f16) y 2,6 GB (fp16) de memoria de proceso en carga ligera según las mediciones del autor; int8 consume 3,6 GB en CPU.
- GPU recomendadas: el autor valida en NVIDIA RTX 4070 Ti (12 GB) con CUDA. No se han publicado pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: sí, con las variantes fp16 y q8f16 (alrededor de 2-2,6 GB de memoria), por lo que es compatible con tarjetas de 4 GB o más.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; WebGPU y WASM en navegador (onnxruntime-web 1.30 o superior); NPU, WebNN y TensorRT para las variantes int16 e int8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18,7-18,8 ejecuciones por segundo en GPU (RTX 4070 Ti) para fp16 y q8f16; 2,9 ejecuciones por segundo en CPU (i7-8700K) para int8. No hay datos de latencia para int16.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (ASR de ~0,6B parámetros) para establecer una comparativa con cifras. La única referencia directa es el modelo base Qwen/Qwen3-ASR-0.6B-hf, del que esta conversión deriva y del que hereda arquitectura, idiomas y licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-ONNX (este) | 0,6B | no disponible | fidelidad 0,999 vs float32 (fp16/q8f16/int16), 0,944 (int8) | apache-2.0 | Hugging Face, formato ONNX |
| Qwen/Qwen3-ASR-0.6B-hf (base) | 0,6B | no disponible | no disponible | apache-2.0 | Hugging Face, formato original |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado métricas de calidad de transcripción (WER/CER) en la información disponible; la fidelidad de 0,999 mide similitud con el grafo float32, no exactitud del reconocimiento.
- La variante int8 pierde calidad de forma apreciable (fidelidad 0,944 frente a 0,999 de las demás) y su uso en producción debería evaluarse con datos reales.
- La variante int16 no incluye `decoder_model_merged`; es necesario tomar el de fp16, lo que complica el despliegue si se busca un paquete autocontenido.
- En navegador, el import plano `onnxruntime-web` mantiene un proveedor WebGPU antiguo donde `q8f16` no carga y algunos grafos `fp16` dan salidas incorrectas; hay que usar `onnxruntime-web/webgpu` 1.30 o superior.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad sin reconstruirlos.
- No se dispone de información sobre sesgos, riesgo de alucinación en transcripción, ni comportamiento en audio con ruido, acentos o dominios específicos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3-ASR-0.6B-hf.
- El repositorio tiene un tamaño de 8,5 GB y muy pocas descargas (79) y likes (0) en el momento de la consulta; conviene validar la integridad de los grafos antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-ASR-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
