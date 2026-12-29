# tjamescouch/bigbabytalk-webgpu

## Resumen

`bigbabytalk-webgpu` es un conjunto de checkpoints en formato `.npz` (FP16/F32) que acompaña a la herramienta de navegador `bigbabytalk`, un banco de pruebas WebGPU sin backend propio orientado a la inferencia de modelos Transformer en el navegador. Lo publica el autor tjamescouch y está pensado como material auxiliar del modelo `tjamescouch/kindera-lily-84m`, junto con vocabularios de fusiones BPE a nivel de byte (`bpe.json`).

El modelo se entrenó a partir de especificaciones declarativas de Selection Calculus (`.sel`) mediante la herramienta `sel2metal`, y se validó frente a una implementación de referencia independiente en NumPy con precisión `float64`, midiendo la pérdida en `nats/char` con normalización exacta de caracteres. La temática de entrenamiento se asocia a TinyStories, por lo que el objetivo es generar texto narrativo sencillo en inglés.

Su relevancia es experimental: se trata de un artefacto de verificación reproducible (especificación declarativa, compilación a Metal/WebGPU y árbitro numérico independiente) más que de un modelo listo para producción. El repositorio ocupa 0,3 GB, no registra descargas ni valoraciones y no dispone de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según etiquetas de la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 y F32 (checkpoints `.npz`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy); vocabulario de fusiones BPE en `bpe.json` |
| Tamano del repositorio | 0,3 GB |
| Tokenizador | BPE a nivel de byte con vocabulario de fusiones propio |

## Arquitectura y entrenamiento

La model card describe un Transformer entrenado a partir de especificaciones Selection Calculus (`.sel`) sin modificar, en concreto `src/models/bpe.sel` y los modelos de diálogo `r2_08`. La cadena de herramientas es `sel2metal`, que compila dichas especificaciones hacia ejecución en Metal (y, en el caso de este paquete, hacia el banco de pruebas WebGPU `bigbabytalk`). Los checkpoints se publican en FP16 y F32 como archivos `.npz`, acompañados de los vocabularios de fusiones BPE (`bpe.json`).

La verificación se realizó contra un árbitro independiente en NumPy con precisión `float64`, comparando métricas de pérdida en `nats/char` con normalización exacta de caracteres. Los tags asocian el entrenamiento al corpus TinyStories. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset, la longitud de contexto ni si se aplicaron etapas de RLHF o DPO. Tampoco se indican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés orientada a narrativa sencilla (estilo TinyStories).
- Tokenización BPE a nivel de byte con vocabulario de fusiones propio (`bpe.json`).
- Ejecución de inferencia en navegador mediante WebGPU a través de `bigbabytalk`.
- Ejecución nativa en Metal mediante `sel2metal`.
- Verificación numérica reproducible frente a un árbitro `float64` en NumPy.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés.
- Modo de razonamiento (etiquetas think): no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Validación reproducible de entrenamiento: usar los checkpoints `.npz` para comprobar que la implementación en WebGPU/Metal produce la misma pérdida en `nats/char` que el árbitro en NumPy `float64`, como test de regresión numérica.
- Pruebas de inferencia en navegador: desplegar `bigbabytalk` con estos checkpoints para evaluar el rendimiento de WebGPU en equipos cliente sin backend servidor.
- Prototipado de interfaces de escritura asistida para relatos cortos en inglés, aprovechando el dominio de entrenamiento estilo TinyStories.
- Educación y demostraciones: ilustrar el ciclo completo especificación `.sel` → compilación → checkpoint → verificación numérica en cursos o talleres de sistemas de ML.
- Investigación sobre lenguajes de especificación de modelos: comparar el enfoque declarativo de Selection Calculus con implementaciones manuales en PyTorch.
- Evaluación de tokenizadores BPE a nivel de byte: reutilizar `bpe.json` para experimentos de segmentación y análisis de vocabulario en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica mencionada es la pérdida en `nats/char` con normalización exacta de caracteres frente a un árbitro `float64`, pero no se aportan valores numéricos.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 0,3 GB en FP16/F32, lo que sugiere que el checkpoint cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponible. El objetivo declarado es WebGPU en navegador y Metal en Apple, por lo que cualquier GPU con soporte WebGPU (integrada o dedicada) es candidata.
- Compatibilidad con GPU consumer: previsiblemente sí, dado el tamaño de 0,3 GB del repositorio, aunque no se especifica el modelo concreto.
- Opciones de despliegue: `bigbabytalk` (WebGPU en navegador), `sel2metal` (Metal), y carga directa de `.npz` en NumPy como árbitro de referencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tjamescouch/bigbabytalk-webgpu | no disponible | no disponible | sin benchmarks publicados | MIT | Hugging Face, 0 descargas |
| tjamescouch/kindera-lily-84m | 84M (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| TinyStories (referencia de dominio) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el entrenamiento en inglés y en dominio TinyStories implica un vocabulario y registro muy restringidos.
- Riesgo de alucinación: alto en dominios ajenos a narrativa infantil sencilla, dado el dominio de entrenamiento.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no especificada.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero el modelo es un artefacto experimental de verificación, sin garantías de calidad.
- El repositorio no registra descargas ni valoraciones y no incluye pipeline declarado en Hugging Face; no hay evidencia de uso en producción.
- Formato de pesos `.npz` en lugar de safetensors o GGUF: requiere conversión para herramientas estándar como vLLM, llama.cpp u Ollama.
- No se documentan datos de entrenamiento, composición del dataset ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/tjamescouch/bigbabytalk-webgpu
- Modelo asociado: https://huggingface.co/tjamescouch/kindera-lily-84m
- Repositorio `bigbabytalk`: https://github.com/tjamescouch/bigbabytalk
- Demo WebGPU: https://tjamescouch.github.io/bigbabytalk/
- Herramienta `sel2metal`: https://github.com/tjamescouch/sel2metal
