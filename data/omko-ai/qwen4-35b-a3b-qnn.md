# omko-ai/Qwen4-35B-A3B-QNN

## Resumen

Qwen4-35B-A3B-QNN es una compilación cuantizada a 2 bits del modelo Qwen4-35B-A3B (un MoE de 35.000 millones de parámetros de la familia Qwen) realizada por omko-ai para ejecutarse en la NPU Hexagon de los teléfonos con Snapdragon 8 Elite Gen 5 (SM8850). El objetivo es llevar un modelo MoE de gran tamaño a un dispositivo móvil con un consumo de memoria máximo de 11,5 GB y una velocidad de generación de 30 tokens por segundo, algo inviable con los formatos de cuantización convencionales en ese hardware.

La build, denominada omko-2bit, ocupa 12,2 GB (sin contar la tabla de embeddings n-gram de 11,5 GB que comparten todas las builds) y se distribuye junto con el runtime Omko para Android y el paquete `omko` instalable vía pipx. La inferencia requiere Qualcomm QAIRT 2.51.200, que no se redistribuye por restricciones de licencia de Qualcomm.

Su relevancia radica en que demuestra que un MoE de 35B puede ejecutarse en la NPU de un smartphone con una fidelidad respecto al modelo original del 86,9% en coincidencia de token superior y un KLD medio de 0,189, superando a builds de tamaño similar de bartowski, Unsloth e ISTA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, según el modelo base Qwen4-35B-A3B |
| Parámetros totales | 35.000 millones (modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantización | 2 bits (omko-2bit) |
| Idiomas soportados | no disponible |
| Licencia | OOML (license_name: ooml, license: other) |
| Formato de pesos | `weights.bin` propietario para el runtime Omko/QNN (no safetensors ni GGUF en este repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35.000 millones de parámetros desarrollado por el equipo Qwen. Esta build no entrena el modelo desde cero: aplica una receta de cuantización propia denominada Omko Fit v1 que comprime los pesos a 2 bits y compila el grafo para la NPU Hexagon del Snapdragon 8 Elite Gen 5 (SM8850). Los pesos se almacenan en un único `weights.bin` compartido entre chips, mientras que cada chip dispone de un archivo con código compilado específico.

La innovación técnica principal es la cuantización a 2 bits con una fidelidad notablemente alta: 86,9% de coincidencia en el token superior respecto al modelo original y un KLD medio de 0,189, frente al 80,3% y 0,421 de la build IQ2_XS de bartowski de tamaño similar (12,1 GB). El runtime Omko gestiona la ejecución sobre QAIRT 2.51.200 y el despliegue en el dispositivo vía `adb`. No se han publicado detalles sobre el dataset de entrenamiento del modelo base ni sobre el proceso de calibración de la cuantización.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y conocimiento general heredados del modelo base Qwen4-35B-A3B.
- Entrada exclusivamente de texto: el modelo original acepta imágenes, pero esta build no.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Ejecución en dispositivo móvil sobre NPU Hexagon con 30 tokens/s de velocidad de generación.

## Casos de uso

- Asistentes conversacionales en el propio teléfono: el modelo se ejecuta localmente en la NPU con 11,5 GB de memoria pico, lo que permite conversaciones multi-turno sin conexión y sin enviar datos a la nube, con una ventana de 16.384 tokens.
- Resumen y análisis de documentos en movilidad: con 16.384 tokens de contexto se pueden procesar correos, informes o artículos largos directamente en el dispositivo, manteniendo la privacidad del contenido.
- Generación de texto offline en entornos sin conectividad: aplicaciones de campo, viajes o zonas con cobertura limitada donde el modelo funciona íntegramente en local.
- Prototipado de aplicaciones Android con IA generativa: el paquete `omko` y el runtime permiten integrar el modelo en flujos de desarrollo mediante `adb` y el comando `omko chat`, útil para validar experiencias de usuario antes de invertir en infraestructura cloud.
- Investigación sobre cuantización extrema: la build sirve como referencia reproducible (receta Omko Fit v1) para estudiar la degradación de calidad a 2 bits en modelos MoE de 35B comparando métricas de coincidencia de token y KLD.
- Evaluación de rendimiento en NPU móvil: con 8,36 s de tiempo hasta el primer token para un prompt de 2.000 tokens y 30 tokens/s de generación, es adecuada para medir latencia y throughput reales en hardware Snapdragon en proyectos de benchmarking.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad respecto al modelo original y velocidad de generación comparadas con otras builds de baja precisión:

| Build | Tamaño (GB) | Coincidencia token superior | KLD medio | Velocidad (tok/s) |
|---|---|---|---|---|
| bartowski IQ2_XS | 12,1 | 80,3% | 0,421 | no disponible |
| omko-2bit (esta build) | 12,2 | 86,9% | 0,189 | 30 |
| Unsloth UD-IQ2_XS | 13,0 | 85,5% | 0,223 | 0,8 |
| ISTA IQ2_S | 13,4 | 84,8% | 0,274 | no disponible |
| bartowski IQ2_M | 14,0 | 83,6% | 0,310 | no disponible |
| Unsloth UD-IQ2_S | 14,0 | 86,8% | 0,185 | no disponible |
| ISTA Q2_K_XL | 14,5 | 86,8% | 0,212 | no disponible |

Los tamaños no incluyen la tabla de embeddings n-gram de 11,5 GB presente en todas las builds. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Snapdragon 8 Elite Gen 5 (SM8850) con NPU Hexagon.
- Memoria pico en uso: 11,5 GB.
- Tamaño del modelo: 12,2 GB (descarga de 24,11 GB en la primera ejecución, que incluye el paquete completo).
- Sistema operativo: Android con depuración USB activada, más un ordenador Linux, macOS o Windows con `adb`.
- Runtime obligatorio: Qualcomm QAIRT 2.51.200 (no redistribuido en el repositorio por licencia de Qualcomm).
- Tiempo hasta el primer token: 8,36 s para un prompt de 2.000 tokens.
- Velocidad de generación: 30 tokens/s.
- Opciones de despliegue: runtime Omko (paquete `omko-0.6.8-py3-none-any.whl` instalado con pipx) y despliegue en el dispositivo en `/data/local/tmp/omko` mediante `omko device install`. Para otras máquinas, el autor ofrece una build GGUF en omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF y una build para Apple Silicon de 24 GB en MLX.
- GPU de escritorio: no aplica; esta build está compilada exclusivamente para la NPU Hexagon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| omko-ai/Qwen4-35B-A3B-QNN (esta build) | 35B MoE (base) | 16.384 | OOML | Snapdragon 8 Elite Gen 5 (NPU Hexagon) | 2 bits, 30 tok/s, 11,5 GB pico |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B MoE | no disponible | no disponible | Servidor/GPU | Acepta imágenes; precisión completa |
| omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF | 35B MoE (base) | no disponible | no disponible | CPU/GPU con llama.cpp | Alternativa del mismo autor para otras máquinas |
| omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX | 35B MoE (base) | no disponible | no disponible | Apple Silicon (24 GB) | Alternativa del mismo autor para Mac |

Frente a las builds GGUF de baja precisión de bartowski, Unsloth e ISTA, esta build ofrece la mejor relación fidelidad/tamaño (86,9% de coincidencia y KLD 0,189 con 12,2 GB) y la única ejecución nativa en NPU móvil a 30 tok/s.

## Limitaciones y advertencias

- Solo entrada de texto: la capacidad de visión del modelo original no está disponible en esta build.
- Contexto limitado a 16.384 tokens, inferior al de muchas implementaciones en servidor.
- Requiere Qualcomm QAIRT 2.51.200, que el usuario debe descargar por separado desde Qualcomm; el repositorio no lo incluye.
- Dependencia de hardware muy específica: solo funciona en teléfonos con Snapdragon 8 Elite Gen 5 (SM8850); no es portable a otras NPU ni a GPU de escritorio.
- La licencia OOML es una licencia propia del autor distinta de las licencias open source habituales; deben revisarse sus términos antes de cualquier uso comercial.
- La cuantización a 2 bits implica pérdida de calidad respecto al modelo original (86,9% de coincidencia en el token superior), aceptable para conversación pero potencialmente problemática en tareas que exijan precisión alta.
- El primer arranque descarga 24,11 GB e instala el modelo en el teléfono, sobrescribiendo lo que hubiera en `/data/local/tmp/omko`.
- Riesgo de alucinación y sesgos del modelo base: no se documentan en la información disponible.
- Idiomas soportados no documentados en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-QNN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Equipo Qwen: https://huggingface.co/Qwen
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Build para Apple Silicon (24 GB, MLX): https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Qualcomm Software Center (QAIRT): https://softwarecenter.qualcomm.com/
