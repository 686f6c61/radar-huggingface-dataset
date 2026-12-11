# tensorninja2/Qwen4-35B-A3B-NInfer

## Resumen

Qwen4-35B-A3B-NInfer es un artefacto de inferencia publicado por el usuario tensorninja2 que contiene el modelo multimodal Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba) convertido al formato propietario `.ninfer`, consumible únicamente por el motor NInfer-4090. No se trata de un checkpoint de Transformers, ni de un repositorio de safetensors, ni de un fichero GGUF: es un contenedor binario de 31,34 GiB pensado para ejecutarse en una única NVIDIA RTX 4090 bajo Linux de 64 bits.

El modelo subyacente es un transformer híbrido de mezcla de expertos (MoE) con unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, capaz de procesar entradas imagen-texto y generar texto. Su interés radica en la combinación de atención dispersa con indexador, capas Gated DeltaNet, cuatro flujos de hiperconexión en el residual y una tabla de embeddings de n-gramas que se mantiene en memoria anfitriona fijada (pinned host memory), lo que permite servir contexto de hasta 262.144 tokens en hardware de consumo.

La relevancia práctica de esta ficha es doble: por un lado, documenta una técnica de cuantización mixta (4/5/8 bits según el tipo de tensor) que conserva una fidelidad medible frente al checkpoint BF16 original; por otro, ilustra un patrón de despliegue muy específico —un solo motor, una sola GPU, un solo formato— que conviene evaluar con cuidado antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas, 10 con atención dispersa sobre claves seleccionadas por indexador y 30 con Gated DeltaNet; 8 de 256 expertos enrutados por capa más un experto compartido; residual con cuatro flujos de hiperconexión; tabla de embeddings de n-gramas |
| Parametros totales | ~35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | Hasta 262.144 tokens (configuración del servidor NInfer) |
| Tipos de cuantizacion | Expertos enrutados: gate/up en 4 bits con superbloques de 256 elementos y codebook no lineal (`NL4B256_F16S`), down en 5 bits (`Q5G64_F16S`); proyecciones densas en 8 bits (`W8G32_F16S`); tabla de n-gramas en 4 bits (`Q4G64_F16S`); Vision en BF16; KV cache en `rk4v4` o BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor binario propietario, versión 2); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina dos mecanismos de atención en una sola pila de 40 capas: 10 capas aplican atención dispersa limitada a las claves que un indexador selecciona, mientras que las 30 restantes usan Gated DeltaNet, un mecanismo de estado recurrente con compuertas. Cada capa enruta cada token hacia 8 de 256 expertos además de un experto compartido, lo que da lugar a los ~3.000 millones de parámetros activos. El flujo residual se organiza en cuatro corrientes de hiperconexión y se añade una tabla de embeddings de n-gramas que aporta una señal adicional por token.

