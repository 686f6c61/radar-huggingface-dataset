# Younicorn/opus-mt-en-de-ONNX

## Resumen

`Younicorn/opus-mt-en-de-ONNX` es una familia de grafos ONNX cuantizados del modelo de traducción automática `Helsinki-NLP/opus-mt-en-de`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki y republicado en formato ONNX por el usuario Younicorn. El modelo resuelve la tarea de traducción directa de inglés a alemán mediante una arquitectura Marian (transformer encoder-decoder) entrenada con los datos del proyecto OPUS, y esta versión empaqueta en un mismo repositorio múltiples precisiones (`fp16`, `fp8`, `int16`, `int8`, `q8`, `yd-q4sf16` y `mxfp4`) para facilitar su despliegue en entornos heterogéneos: GPU con CUDA o TensorRT, CPU, WebGPU y WASM en navegador, o aceleradores NPU/WebNN.

La relevancia de esta reedición radica en la portabilidad y la eficiencia. El repositorio ocupa 2,6 GB e incluye grafos de 106 MB (`q8`) a 209 MB (`fp16`), con pesos externos (`*.onnx_data`) y fidelidad medida frente al grafo float32 de referencia. Cualquier programa capaz de cargar ONNX Runtime —Python, C++, C#, `transformers.js` o `onnxruntime-web`— puede ejecutarlos directamente, lo que convierte al modelo en candidato para traducción integrada en el navegador, en aplicaciones de escritorio o en servicios ligados a CPU sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estático (W8A8), q8 (int8 dinámico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media con cómputo float16), mxfp4 (pesos MXFP4 en bloques de 32) |
| Idiomas soportados | inglés (en), alemán (de) |
| Licencia | apache-2.0-and-cc-by-4.0 (etiquetada como `other` en los metadatos de Hugging Face) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-de` es un transformer encoder-decoder de la familia Marian, diseñado específicamente para traducción automática bilingüe inglés-alemán. Younicorn no reentrena el modelo: convierte los pesos originales a un grafo ONNX de referencia en float32 (no publicado) y de ahí deriva cada precisión publicada, manteniendo la estructura de componentes del modelo original (codificador, decodificador y sus variantes combinadas o divididas).

Las variantes se diferencian por dónde aplican la cuantización: `fp16` usa pesos y cómputo float16; `fp8` aplica FP8 E4M3 a pesos y activaciones (W8A8); `int16` combina activaciones int16 con pesos int8 (A16W8); `int8` es estático W8A8; `q8` es int8 dinámico; `yd-q4sf16` es una cuantización propietaria de Younicorn de 4,5 bits de media con cómputo float16; y `mxfp4` almacena pesos en bloques de 32 con una escala compartida según el estándar OCP Microscaling. El autor indica que las variantes que perdían calidad o no aportaban ganancias fueron eliminadas, y que los datos de fidelidad se obtuvieron comparando la similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

## Capacidades

- Traducción automática directa de inglés a alemán, tarea única del pipeline `translation`.
- Ejecución multiplataforma vía ONNX Runtime en Python, C++, C#, `transformers.js` y `onnxruntime-web`.
- Despliegue en GPU (CUDA, TensorRT), CPU, WebGPU, WASM, NPU y WebNN según la precisión elegida.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- Capacidad multilingüe limitada a un único par de idiomas (en→de).
- No se documentan capacidades de visión, audio ni modalidades adicionales.

## Casos de uso

- Traducción en navegador sin servidor: los grafos `q8` (106 MB) y `fp16` (209 MB) se pueden cargar con `onnxruntime-web` 1.30 o posterior, lo que permite ofrecer traducción inglés-alemán del lado del cliente en aplicaciones web, con WASM como alternativa a WebGPU cuando esta no está disponible.
- Traducción de bajo coste en CPU: la variante `int8` alcanza 43,2 runs/s y un uso de memoria de proceso de 672 MB en un Intel i7-8700K, lo que la hace adecuada para servicios de traducción de documentación en servidores sin GPU.
- Aplicaciones de escritorio multi-lenguaje: al distribuir los grafos ONNX con pesos externos, herramientas en C++, C# o Python pueden integrar la traducción localmente con `q8`, que ocupa 324 MB de memoria y rinde 18,4 runs/s en el entorno medido.
- Despliegue en GPU de bajo perfil: `fp16` ofrece 41,3 runs/s en una RTX 4070 Ti (12 GB) y `yd-q4sf16` 40,0 runs/s con 865 MB de memoria, opciones válidas para servidores de traducción moderados con tarjeta gráfica de gama consumidora.
- Inferencia en aceleradores de borde: la variante `int16` está pensada para NPU, CPU, WebNN y WASM, y `mxfp4` para GPUs capaces de computar FP4 (TensorRT o CPU en la tabla), útil en hardware de borde que soporte estas rutas de ONNX Runtime.
- Procesamiento de localización y subtítulos en lote: el alto rendimiento medido por segundo y la ausencia de dependencias fuera de ONNX Runtime permiten pipelines de traducción continua de cadenas en inglés a alemán dentro de flujos de localización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks genéricos (MMLU, HumanEval, GSM8K, BLEU) en la información disponible. La model card sí reporta métricas de fidelidad y rendimiento de las tensoras cuantizadas frente al grafo float32 y la propia tabla de precisiones:

| Precisión | Tamaño | Entorno de ejecución | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 209 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,3 runs/s (GPU) | 1.429 MB |
| `fp8` | 161 MB | TensorRT, CUDA | 0,998 | no disponible | no disponible |
| `int16` | 163 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| `int8` | 162 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,977 | 43,2 runs/s (CPU) | 672 MB |
| `q8` | 106 MB | CPU, WASM | 0,989 | 18,4 runs/s | 324 MB |
| `yd-q4sf16` | 151 MB | GPU, CPU, WASM | 0,992 | 40,0 runs/s (GPU) | 865 MB |
| `mxfp4` | 145 MB | TensorRT, CPU | 0,985 | no disponible | no disponible |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Un "run" corresponde a una llamada de cada componente sobre entradas grabadas. El autor advierte de que la memoria corresponde a un proceso bajo carga ligera y que un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- Memoria de proceso medida: 324 MB con `q8`, 672 MB con `int8`, 865 MB con `yd-q4sf16` y 1.429 MB con `fp16`.
- Tamaño en disco por programa: entre 106 MB (`q8`) y 209 MB (`fp16`); el repositorio completo ocupa 2,6 GB.
- GPU recomendadas: los resultados de la model card se obtuvieron en una RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA, `mxfp4` está orientado a GPUs que computan FP4 y la variante `int16` apunta a NPU, CPU, WebNN y WASM.
- Cabe con holgura en GPU de gama consumidora: los pesos más grandes ocupan 209 MB y el proceso `fp16` 1,4 GB, por lo que sí entra en tarjetas con 8-12 GB y en GPUs integradas vía WASM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y otros lenguajes; `onnxruntime-web` 1.30 o superior para WebGPU y WASM en navegador; TensorRT para `fp8` y `mxfp4`; WebNN para las variantes `int16` e `int8`. No se documentan rutas de despliegue específicas para vLLM, llama.cpp u Ollama, ni soporte directo de TGI.
- Rendimiento y latencia: 41,3 runs/s (`fp16`, GPU), 43,2 runs/s (`int8`, CPU), 40,0 runs/s (`yd-q4sf16`, GPU) y 18,4 runs/s (`q8`, CPU); no se especifican latencias por token.
- WebGPU requiere importar `onnxruntime-web/webgpu` 1.30 o posterior: el import genérico de `onnxruntime-web` conserva el proveedor WebGPU antiguo, que produce salidas incorrectas en gráficos `fp16`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato / distribución | Licencia | Rendimiento |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-de-ONNX` | Marian (transformer enc-dec) | en→de | ONNX cuantizado (7 precisiones) | apache-2.0 + cc-by-4.0 | Fidelidad 0,977-1,000 vs float32; 18,4-43,2 runs/s según precisión |
| `Helsinki-NLP/opus-mt-en-de` | Marian (transformer enc-dec) | en→de | PyTorch (safetensors/bin) | apache-2.0 + cc-by-4.0 | no disponible en la información |
| Otras variantes ONNX de modelos Marian de OPUS | Marian | varía por par | ONNX | varía | no disponible en la información |

