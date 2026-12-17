# nnopt-dev/Ternary-Bonsai-2-2B-QAIRT

## Resumen

Ternary-Bonsai-2-2B-QAIRT es un port del modelo Ternary-Bonsai-2-2B de Prism ML, compilado específicamente para la NPU Hexagon v81 del Snapdragon 8 Elite Gen 5 (SM8850) de Qualcomm, con el objetivo de ejecutarlo en el Samsung Galaxy S26+ con Android 16. El repositorio contiene cuatro binarios de contexto QNN (1,08 GB en total) junto con la tabla de embeddings y el tokenizador, más un runner en C++ propio de nnopt que no depende de llama.cpp, LiteRT ni ONNX Runtime. El modelo base emplea pesos ternarios exactos {-1, 0, +1} con escalas de Prism, sin recuantización, y activaciones en fp16.

La relevancia de este port radica en que demuestra inferencia de un LLM de 2B parámetros directamente en la NPU de un teléfono de consumo, con 39,0 tokens/s en decodificación, 343 tokens/s en prefill, 277 ms hasta el primer token y un pico de memoria de 460 MB. El modelo está pensado para despliegue on-device en Android, con una ventana de contexto limitada a 1.024 tokens (prompt más respuesta) y sin capacidades de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (24 capas), portado a QNN HTP |
| Parámetros totales | 2B (según el nombre del modelo; no se detalla el desglose) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.024 tokens (prompt + respuesta) |
| Tipos de cuantización | Pesos ternarios exactos {-1, 0, +1} con escalas de Prism (Q2_0 en el GGUF base); activaciones fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (4 ficheros, 1,08 GB) + embeddings y tokenizador; el modelo base está en GGUF |

## Arquitectura y entrenamiento

El modelo base Ternary-Bonsai-2-2B es un transformer de 24 capas con pesos ternarios {-1, 0, +1} y escalas por tensor, una técnica de cuantización extrema que reduce el tamaño de los pesos a aproximadamente 2 bits por parámetro. El port de nnopt ejecuta en la NPU Hexagon HTP v81 las 24 capas, las transformadas de Hadamard y la LM head, mientras que la CPU se encarga del tokenizado, la búsqueda de embeddings, el argmax y la copia de estado entre ejecuciones del grafo. Las activaciones se mantienen en fp16 y no se produce ninguna recuantización de los pesos ternarios originales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El runtime utilizado es Qualcomm QAIRT 2.50.0.260828 con el backend QNN HTP y binarios de contexto, gestionado por un runner en C++ propio de nnopt.

## Capacidades

- Generación de texto en modalidad texto a texto (sin visión).
- Inferencia on-device en la NPU Hexagon v81 del Snapdragon 8 Elite Gen 5.
- Ejecución con pesos ternarios exactos y activaciones fp16.
- Contexto de hasta 1.024 tokens (prompt más respuesta).
- Decodificación token a token sin decodificación especulativa.
- Verificación de acuerdo de siguiente token del 100,0% frente a llama.cpp en CPU (umbral mínimo del 93,0%).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Asistentes de texto on-device en Android: el modelo puede ejecutarse íntegramente en la NPU del Galaxy S26+ con 460 MB de memoria pico, lo que permite respuestas locales sin conexión a la nube en un contexto de 1.024 tokens.
- Autocompletado y generación de texto en aplicaciones móviles: con 39,0 tokens/s de decodificación y 277 ms hasta el primer token, es adecuado para sugerencias de texto y respuestas cortas en interfaces de usuario.
- Procesamiento de prompts cortos en el dispositivo: con 343 tokens/s de prefill, puede procesar instrucciones y documentos breves (hasta 1.024 tokens) antes de generar la respuesta.
- Prototipado de inferencia en NPU para desarrolladores: el repositorio incluye el runner en C++, los scripts de compilación y despliegue, y el informe de verificación, lo que facilita reproducir y adaptar el port a otros dispositivos SM8850.
- Evaluación de modelos ternarios en hardware de consumo: sirve como referencia para medir el rendimiento real de pesos ternarios en NPU frente a GPU (el port OpenCL del mismo modelo alcanza 72,7 tokens/s).
- Aplicaciones de privacidad y cumplimiento: al ejecutarse localmente en el teléfono, evita el envío de datos a servidores externos, útil para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Decodificación | 39,0 tokens/s (un token por paso, sin decodificación especulativa) |
| Prefill | 343 tokens/s |
| Tiempo hasta el primer token | 277 ms |
| Tiempo de carga | 812 ms |
| Memoria pico | 460 MB |
| Acuerdo de siguiente token vs. llama.cpp en CPU | 100,0% (umbral mínimo 93,0%) |
| Decodificación tras 3 minutos de ejecución continua | 20,6 tokens/s (descenso por calentamiento) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Dispositivo: teléfono con Snapdragon SM8850 (Galaxy S26, S26+ o S26 Ultra con Snapdragon; probado en el S26+), Android 16.
- Procesador: NPU Hexagon HTP v81 para las 24 capas, transformadas de Hadamard y LM head; CPU para tokenizado, embeddings, argmax y copia de estado.
- Memoria: 460 MB de pico en el dispositivo.
- Host de compilación: Linux x86-64 o macOS arm64 con bash, curl, python3 y unzip; NDK r27d y QAIRT 2.50.0.260828 (2,6 GB) descargados por `build.sh`.
- Despliegue: mediante adb (`deploy.sh`) y ejecución con `run.sh`; no usa llama.cpp, LiteRT ni ONNX Runtime.
- No cabe en GPU de consumo convencional: el port está compilado exclusivamente para la NPU Hexagon v81 del SM8850. Existe un port OpenCL separado (Ternary-Bonsai-2-2B-OpenCL) con 72,7 tokens/s.
- Latencia y throughput: 277 ms hasta el primer token, 39,0 tokens/s de decodificación, 343 tokens/s de prefill; el rendimiento cae a 20,6 tokens/s tras unos 3 minutos por calentamiento del dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B-QAIRT | 2B (ternario) | 1.024 tokens | 39,0 tokens/s en NPU SM8850 | Apache 2.0 | Hugging Face (port nnopt) |
| Ternary-Bonsai-2-2B-OpenCL | 2B (ternario) | No disponible | 72,7 tokens/s en GPU | Apache 2.0 | Hugging Face (port nnopt) |
| prism-ml/Ternary-Bonsai-2-2B-gguf | 2B (ternario) | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 1.024 tokens en total (prompt más respuesta), insuficiente para conversaciones largas o documentos extensos.
- Sin capacidades de visión: solo texto a texto.
- Rendimiento dependiente de la temperatura: en una ejecución de 10 minutos, la decodificación cayó de 32 a 20,6 tokens/s tras unos 3 minutos.
- Hardware restringido: requiere un Snapdragon SM8850 (Galaxy S26, S26+ o S26 Ultra con Snapdragon); no es portable a otros dispositivos sin recompilación.
- Dependencia de QAIRT de Qualcomm: el runtime no se incluye en el repositorio y se descarga bajo la licencia de Qualcomm, lo que condiciona su redistribución.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no documentados.
- El tokenizador utiliza código Unicode de llama.cpp bajo licencia MIT; el resto del port es Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2-2B-QAIRT
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf
- Port OpenCL: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2-2B-OpenCL
- Carpeta del port NPU: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2-2B-QAIRT/tree/main/sm8850-npu-q2_0
- Plataforma nnopt: https://nnopt.dev