El artefacto `.ninfer` se generó a partir del checkpoint BF16 original mediante cuantización ponderada por importancia (receta `qwen4_35b_a3b-v4`), con precisión distinta según el tipo de tensor: 4 y 5 bits para los expertos enrutados, 8 bits para las proyecciones densas y BF16 para el codificador de visión. El contenedor incluye además la capa MTP (multi-token prediction), el tokenizador, el codificador de chat y los ficheros del procesador de medios. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO aplicadas al modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de hasta 262.144 tokens.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`), con codificador de visión en BF16 y modo Vision dinámico o fijo en GPU.
- Razonamiento de múltiples pasos y decodificación especulativa mediante la capa MTP incluida en el artefacto (1 a 3 tokens borrador, siendo 2 la configuración más rápida).
- Soporte de contexto muy largo con atención dispersa: solo las 10 capas con indexador leen el contexto, y solo en las claves seleccionadas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: el servidor NInfer admite peticiones de hasta 262.144 tokens en ocho carriles que comparten un único pool de KV, lo que permite mantener conversaciones con historiales extensos o documentos completos en memoria sin truncar.
- Análisis de documentación técnica y código: con velocidades de prefill de 8.492 a 8.878 tok/s sobre ventanas de 131.059 y 258.026 tokens de código fuente, resulta adecuado para resumir, revisar o responder preguntas sobre repositorios completos.
- Procesamiento de imágenes y vídeo en local: el modo Vision dinámico mantiene los pesos del codificador en RAM anfitriona y toma prestadas páginas KV solo durante la codificación, lo que permite describir o extraer información de material visual sin reservar VRAM de forma permanente.
- Generación interactiva de baja latencia: con MTP y 2 tokens borrador se alcanzan 303,8 tok/s en un solo flujo (70,2 % de aceptación), suficiente para autocompletado o chat en tiempo real sobre una RTX 4090.
- Atención al cliente automatizada: la combinación de contexto de 262K y ocho carriles concurrentes con 814,4 tok/s agregados sin drafter y 905,6 tok/s con MTP2 permite atender varias sesiones simultáneas en una sola GPU.
- Extracción de información sobre corpus extensos: la decodificación a 258K de profundidad conserva el 88 % de la velocidad en contextos superficiales (169,7 tok/s sin drafter, 301,4 tok/s con MTP2), lo que hace viable el barrido de documentos largos sin penalización severa.
- Despliegue en estación de trabajo con una sola GPU: el contenedor Docker de NInfer-4090 permite montar el artefacto y servir el modelo en el puerto 8080 con una única RTX 4090, útil para prototipos y entornos de investigación con hardware acotado.

## Benchmarks y rendimiento

Calidad medida frente al forward en FP32 del checkpoint BF16 sobre 48 ventanas reservadas y 70.641 posiciones de turnos del asistente:

| Fila | KLD | Top-1 |
|---|---:|---:|
| Checkpoint BF16 en aritmética BF16 | 0,01279 | 96,39 % |
| Pesos de este artefacto en aritmética FP32 | 0,01999 | 95,55 % |
| Unsloth UD-IQ4_NL (referencia comparativa) | 0,02008 | 95,53 % |
| Unsloth UD-Q4_K_M (referencia comparativa) | 0,01651 | 95,90 % |
| NInfer frente a los pesos del artefacto en FP32, KV BF16 | 0,00781 | 97,16 % |
| NInfer frente a los pesos del artefacto en FP32, KV `rk4v4` | 0,01441 | 96,14 % |
| NInfer extremo a extremo frente al checkpoint, KV BF16 | 0,02050 | 95,56 % |
| NInfer extremo a extremo frente al checkpoint, KV `rk4v4` | 0,02420 | 94,98 % |

Rendimiento en una RTX 4090 a 480 W, KV `rk4v4`, CUDA Graphs activado, bloques de prefill de 1.024 tokens y Vision desactivado:

| Carga de trabajo | Resultado |
|---|---:|
| Prefill, 4.094 / 32.767 / 131.070 tokens de palabras de diccionario | 12.214 / 10.908 / 10.051 tok/s |
| Prefill, 131.059 / 258.026 tokens de código fuente | 8.878 / 8.492 tok/s |
| Decode, un flujo, sin drafter | 193,6 tok/s |
| Decode, un flujo, MTP con 2 tokens borrador | 303,8 tok/s con 70,2 % de aceptación |
| Decode, 8 flujos simultáneos, sin drafter / MTP2 | 814,4 / 905,6 tok/s |
| Decode a 258K de profundidad, greedy, sin drafter / MTP2 | 169,7 / 301,4 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: NVIDIA GeForce RTX 4090 (`sm_89`) exclusivamente; el artefacto no está pensado para otras arquitecturas.
- VRAM: el fichero pesa 31,34 GiB; debe caber junto con el pool KV y el estado del servidor en los 24 GB de la RTX 4090, por lo que la configuración de contexto y concurrencia condiciona el uso efectivo.
- RAM anfitriona: unos 11 GiB libres, ya que la tabla de n-gramas de 10,13 GiB permanece en memoria fijada y la GPU la lee directamente.
- Sistema operativo: Linux de 64 bits.
- CUDA Toolkit 12.8 o superior.
- Motor: NInfer-4090 compilado desde fuente (la compilación por defecto incluye Qwen4-35B-A3B); también existe imagen Docker `ghcr.io/tensorninja/ninfer-4090:latest`, que por defecto descarga Qwen3.8-27B y requiere montar el artefacto y usar `ninfer-serve` como comando.
- Despliegue alternativo: no disponible; el fichero solo funciona con NInfer, no con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de rendimiento (303,8 tok/s en un flujo con MTP2; 905,6 tok/s agregados en ocho flujos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NInfer (este artefacto) | ~35B totales, ~3B activos | 262.144 tokens | Apache 2.0 | `.ninfer` exclusivo de NInfer-4090 | Cuantización mixta 4/5/8 bits; solo RTX 4090 |
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | No disponible | Apache 2.0 | Checkpoint BF16 en Hugging Face | Referencia de calidad; requiere hardware mayor para inferencia cómoda |
| Unsloth UD-IQ4_NL (cuantización del base) | ~35B totales, ~3B activos | No disponible | Apache 2.0 | GGUF (llama.cpp y afines) | KLD 0,02008 / Top-1 95,53 %; portabilidad amplia |
| Unsloth UD-Q4_K_M (cuantización del base) | ~35B totales, ~3B activos | No disponible | Apache 2.0 | GGUF (llama.cpp y afines) | KLD 0,01651 / Top-1 95,90 %; mejor fidelidad que IQ4_NL |

## Limitaciones y advertencias

- El artefacto solo funciona con el motor NInfer-4090: no es un checkpoint de Transformers, ni safetensors, ni GGUF, y no puede cargarse en vLLM, llama.cpp, Ollama ni TGI.
- Requiere una RTX 4090 (`sm_89`) concreta; no hay soporte declarado para A100, H100 ni otras GPU.
- Con 262.144 tokens de contexto, el modo `--vision on` solo arranca con un carril y sin MTP, lo que reduce drásticamente la concurrencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-11); se trata de una publicación sin validación comunitaria.
- El autor del artefacto (tensorninja2) no es el desarrollador del modelo base; la calidad del resultado depende de la receta de conversión `qwen4_35b_a3b-v4`.
- La cuantización introduce una degradación medible: KLD de 0,02420 y Top-1 del 94,98 % en la configuración extremo a extremo con KV `rk4v4`, frente a 0,01279 y 96,39 % del checkpoint BF16.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación específico ni comportamiento de tool calling; deben evaluarse empíricamente antes de usar el modelo en producción.
- La licencia Apache 2.0 del artefacto permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los componentes incluidos (tokenizador, codificador de chat, procesador de medios).
- El SHA-256 del fichero (`59994802452fc867cce4a16d17f1c350609e6c744a1eee953f69fa100765cc01`) debe comprobarse con `SHA256SUMS` tras la descarga para descartar corrupciones.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/tensorninja2/Qwen4-35B-A3B-NInfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Documentación de rendimiento: https://github.com/tensorninja/ninfer-4090/blob/tensorninja/docs/performance.md#qwen4_35b_a3b
- Sección del README de NInfer sobre este modelo: https://github.com/tensorninja/ninfer-4090#qwen4-35b-a3b
- Imagen Docker: ghcr.io/tensorninja/ninfer-4090:latest
