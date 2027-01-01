# Younicorn/whisper-tiny.en-ONNX

## Resumen

`Younicorn/whisper-tiny.en-ONNX` es una exportación a formato ONNX del modelo `openai/whisper-tiny.en`, el modelo de reconocimiento automático del habla (ASR) más pequeño de la familia Whisper de OpenAI, orientado exclusivamente a inglés. Lo publica el usuario `Younicorn` como un repositorio único que reúne el grafo float32 de referencia y varias precisiones cuantizadas (`fp32`, `fp16`, `int16` con formato A16W8), cada una en un archivo `onnx/{componente}_{precision}.onnx` con pesos externos adyacentes en `*.onnx_data`.

El objetivo del paquete es facilitar el despliegue de Whisper tiny.en fuera de PyTorch: cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente, incluido el navegador mediante WebGPU o WASM con `onnxruntime-web` 1.30 o superior. El modelo base tiene unos 39 millones de parámetros y una ventana de audio de 30 segundos, y resuelve tareas de transcripción de voz en inglés en entornos con recursos limitados (CPU, NPU, WebNN o GPU de consumo).

Su relevancia actual radica en que ofrece variantes cuantizadas con fidelidad verificada frente al grafo float32 (similitud coseno 1.000 en `fp16` e `int16`), con tamaños de 73-151 MB por ejecución, lo que permite transcripción en navegador y dispositivos de borde sin perder calidad medible (WER 12.64 % en `fleurs-en` para la variante `fp16`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny.en, exportado a ONNX) |
| Parametros totales | No disponible explicitamente en la ficha del repo (modelo base Whisper tiny.en: ~39 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio estandar Whisper de 30 s) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16 + pesos int8, A16W8) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del encoder-decoder transformer de Whisper en su variante tiny y solo-inglés (`openai/whisper-tiny.en`). La exportación mantiene todos los componentes del pipeline de Whisper como grafos ONNX independientes (`onnx/{componente}_{precision}.onnx`), de modo que un programa cliente orquesta el encoder, el decoder y los componentes auxiliares. El repo publica el grafo float32 como referencia y deriva de él las variantes `fp16` e `int16` (A16W8), descartando las que perdían calidad o no aportaban ganancia.

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF/DPO; esos datos corresponden al modelo base de OpenAI, no al repositorio de exportación. La innovación técnica destacable de este paquete es la cuantización A16W8 con activaciones int16 y pesos int8, que mantiene fidelidad completa (similitud coseno 1.000 respecto a float32) y habilita ejecución en NPU, CPU, WebNN y WASM. Las mediciones publicadas se hicieron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K para las precisiones de CPU.

## Capacidades

- Reconocimiento automático del habla en inglés (transcripción de audio a texto).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, y en navegador con `onnxruntime-web` (WebGPU y WASM).
- Soporte de aceleración en GPU (CUDA), CPU, NPU y WebNN.
- Variantes de precisión con fidelidad verificada frente a float32 (1.000 en `fp16` e `int16`).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido en la información disponible.
- Capacidad multilingüe no aplicable: el modelo está restringido a inglés.

## Casos de uso

