# thefinalboss/Base9-Mini

## Resumen

Base9-Mini es un artefacto de investigación publicado por el usuario thefinalboss en Hugging Face, derivado de microsoft/Phi-4-mini-instruct mediante una cuantización experimental en base 9 (denominada B9_0, 3,375 bits por peso) con la excepción de la matriz de embeddings compartida con la cabeza de salida, que se mantiene en Q8_0. El resultado es un fichero GGUF de 2,02 GB (2.021.013.600 bytes) con 3.836.021.856 parámetros, pensado para ejecutarse con un fork de llama.cpp que implementa decodificación en base 9. El modelo no se ha reentrenado: el híbrido es un empalme byte a byte de dos cuantizaciones.

La relevancia del proyecto es metodológica más que práctica. El autor documenta que la cuantización pura en base 9 destruye por completo la capacidad de generar lenguaje en Phi-4-mini (el modelo degenera en repeticiones del tipo "211717 bScOScO…"), y que el daño se concentra en un único tensor, la cabeza de embeddings compartida. Restaurar solo ese tensor a 8 bits devuelve la capacidad de hablar. Esta observación sobre la sensibilidad de la cabeza de salida a cuantizaciones extremas es el hallazgo central.

El modelo conserva la plantilla de chat nativa de Phi-4 y atribuye correctamente su modelo base. Está etiquetado para inglés y francés, con licencia MIT, y se distribuye como artefacto de investigación con velocidades de decodificación muy bajas en CPU (0,2-0,5 tok/s en un equipo de 4 núcleos). No es un motor de inferencia de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-4-mini-instruct), con cuantización base 9 en el fork de llama.cpp |
| Parámetros totales | 3.836.021.856 (según model card); el campo safetensors del repo indica 9.842.688, discrepancia no aclarada |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Phi-4-mini, sin confirmar) |
| Tipos de cuantización | B9_0 (base 9, 3,375 bits por peso) en 128 tensores; Q8_0 en `token_embd.weight`; 67 tensores en F32; media de 4,20 bits por peso |
| Idiomas soportados | inglés, francés |
| Licencia | MIT |
| Formato de pesos | GGUF (dividido en 8 partes de 256 MiB con MANIFEST.json y SHA-256 por parte) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Phi-4-mini-instruct de Microsoft, un transformer decoder-only con embeddings y cabeza de salida compartidos (`token_embd.weight`). Sobre esa base, el autor aplica una cuantización post-entrenamiento en base 9: cada peso se representa como dígitos en base 9 (0-8), empaquetados 20 dígitos por palabra de 64 bits, lo que da 3,375 bits por peso. No hay entrenamiento ni ajuste fino del esqueleto; el híbrido se obtiene sustituyendo un único tensor (la cabeza compartida) por su versión Q8_0 del modelo original.

El proceso de descubrimiento se describe como empírico: el autor fue sustituyendo familias de pesos una a una hasta aislar que el fallo de generación se concentraba en la cabeza de embeddings. La decodificación en base 9 se implementa en un fork propio de llama.cpp con una ruta escalar, lo que explica la lentitud. Además, el autor publica un adaptador de bucle de identidad (`Base9-Mini-loop-identity.gguf`, 39 MB) entrenado con el esqueleto congelado, que solo funciona bajo el runtime de bucle en PyTorch y que enseña al modelo a identificarse como Base9-Mini. El adaptador no modifica el esqueleto: eliminarlo devuelve el híbrido bit a bit.

## Capacidades

- Generación de texto en inglés y francés, con plantilla de chat nativa de Phi-4.
- Razonamiento aritmético sencillo verificado: 17 + 25 = 42 y 60 km en 45 min = 80 km/h en generación greedy con `-n 128`.
- Generación de código Python funcional, verificado ejecutando el código: Fibonacci F(10) = 55, inversión de la cadena 'hello' a 'olleh' y suma de pares en [1..6] = 12, tanto en greedy como con temperatura 0,7 y semilla 42.
- Razonamiento paso a paso mediante el envoltorio de instrucciones de Phi-4.
- Identidad propia solo con el adaptador de bucle activo: responde "Base9-Mini" en chat plano en francés e inglés, y en inglés bajo el envoltorio de instrucciones; falla en francés bajo ese envoltorio.
- Sin soporte documentado de tool calling, function calling, agentes multi-paso, visión ni audio.
- Sin modo thinking explícito más allá del razonamiento paso a paso heredado.

## Casos de uso

- Investigación sobre cuantización extrema: el modelo sirve como caso de estudio reproducible de cómo la sensibilidad a la cuantización se concentra en tensores concretos; el autor documenta el método de sustitución por familias de pesos.
- Docencia sobre formatos numéricos y empaquetado de bits: el esquema B9_0 (20 dígitos base 9 por palabra de 64 bits, 3,375 bits por peso) es un ejemplo tangible para explicar trade-offs entre precisión y tamaño.
- Validación de forks de llama.cpp: permite probar la ruta de decodificación escalar en base 9 y comparar su comportamiento con la ruta estándar en binario.
- Pruebas de regresión de generación de código: los casos de Fibonacci, inversión de cadenas y suma de pares con extracción y ejecución del código son un conjunto mínimo verificable para pipelines de evaluación.
- Experimentos de identidad y adaptadores: el adaptador de bucle de 39 MB permite estudiar cómo un adaptador pequeño enseña identidad sin tocar el esqueleto, y su dependencia de omega (ω) en la estabilidad de la generación.
- Reproducibilidad de artefactos: el repo incluye SHA-256 del fichero completo, hashes por parte y comandos de ejecución, útil para prácticas de verificación de artefactos en investigación.
- Evaluación de robustez en CPU: con 0,2-0,5 tok/s en 4 núcleos, sirve para medir latencia de rutas escalares sin GPU.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son pruebas de generación libre registradas y reproducibles:

