# the-dev-kumar/slab-9.7b

## Resumen

slab-9.7b es un modelo de lenguaje pretrained de tipo texto, desarrollado por TheOrionic (publicado en Hugging Face bajo el usuario the-dev-kumar). Se trata de un modelo de investigación con una arquitectura poco convencional: un backbone transformer compacto de 1,29B de parámetros combinado con una "memoria entrenada" de 8,46B de parámetros que sustituye el bloque feed-forward en dos de sus capas. En cada token, un router selecciona 4 slabs (tablas de 4.096 filas de claves y valores entrenadas) y el token atiende sobre sus filas. No es un modelo de chat, sino un modelo de completado de texto.

El modelo tiene 26 capas, anchura 2.048 y 16 cabezas de atención, con una ventana de contexto de 4.096 tokens. Fue entrenado con 399B de tokens procedentes de código, inglés, matemáticas y texto índico de datasets públicos, y su entrenamiento se detuvo aproximadamente a la mitad de la longitud planificada. Es relevante ahora como ejemplo de exploración de arquitecturas alternativas de memoria paramétrica en lugar de escalar únicamente el backbone, y por su soporte de JAX/Flax con un motor de inferencia propio (mpengine) escrito en Rust.

La licencia es Apache 2.0 y los idiomas declarados son inglés e hindi. El repositorio ocupa 22,1 GB y los pesos se distribuyen en tres ficheros msgpack con parámetros Flax.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone compacto y memoria entrenada (slabs) en dos capas; router que selecciona 4 slabs por token |
| Parametros totales | 9,75B (1,29B backbone + 8,46B memoria) |
| Parametros activos | No disponible (no es MoE clasico; el router selecciona slabs por token) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | q8 en el conversor de mpengine; no se documentan otras |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Flax parameters en msgpack (3 ficheros, 22 GB); tokenizer.json (BPE byte-level de 65.536 tokens) |

## Arquitectura y entrenamiento

El modelo combina un backbone transformer de 26 capas con anchura 2.048 y 16 cabezas de atención (1,29B de parámetros) con una memoria entrenada de 8,46B de parámetros distribuida en dos capas (capas 9 y 17), con un total de 7.168 slabs. Cada slab es una tabla de 4.096 filas de claves y valores entrenadas; para cada token, un router elige 4 slabs y el token atiende sobre sus filas. La memoria no almacena texto: sus filas son parámetros entrenados. Esta sustitución del bloque feed-forward por memoria enrutada es la innovación técnica principal.

El entrenamiento utilizó 399B de tokens de código, inglés, matemáticas y texto índico de datasets públicos. Se eliminaron documentos que declaraban una identidad de modelo o que solapaban con benchmarks conocidos de código y matemáticas. La pérdida held-out fue de 1,329 en el paso 94.156; los pesos publicados corresponden al paso 95.130. El entrenamiento se detuvo aproximadamente a la mitad de la longitud planificada. No se documenta RLHF, DPO ni ajuste de instrucciones: es un modelo pretrained de completado. El modelo no es compatible con Transformers; requiere el motor mpengine (Rust) y se entrenó/soporta en JAX/Flax, con soporte de Cloud TPUs de Google TRC.

## Capacidades

- Generación de texto y completado de documentos (modelo pretrained, no chat).
- Sesgo hacia código y matemáticas por la composición del dataset de entrenamiento.
- Capacidades multilingües limitadas a inglés e hindi; el texto índico está presente en el entrenamiento.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No es multimodal: solo texto.
- No hay ajuste de instrucciones, por lo que no se comporta como asistente conversacional.

## Casos de uso

- Completado de código en editores: al estar entrenado con una mezcla con mucho código, puede usarse para autocompletar fragmentos en pipelines de desarrollo, siempre que se integre vía mpengine y se asuma que no es un modelo de instrucciones.
- Investigación en arquitecturas de memoria paramétrica: sirve como referencia reproducible para estudiar el enrutado de slabs y comparar con transformers densos de tamaño similar.
- Experimentación académica con JAX/Flax: los pesos en formato Flax permiten reutilizar el modelo en flujos de investigación sobre memoria entrenada y atención sobre tablas.
- Completado de texto en inglés e hindi: aplicaciones de generación de texto en esos dos idiomas, con contexto de 4.096 tokens, en escenarios donde no se requiere seguimiento de instrucciones.
- Generación de documentación técnica y fragmentos descriptivos: el sesgo a código y matemáticas facilita completar explicaciones técnicas en inglés.
- Banchmarking interno de motores de inferencia: el modelo permite evaluar el rendimiento de mpengine con cuantización q8 y comparar latencias con otras implementaciones.
- Exploración de lectura parcial de slabs (`--slab-rows 32`): útil para estudiar el compromiso entre coste de memoria y calidad, aunque los pesos no se entrenaron para ello.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ejecutó ningún benchmark sobre este modelo y que los pesos no se han probado en mpengine. El único dato de rendimiento es la pérdida held-out de 1,329 en el paso 94.156.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 9,75B de parámetros, en q8 el peso ronda los 10 GB, y en precisión completa (Flax, ~2 bytes/param) alrededor de 20 GB, más overhead de activaciones y slabs.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs de 24 GB (RTX 4090, A10G) en cuantización q8, y en A100/H100 con margen amplio para precisión completa.
- Cabe en GPU consumer: probablemente sí en RTX 4090 (24 GB) con q8, aunque no está verificado por el autor.
- Opciones de despliegue: mpengine (Rust, con `mpe convert` y `mpe generate`); no es compatible con Transformers, por lo que vLLM, TGI, llama.cpp u Ollama no están soportados de forma nativa.
- Latencia y throughput estimados: no disponibles. El autor no ha ejecutado los pesos en mpengine.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| slab-9.7b | 9,75B (1,29B backbone + 8,46B memoria) | 4.096 | Apache 2.0 | Hugging Face (msgpack/Flax), motor mpengine |
| Alternativas densas de ~9-10B | ~9-10B | 4.096-8.192 | Variable (Apache/MIT/otros) | Transformers, GGUF, vLLM, llama.cpp |
| MoE de ~9-10B totales | ~9-10B totales, activos menores | Variable | Variable | Transformers, vLLM |

No se dispone de modelos comparables concretos en la información proporcionada; la comparativa se limita a categorías genéricas. No disponible para una comparación numérica detallada.

## Limitaciones y advertencias

- Modelo pretrained sin ajuste de instrucciones: no es un chat model y no sigue instrucciones de forma fiable.
- Sin entrenamiento ni evaluación de seguridad: las salidas pueden ser incorrectas, inseguras u ofensivas.
- Entrenamiento detenido a la mitad de la longitud planificada y con una sola ejecución y una sola semilla; conjuntos de test pequeños.
- No se ha ejecutado ningún benchmark ni se han probado los pesos en mpengine, por lo que el rendimiento real es desconocido.
- La lectura parcial de slabs (`--slab-rows 32`) no fue contemplada en el entrenamiento y su pérdida no se ha medido.
- Idiomas limitados a inglés e hindi; el comportamiento en castellano no está documentado.
- Contexto de 4.096 tokens, inferior al de modelos actuales de su tamaño.
- Dependencia de un motor propio (mpengine) y formato msgpack/Flax, lo que reduce la portabilidad frente a GGUF o safetensors.
- Los datos de entrenamiento provienen de datasets públicos; el usuario debe verificar que sus términos encajan con su uso.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías ni evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/the-dev-kumar/slab-9.7b
- Motor mpengine: https://github.com/theorionic/mpengine
- Repositorio del autor (TheOrionic): https://github.com/theorionic
