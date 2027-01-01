# Younicorn/moonshine-base-ko-ONNX

## Resumen
`Younicorn/moonshine-base-ko-ONNX` es la exportación a ONNX de `UsefulSensors/moonshine-base-ko`, un modelo de reconocimiento automático del habla (ASR) en coreano basado en la familia Moonshine. El repositorio reúne todas las precisiones disponibles (fp32, fp16, int16, yd-q4sf16, q4f16 y q4) en un único espacio, con grafos separados por componente y pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

La relevancia práctica reside en la cuantización: frente al grafo fp32 de 247 MB, la variante `q4f16` ocupa 60 MB manteniendo una fidelidad de 0,954 (similitud coseno frente a float32) y 34,0 ejecuciones por segundo en una RTX 4070 Ti, mientras que `q4` en CPU rinde 9,9 ejecuciones por segundo con 153 MB de memoria. Esto lo hace apto para transcripción en navegador (WebGPU/WASM) y entornos de recursos limitados.

El modelo es un fine-tuning coreano de un Moonshine base, por lo que hereda la arquitectura encoder-decoder propia de la familia y la licencia `base-model-licence` del modelo padre. El repo pesa 2,2 GB en total porque agrupa todas las precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder-decoder estilo Moonshine (grafos ONNX por componente, con decodificador y decodificador con past-KV) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), yd-q4sf16 (Youni Dynamic, 4,5 bits de media), q4f16, q4 |
| Idiomas soportados | coreano (ko) |
| Licencia | other (`base-model-licence`, heredada del modelo base) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento
La ficha no detalla la arquitectura interna ni el proceso de entrenamiento. Lo disponible indica que se trata de la exportación ONNX de `UsefulSensors/moonshine-base-ko`, un modelo de ASR de la familia Moonshine, orientado a transcripción en coreano. Cada precisión se distribuye como un conjunto de grafos denominados `onnx/{componente}_{precision}.onnx`, con los pesos en ficheros adyacentes `*.onnx_data`.

En el caso de `int16` no existe `decoder_with_past_model`; el autor indica usar el de `fp16`. Las variantes que perdían calidad o no aportaban ganancia fueron descartadas y no se publican. El grafo fp32 se incluye como referencia de fidelidad frente a las cuantizaciones.

## Capacidades
- Reconocimiento automático del habla en coreano.
- Transcripción a partir de audio con soporte en navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior).
- Ejecución en Python, C++, C# y transformers.js vía ONNX Runtime.
- Variantes optimizadas para CPU/NPU/WASM (`int16`, `q4`) y para GPU/WebGPU (`fp16`, `yd-q4sf16`, `q4f16`).
- Soporte de cuantización dinámica propietaria `yd-q4sf16` (4,5 bits de media, cómputo float16).
- Tool calling y agentes: no disponible.
- Capacidades multilingües más allá del coreano: no disponibles.
- Modo de razonamiento o `think`: no disponible.

## Casos de uso
- Transcripción en el navegador: gracias a las variantes WebGPU/WASM y al tamaño reducido de `q4f16` (60 MB), es posible transcribir audio en cliente sin enviar datos al servidor.
- Subtitulado automático de contenido en coreano: el modelo puede integrarse en un pipeline que reciba audio y emita texto con baja latencia en GPU (34 ejecuciones/s en RTX 4070 Ti para `q4f16`).
- Asistentes de voz en aplicaciones móviles: la variante `q4` con 153 MB de memoria y 9,9 ejecuciones/s en CPU permite transcripción embebida en dispositivos sin GPU dedicada.
- Procesado por lotes en servidores sin GPU: `q4` o `int16` conceden despliegue en CPU de forma razonable para trabajos asíncronos de transcripción.
- Integración en aplicaciones .NET o C++: los grafos ONNX son consumibles desde ONNX Runtime C# o C++ sin dependencia de Python.
- Uso educativo o de prototipado en navegador: `transformers.js` con onnxruntime-web permite experimentar con el modelo desde una página web.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor proporciona métricas de tamaño, fidelidad frente al grafo fp32, velocidad y memoria en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 247 MB | GPU, CPU, WebGPU, WASM | referencia | 36,1 ejec/s (GPU) | 613 MB |
| fp16 | 124 MB | GPU, CPU, WebGPU, WASM | 1,000 | 33,1 ejec/s (GPU) | 429 MB |
| int16 | 115 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| yd-q4sf16 | 85 MB | GPU, CPU, WebGPU, WASM | 0,979 | 32,9 ejec/s (GPU) | 351 MB |
| q4f16 | 60 MB | GPU, CPU, WebGPU, WASM | 0,954 | 34,0 ejec/s (GPU) | 365 MB |
| q4 | 98 MB | CPU, WASM | 0,919 | 9,9 ejec/s | 153 MB |

