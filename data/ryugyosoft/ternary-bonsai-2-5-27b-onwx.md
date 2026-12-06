# ryugyosoft/Ternary-Bonsai-2.5-27B-onwx

## Resumen

Ternary Bonsai 2.5 27B onwx es una conversión del modelo Ternary-Bonsai-2.5-27B de Prism ML (a su vez un reentrenamiento con pesos ternarios del Qwen3.8-27B) para ejecutarse exclusivamente sobre la NPU XDNA2 de los procesadores AMD Ryzen AI mediante la aplicación onwx. El modelo original emplea una arquitectura híbrida con capas Gated DeltaNet y atención, y pesos ternarios (valores -1, 0 y +1) almacenados en formato de 2 bits, lo que reduce el peso del repositorio a 7,8 GB. La conversión reordena los pesos al orden de lectura de los 32 motores de IA de la NPU y empaqueta programas NPU precompilados.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de 27B parámetros con cuantización ternaria íntegramente en la NPU de un PC de consumo, sin GPU discreta y sin compilación en tiempo de ejecución. Según la model card, en un Ryzen AI Max+ 395 bajo Windows alcanza unos 7,0 tok/s de generación y unos 115 tok/s de lectura de prompt, con un consumo de memoria de aproximadamente 9,2 GB más unos 34 MB por cada 1.000 tokens de contexto.

El modelo está orientado a generación de texto, razonamiento con modo de pensamiento, llamadas a herramientas y tareas agénticas de código, con soporte declarado únicamente para japonés e inglés. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated DeltaNet y atención (base Qwen3.5/Qwen3.8), pesos ternarios |
| Parametros totales | 27B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (límite del modelo) |
| Tipos de cuantizacion | Ternaria de 2 bits (aproximadamente 2,1 bits por peso, con escalas bf16 cada 128 pesos) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Blobs propietarios para NPU (`blobs/L*.wgt`), no safetensors ni GGUF; tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas Gated DeltaNet (una forma de atención lineal con estado recurrente) con capas de atención convencional, según se deduce de las etiquetas y de la descripción del reparto de trabajo en la NPU (16 motores para matrices, 8 para DeltaNet y 4 para atención). Los pesos son ternarios: cada peso toma uno de tres valores (-1, 0, +1) y se almacena con 2 bits, acompañado de escalas bf16 cada 128 pesos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica principal de esta conversión es la ejecución completa en NPU: la multiplicación matriz-vector de generación se reparte entre los 32 motores de IA, la lectura de prompt agrupa bloques de 1.024 o 2.048 tokens expandiendo los pesos ternarios a bfp16 sobre la NPU justo antes de cada capa, y la caché de atención se rota con matrices de Hadamard y se guarda en int8. Además incorpora decodificación especulativa (MTP) con una cabeza de una capa y vocabulario restringido a 32K tokens, que verifica dos tokens por lectura de pesos y mantiene resultados idénticos a temperatura 0.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think).
- Llamadas a herramientas (tool calling) y razonamiento multi-paso orientado a agentes.
- Tareas agénticas de código: la model card cita mejoras en SWE-bench Verified, AppWorld y Terminal-Bench 2.1 respecto a la versión anterior.
- Capacidades multilingües limitadas a japonés e inglés.
- Decodificación especulativa MTP para acelerar la generación.
- No admite entrada de imágenes (sin visión).

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un editor o CLI mediante la API compatible con OpenAI en `http://127.0.0.1:8100/v1`, aprovechando su rendimiento en tareas agénticas de código y su ejecución sin GPU discreta.
- Automatización de tareas de terminal: con soporte de tool calling y razonamiento multi-paso, puede encadenar comandos y verificar resultados en flujos tipo Terminal-Bench sobre un portátil con Ryzen AI.
- Atención al cliente en japonés e inglés: la ventana de 262.144 tokens permite mantener conversaciones largas con historial extenso, aunque el rendimiento decae con contextos muy grandes.
- Procesamiento de documentos largos en local: la lectura de prompt agrupada (unos 115 tok/s en bloques de 2.000 tokens) hace viable resumir o extraer información de documentos extensos sin enviar datos a la nube.
- Desarrollo de agentes con API compatible con OpenAI: permite sustituir un endpoint remoto por el servidor local de onwx en prototipos que ya usan el SDK de OpenAI.
- Inferencia en entornos con restricciones de privacidad: al ejecutarse íntegramente en la NPU local con licencia Apache-2.0, es adecuado para prototipos donde los datos no pueden salir del equipo.
- Evaluación de cuantización ternaria: útil para investigadores que quieran medir la calidad de pesos de 2 bits frente a modelos de mayor precisión en tareas de razonamiento y código.

