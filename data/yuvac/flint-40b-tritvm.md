# yuvac/flint-40b-tritvm

## Resumen

Flint 40B TritVM es una cuantización extrema del modelo RecursiveSI/flint, un transformer de mezcla de expertos (MoE) de 40.000 millones de parámetros, publicada por el usuario yuvac. El paquete reduce el peso original de 74 GB a 16,7 GB mediante cuantización GPTQ a aproximadamente 3,4 bits por peso, con el objetivo explícito de ejecutar un modelo de esta escala en hardware de consumo: un portátil con 16 GB de RAM y una GPU NVIDIA de 8 GB de VRAM.

El interés técnico de esta ficha no está en el modelo base, del que no se publican especificaciones detalladas en la información disponible, sino en el formato de empaquetado propietario `.kslab` y en el runtime tritvm que lo acompaña. El autor documenta velocidades de decodificación de 16,8 a 18,6 tokens por segundo en un i7-12700H con RTX 4060 Laptop, y una degradación de calidad medible: la perplejidad sube de 17,59 (BF16 original) a 22,82, y solo el 76 % de los tokens predichos coinciden con la salida del modelo sin cuantizar.

Es relevante ahora porque demuestra una vía de despliegue local de modelos MoE de 40B fuera del ecosistema habitual (transformers, llama.cpp, Ollama), a costa de un formato cerrado, requisitos de CPU muy específicos (AVX2 y AVX-VNNI, es decir, Intel de 12.ª generación o AMD Zen 5 en adelante) y una calidad notablemente inferior a la del original. No es un lanzamiento oficial de RecursiveSI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según tags del repo; detalles del modelo base no disponibles |
| Parámetros totales | 40B (según nombre del modelo); desglose no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada; el autor reporta pruebas con 16k de contexto en OpenCode |
| Tipos de cuantización | GPTQ a ~3,4 bits por peso, con calibración posterior de escalas de fila; formato propietario `.kslab` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base; no es una release oficial de RecursiveSI) |
| Formato de pesos | `.kslab` (exclusivo de tritvm); no compatible con safetensors, GGUF ni transformers |
| Tamaño del repo | 16,7 GB |
| Modelo base | RecursiveSI/flint (74 GB en BF16) |
| Número de expertos | 12.032 (según calibración de escalas `expert_scales24.bin`) |
| Runtime | tritvm (librería `tritvm`, repo YuvaDevelop/tritvm) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40.000 millones de parámetros totales y 12.032 expertos, según se deduce del proceso de calibración descrito en la model card. No se dispone de información sobre el número de parámetros activos por token, la composición del dataset de entrenamiento original, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos no aparecen en la información proporcionada y corresponderían a la model card de RecursiveSI/flint, que no se ha facilitado.

La innovación de esta publicación es el pipeline de compresión: todas las matrices de pesos se empaquetan a unos 3,4 bits con GPTQ usando 8.192 tokens de texto y código como conjunto de calibración; después se recalibran las escalas de fila de las matrices densas y de los 12.032 expertos (archivo `expert_scales24.bin`). Se conservan el tokenizer, la plantilla de chat y la configuración originales. El archivo `usage23.json` registra la frecuencia de uso de cada experto durante la calibración, y tritvm lo emplea para decidir qué expertos residen en VRAM y cuáles en RAM, un esquema de offloading guiado por popularidad. El runtime requiere CPU x86-64 con AVX2 y AVX-VNNI y un compilador clang++ o g++; el autor solo validó el modelo completo en Windows 11.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Generación de código, según el tag `code` del repositorio y el uso documentado con OpenCode a 16k de contexto.
- Razonamiento de varios pasos en tareas de agente: el autor reporta 35 de 36 tareas superadas en su propio test de agente.
- Ejecución local en hardware de consumo mediante el runtime tritvm, con reparto de expertos entre VRAM y RAM.
- Capacidades multilingües: no disponibles (no se declaran idiomas en la información proporcionada).
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible; no se mencionan en la model card.

## Casos de uso

- Asistencia de código en local sin conexión: el modelo se integra con OpenCode a 16k de contexto y sostiene entre 11,1 y 11,8 tok/s de decodificación, suficiente para autocompletado y refactorización en un portátil con GPU de 8 GB, sin enviar código a servicios externos.
- Prototipado de agentes en estaciones de trabajo modestas: el reparto de expertos entre VRAM (4,66 GB) y RAM (8,65 GB) permite ejecutar un MoE de 40B en un equipo de 16 GB, útil para validar flujos de agente antes de escalar a hardware mayor.
- Evaluación de técnicas de cuantización extrema: investigadores que estudien el impacto de GPTQ a 3,4 bits sobre modelos MoE pueden usar la comparativa de perplejidad (17,59 frente a 22,82) y la coincidencia de token top-1 (76 %) como referencia reproducible.
- Desarrollo y pruebas del runtime tritvm: el paquete sirve como caso de prueba real para el formato `.kslab` y el planificador de offloading basado en `usage23.json`.
- Generación de texto por lotes en entornos con restricciones de memoria: con 16,7 GB de repo y un consumo combinado de unos 13,3 GB entre VRAM y RAM, encaja en portátiles de gama media-alta para tareas de resumen o extracción no críticas.
- Docencia y demostraciones de arquitecturas MoE: permite mostrar en un aula el comportamiento de un modelo con más de 12.000 expertos sin acceso a clústeres, aceptando la pérdida de calidad documentada.

