# puranikyashaswinsharma/qwen4-35b-a3b-ferrotensor-q4

## Resumen

Qwen4-35B-A3B en cuantización de 4 bits para Ferrotensor es una conversión del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario puranikyashaswinsharma. Se distribuye como un único archivo GGUF de 32,3 GB y está pensada para ejecutarse con Ferrotensor, un motor de inferencia en Rust con soporte para Metal y Vulkan que aplica carga selectiva de expertos desde SSD para reducir los requisitos de memoria.

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token. Cada capa contiene 256 expertos y cada token utiliza 8 de ellos, lo que permite mantener solo una parte en memoria y leer el resto del almacenamiento cuando se necesita. Con esta estrategia, la ficha del autor indica que el modelo funciona en equipos con 8 GB de memoria.

Su relevancia radica en que demuestra inferencia de un MoE de 35B en hardware de consumo, con velocidades de entre 3,8 y 4,1 tokens por segundo en un Apple M2 MacBook Air de 8 GB y de 1,2 a 9,4 tokens por segundo en una NVIDIA L4 bajo Linux. La calidad se mantiene en matemáticas, código y conocimiento, pero el autor advierte de un deterioro claro en llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | 3B por token (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (Q4), con modo rápido opcional en Ferrotensor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 32,3 GB, extensión .ft.gguf) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos. Según la model card, cada capa dispone de 256 expertos y cada token activa 8. Esta conversión no modifica la arquitectura: aplica una cuantización de 4 bits y la empaqueta en un único archivo GGUF para el motor Ferrotensor.

El motor Ferrotensor implementa carga selectiva de expertos: mantiene un número configurable de expertos por capa en memoria (`--expert-slots`) y lee del SSD los restantes cuando son necesarios. El modo rápido (`--fast`) omite parte de los expertos menos relevantes y aplica decodificación especulativa, escribiendo varios tokens por paso cuando las predicciones son correctas. Según el autor, en modo rápido el modelo eligió el mismo siguiente token que en modo normal en el 91 % de las posiciones sobre 1.850 tokens, con un 98 % en matemáticas, un 95 % en código y un 85 % en explicaciones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto en inglés.
- Razonamiento, matemáticas y conocimiento general, con calidad comparable al modelo original según el autor.
- Generación de código, con calidad comparable al modelo original según el autor.
- Llamadas a herramientas (tool calling): el autor señala un rendimiento claramente peor que el modelo original.
- Modo rápido con decodificación especulativa y omisión selectiva de expertos.
- Servidor compatible con la API de chat completions de OpenAI mediante `ferrotensor serve`.
- Soporte de conversaciones multi-turno en el chat interactivo (`/reset` para reiniciar).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia local de un MoE de 35B en un portátil con 8 GB de memoria: el modelo permite ejecutar un modelo de gran tamaño en un Apple M2 MacBook Air mediante carga selectiva de expertos desde SSD, a unas 4 tokens por segundo en modo normal.
- Servidor local compatible con OpenAI: `ferrotensor serve` expone un endpoint en `http://127.0.0.1:8790/v1` con el nombre de modelo `qwen4-35b-a3b`, útil para integrar el modelo en aplicaciones locales que ya hablan el protocolo de chat completions.
- Asistencia en matemáticas y código en entornos sin GPU de gran memoria: el modo normal mantiene una calidad cercana al original en estas tareas, lo que permite usarlo para resolución de problemas y generación de código en equipos modestos.
- Prototipado y experimentación con arquitecturas MoE: el proyecto Ferrotensor y esta conversión sirven para evaluar estrategias de offloading de expertos y decodificación especulativa sobre hardware de consumo.
- Despliegue en servidores con GPU de gama profesional: en una NVIDIA L4 de 24 GB bajo Linux con Vulkan, el modelo ocupa entre 2,5 y 2,7 GB de VRAM y alcanza entre 1,2 y 9,4 tokens por segundo, adecuado para pruebas de concepto en infraestructura existente.
- Evaluación de compromisos precisión-velocidad: el modo rápido permite medir el impacto de la omisión de expertos y la decodificación especulativa frente al modo normal en tareas de matemáticas, código y explicaciones.
- Generación de texto en inglés en flujos por lotes de baja concurrencia: el servidor atiende una petición cada vez, por lo que encaja en cargas de trabajo secuenciales de un solo usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta únicamente mediciones de velocidad y una estimación de coincidencia de tokens del modo rápido frente al modo normal:

