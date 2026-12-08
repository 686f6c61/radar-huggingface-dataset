# pawanpaudel93/Qwen3-0.6B-int4-sym-g32-ov

## Resumen

Qwen3-0.6B-int4-sym-g32-ov es una exportación cuantizada del modelo Qwen3-0.6B de Alibaba Qwen, publicada por el usuario pawanpaudel93. Se trata de un artefacto de inferencia en formato OpenVINO IR en el que todos los pesos MatMul se han comprimido a int4 simétrico con tamaño de grupo 32, incluido el `lm_head` y el embedding de tokens (que comparten constante por pesos atados). El resultado es un modelo de aproximadamente 0,4 GB de repositorio pensado exclusivamente para ejecución en CPU mediante el plugin CPU de OpenVINO.

El modelo base Qwen3-0.6B es un transformer decoder-only de 0,6 mil millones de parámetros con modo de razonamiento (thinking mode) y capacidades multilingües, adecuado para tareas ligeras de generación de texto, conversación y clasificación. Esta exportación concreta no añade capacidades nuevas: su relevancia está en el plano de la eficiencia, ya que reduce el peso leído por token generado a unos 335 MB frente a los 432 MB de la variante hermana g64-r08, con una perplejidad ligeramente inferior (24,88 frente a 25,33 en wikitext-2-raw-v1).