- Transcripción en navegador: integrar los grafos `fp16` o `int16` con `onnxruntime-web` 1.30+ y WebGPU/WASM para dictado o subtitulado local sin enviar audio a un servidor, con ~76 MB de pesos `fp16`.
- Aplicaciones de escritorio con C++ o C#: cargar los grafos ONNX directamente en procesos nativos (por ejemplo, un transcriptor de reuniones en Windows) aprovechando la variante `int16` para NPU o CPU.
- Servicios de atención al cliente en inglés: transcripción de llamadas grabadas en lotes sobre CPU con `int16` (73 MB) donde no hay GPU disponible y el coste por inferencia debe ser mínimo.
- Subtitulado de vídeo en pipelines de medios: usar `fp32` en GPU (39.2 runs/s en RTX 4070 Ti) para generar subtítulos en inglés con la máxima fidelidad al modelo original.
- Prototipado con transformers.js: sustituir el modelo PyTorch por los grafos ONNX en aplicaciones JavaScript/TypeScript existentes sin cambiar de ecosistema.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `fp32`, `fp16` e `int16` con métricas de fidelidad y WER, útil como banco de pruebas para estudiar el impacto de la cuantización en ASR.
- Despliegue en dispositivos de borde: la variante `int16` (A16W8) está pensada para NPU y WebNN, adecuada para transcripción local en hardware embebido con presupuesto de memoria reducido.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp32` | 151 MB | GPU, CPU, WebGPU, WASM | referencia | 1.000 (referencia) | 39.2 runs/s (GPU) | 865 MB |
| `fp16` | 76 MB | GPU, CPU, WebGPU, WASM | WER 12.64 % en fleurs-en | 1.000 | 41.2 runs/s (GPU) | 581 MB |
| `int16` | 73 MB | NPU, CPU, WebNN, WASM | no medido | 1.000 | no medido | no medido |

Notas de la model card: una "run" es una llamada a cada componente sobre entradas grabadas; la memoria es la del proceso en carga ligera (batches mayores o el pool de memoria por defecto de ONNX Runtime consumen más); el tamaño es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). No se publican resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no se publica VRAM en sentido estricto; la memoria del proceso medida es de 865 MB (`fp32`) y 581 MB (`fp16`) en carga ligera.
- GPU recomendadas: se validó con NVIDIA RTX 4070 Ti (12 GB) vía CUDA; el tamaño reducido (73-151 MB de pesos) permite GPUs de consumo de gama media y baja.
- Cabe en GPU de consumo: sí; con 76 MB (`fp16`) y 73 MB (`int16`) de pesos, cualquier GPU con soporte CUDA o WebGPU es suficiente.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, `onnxruntime-web` 1.30+ con `executionProviders: ["webgpu"]` o WASM, WebNN y NPU.
- Latencia y throughput: 39.2 runs/s en GPU con `fp32` y 41.2 runs/s con `fp16` (RTX 4070 Ti). Para `int16` no hay mediciones de velocidad ni memoria.
- Advertencia de navegador: el import `onnxruntime-web/webgpu` (1.30+) es necesario para WebGPU; el import plano `onnxruntime-web` contiene el proveedor WebGPU antiguo y con él algunos grafos `fp16` dan salidas incorrectas. WASM funciona desde ambos imports.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/whisper-tiny.en-ONNX` | ~39 M (base) | ventana estandar Whisper de 30 s (no detallado en la ficha) | Ingles | apache-2.0 | ONNX (fp32/fp16/int16), 109 descargas, 0 likes |
| `openai/whisper-tiny.en` | ~39 M | 30 s | Ingles | apache-2.0 | PyTorch (modelo base) |
| `openai/whisper-tiny` | ~39 M | 30 s | Multilingue | apache-2.0 | PyTorch |
| Otras exportaciones ONNX de Whisper tiny.en | ~39 M | 30 s | Ingles | apache-2.0 | No disponible en la informacion proporcionada |

La ventaja diferencial de este repositorio frente a `openai/whisper-tiny.en` es la disponibilidad de grafos ONNX cuantizados con métricas de fidelidad y WER publicadas, además de soporte documentado para WebGPU, WASM, WebNN y NPU. Frente a `whisper-tiny` multilingüe, sacrifica cobertura de idiomas a cambio de mayor precisión en inglés.

## Limitaciones y advertencias

- Solo inglés: la model card declara `language: ["en"]`; no transcribe otros idiomas.
- Riesgo de alucinación: como todo Whisper, puede generar texto plausible en segmentos con ruido, silencio o audio no inglés.
- Sin métricas para `int16`: no se publican WER, velocidad ni memoria de esa precisión, solo su fidelidad coseno de 1.000 al grafo float32.
- Precisión de `fp16` en navegador: con el import plano de `onnxruntime-web` (proveedor WebGPU antiguo) algunos grafos `fp16` producen salidas incorrectas; es obligatorio `onnxruntime-web/webgpu` 1.30+.
- Memoria dependiente de la carga: los valores de 865 MB (`fp32`) y 581 MB (`fp16`) corresponden a carga ligera; lotes mayores o el pool de memoria por defecto incrementan el consumo.
- Repositorio poco adoptado: 109 descargas, 0 likes y actualización reciente (dic. 2026); no hay evidencia de mantenimiento continuado ni de pruebas en producción por terceros.
- Licencia: apache-2.0, heredada de `openai/whisper-tiny.en`, permisiva para uso comercial con atribución y aviso de licencia.
- Ficha del repo sin datos de entrenamiento: no se documentan tokens, dataset ni etapas de alineación; deben consultarse en la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-tiny.en-ONNX
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
