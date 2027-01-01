# utkucoban/NanoDiffuser

## Resumen

NanoDiffuser es un modelo de generación de imágenes texto-a-imagen derivado de Stable Diffusion, publicado por utkucoban en Hugging Face. Su propuesta es ejecutar difusión de un solo paso completamente en el navegador del usuario mediante WebGPU y ONNX Runtime Web, sin servidor de inferencia, sin clave de API y sin GPU en el lado del servidor. Los ficheros del modelo ocupan aproximadamente 259 MiB (272,1 MB en unidades decimales), frente a los 400,5 MB de la exportación v1 anterior.

El paquete no incluye entrenamiento ni ajuste adicional: las modificaciones se centran en la conversión a ONNX, la cuantización de precisión mixta, la compatibilidad con navegador y el despliegue estático. La generación produce una imagen RGB de 512 × 512 con un único paso de denoising (timestep 999) utilizando coeficientes de DEIS exportados. El modelo base declarado en fuentes externas es SDXS-512-DreamShaper, bajo licencia CreativeML Open RAIL++-M.

Su relevancia actual reside en la combinación de tamaño reducido, latencia de un solo paso y despliegue puramente estático: el modelo puede servirse como HTML, CSS, JavaScript, WebAssembly y pesos ONNX desde cualquier CDN, lo que reduce coste de infraestructura para demos y aplicaciones ligeras de generación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion modificada (CLIP + U-Net + decodificador TAESD/AutoencoderTiny) exportada a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de texto truncada o rellenada a 77 tokens) |
| Tipos de cuantizacion | FP16, INT8 y Q4 asimétrica con block size 64 (y 32 en convoluciones 1×1 cuantizadas), mediante AW-LSQ y `MatMulNBits` / `GatherBlockQuantized` |
| Idiomas soportados | inglés (en) |
| Licencia | openrail++ (CreativeML Open RAIL++-M) |
| Formato de pesos | ONNX con pesos externos (grafo + pesos), tokenización en JavaScript vía Transformers.js |

## Arquitectura y entrenamiento

NanoDiffuser no entrena un modelo nuevo: reexporta y cuantiza una Stable Diffusion modificada. El pipeline consta de tres componentes. El codificador de texto CLIP se exporta en FP16, con MatMul y Gather cuantizados a Q4 (bloque 64) mediante AW-LSQ y ocho capas lineales sensibles mantenidas en INT8; produce embeddings de texto de forma `[1, 77, 768]` y pesa 66,60 MiB. El U-Net se exporta en FP16 con limpieza de sesgos a cero y opset-21, con cuantización por bloques Q4/INT8 en convoluciones, AW-LSQ Q4 y INT8 selectivo en MatMul y Q4 en la proyección temporal; ocupa 187,03 MiB. El decodificador TAESD (`AutoencoderTiny`) permanece en FP16 y pesa 2,36 MiB.

Los detalles técnicos incluyen cuantización asimétrica de 4 bits ponderada por activaciones (AW-LSQ) con escalas FP16 y puntos cero empaquetados en UINT8, `accuracy_level=2` en `MatMulNBits` y `GatherBlockQuantized`, y retención en INT8 de las proyecciones clave de atención cruzada (`attn2.to_v/to_out`, `attn1.to_v/to_out`), proyecciones 1×1 y convoluciones superficiales de 64×64. Las convoluciones 3×3 profundas (12 capas en 16×16/32×32) y las convoluciones 1×1 robustas (10 capas) usan `DequantizeLinear` por bloques en opset-21, mientras que `conv_in` y `conv_out` permanecen en FP16. La exportación usa el `AttnProcessor` explícito de Diffusers.

La generación es de un solo paso: el ruido gaussiano de forma `[1, 4, 64, 64]` (semilla generada en JavaScript con transformada de Box–Muller) se pasa al U-Net junto con los embeddings y el timestep 999. La salida se combina con el latente inicial usando coeficientes DEIS exportados (`sampleCoefficient = 14.642590522766113`, `outputCoefficient = -14.579278945922852`), sin classifier-free guidance adicional. No se realizó entrenamiento ni ajuste posterior en este paquete.

## Capacidades