Las cifras de memoria se midieron con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Requisitos de hardware
- VRAM estimada (proceso completo según tabla del autor): 613 MB en `fp32`, 429 MB en `fp16`, 351 MB en `yd-q4sf16`, 365 MB en `q4f16`, 153 MB en `q4`. Valores bajo carga ligera.
- GPU recomendadas: cualquier GPU con soporte CUDA para las variantes GPU; el autor midió con NVIDIA RTX 4070 Ti (12 GB). Para `fp16`/WebGPU también GPU de navegador compatibles con WebGPU.
- Consumer GPU: sí, cabe ampliamente en tarjetas consumer como RTX 4070 Ti y en GPUs integradas en navegador (WebGPU). Las cifras de memoria del proceso son inferiores a 700 MB en todas las precisiones.
- Despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o superior para WebGPU/WASM, transformers.js; no se mencionan vLLM, llama.cpp ni Ollama (son modelos para ASR, no de generación de texto).
- Latencia y throughput (RTX 4070 Ti, ONNX Runtime 1.29): 33–36 ejecuciones/s con GPU en `fp32`, `fp16`, `yd-q4sf16` y `q4f16`; 9,9 ejecuciones/s con CPU en `q4`. Una "ejecución" es una llamada de todos los componentes con entradas grabadas.
- Advertencia sobre WebGPU: es necesario importar `onnxruntime-web/webgpu` 1.30 o superior y crear la sesión con `executionProviders: ["webgpu"]`; la importación simple de `onnxruntime-web` usa un proveedor WebGPU antiguo donde las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` producen salidas erróneas. WASM funciona desde cualquiera de las dos importaciones.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Precisiones | Tamaño mínimo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/moonshine-base-ko-ONNX | ASR Moonshine (ONNX) | coreano | fp32, fp16, int16, yd-q4sf16, q4f16, q4 | 60 MB (q4f16) | other (base-model-licence) | Hugging Face |
| UsefulSensors/moonshine-base-ko | ASR Moonshine (modelo base) | coreano | no disponible | no disponible | other | Hugging Face |
| moonshine-ai/moonshine-base (familia) | ASR Moonshine | inglés (base original) | no disponible | no disponible | no disponible | Hugging Face |

Los datos comparativos de parámetros, contexto y benchmarks de los modelos alternativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado; en ASR, como en cualquier modelo de transcripción, pueden aparecer inserciones o sustituciones incorrectas.
- Idioma: el modelo está orientado a coreano; no hay información sobre su comportamiento en otros idiomas.
- Restricción de licencia: la licencia es `other` con nombre `base-model-licence`, enlazada al modelo base `UsefulSensors/moonshine-base-ko`; el uso comercial debe verificarse en dicha licencia antes de emplearlo en producción.
- En la variante `int16` no existe `decoder_with_past_model`; es necesario usar el de `fp16`.
- Para WebGPU es imprescindible onnxruntime-web 1.30 o superior; las versiones anteriores provocan errores de carga en capas de 8 bits y salidas incorrectas en algunos grafos `fp16`.
- Las mediciones de velocidad y memoria fueron tomadas en un único entorno (RTX 4070 Ti + i7-8700K, ONNX Runtime 1.29) y con carga ligera; bajo cargas reales pueden variar.
- La cuantización `q4` pierde más fidelidad (0,919 frente a fp32) que `q4f16` (0,954), por lo que su uso en producción conviene contrastarlo con datos propios.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-ko-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ko
- Familia Moonshine (referencia base): https://huggingface.co/moonshine-ai/moonshine-base
- Licencia: https://huggingface.co/UsefulSensors/moonshine-base-ko
- ONNX Runtime (despliegue): no disponible en la información proporcionada
- onnxruntime-web (WebGPU/WASM): no disponible en la información proporcionada
- transformers.js: no disponible en la información proporcionada
