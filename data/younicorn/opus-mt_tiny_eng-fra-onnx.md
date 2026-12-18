# Younicorn/opus-mt_tiny_eng-fra-ONNX

## Resumen

`Younicorn/opus-mt_tiny_eng-fra-ONNX` es una conversión a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt_tiny_eng-fra`, un transformer Marian entrenado para traducir de inglés a francés. El repositorio empaqueta el modelo en múltiples precisiones (fp32, fp16, int16, int8, q8, q4 y mxfp4) dentro de un único espacio, de modo que cualquier programa compatible con ONNX Runtime puede cargar los grafos directamente sin depender de PyTorch.

La relevancia de esta ficha radica en que ofrece un abanico de cuantizaciones medidas y comparadas entre sí por fidelidad respecto al grafo fp32 de referencia, con cifras concretas de tamaño, velocidad y memoria. El modelo base es pequeño (el grafo fp32 ocupa 135 MB), lo que lo hace apto para despliegue en CPU, navegador (WebGPU/WASM) o dispositivos con NPU, y la licencia Apache 2.0 permite uso comercial sin restricciones.

El repositorio tiene 1,6 GB en total porque incluye todas las precisiones a la vez; en producción solo se descarga la variante necesaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 (W8A8), q8 (int8 dinamico), q4 (pesos 4 bits, computo fp32), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | ingles (en) y frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un transformer Marian de tipo encoder-decoder, la arquitectura estándar de la familia OPUS-MT de Helsinki-NLP para traducción neuronal. El repositorio no documenta detalles del entrenamiento del modelo original (número de tokens, composición del corpus, técnicas de ajuste), por lo que esos datos no están disponibles en la información proporcionada.

La aportación técnica de este repositorio es la exportación a ONNX con múltiples precisiones y su evaluación comparativa. Cada componente se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos al lado. Se midió la fidelidad de cada precisión como similitud coseno frente a las salidas del grafo fp32 sobre entradas reales, y se descartaron las variantes que perdían calidad o no aportaban ganancia. La variante `mxfp4` almacena los pesos como floats de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling); como ONNX Runtime 1.29 no dispone de kernel para computar FP4 en la máquina de pruebas, su calidad se midió decodificando esos mismos pesos a float16, sin cifras de velocidad ni memoria.

## Capacidades

- Traducción automática de inglés a francés (pipeline `translation`).
- Ejecución en múltiples backends: GPU con CUDA, CPU, WebGPU, WASM, NPU, TensorRT y WebNN según la precisión elegida.
- Integración directa desde Python, C++, C#, transformers.js y onnxruntime-web.
- Uso en navegador con WebGPU (requiere `onnxruntime-web` 1.30 o superior; la importación `onnxruntime-web/webgpu` es necesaria para evitar salidas incorrectas en algunos grafos fp16) y con WASM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso; el modelo es exclusivamente de traducción.

## Casos de uso

- Traducción de contenido web en el navegador: con las variantes q8 (34 MB) o q4 (76 MB) se puede ejecutar la traducción íntegramente en el cliente mediante WASM o WebGPU, sin enviar el texto a un servidor, lo que reduce latencia y coste de infraestructura.
- Servicio de traducción de bajo coste en CPU: la variante q8 alcanza 107,7 ejecuciones por segundo en un Intel i7-8700K con 55 MB de memoria, suficiente para atender peticiones de traducción en un microservicio sin GPU.
- Traducción por lotes en pipelines de datos: el grafo fp32 o fp16 (79,8 y 82,0 ejecuciones por segundo en una RTX 4070 Ti) permite procesar corpus en inglés y generar versiones en francés para indexación o análisis.
- Despliegue en dispositivos con NPU: las variantes int16 e int8 están pensadas para NPU y WebNN, lo que permite integrar la traducción en aplicaciones de escritorio o móviles con aceleración dedicada.
- Traducción en entornos con memoria muy restringida: q8 (55 MB de memoria de proceso) y q4 (94 MB) caben en contenedores pequeños o funciones serverless con límites estrictos de RAM.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX estándar, se pueden cargar desde C# o C++ con ONNX Runtime sin dependencia de Python, útil en aplicaciones de escritorio o videojuegos que necesiten traducción local.
- Evaluación de compromiso calidad/velocidad: el repositorio publica fidelidad y rendimiento de cada precisión, lo que permite elegir la variante adecuada (por ejemplo, q8 con fidelidad 0,997 frente a q4 con 0,968) según los requisitos del producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de traducción (BLEU, COMET, etc.) en la información disponible. El autor sí publica métricas de fidelidad, velocidad y memoria de cada precisión, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 135 MB | GPU, CPU, WebGPU, WASM | referencia | 79,8 runs/s (GPU) | 393 MB |
| fp16 | 68 MB | GPU, CPU, WebGPU, WASM | 1,000 | 82,0 runs/s (GPU) | 329 MB |
| int16 | 128 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 128 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,988 | 70,0 runs/s (CPU) | 136 MB |
| q8 | 34 MB | CPU, WASM | 0,997 | 107,7 runs/s | 55 MB |
| q4 | 76 MB | CPU, WASM | 0,968 | 65,8 runs/s | 94 MB |
| mxfp4 | 43 MB | TensorRT, CPU | 0,964 | no disponible | no disponible |

La fidelidad es la similitud coseno de las salidas frente al grafo fp32 sobre entradas reales (1 = idéntico). Una ejecución equivale a una llamada de todos los componentes sobre entradas grabadas. La memoria corresponde al proceso en carga ligera.

## Requisitos de hardware

- VRAM estimada: el grafo fp32 ocupa 393 MB de memoria de proceso en GPU; fp16, 329 MB. Las variantes para CPU (q8, q4) usan 55 MB y 94 MB de memoria de proceso respectivamente.
- GPU recomendadas: cualquier GPU con CUDA para fp32/fp16 (la medición se hizo en una RTX 4070 Ti de 12 GB, pero el modelo es lo bastante pequeño para GPUs muy inferiores). int8 puede ejecutarse en TensorRT; mxfp4 está pensado para GPUs que computen FP4.
- Cabe en GPU de consumo: sí, con amplio margen; el modelo ocupa menos de 400 MB en fp32.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU y WASM, versión 1.30 o superior), TensorRT, WebNN y NPU.
- Latencia y throughput: 79,8 runs/s en GPU (fp32), 82,0 runs/s en GPU (fp16), 70,0 runs/s en CPU (int8) y 107,7 runs/s en CPU (q8) sobre el i7-8700K de pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt_tiny_eng-fra-ONNX | no disponible | no disponible | fidelidad 0,964-1,000 frente a fp32; 65,8-107,7 runs/s | Apache 2.0 | ONNX multi-precision |
| Helsinki-NLP/opus-mt_tiny_eng-fra | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch (modelo base) |
| Otros modelos de traducción en/fr | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de traducción ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a las variantes de precisión del propio repositorio.

## Limitaciones y advertencias

- El modelo solo traduce de inglés a francés; no soporta otros pares de idiomas ni direcciones inversas.
- No se han publicado métricas de calidad de traducción (BLEU, COMET); la fidelidad publicada mide únicamente la cercanía al grafo fp32, no la calidad lingüística.
- Las variantes q4 y mxfp4 pierden calidad respecto a fp32 (fidelidad 0,968 y 0,964), lo que puede degradar traducciones sensibles.
- mxfp4 no tiene cifras de velocidad ni memoria porque ONNX Runtime 1.29 no computa FP4 en la máquina de pruebas; su uso real requiere hardware con soporte FP4.
- En navegador, la importación genérica `onnxruntime-web` mantiene un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos fp16; es necesario importar `onnxruntime-web/webgpu` (1.30 o superior).
- La memoria y velocidad publicadas corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más recursos.
- El repositorio ocupa 1,6 GB porque contiene todas las precisiones; en producción conviene descargar solo la variante necesaria.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto del modelo base en la información disponible.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_eng-fra-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_eng-fra