- Generación de imágenes texto-a-imagen de 512 × 512 píxeles en un único paso de denoising.
- Ejecución local en el navegador mediante WebGPU y ONNX Runtime Web, sin servidor de inferencia ni GPU remota.
- Exportación directa a PNG desde el lienzo del navegador.
- Tokenización y orquestación en JavaScript con Transformers.js (entrada fijada a 77 tokens).
- Semillas reproducibles dentro de la misma implementación JavaScript.
- Soporte exclusivo de prompts en inglés.
- No dispone de tool calling, agentes, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Demos públicas de generación de imágenes sin coste de GPU: al servirse como ficheros estáticos desde una CDN, cualquier web puede ofrecer un generador de 512 × 512 sin mantener un servidor de inferencia ni gestionar claves de API.
- Herramientas de diseño exploratorias en cliente: un generador de miniaturas o borradores que aprovecha la GPU del propio usuario y evita enviar prompts a servicios externos.
- Aplicaciones educativas de difusión: el código JavaScript y los grafos ONNX permiten inspeccionar paso a paso tokenización, ruido, U-Net y decodificación TAESD en un entorno comprensible.
- Prototipado de flujos offline o de privacidad: como los prompts no salen del navegador y el peso total ronda los 260 MiB, es viable en entornos con conectividad limitada tras la primera carga.
- Integración en extensiones o aplicaciones de escritorio tipo webview (por ejemplo, la app iOS publicada en App Store), donde no se depende de un backend.
- Pruebas de cuantización y exportación ONNX: sirve como referencia reproducible de cuantización mixta Q4/INT8 con opset-21 y de medición de rendimiento WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente menciona mejoras cualitativas frente a la exportación v1 (mayor nitidez y carga e inferencia WebGPU más rápidas), sin cifras comparativas de FID, CLIP score ni latencias medidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete de activos pesa aproximadamente 259 MiB (272,1 MB) sin contar los activos JavaScript y WebAssembly, por lo que el consumo de memoria es la suma de pesos cuantizados, activaciones FP16 intermedias y buffers WebGPU.
- GPU recomendadas: no disponibles en la documentación; requiere un navegador con WebGPU habilitado (Chrome, Edge u otros navegadores compatibles).
- Compatibilidad con GPU de consumo: el diseño está orientado a ejecutarse en la GPU del visitante, por lo que cabe en GPUs de consumo compatibles con WebGPU, aunque el autor no publica una lista de modelos validados.
- Opciones de despliegue: únicamente ONNX Runtime Web con WebGPU; el paquete se sirve como HTML, CSS, JavaScript, WebAssembly y ficheros de modelo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numéricamente; la model card indica que la v2 tiene una carga e inferencia WebGPU más rápidas que la v1.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Pasos de inferencia | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoDiffuser | ~259 MiB (272,1 MB) | 1 | Navegador con WebGPU y ONNX Runtime Web | openrail++ | Hugging Face y Space de demo |
| Stable Diffusion 1.5 (original, FP16) | no disponible en la informacion | Múltiples | PyTorch/Diffusers con GPU | CreativeML Open RAIL++-M | Amplia |
| SDXS-512-DreamShaper | no disponible en la informacion | Reducido (de un solo paso según su línea) | PyTorch/Diffusers | CreativeML Open RAIL++-M | Hugging Face |
| Modelos tipo nano con cuantización local | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado cifras de rendimiento comparativas entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Sin entrenamiento ni ajuste adicional: la calidad heredada depende del modelo base (SDXS-512-DreamShaper, según la documentación externa) y de la cuantización agresiva a Q4, que puede introducir artefactos en detalles finos.
- Idiomas: solo inglés; los prompts en otros idiomas no están soportados oficialmente.
- Contexto de texto fijo a 77 tokens, con relleno o truncado del prompt.
- Un solo paso de denoising sin classifier-free guidance limita el control fino sobre la adherencia al prompt respecto a pipelines multi-paso.
- Determinismo: las semillas fijas reproducen la secuencia de ruido dentro de la implementación JavaScript, pero no garantizan resultados idénticos a píxel frente a PyTorch ni entre diferentes navegadores o GPUs.
- Requisito de WebGPU: los navegadores sin WebGPU habilitado no pueden ejecutar la inferencia.
- Licencia openrail++ (CreativeML Open RAIL++-M): incluye restricciones de uso aceptable; el uso comercial está permitido pero condicionado al cumplimiento de esas restricciones y a la conservación de avisos de licencia. La documentación externa señala la existencia de licencias y condiciones de remezcla adicionales en el ecosistema de aplicaciones que lo empaquetan.
- No existen benchmarks publicados de fidelidad ni de latencia que permitan validar afirmaciones de rendimiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/utkucoban/NanoDiffuser
- Demo (Hugging Face Spaces): https://huggingface.co/spaces/utkucoban/NanoDiffuser
- App Store (NanoDiffuser: Fast Local AI): https://apps.apple.com/us/app/nanodiffuser-fast-local-ai/id6838160282
- Términos y licencia de remezcla (Heimdall): https://heimdall.fyi/legal/terms/
