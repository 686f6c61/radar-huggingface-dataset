# yunfengwang/DeltaStitch-0.6B

## Resumen

DeltaStitch-0.6B es un checkpoint de investigación publicado por Yunfeng Wang, orientado a un experimento de inferencia de texto directamente en navegador. No es un modelo entrenado desde cero: parte del backbone de texto de Qwen3.5-0.8B (24 capas) y le incorpora cuatro bloques comprimidos derivados de la capa 17 a 20 (indexadas desde uno) del GGUF cuantizado AtomicChat/Qwen4-35B-A3B-Uncensored en formato AD-IQ2_XS. Esos bloques se transfieren a las capas 9 a 12 del backbone mediante calibración emparejada, análisis de correlación canónica regularizado (CCA) y ajustes lineales restringidos.

El resultado es un modelo de 599.911.810 parámetros distribuidos en 448 tensores, con vocabulario reindexado de 64.000 tokens, empaquetado en safetensors y consumido por MLX y por un runtime propio en WebAssembly y JavaScript. El repositorio ocupa 1,2 GB e incluye `cca.safetensors` (1.215.466.381 bytes), `tokenizer.json` y `config.json`.

Su relevancia es acotada y experimental: demuestra un mecanismo de transferencia entre modelos de escalas muy distintas y un pipeline de ejecución en cliente, pero no está planteado como un modelo de producción. La model card lo restringe a investigación y comparaciones controladas, y advierte de que un loader estándar de Qwen en Transformers no ejecuta las rutas adicionales de atención y expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5-0.8B de 24 capas con rutas adicionales de atención y expertos (arquitectura personalizada, tags: mixture-of-experts, experimental, custom-architecture) |
| Parametros totales | 599.911.810 (448 tensores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No se distribuyen cuantizaciones propias; los bloques transferidos provienen de un GGUF AD-IQ2_XS del modelo donante |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`cca.safetensors`), más `tokenizer.json` y `config.json`; librería declarada: MLX |

## Arquitectura y entrenamiento

El diseño combina dos modelos preentrenados. El backbone es el modelo de texto de Qwen3.5-0.8B, con 24 capas y vocabulario reindexado a 64.000 tokens. Sobre él se injertan cuatro bloques comprimidos extraídos de las capas 17, 18, 19 y 20 del GGUF `AtomicChat/Qwen4-35B-A3B-Uncensored` (cuantización AD-IQ2_XS, indexado desde uno), que se escriben en las capas 9, 10, 11 y 12 del backbone. El autor indica que el traspaso se realizó con calibración emparejada, CCA regularizado y ajustes lineales con restricciones, y que ambos modelos base estaban preentrenados, por lo que no hay una fase de entrenamiento desde cero documentada.

El runtime es específico: el config JSON describe únicamente el backbone de texto, y el autor advierte de que un loader estándar de Qwen en Transformers no ejecutará las rutas adicionales de atención y expertos. En el navegador se usa Transformers.js para la tokenización y un forward pass propio en WebAssembly y JavaScript. No se necesita profesor en tiempo de ejecución. No se documenta número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO; la model card tampoco detalla mecanismos como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en chino e inglés, el único alcance declarado por el autor.
- Ejecución nativa en MLX y en navegador mediante WebAssembly y JavaScript.
- Tokenización con Transformers.js sobre el vocabulario reducido de 64.000 tokens incluido en el repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (visión, audio): no disponibles; el autor lo describe explícitamente como text-only.
- Modo de razonamiento o etiquetas think: no disponible.
- Capacidad multilingüe más allá de zh y en: no declarada.

## Casos de uso

- Investigación sobre transferencia entre modelos: el checkpoint permite reproducir y evaluar el método de calibración emparejada con CCA y ajustes lineales restringidos, comparando el resultado con el backbone sin modificar.
- Experimentos de inferencia en cliente: sirve para prototipar un forward pass en WebAssembly y JavaScript con el runtime del autor, sin enviar datos a un servidor.
- Comparativas controladas con modelos ligeros de 0,6–0,8 mil millones de parámetros: útil como referencia académica en pruebas pequeñas y acotadas.
- Estudio de destilación y compresión de conocimiento: los cuatro bloques derivados de un GGUF de 2 bits constituyen un caso de estudio sobre cuánta información del donante sobrevive al traspaso.
- Validación de vocabularios reducidos: el repositorio incluye tokenizer y config coherentes con los 64.000 tokens, lo que permite medir el impacto de la reindexación frente al vocabulario original.
- Educación y demos técnicas: el autor ofrece una demo en navegador para ilustrar cómo se ejecuta un transformer con rutas personalizadas del lado del cliente.
- Atención al cliente, generación de código en producción o pipelines de CI/CD: no recomendable, ya que el modelo no ha pasado evaluación de seguridad de producción y su autor lo restringe a investigación.