Es un artefacto muy específico: no es un modelo entrenado desde cero ni un ajuste fino, sino el resultado reproducible de un pipeline de cuantización con optimum-intel y NNCF sobre una revisión concreta del modelo base. Su utilidad principal es el despliegue en CPU de bajo consumo, incluidos entornos WebAssembly, y sirve como referencia de receta de cuantización int4 simétrica con estimación de escalas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado a OpenVINO IR |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | int4 simetrico, group size 32, escalas f16; 197 capas MatMul al 100 % en int4; `lm_head`/embedding atados en int4 round-to-nearest |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` + `openvino_model.bin`), tokenizer OpenVINO |
| Tamano del repositorio | 0,4 GB |
| Revision del modelo base | `c1899de289a04d12100db370d81485cdf75e47ca` |
| Herramientas de exportacion | openvino 2026.4.1, openvino-tokenizers 2026.4.1.0, nncf 3.3.0, optimum-intel 2.3.0, transformers 5.15.1, torch 2.15.0 (CPU) |
| Dataset de calibracion | `allenai/c4` (128 muestras de 32 tokens, revision `1588ec454efa1a09f29cd18ddd04fe05fc8653a2`) |
| sha256 de `openvino_model.bin` | `b1e89c19b32c548138f26c5bfb61193ec7ab55a3a6dac96e81505593bdf7b083` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, con pesos atados entre el embedding de tokens y el `lm_head`. Esta exportación no entrena ni ajusta el modelo: parte de la revisión `c1899de289a04d12100db370d81485cdf75e47ca` y aplica cuantización post-entrenamiento con NNCF a través de optimum-intel, usando la tarea `text-generation-with-past` (con caché KV) y el flag `--weight-format int4 --sym --group-size 32 --ratio 1.0 --all-layers --scale-estimation`.

La innovación técnica está en el esquema de cuantización: los 197 pesos MatMul (596,0 M de valores) quedan en int4 simétrico sin punto cero, con escalas en f16 y tamaño de grupo 32. NNCF aplica estimación de escalas sobre 196 capas usando estadísticas de activación del dataset C4; la constante compartida entre `lm_head` y embedding no dispone de estadísticas de activación, por lo que permanece en round-to-nearest simple. El flag `--backup-precision int8_sym` no altera ningún peso en esta configuración (ninguna capa cae al respaldo con `--ratio 1.0 --all-layers`), pero queda registrado en los metadatos del `.xml`. La exportación es determinista: dos máquinas x86 distintas produjeron ficheros idénticos.

Tras la exportación se aplicaron dos ediciones: copiar la plantilla de chat de `chat_template.jinja` a `tokenizer_config.json` y corregir el campo `tokenizer` de `openvino_config.json` para que apunte a `Qwen/Qwen3-0.6B` en lugar de a la ruta local de descarga.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-0.6B.
- Modo de razonamiento del modelo base (thinking mode), con etiquetas think en la plantilla de chat original.
- Capacidades multilingües del modelo base (los idiomas concretos no se detallan en la información disponible).
- Generación con caché KV (`text-generation-with-past`), lo que permite decodificación incremental token a token.
- Ejecución en CPU mediante el plugin CPU de OpenVINO, incluido el camino Arm con KleidiAI que mantiene comprimidos los pesos simétricos.
- Ejecución en WebAssembly, según las mediciones del autor en Node.js y en el navegador Brave.
- No se documenta soporte específico de tool calling, function calling, agentes, visión ni audio en la información proporcionada; cualquier capacidad de este tipo dependería del modelo base y no está verificada en esta exportación.

## Casos de uso

- Despliegue en CPU de bajo consumo: el modelo ocupa 0,4 GB y lee unos 335 MB de pesos y escalas por token, lo que lo hace viable en servidores sin GPU y en portátiles convencionales.
- Inferencia en el navegador vía WebAssembly: el autor mide 195,4 tok/s en Brave con el playground Cascadia, lo que permite prototipos de chat o autocompletado que se ejecutan íntegramente en el cliente sin backend.
- Asistentes locales en aplicaciones de escritorio: al integrarse con el plugin CPU de OpenVINO, puede empaquetarse en herramientas de escritorio para tareas de resumen, reescritura o clasificación de texto sin depender de servicios en la nube.
- Generación de texto en entornos edge o embebidos x86 y Arm: el soporte de KleidiAI en el camino Arm CPU mantiene los pesos comprimidos, lo que reduce el ancho de banda de memoria en dispositivos tipo Raspberry Pi o mini-PC.
- Filtrado y preprocesado de datos a gran escala: con 0,6 B de parámetros y decodificación rápida en CPU, es adecuado para etiquetado, deduplicación semántica o generación de datos sintéticos en lotes donde el coste por token importa más que la calidad máxima.
- Base para experimentación en cuantización: sirve como referencia reproducible (hash determinista, receta documentada) para comparar esquemas int4 simétricos frente a int8 o frente a cuantizaciones de llama.cpp como Q4_0.
- Evaluación de pipelines OpenVINO: útil para validar integraciones de optimum-intel, NNCF y openvino-tokenizers antes de escalar a modelos mayores de la misma familia.

## Benchmarks y rendimiento

Perplejidad en wikitext-2-raw-v1 test (primeros 64 fragmentos de 512 tokens, evaluados como `llama-perplexity` sobre los últimos 255 tokens de cada fragmento), OpenVINO 2026.4.1 en x86 con inferencia f32:

| Modelo | Perplejidad | KL media vs fp32 (nats) | Acuerdo top-1 vs fp32 |
|---|---|---|---|
| Qwen3-0.6B sin cuantizar (fp32) | 22,04 | - | - |
| Esta exportación (int4 sym g32) | 24,88 | 0,1755 | 78,81 % |
| pawanpaudel93/Qwen3-0.6B-int4-sym-g64-r08-ov | 25,33 | 0,1736 | 79,23 % |
| llama.cpp Q4_0 (`llama-perplexity`, b12843) | 25,39 | - | - |

Velocidad de generación (greedy, respuesta de 128 tokens), comparada con la variante g64-r08 en la misma máquina (Apple M4 Max, plugin CPU de OpenVINO compilado para WebAssembly):

| Entorno | g64-r08 | Esta exportación |
|---|---|---|
| Node.js, mediana de 3 rondas | 4,568 ms/token | 4,326 ms/token (-5,6 %, más rápido en 3 de 3 rondas) |
| Brave, página del playground, mediana agrupada de 4 bloques | 187,0 tok/s | 195,4 tok/s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. El repositorio ocupa 0,4 GB y cada token generado lee unos 335 MB de pesos y escalas.
- GPU: no soportado por el plugin Vulkan de OpenVINO, que solo acepta pesos int8 por fila para el embedding y el `lm_head`; el autor indica explícitamente que este fichero no funciona con ese plugin.
- CPU: cualquier x86 con AVX2 o superior y soporte del plugin CPU de OpenVINO 2026.4.1; en Arm, el camino KleidiAI mantiene los pesos simétricos comprimidos.
- Cabe holgadamente en cualquier equipo de consumo: 0,4 GB de almacenamiento y un pico de memoria RAM del orden de unos cientos de MB durante la inferencia.
- Despliegue: OpenVINO Runtime con el plugin CPU (Python, C++ o vía WebAssembly); también es posible usar optimum-intel para cargarlo desde Python. No está pensado para vLLM, llama.cpp, Ollama ni TGI, que esperan formatos distintos (safetensors, GGUF).
- Latencia y throughput: 4,326 ms/token en Node.js y 195,4 tok/s en Brave sobre Apple M4 Max, según las mediciones del autor; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Perplejidad (wikitext-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta exportación (Qwen3-0.6B int4 sym g32) | 0,6 B | no disponible | OpenVINO IR | 24,88 | Apache-2.0 | Hugging Face, CPU OpenVINO |
| pawanpaudel93/Qwen3-0.6B-int4-sym-g64-r08-ov | 0,6 B | no disponible | OpenVINO IR | 25,33 | Apache-2.0 | Hugging Face, CPU OpenVINO |
| Qwen3-0.6B sin cuantizar | 0,6 B | no disponible | safetensors | 22,04 | Apache-2.0 | Hugging Face |
| llama.cpp Q4_0 (referencia de cuantización) | 0,6 B | no disponible | GGUF | 25,39 | Apache-2.0 | llama.cpp |

La comparación se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de tareas frente a otras familias (Llama 3.2 1B, Gemma 3 1B, Phi-3.5-mini) en la información proporcionada.

## Limitaciones y advertencias

- Solo CPU: el plugin Vulkan (GPU) de OpenVINO no ejecuta este fichero porque exige int8 por fila para el embedding y el `lm_head`.
- Pérdida de calidad medible: la perplejidad sube de 22,04 (fp32) a 24,88, con un acuerdo top-1 del 78,81 % frente a fp32; no es adecuado para tareas que exijan fidelidad máxima al modelo original.
- El `lm_head` y el embedding atados quedan en int4 round-to-nearest sin estimación de escalas, lo que puede afectar más a la distribución de salida que las capas calibradas.
- Riesgo de alucinación inherente a un modelo de 0,6 B de parámetros; no se han publicado evaluaciones de sesgo ni de robustez para esta exportación.
- Idiomas soportados no documentados en la información disponible; la calibración se hizo con C4 en inglés, lo que puede sesgar la cuantización hacia ese idioma.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial; conviene conservar el fichero `LICENSE` y la atribución.
- Reproducibilidad dependiente de versiones: la receta fija openvino 2026.4.1, nncf 3.3.0, optimum-intel 2.3.0 y torch 2.15.0; con torchvision presente en el entorno, `optimum-cli` falla con `operator torchvision::nms does not exist`.
- No se documenta soporte de tool calling, agentes ni multimodalidad en esta exportación; no debe asumirse en producción sin verificarlo contra el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pawanpaudel93/Qwen3-0.6B-int4-sym-g32-ov
- Variante hermana g64-r08: https://huggingface.co/pawanpaudel93/Qwen3-0.6B-int4-sym-g64-r08-ov
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de calibración allenai/c4: https://huggingface.co/datasets/allenai/c4
- Dataset de evaluación Salesforce/wikitext: https://huggingface.co/datasets/Salesforce/wikitext
- OpenVINO: https://github.com/openvinotoolkit/openvino
- NNCF: https://github.com/openvinotoolkit/nncf
- optimum-intel: https://github.com/huggingface/optimum-intel
- llama.cpp (referencia Q4_0): https://github.com/ggml-org/llama.cpp
