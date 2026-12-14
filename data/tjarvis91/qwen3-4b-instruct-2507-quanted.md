# tjarvis91/Qwen3-4B-Instruct-2507-quanted

## Resumen

Qwen3-4B-Instruct-2507-quanted es una versión cuantizada del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por tjarvis91 (JE Horizon LLC) bajo el identificador `tjarvis91/Qwen3-4B-Instruct-2507-quanted`. El modelo aplica la técnica propietaria LookAtMyQuant (LAMQ), que combina una transformada de Hadamard con cuantización row-trellis para comprimir los pesos originales en BF16 (7,492 GiB) hasta un paquete de 1,118 GiB, lo que supone una compresión de 6,7x y una media de 2,387 bits efectivos por peso.

El problema que resuelve es el despliegue de un modelo de 4B parámetros en entornos con VRAM muy limitada o en CPU, a costa de una pérdida de calidad medible (RMSE medio de reconstrucción de matrices de 0,20466) y de un rendimiento notablemente inferior: según el propio autor, en CPU el archivo LAMQ resultó 4,72x más lento que un GGUF Q4_K_S de Qwen3-1.7B en llama.cpp (72,679 s frente a 15,384 s de mediana) y con mayor RSS pico (9,223 GiB frente a 2,009 GiB).

Es relevante ahora como ejemplo de cuantización extrema (por debajo de 3 bits por peso) orientada a runtimes específicos, no a ecosistemas estándar. No es un modelo nuevo: hereda las capacidades del Qwen3-4B-Instruct-2507 original, pero solo es utilizable con runtimes compatibles con LAMQ, lo que limita seriamente su adopción práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507), pesos empaquetados con cuantización row-trellis y transformada de Hadamard (LAMQ) |
| Parametros totales | 4,02B (según model card); los metadatos del Hub reportan 301.523.328 parámetros de pesos completos |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base y del runtime) |
| Tipos de cuantizacion | LAMQ (LookAtMyQuant), 2,387 bits efectivos por peso; no incluye GGUF, GPTQ ni AWQ |
| Idiomas soportados | en (inglés, según metadatos y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetado (`model.safetensors`) con fichero de configuración `lamq.json` |

## Arquitectura y entrenamiento

El modelo no se ha entrenado: es una cuantización del Qwen3-4B-Instruct-2507 original. La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parámetros con atención estándar y modo instruct (sin modo thinking, según la convención de la variante 2507). Sobre esa base, JE Horizon aplica dos transformaciones: una transformada de Hadamard sobre las matrices de pesos para redistribuir la energía y facilitar la cuantización, y una cuantización row-trellis (por filas, con retícula) que empaqueta los pesos a una media de 2,387 bits por peso.

No se proporcionan en la información disponible datos sobre el dataset de entrenamiento, número de tokens, composición, ni sobre procesos de RLHF o DPO del modelo base. La innovación técnica destacable es exclusivamente el esquema de compresión LAMQ y su formato de carga (`lamq.json` + safetensors empaquetado), que requiere un runtime compatible con LookAtMyQuant. El autor reporta un RMSE medio de reconstrucción de matrices de 0,20466, un valor alto que anticipa degradación de calidad respecto al BF16 original.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredadas del Qwen3-4B-Instruct-2507 base.
- Razonamiento y matemáticas de nivel medio, limitados por el tamaño de 4B parámetros y por la degradación de la cuantización.
- Generación de código, sujeta a la pérdida de precisión del esquema de 2,387 bits por peso.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta versión cuantizada; depende del runtime LAMQ.
- Soporte de agentes y razonamiento multi-paso: no confirmado para esta versión.
- Capacidades multilingües: la model card y los metadatos solo declaran inglés (`en`), aunque el modelo base Qwen3 es multilingüe.
- Capacidades especiales: no se documentan modo thinking, visión ni audio en esta ficha.

## Casos de uso

- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar el compromiso entre compresión (6,7x) y calidad (RMSE 0,20466) en modelos de 4B, comparando contra GGUF Q4_K_S u otros esquemas.
- Despliegue en entornos con VRAM muy restringida: el paquete de 1,118 GiB permite cargar el modelo en dispositivos con poca memoria, siempre que se use un runtime compatible con LAMQ y se acepte la pérdida de calidad.
- Pruebas de concepto en CPU: útil para validar pipelines en máquinas sin GPU, aunque el propio autor documenta latencias de 72,679 s de mediana y 87,010 s hasta el primer token en su estudio, lo que lo descarta para uso interactivo.
- Evaluación de runtimes LAMQ: sirve para medir el rendimiento y la corrección de implementaciones de LookAtMyQuant frente a llama.cpp u otros backends.
- Reproducción de benchmarks de memoria: el tamaño exacto del archivo (1.200.402.152 bytes) y su SHA-256 permiten verificar la integridad del peso en estudios comparativos.
- Docencia y demostraciones sobre compresión de modelos: ilustra de forma tangible el efecto de bajar de 16 bits a 2,387 bits por peso en un modelo instruct conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo publica métricas de compresión y de rendimiento en CPU:

| Metrica | Resultado |
|---|---|
| Pesos originales BF16 | 7,492 GiB |
| Pesos LAMQ | 1,118 GiB |
| Compresion | 6,7x |
| Bits efectivos por peso | 2,387 |
| RMSE medio de reconstruccion de matrices | 0,20466 |
| Latencia CPU (mediana) frente a GGUF Q4_K_S de Qwen3-1.7B | 72,679 s frente a 15,384 s (4,72x mas lento) |
| RSS pico en CPU | 9,223 GiB frente a 2,009 GiB del GGUF |
| Primer token en sonda empaquetada de un solo token | 87,010 s, con pico de 2,448 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete de pesos ocupa 1,118 GiB; el consumo real depende de la longitud de contexto, la caché KV y el backend, y no se detalla en la información disponible.
- GPU recomendadas: no disponibles; el autor solo documenta pruebas en CPU.
- ¿Cabe en GPU de consumo? Los pesos (1,118 GiB) caben en cualquier GPU con 2 GB o más, pero el runtime LAMQ y la caché KV pueden elevar el requisito; no hay datos confirmados.
- Opciones de despliegue: exclusivamente runtimes compatibles con LookAtMyQuant (repositorio `ShinMegamiBoson/lookatmyquant`). No es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa.
- Latencia y throughput: en CPU, 72,679 s de mediana por generación y 87,010 s hasta el primer token en la sonda de un solo token; no hay datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-quanted (este) | 4,02B | no disponible | LAMQ, 2,387 bits/peso, 1,118 GiB | apache-2.0 | Hugging Face, runtime LAMQ |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | BF16, 7,492 GiB | apache-2.0 | Hugging Face, ecosistema estandar |
| Qwen3-1.7B Q4_K_S GGUF (referencia del autor) | 1,7B | no disponible | GGUF Q4_K_S | apache-2.0 | llama.cpp y derivados |

La comparación directa con el base muestra la disyuntiva: 6,7x menos peso a cambio de un RMSE de 0,20466 y de un runtime no estándar. Frente al GGUF Q4_K_S de 1,7B usado como referencia por el autor, el modelo LAMQ es 4,72x más lento y consume más memoria en CPU, pese a tener más parámetros nominales.

## Limitaciones y advertencias

- Degradación de calidad: el RMSE de reconstrucción de 0,20466 es elevado y anticipa errores en tareas que requieren precisión, como matemáticas o código.
- Compatibilidad restringida: solo funciona con runtimes que soportan LAMQ; no es cargable en vLLM, llama.cpp, Ollama, TGI ni transformers estándar.
- Rendimiento pobre en CPU: 72,679 s de mediana y 87,010 s hasta el primer token en el estudio del autor, con RSS pico de 9,223 GiB, lo que lo hace inviable para uso interactivo.
- Idiomas: solo se declara inglés; el multilingüismo del base Qwen3 no está garantizado tras la cuantización.
- Sesgos y alucinaciones: no documentados para esta versión; hereda los del modelo base, agravados por la pérdida de precisión.
- Licencia: apache-2.0 permite uso comercial, pero la licencia del runtime LAMQ y las condiciones de JE Horizon deben verificarse por separado.
- Metadatos inconsistentes: el Hub reporta 301.523.328 parámetros de pesos completos frente a los 4,02B de la model card; conviene tratar la cifra con cautela.
- Sin benchmarks de calidad publicados: no hay evidencia de MMLU, HumanEval ni GSM8K para esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-quanted
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Estudio CPU de JE Horizon: https://jehorizon.com/research/lookatmyquant-cpu/
- Resumen y citación en GitHub: https://github.com/jarvist0254/research/tree/main/lookatmyquant-cpu
- Páginas de investigación de JE Horizon: https://jehorizon.com/research/
- Resúmenes en GitHub: https://github.com/jarvist0254/research
- Colección de Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Discord de JE Horizon: https://discord.gg/PtuHZDv5ju