## Benchmarks y rendimiento

El autor reporta una única evaluación interna: en 96 prompts abiertos, redactados en el momento del lanzamiento y corregidos por un único evaluador de IA a ciegas, 17 obtuvieron puntuación completa con este checkpoint, frente a 23 con el backbone de vocabulario reducido sin modificar y 70 con el profesor cuantizado local. El autor aclara que es un test reducido del runtime nativo en MLX y que la computación en navegador usa aritmética distinta y puede divergir. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Evaluación | DeltaStitch-0.6B | Backbone reducido | Profesor cuantizado |
|---|---|---|---|
| Crédito completo, 96 prompts (evaluador IA a ciegas, según el autor) | 17 | 23 | 70 |

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,2 GB; con 599,9 millones de parámetros, un checkpoint en bfloat16 rondaría 1,2 GB y en 8 bits aproximadamente 0,6 GB. El autor no publica cifras de memoria pico.
- GPU recomendadas: no documentadas. Por tamaño cabe en GPUs de consumo, aunque no hay datos de rendimiento en NVIDIA ni Apple Silicon publicados.
- Compatibilidad con MLX: el autor indica que el runtime nativo probado es MLX, por lo que el camino mejor soportado es Apple Silicon.
- Opciones de despliegue: el README no menciona vLLM, llama.cpp, Ollama ni TGI; el repo solo declara MLX y el runtime WebAssembly y JavaScript del navegador. Un loader estándar de Qwen en Transformers no ejecuta las rutas adicionales.
- Latencia y throughput: no disponibles. El autor advierte que la aritmética del navegador difiere de la de MLX y puede divergir en resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeltaStitch-0.6B (yunfengwang) | 599.911.810 | no disponible | Apache 2.0 | Hugging Face, repo de 1,2 GB, librería MLX |
| Qwen3.5-0.8B | no disponible en la información | no disponible | no disponible en la información | Hugging Face, usado como backbone |
| AtomicChat Qwen4-35B-A3B-Uncensored GGUF | no disponible en la información | no disponible | no disponible en la información | GGUF AD-IQ2_XS, usado como donante de bloques |

El resto de comparaciones con modelos de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor indica que el modelo puede inventar hechos, repetirse y generar contenido ofensivo o inseguro. No ha pasado una evaluación de seguridad de producción.
- El propio README pide usarlo solo para investigación y comparaciones controladas, y no apoyarse en él para decisiones con consecuencias. Es un derivado independiente, no una versión oficial de Qwen ni de AtomicChat.
- En la prueba interna del autor, el resultado es peor que el del backbone de vocabulario reducido sin modificar (17 frente a 23 de 96), lo que sugiere que los bloques transferidos no mejoran de forma general.
- Requiere un runtime específico: el config JSON describe solo el backbone de texto, y un loader estándar de Qwen en Transformers no ejecutará las rutas adicionales de atención y expertos.
- La computación en navegador usa aritmética distinta a la de MLX y puede divergir en las salidas.
- Cobertura lingüística limitada a chino e inglés, según los tags del repositorio.
- El repositorio tiene 2 descargas y 0 likes, y se publicó y actualizó el mismo día: es un checkpoint recién lanzado, sin validación de terceros documentada.
- La demo en navegador podía no estar aún desplegada en el momento del lanzamiento inicial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yunfengwang/DeltaStitch-0.6B
- Demo en navegador: https://deltastitch-emvyvc6wqp1.qoder.zone/
- Perfil del autor: https://github.com/vra/
- Modelo base del backbone: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo donante (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/15a106ab34b68be0f4198355b9292c4d92fa9a3b
- Archivos citados en la model card: `NOTICE` y `LICENSE` del repositorio, `cca.safetensors`, `tokenizer.json`, `config.json`
