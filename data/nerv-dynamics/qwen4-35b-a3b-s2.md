# nerv-dynamics/Qwen4-35B-A3B-S2

## Resumen

Qwen4-35B-A3B-S2 es una conversión cuantizada del modelo Qwen4-35B-A3B de Qwen, empaquetada por nerv-dynamics en el formato propietario de S2, el motor de inferencia de Nerv Linux. El modelo se distribuye en NVFP4 (punto flotante de 4 bits nativo de NVIDIA) mediante GPTQ y se acompaña de un drafter DFlash2 de incoai para decodificación especulativa. Está pensado para ejecutarse exclusivamente sobre S2, no sobre runtimes estándar como vLLM, llama.cpp o TGI.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un fine-tuning, sino un artefacto de despliegue concreto para un stack de inferencia específico. El repositorio ocupa 33,1 GB e incluye tres ficheros en formato `.s2w` y `.s2ng`, con pesos cuantizados, tabla de embeddings de n-gramas y el drafter repackado. La licencia es Apache-2.0, heredada del modelo base y del drafter original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el modelo base Qwen4-35B-A3B sugiere arquitectura MoE por la nomenclatura A3B, pero no se detalla) |
| Parametros totales | No disponible (la nomenclatura del ID sugiere 35B totales, sin confirmacion en la model card) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 con GPTQ |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario de S2: `.s2w` (pesos) y `.s2ng` (tabla de embeddings de n-gramas); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento. Lo que sí se documenta es el pipeline de conversión: los pesos de Qwen/Qwen4-35B-A3B se cuantizan a NVFP4 mediante GPTQ y se empaquetan en el formato `.s2w` de S2, junto con el tokenizador y el formato de chat de Qwen4. Adicionalmente se incluye una tabla de embeddings de n-gramas (`.s2ng`) que S2 lee en paralelo a los pesos, y el drafter DFlash2 de incoai repackado en el mismo formato para decodificación especulativa.

La innovación técnica destacable es la combinación de cuantización NVFP4 (4 bits con escalado de bloque, orientada a las unidades tensor de las GPU NVIDIA recientes) con decodificación especulativa mediante un modelo borrador DFlash2. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en formato chat de Qwen4 (el formato de chat se incluye en el paquete).
- Decodificación especulativa acelerada mediante el drafter DFlash2 incluido.
- Servicio de API compatible con OpenAI chat completions en `http://127.0.0.1:8000/v1` a través del dashboard de S2.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada (dependen del modelo base Qwen4-35B-A3B, no documentadas aquí).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue local en Nerv Linux: el caso de uso principal y explícito. Se instala con `dnf install nerv-s2`, se descarga con `s2 pull qwen4-35b-a3b` y se sirve desde el dashboard de S2 con API compatible con OpenAI, lo que permite integrarlo con clientes que hablen ese protocolo sin adaptadores.
- Asistente de chat local en estación de trabajo con GPU NVIDIA: el formato NVFP4 está orientado a GPUs con soporte de FP4 nativo, y la decodificación especulativa con DFlash2 reduce la latencia de generación token a token en cargas interactivas.
- Servicio de inferencia interno con verificación de integridad: el paquete registra el SHA-256 de los tres ficheros, lo que facilita despliegues reproducibles en entornos con requisitos de cadena de suministro.
- Evaluación de cuantización NVFP4 frente al modelo base: al ser una conversión directa de Qwen4-35B-A3B, sirve para medir la pérdida de calidad de NVFP4+GPTQ en tareas concretas comparando contra la versión original.
- Prototipado de pipelines con decodificación especulativa: el drafter DFlash2 incluido permite experimentar con esta técnica sin montar un stack de inferencia adicional.
- Integración en flujos de trabajo con formato de chat Qwen4: el paquete incluye el tokenizador y el formato de chat, por lo que cualquier aplicación que ya use ese formato puede apuntar al endpoint de S2 sin cambios en el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 33,1 GB y los pesos están en NVFP4 (4 bits), lo que sitúa la huella de pesos en torno a 17-18 GB para 35B parámetros; la VRAM real depende de la caché KV, el contexto y el drafter, no documentados.
- GPU recomendadas: no disponibles. NVFP4 requiere GPUs NVIDIA con soporte de FP4 (generación Blackwell y posteriores); la model card no confirma modelos concretos.
- Cabe en GPU de consumo: no confirmado. Con ~17-18 GB de pesos, encajaría en GPUs de 24 GB o más si el soporte NVFP4 está presente, pero no hay confirmación en la documentación.
- Opciones de despliegue: exclusivamente S2 (motor de Nerv Linux). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los ficheros `.s2w` y `.s2ng` son un formato propietario.
- Latencia y throughput: no disponibles. La decodificación especulativa con DFlash2 está pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-S2 (este) | No disponible (nomenclatura 35B-A3B) | No disponible | `.s2w` / `.s2ng` (S2) | Apache-2.0 | Solo S2 |
| Qwen/Qwen4-35B-A3B (base) | No disponible (nomenclatura 35B-A3B) | No disponible | safetensors (presumible) | Apache-2.0 | Multiples |
| incoai/Qwen4-35B-A3B-DFlash2 (drafter) | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |

La comparativa se limita a los tres artefactos citados en la model card; no se dispone de datos de benchmarks ni de contexto para comparar rendimiento frente a alternativas.

## Limitaciones y advertencias

- Formato propietario: los ficheros `.s2w` y `.s2ng` solo funcionan en S2. No hay conversión documentada a safetensors ni a GGUF, lo que ata el artefacto a Nerv Linux.
- Dependencia de hardware: NVFP4 requiere GPUs NVIDIA con soporte de FP4; en hardware sin esa capacidad el modelo no es utilizable.
- Sin datos de calidad: no se publican benchmarks ni comparativas de la cuantización NVFP4+GPTQ frente al modelo base, por lo que se desconoce la pérdida de precisión.
- Sin datos de idiomas ni contexto: no se documenta qué idiomas soporta ni la longitud de contexto efectiva.
- Sesgos y alucinaciones: no documentados en la información proporcionada; son los heredados del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0: permite uso comercial, pero el `LICENSE` incluido es el texto de Qwen y conviene verificar las condiciones del modelo base y del drafter de incoai antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/nerv-dynamics/Qwen4-35B-A3B-S2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Nerv Linux: https://nervlinux.org