La comparativa directa más relevante es con el modelo base: esta versión no cambia arquitectura ni licencia, sino que añade cuantización y formato ONNX para ejecución fuera de PyTorch y mediciones de fidelidad frente al grafo float32. No hay datos de benchmarks (por ejemplo BLEU) que permitan comparar calidad de traducción con otros modelos de traducción en esta información.

## Limitaciones y advertencias

- Riesgo de alucinación y errores de traducción inherentes a un modelo NMT entrenado en OPUS; la cuantización puede degradar géneros, terminología o nombres propios.
- La fidelidad reportada es frente al grafo float32 del propio modelo, no frente a referencias humanas; `int8` es la variante con menor fidelidad (0,977) y `mxfp4` (0,985) se midió decodificando sus pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel para FP4 en la máquina de pruebas.
- La variante `mxfp4` no tiene datos de velocidad ni memoria; `fp8`, `int16` y `mxfp4` no tienen cifras de velocidad y memoria publicadas.
- Limitación de idioma: solo en→de, sin soporte de otros pares ni multilingüismo; no hay información sobre la longitud máxima de secuencia del modelo base.
- Licencia mixta `apache-2.0-and-cc-by-4.0`: ambos conjuntos de términos aplican y hay que cumplir la atribución de CC-BY; los metadatos de Hugging Face la etiquetan como `other` con enlace al modelo base.
- Los pesos no se publican en float32, solo las precisiones cuantizadas, lo que impide reproducir el grafo de referencia.
- `fp8` está restringido a TensorRT y CUDA; `q8` a CPU y WASM; `mxfp4` a TensorRT y CPU; no todas las precisiones funcionan en todos los entornos.
- En navegadores, el uso de WebGPU con `fp16` exige `onnxruntime-web/webgpu` 1.30 o posterior por el comportamiento incorrecto del proveedor WebGPU antiguo del import genérico.
- Repositorio con 28 descargas y 0 likes, creado en diciembre de 2026: comunidad y madurez reducidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-de-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- Licencia y referencia del modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