## Benchmarks y rendimiento

El autor no ejecutó benchmarks públicos como SWE-bench o MMLU. Los únicos datos publicados son de perplejidad y de velocidad, medidos en un i7-12700H con 16 GB DDR4-3200, RTX 4060 Laptop de 8 GB, NVMe y Windows 11:

| Métrica | Original BF16 | Flint 40B TritVM |
|---|---|---|
| Perplejidad (8 ventanas de 256 tokens) | 17,59 | 22,82 |
| Coincidencia de token top-1 con BF16 | — | 76 % |
| Test de agente propio (36 tareas) | no disponible | 35 superadas |

| Métrica de velocidad | Valor |
|---|---|
| Decodificación, 64 tokens | 16,8 tok/s |
| Decodificación en chat | 17,6 a 18,6 tok/s |
| Decodificación con OpenCode a 16k de contexto | 11,1 a 11,8 tok/s |
| VRAM adicional | +4,66 GB |
| RAM adicional | +8,65 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,66 GB adicionales en el equipo de referencia; una GPU de 8 GB es suficiente según el autor.
- RAM: 8,65 GB adicionales; el autor indica que funciona en un portátil con 16 GB de RAM total.
- CPU: x86-64 con AVX2 y AVX-VNNI obligatorios (Intel 12.ª generación o AMD Zen 5 y posteriores); no funciona en CPUs anteriores.
- GPU recomendadas: RTX 4060 Laptop validada; no se documentan otras. Cualquier GPU NVIDIA con 8 GB o más debería encajar, pero no está verificado en la información disponible.
- Cabe en GPU de consumo: sí, en el escenario validado (portátil con GPU de 8 GB más offloading a RAM).
- Opciones de despliegue: exclusivamente tritvm (`tritvm serve`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: 16,8 tok/s en decodificación de 64 tokens y 11,1 a 11,8 tok/s con 16k de contexto, medidos en el hardware de referencia.
- Sistema operativo: el autor solo probó el modelo completo en Windows 11; otros sistemas no están verificados.

## Comparativa con modelos similares

No se dispone de datos de benchmarks públicos ni de especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. La comparación más directa es con el propio modelo original:

| Modelo | Parámetros | Tamaño en disco | Contexto | Licencia | Runtime | Calidad |
|---|---|---|---|---|---|---|
| Flint 40B TritVM (esta ficha) | 40B MoE | 16,7 GB | no disponible | Apache-2.0 | tritvm (exclusivo) | Perplejidad 22,82 |
| RecursiveSI/flint (original) | 40B MoE | 74 GB | no disponible | Apache-2.0 | transformers y otros | Perplejidad 17,59 |
| Alternativas de 40B cuantizadas a 4 bits en GGUF | ~40B | ~20-24 GB | según modelo | según modelo | llama.cpp, Ollama | no disponible |

La comparación con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad cuantificable: la perplejidad aumenta un 29,7 % (de 17,59 a 22,82) y solo el 76 % de los tokens top-1 coinciden con el modelo BF16; no debe esperarse el rendimiento de la model card original.
- Formato y runtime cerrados: los archivos `.kslab` solo cargan en tritvm; no hay interoperabilidad con el ecosistema estándar, lo que ata el despliegue a un proyecto pequeño y de un solo mantenedor.
- Requisito de CPU restrictivo: AVX-VNNI limita la ejecución a Intel de 12.ª generación o AMD Zen 5 en adelante; en hardware anterior el modelo no arranca.
- Validación limitada: el autor solo probó el modelo completo en Windows 11; no hay evidencia de funcionamiento en Linux o macOS.
- Sin benchmarks públicos: no se han ejecutado MMLU, SWE-bench ni HumanEval, por lo que las afirmaciones de capacidad se apoyan en un test propio de 36 tareas.
- Riesgo de alucinación: inherente a los modelos de lenguaje y probablemente agravado por la cuantización agresiva; no se documentan evaluaciones de factualidad.
- Sesgos: no documentados en la información proporcionada.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingüe es desconocido.
- Licencia: Apache-2.0 permite uso comercial, pero esta publicación no es una release oficial de RecursiveSI y el autor no ofrece garantías; conviene verificar la licencia del modelo base antes de producción.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día; no hay historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuvac/flint-40b-tritvm
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio del runtime tritvm: https://github.com/YuvaDevelop/tritvm
- Documentación de benchmarks: https://github.com/YuvaDevelop/tritvm/blob/main/docs/BENCHMARKS.md
- Documentación de arquitectura: https://github.com/YuvaDevelop/tritvm/blob/main/docs/ARCHITECTURE.md