| Maquina | Configuracion | Tokens por segundo |
|---|---|---|
| Apple M2 MacBook Air, 8 GB | chat normal, release 0.7.5 | 3,8 a 4,1 |
| Apple M2 MacBook Air, 8 GB | modo rápido, dos ejecuciones | 11,7 a 25,6 |
| Apple M2 MacBook Air, 8 GB | modo rápido, respuesta de 1.024 tokens | 24,4 y 23,0 |
| NVIDIA L4 (24 GB), Linux, Vulkan | chat normal, dos máquinas | 1,2 a 9,4 |

Coincidencia del modo rápido con el modo normal sobre 1.850 tokens: 91 % global, 98 % en matemáticas, 95 % en código y 85 % en explicaciones.

## Requisitos de hardware

- Memoria: 8 GB de RAM como mínimo según el autor; en Mac el chat ocupa unos 2,6 GB y el modo rápido unos 4,9 GB. Con `--expert-slots 32` el programa consume 4,1 GB.
- VRAM en GPU discreta: entre 2,5 y 2,7 GB en una NVIDIA L4 de 24 GB.
- Almacenamiento: 35 GB libres en un SSD rápido.
- Plataformas: Mac con Apple silicon (Metal) o PC Linux x86_64 con GPU y driver Vulkan (glibc 2.28 o superior).
- GPU recomendadas: NVIDIA L4 es la única GPU medida; el autor indica que las tarjetas de escritorio y portátiles no se han medido.
- Cabe en hardware de consumo: sí, en un Apple M2 MacBook Air de 8 GB. No hay datos para GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: Ferrotensor CLI (chat y servidor compatible con OpenAI), binarios precompilados para macOS aarch64 y Linux x86_64, o compilación con `cargo install ferrotensor-cli --version 0.7.5` con Rust 1.88 o superior. El modo rápido requiere compilar la rama `develop`.
- Latencia: en el Mac, la respuesta a una pregunta corta comienza entre 5 y 10 segundos después.
- Concurrencia: el servidor atiende una petición cada vez y no soporta modo rápido.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia explícito es el modelo base Qwen/Qwen4-35B-A3B, del que esta conversión hereda arquitectura y licencia:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| puranikyashaswinsharma/qwen4-35b-a3b-ferrotensor-q4 | 35B totales, 3B activos | no disponible | GGUF 4 bits (32,3 GB) | Apache 2.0 | Hugging Face, 150 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |

## Limitaciones y advertencias

- El archivo está hecho para Ferrotensor y no se ha probado en otros programas; no es directamente utilizable en llama.cpp, vLLM u Ollama.
- El rendimiento en llamadas a herramientas es claramente inferior al del modelo original.
- El modo rápido produce respuestas distintas del modo normal y pierde precisión (85 % de coincidencia en explicaciones); el autor recomienda el modo normal cuando la respuesta importa.
- El modo rápido solo se ha medido en el Apple M2 MacBook Air y no está incluido en la release 0.7.5.
- El servidor no tiene autenticación y debe permanecer en `127.0.0.1`; además atiende una sola petición a la vez.
- El modelo solo declara soporte de inglés.
- No hay datos publicados de benchmarks de calidad, contexto máximo ni evaluación de sesgos.
- El rendimiento depende de la velocidad del SSD, ya que los expertos no residentes se leen de disco.
- Las tarjetas gráficas de escritorio y portátiles no han sido medidas; solo hay datos de una NVIDIA L4.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/puranikyashaswinsharma/qwen4-35b-a3b-ferrotensor-q4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Ferrotensor: https://github.com/puranikyashaswin/ferrotensor
- Release v0.7.5: https://github.com/puranikyashaswin/ferrotensor/releases/tag/v0.7.5
- Guía de Qwen4 en Ferrotensor: https://github.com/puranikyashaswin/ferrotensor/blob/develop/docs/qwen4.md
- Rust: https://rustup.rs
