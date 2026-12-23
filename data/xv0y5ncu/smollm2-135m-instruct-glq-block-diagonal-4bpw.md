# xv0y5ncu/SmolLM2-135M-Instruct-GLQ-block-diagonal-4bpw

## Resumen

SmolLM2-135M-Instruct-GLQ-block-diagonal-4bpw es una cuantización a 4 bits por peso (bpw) del modelo instructivo SmolLM2-135M-Instruct de HuggingFaceTB, publicada por el usuario xv0y5ncu. Utiliza GLQ, un esquema de cuantización basado en retículos E8 combinado con una transformada de Hadamard aleatorizada de tipo block-diagonal y el algoritmo LDLQ. El resultado es un checkpoint de aproximadamente 111 MB, frente a los ~270 MB del original en bf16, manteniendo una tasa efectiva cercana a los 4 bpw nominales.

La relevancia de esta ficha radica en que corrige un problema de la versión anterior del mismo autor (GLQ-4bpw), que rellenaba con ceros las dimensiones no potencia de dos hasta la siguiente potencia de dos para aplicar la transformada rápida de Hadamard, inflando la tasa efectiva a ~10 bpw (~191 MB). La variante block-diagonal almacena solo los pesos reales, reduce el tamaño y mejora la relación señal-cuantización (SQNR) por bit.

El modelo base es un transformer decoder-only de 135 millones de parámetros, orientado a generación de texto y conversación en inglés, con licencia Apache 2.0. Esta cuantización está pensada para despliegues con memoria muy limitada, prototipado en GPU de consumo e integración con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, según tag `llama`) |
| Parametros totales | 135 M (modelo base); 55.194.048 parámetros en los pesos almacenados del checkpoint cuantizado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GLQ 4 bpw uniforme (retículo E8 + transformada de Hadamard block-diagonal + LDLQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere plugin `glq` para carga en transformers/vLLM) |

## Arquitectura y entrenamiento

El modelo base SmolLM2-135M-Instruct es un transformer decoder-only denso de 135 millones de parámetros entrenado por HuggingFaceTB. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden a la model card del modelo base, no incluida en la información proporcionada.

La innovación técnica de esta ficha es el método de cuantización GLQ: un codebook basado en el retículo E8, una transformada de Hadamard aleatorizada con estructura block-diagonal (sin padding a potencias de dos) y LDLQ para la asignación de pesos. La calibración se realizó con WikiText-2, 128 muestras y longitud de secuencia 2048. El SQNR medio reportado es de 18,6 dB. Al no requerir padding, el tamaño almacenado (~111 MB) coincide con la tasa nominal de 4 bpw, y a igual almacenamiento el esquema block-diagonal obtiene mayor SQNR que la variante con padding.

## Capacidades

- Generación de texto en inglés y modo conversacional (modelo instructivo).
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 135 M de parámetros.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documenta modo thinking, visión ni audio.
- Ejecución eficiente en memoria gracias a la cuantización a 4 bpw (~111 MB de checkpoint).

## Casos de uso

- Prototipado rápido en GPU de consumo: el checkpoint de ~111 MB cabe holgadamente en cualquier GPU con 4 GB o más de VRAM, lo que permite iterar sobre pipelines de generación de texto sin infraestructura dedicada.
- Evaluación de esquemas de cuantización: sirve como banco de pruebas para comparar GLQ block-diagonal frente a bf16 y frente a la variante GLQ-4bpw con padding, usando las tareas de lm-evaluation-harness reportadas.
- Despliegue en entornos con memoria restringida: al ocupar ~111 MB, es adecuado para contenedores pequeños, dispositivos edge o instancias CPU con poca RAM donde un modelo de 270 MB en bf16 resultaría ajustado.
- Servicio de inferencia con vLLM: el modelo se sirve con `vllm serve ... --quantization glq`, lo que permite integrarlo en infraestructuras ya basadas en vLLM para tareas de generación de texto en inglés.
- Generación de texto para tareas auxiliares: completado de frases, resúmenes cortos o clasificación ligera en inglés, aprovechando el modo instructivo del modelo base.
- Docencia e investigación sobre cuantización: el repositorio y el código GLQ (Apache 2.0) permiten reproducir el flujo de calibración y medir SQNR, útil para estudiar retículos E8 y transformadas de Hadamard en cuantización de LLM.

## Benchmarks y rendimiento

Resultados de lm-evaluation-harness (5 tareas), medidos con el mismo stack (backend vLLM, transformers 5.x) para GLQ 4 bpw y bf16:

| Tarea | GLQ 4 bpw | bf16 | GLQ / bf16 |
|---|---|---|---|
| arc_easy | 0.4407 | 0.4899 | 90.0% |
| hellaswag (acc_norm) | 0.4178 | 0.4294 | 97.3% |
| piqa | 0.6545 | 0.6687 | 97.9% |
| winogrande | 0.5422 | 0.5107 | 106.2% |
| lambada_openai | 0.3846 | 0.4007 | 96.0% |
| **Promedio** | **0.4880** | **0.4999** | **97.6%** |

Notas de la model card: se usa `acc_norm` cuando está disponible y `acc` en caso contrario; las ratios por tarea ligeramente superiores al 100% se atribuyen al ruido de lm-eval. SQNR medio: 18,6 dB.

## Requisitos de hardware

- VRAM estimada para inferencia: ~111 MB de pesos en 4 bpw; con activaciones y overhead de runtime, el consumo real es de unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; el modelo es trivial para A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con soporte CUDA, incluidas RTX 3060, RTX 4060 o laptops con 4 GB.
- Opciones de despliegue: vLLM (`vllm serve ... --quantization glq`), transformers con el plugin `glq` (`pip install 'glq[vllm]'` e `import glq.hf_integration`). No se documenta soporte en llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-GLQ-block-diagonal-4bpw | 135 M (55,2 M almacenados) | No disponible | GLQ 4 bpw (~111 MB) | Apache 2.0 | Hugging Face, 35 descargas |
| SmolLM2-135M-Instruct-GLQ-4bpw (versión previa del mismo autor) | 135 M | No disponible | GLQ con padding (~191 MB, ~10 bpw efectivos) | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct (bf16 original) | 135 M | No disponible | bf16 (~270 MB) | Apache 2.0 | Hugging Face |

La diferencia clave frente a la versión previa GLQ-4bpw es el tamaño (111 MB frente a ~191 MB) y la tasa efectiva real (4 bpw frente a ~10 bpw), con mayor SQNR a igual almacenamiento. Frente al original en bf16, el promedio de lm-eval baja de 0,4999 a 0,4880 (97,6% de retención).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de SmolLM2-135M-Instruct, hereda los sesgos del modelo base.
- Riesgo de alucinación: elevado para un modelo de 135 M de parámetros; no es adecuado para tareas que requieran precisión factual alta sin verificación.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada en la información disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial; tanto el modelo base como el tooling GLQ son Apache 2.0.
- Caveat de producción: la carga requiere el plugin `glq` (no es un formato estándar de transformers ni de llama.cpp); sin él, el checkpoint no se puede cargar. El soporte de vLLM está documentado, pero no el de otros runtimes.
- La cuantización introduce pérdida de calidad medible: arc_easy cae al 90,0% del rendimiento bf16, la mayor degradación entre las tareas evaluadas.
- El checkpoint tiene 35 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación con validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM2-135M-Instruct-GLQ-block-diagonal-4bpw
- Versión previa GLQ-4bpw: https://huggingface.co/xv0y5ncu/SmolLM2-135M-Instruct-GLQ-4bpw
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio GLQ en GitHub: https://github.com/cnygaard/glq