| Prueba | Protocolo | Resultado |
|---|---|---|
| 17 + 25 y 60 km en 45 min | greedy, `-n 128`, plantilla nativa Phi-4, fork `llama-completion` | 42 correcto y 80 km/h correcto |
| Fibonacci F(10) | temp 0,7 semilla 42 y greedy, `-n 512` | código ejecuta e imprime 55 correcto (ambas pasadas) |
| Invertir 'hello' | temp 0,7 semilla 42 y greedy, `-n 512` | código ejecuta e imprime 'olleh' correcto (ambas pasadas) |
| Suma de pares en [1..6] | temp 0,7 semilla 42 y greedy, `-n 512` | código ejecuta e imprime 12 correcto (ambas pasadas) |
| Identidad "Qui es-tu ?" / "Who are you?" | greedy, adaptador de bucle activo, chat plano | responde Base9-Mini: FR 18 tokens con EOS; EN 28 tokens con EOS |
| Canónico con adaptador (ω0.0) | greedy, adaptador activo | 42 correcto y 80 correcto |
| Canónico con adaptador (ω0.3) | greedy, adaptador activo | 42 correcto, 80 incorrecto (bucle de repetición en la división) |
| Fibonacci con adaptador (ω0.3) | greedy, adaptador activo, código extraído y ejecutado | código correcto, imprime 55, sin EOS (cola repetida) |
| Fibonacci con adaptador (ω0.0) | greedy, adaptador activo, código extraído | código incorrecto (`fibonacci(n-1) + fibonacci(n-1)` da 512), sin EOS |

No se han publicado resultados de benchmarks estándar en la información disponible. El autor declara explícitamente que no ofrece perplejidad como prueba de calidad, porque la midió tres veces mientras la generación seguía muerta.

## Requisitos de hardware

- VRAM estimada: no aplica para la ruta documentada; el modelo corre en CPU. El fichero GGUF ocupa 2,02 GB en disco; con overhead de runtime, unos 2,5 GB de disco libres según el quickstart.
- GPU recomendadas: no disponibles; el autor indica que no se necesita GPU.
- Cabe en GPU de consumo por tamaño (2 GB), pero el fork documentado usa una ruta escalar de CPU; no hay datos de aceleración GPU para base 9.
- Despliegue: fork propio de llama.cpp (`llama-completion`), con `cmake` ≥ 3.14, compilador C/C++, git y curl. El adaptador de identidad requiere el runtime de bucle en PyTorch.
- Latencia y throughput: aproximadamente 0,2-0,5 tok/s en un equipo de escritorio de 4 núcleos. El autor lo califica de artefacto de investigación, no de motor de inferencia rápido.
- Descarga: el modelo se reparte en 8 partes de 256 MiB con `parts/MANIFEST.json` y hashes SHA-256 por parte; el SHA-256 del fichero completo es `b80d81ddd0b6d0dd0b014956fb01a04b4b744f79076b4722647cc94fe3d31c55`.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Base9-Mini | 3.836.021.856 | B9_0 + Q8_0 en cabeza (4,20 bits/peso) | 2,02 GB | no disponible | MIT | GGUF en HF, fork de llama.cpp |
| microsoft/Phi-4-mini-instruct | no disponible en la información | binaria estándar (Q4, Q8, etc.) | depende de la cuantización | no disponible en la información | MIT | safetensors y GGUF en HF |
| Phi-4-mini cuantizado a Q4_K_M (referencia genérica) | mismo que el base | 4 bits binarios | aproximadamente 2,3 GB | heredado del base | MIT | llama.cpp, Ollama, vLLM |

La comparación directa con otras cuantizaciones de 4 bits es la más pertinente: Base9-Mini ocupa un espacio similar a un Q4_K_M de Phi-4-mini, pero con una ruta de decodificación no estándar y mucho más lenta, y con un rendimiento verificado solo en pruebas de generación libre. No hay datos de benchmarks que permitan afirmar equivalencia de calidad con cuantizaciones binarias convencionales.

## Limitaciones y advertencias

- La cuantización pura en base 9 no genera lenguaje: degenera en repeticiones sin respuesta. El híbrido con cabeza Q8_0 es el único modelo funcional del repo.
- El autor registra un comentario incorrecto en una ejecución con temperatura 0,7: el modelo escribió "This will print 6" sobre código que imprimía 12. El código era correcto; la prosa no. Hay que verificar el código, no el texto.
- No se reclama perplejidad como métrica de calidad; la perplejidad se midió tres veces mientras la generación seguía sin funcionar.
- La identidad "Base9-Mini" requiere el adaptador de bucle y es parcial: falla en francés bajo el envoltorio de instrucciones y desestabiliza la generación larga de forma dependiente de omega. A ω0.3 se pierde el 80 canónico por bucle de repetición; a ω0.0 el código de Fibonacci sale mal. Regla del autor: el fichero sin adaptador es el hablante fiable (7/7); el adaptador es para identidad, no para razonamiento.
- Rendimiento muy bajo en CPU (0,2-0,5 tok/s), lo que descarta uso interactivo o de producción.
- Idiomas limitados a inglés y francés; no hay evaluación en castellano.
- Licencia MIT, que permite uso comercial, pero el estado experimental y la falta de benchmarks desaconsejan cualquier despliegue en producción.
- Discrepancia de datos: el campo de parámetros safetensors del repo indica 9.842.688, mientras la model card declara 3.836.021.856; conviene verificar antes de cualquier uso.
- Alucinación esperable por herencia de Phi-4-mini y agravada por la cuantización extrema; sin evaluación de sesgos publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thefinalboss/Base9-Mini
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios del fork o demos adicionales.