## Benchmarks y rendimiento

La model card cita mejoras del modelo base respecto a Ternary Bonsai 2 27B, sin detallar la metodología completa:

| Benchmark | Bonsai 2 27B | Bonsai 2.5 27B |
|---|---|---|
| SWE-bench Verified | 60,8 | 75,6 |
| AppWorld | 51,2 | 90,5 |
| Terminal-Bench 2.1 | 52,8 | 60,1 |

Rendimiento de inferencia medido en Ryzen AI Max+ 395 (Windows, onwx 1.3.2/1.4.0):

| Métrica | Valor |
|---|---|
| Lectura de prompt | 2.000 tokens en ~19,5 s (~115 tok/s) |
| Generación | ~7,0 tok/s; con MTP ~8,3 tok/s en código y ~8,9 tok/s en pensamiento |
| Memoria usada | ~9,2 GB + ~34 MB por 1.000 tokens de contexto |
| Carga del modelo | ~9 s (sin compilación) |
| Descarga | 7,8 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU XDNA2 de AMD Ryzen AI: series Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370) y Ryzen AI Max (Strix Halo, p. ej. Ryzen AI Max+ 395).
- Windows 11 con driver NPU de AMD (32.0.203 o posterior verificado); Ubuntu es experimental (requiere driver amdxdna y XRT).
- Memoria del sistema: 16 GB mínimo; ~9,2 GB de uso más ~34 MB por 1.000 tokens de contexto.
- No requiere GPU discreta; toda la inferencia ocurre en la NPU.
- Despliegue mediante la aplicación onwx, que expone una API compatible con OpenAI en el puerto 8100.
- En modo de energía estándar la NPU baja de frecuencia y el rendimiento cae en torno a un 20 %; se recomienda el modo performance (`xrt-smi.exe configure --pmode performance`).
- Las funciones de IA de Copilot+ que usen la NPU pueden reducir el rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Ejecución |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-onwx | 27B | 262.144 | Ternaria 2 bits | Apache-2.0 | NPU AMD XDNA2 (onwx) |
| Ternary-Bonsai-2.5-27B-mlx-2bit | 27B | 262.144 | Ternaria 2 bits | Apache-2.0 | MLX (Apple Silicon) |
| Ternary-Bonsai-2-27B-onwx | 27B | no disponible | Ternaria 2 bits | Apache-2.0 | NPU AMD XDNA2 (onwx) |

No se dispone de datos de benchmarks comparativos con modelos de otros formatos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés e inglés de forma declarada; el rendimiento en castellano no está garantizado.
- No procesa imágenes ni audio.
- El rendimiento decae con contextos largos; la generación es de unos 7 tok/s, adecuada para uso interactivo pero no para alto throughput.
- Depende de hardware específico (NPU XDNA2) y de la aplicación onwx; no es desplegable en vLLM, llama.cpp, Ollama ni TGI.
- El soporte en Ubuntu es experimental y requiere drivers adicionales.
- La cuantización ternaria de 2 bits puede degradar la precisión frente al modelo original en tareas sensibles; no se aportan métricas de calidad detalladas más allá de los benchmarks citados.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Prism ML y de Qwen3.8-27B.
- El repositorio tiene pocas descargas (99) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2.5-27B-onwx
- Modelo base (MLX 2 bits): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- Versión anterior para onwx: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2-27B-onwx
