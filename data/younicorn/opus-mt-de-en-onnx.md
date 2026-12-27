# Younicorn/opus-mt-de-en-ONNX

## Resumen

`Younicorn/opus-mt-de-en-ONNX` es una familia de grafos ONNX cuantizados del modelo de traducción alemán-inglés `Helsinki-NLP/opus-mt-de-en`, basado en la arquitectura Marian (transformer encoder-decoder) del proyecto OPUS-MT de la Universidad de Helsinki. El modelo traduce texto de alemán (`de`) a inglés (`en`) y se publica en un único repositorio con siete precisiones distintas, desde `fp16` hasta `q8` y `mxfp4`, junto con sus pesos externos (`*.onnx_data`).

La relevancia de esta publicación radica en que elimina la dependencia de PyTorch para desplegar el traductor: cualquier runtime de ONNX (Python, C++, C#, `transformers.js`, WebGPU o WASM en navegador) puede cargar los grafos directamente. El autor documenta fidelidad (similitud coseno frente al grafo float32), tamaño, velocidad y memoria de cada precisión, lo que permite elegir el compromiso entre calidad y coste de inferencia sin reentrenar ni reconvertir.

El repositorio ocupa 2,2 GB en total, pero cada archivo individual es mucho menor (de 106 MB en `q8` a 429 MB en `int16`), lo que lo hace apto para entornos con recursos limitados, desde un servidor CPU hasta un navegador con WebGPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, OPUS-MT) |
| Parámetros totales | No disponible (el modelo base `Helsinki-NLP/opus-mt-de-en` no declara el dato en la información proporcionada) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `fp16`, `fp8` (E4M3, W8A8), `int16` (A16W8), `int8` estático (W8A8), `q8` dinámico, `yd-q4sf16` (Youni Dynamic, 4,5 bits de media, cómputo en float16), `mxfp4` (MXFP4, bloques de 32) |
| Idiomas soportados | Alemán (`de`) y inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-de-en` es un transformer encoder-decoder de la familia Marian, entrenado dentro del proyecto OPUS-MT de la Universidad de Helsinki sobre corpus paralelos de OPUS. Los grafos ONNX publicados son una conversión del modelo base: el autor indica que los grafos float32 son la referencia a partir de la cual se construyen el resto y que no se publican.

La innovación técnica de esta ficha no está en el entrenamiento, sino en el empaquetado. El autor descarta explícitamente las variantes cuantizadas que pierden calidad o no aportan nada, y publica métricas de fidelidad medidas como similitud coseno de las salidas frente al grafo float32 en entradas reales: `fp16` e `int16` alcanzan 1,000, `fp8` 0,997, `q8` 0,989, `yd-q4sf16` 0,984, `mxfp4` 0,980 e `int8` 0,976. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO, ya que no corresponde a esta conversión.

## Capacidades

- Traducción automática directa de alemán a inglés, tarea para la que está etiquetado el pipeline (`translation`).
- Inferencia en múltiples entornos: Python con ONNX Runtime, C++, C#, WASM y navegador mediante `onnxruntime-web` 1.30 o superior.
- Aceleración por GPU (CUDA para `fp16`/`fp8`/`yd-q4sf16`), NPU y WebNN (`int16`/`int8`), CPU (`int8`/`q8`/`mxfp4`) y WebGPU en navegador (`fp16`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito. El modelo está especializado exclusivamente en traducción.

## Casos de uso

- Traducción de documentación técnica de alemán a inglés dentro de pipelines de CI/CD: el grafo `q8` (106 MB) se puede cargar en un job de integración continua con CPU estándar y producir traducciones a 18,2 ejecuciones por segundo.
- Localización de contenido web en el navegador: con `fp16` (209 MB) y `onnxruntime-web/webgpu` 1.30+, la traducción se ejecuta en cliente sin enviar texto al servidor, útil para escenarios de privacidad o cumplimiento del RGPD.
- Procesamiento por lotes de corpus alemán (reseñas, informes, tickets de soporte) en servidores con GPU modesta: `yd-q4sf16` ofrece 39,6 ejecuciones por segundo en una RTX 4070 Ti con una fidelidad de 0,984 frente a float32.
- Integración en aplicaciones de escritorio o móvil mediante ONNX Runtime en C++ o C#, usando `int16` (429 MB) o `int8` (428 MB) para NPU.
- Traducción al vuelo en ingestión de datos para modelos de lenguaje o bases de conocimiento que requieren texto en inglés, usando `q8` para desplegar varios workers en paralelo con 320 MB de memoria por proceso.
- Prototipado rápido sin dependencias de PyTorch: al ser grafos ONNX con pesos externos, se pueden cargar en un script corto de Python con ONNX Runtime y servir traducciones puntuales con fidelidad de 0,976 a 1,000 según la precisión elegida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, BLEU, SacreBLEU u otros) en la información disponible. El autor sí publica métricas de calidad y rendimiento de la cuantización, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Entorno de ejecución | Calidad (fidelidad a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 209 MB | GPU, CPU, WebGPU, WASM | 1,000 | 37,0 ejecuciones/s (GPU) | 1.209 MB |
| `fp8` | 161 MB | TensorRT, CUDA | 0,997 | No disponible | No disponible |
| `int16` | 429 MB | NPU, CPU, WebNN, WASM | 1,000 | No disponible | No disponible |
| `int8` | 428 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,976 | 26,4 ejecuciones/s (CPU) | 721 MB |
| `q8` | 106 MB | CPU, WASM | 0,989 | 18,2 ejecuciones/s | 320 MB |
| `yd-q4sf16` | 161 MB | GPU, CPU, WASM | 0,984 | 39,6 ejecuciones/s (GPU) | 973 MB |
| `mxfp4` | 145 MB | TensorRT, CPU | 0,980 | No disponible | No disponible |

Notas del autor: una ejecución equivale a una llamada de cada componente del modelo; la memoria indica lo que consume el proceso en carga ligera; la calidad de `mxfp4` se midió decodificando sus pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel para FP4 en el equipo de pruebas.

## Requisitos de hardware

- VRAM/RAM estimada según precisión: de 320 MB (`q8` en CPU) a 1.209 MB (`fp16` en GPU) para un proceso lote ligero.
- GPU con CUDA válidas para `fp16` (37,0 ejecuciones/s), `yd-q4sf16` (39,6 ejecuciones/s) y `fp8` (medido en TensorRT/CUDA). El autor midió en RTX 4070 Ti de 12 GB; precisiones más pequeñas caben ampliamente en GPUs consumer como RTX 3060, 4060 o superiores.
- `int16` e `int8` están destinados a NPU, CPU, WebNN y WASM; `q8` a CPU y WASM; `mxfp4` a TensorRT y CPU, y en particular a GPUs que computen FP4.
- `fp16` funciona en WebGPU siempre que se importe `onnxruntime-web/webgpu` (versión 1.30 o superior); el importe antiguo de `onnxruntime-web` produce salidas incorrectas con algunos grafos `fp16` según el autor.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebNN, WASM), `onnxruntime-web` 1.30+ (WebGPU y WASM) y `transformers.js`.
- Latencia y throughput concretos solo están disponibles en las cifras de la tabla de precisión ya incluida; no se publican tiempos de latencia por token.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `Younicorn/opus-mt-de-en-ONNX` (esta ficha) | Marian transformer, encoder-decoder cuantizado en ONNX | de → en | No disponible | Apache 2.0 | ONNX con pesos externos | Hugging Face (0 descargas, 0 likes en la fecha de referencia) |
| `Helsinki-NLP/opus-mt-de-en` (modelo base) | Marian transformer | de → en | No disponible | Apache 2.0 | PyTorch / safetensors (no especificado en la información) | Ampliamente disponible en Hugging Face |
| Otros modelos OPUS-MT alemán-inglés | Marian transformer | de → en | No disponible | Apache 2.0 | PyTorch | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes ni del reparto de parámetros, por lo que no puede evaluarse el rendimiento relativo. La única diferencia documentada entre el modelo base y esta conversión es el formato y las siete precisiones cuantizadas publicadas, con fidelidades de 0,976 a 1,000 frente a float32.

## Limitaciones y advertencias

- Idiomas restringidos: el modelo solo traduce de alemán a inglés; no soporta la dirección inversa ni otros idiomas.
- No se ha publicado la longitud máxima de contexto; conviene asumir el límite estándar de la arquitectura Marian original y validar con frases largas antes de llevarlo a producción.
- Riesgo de alucinación y errores en terminología especializada: al ser una traducción estadística, puede producir traducciones plausibles pero incorrectas en dominios técnicos o con nombres propios; no hay métricas BLEU/SacreBLEU publicadas para cuantificarlo.
- `mxfp4` no dispone de kernel de FP4 en ONNX Runtime 1.29 según el autor; su uso en producción requiere un runtime con soporte FP4 real.
- El importe antiguo `onnxruntime-web` produce salidas incorrectas con algunos grafos `fp16`; hay que usar `onnxruntime-web/webgpu` 1.30+ si se usa WebGPU.
- Los grafos float32 de referencia no se publican; la fidelidad de cada precisión solo se conoce por las cifras reportadas por el autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni evidencia de mantenimiento posterior a los dos minutos entre creación y actualización registradas.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene revisar las condiciones del modelo original en Helsinki-NLP.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/opus-mt-de-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-de-en
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
