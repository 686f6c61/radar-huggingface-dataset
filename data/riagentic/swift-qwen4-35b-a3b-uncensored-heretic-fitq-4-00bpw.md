# riagentic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-FITQ-4.00bpw

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-FITQ-4.00bpw es una cuantización de 4 bits por peso del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, un derivado "sin censura" (abliterated/decensored) del Qwen4-35B-A3B de Qwen. La empaqueta el usuario riagentic mediante el conversor FITQ 1.0.3, un formato propietario del motor TensorFold que reduce el peso original de 106 GB a 40 GB manteniendo una fidelidad muy alta respecto al modelo de 16 bits.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros totales y 3 mil millones activos por token, lo que le permite un rendimiento de inferencia propio de un modelo mucho más pequeño. Esta versión cuantizada está pensada para ejecutarse íntegramente en una única GPU Blackwell de 24 GB, algo imposible con el original en 16 bits.

La relevancia de este artefacto es doble: por un lado demuestra la viabilidad de comprimir un MoE de 35B a 4 bits con pérdida mínima (KL de 0,0228 y 95,30 % de coincidencia en el token superior frente al original); por otro, su naturaleza "uncensored" lo hace inadecuado para producción sin salvaguardas adicionales, y está orientado a investigación y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Qwen4 |
| Parametros totales | 35B (35 mil millones) |
| Parametros activos | 3B (3 mil millones) por token |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | FITQ a 4,00 bits por peso (bloques de rotación de hasta 4096); KV cache en fp8 |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ (model.fitq), no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional de la inferencia manteniendo la capacidad de un modelo de mayor tamaño. Sobre esa base, UkisAI produjo Swift-Qwen4-35B-A3B y OS-Software aplicó técnicas de "abliteration" (eliminación de la formación de seguridad) con la herramienta Heretic de p-e-w para obtener la variante Uncensored-Heretic. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en las etapas originales.

La contribución de esta ficha es exclusivamente de cuantización: los pesos se empaquetaron con el conversor FITQ 1.0.3 desde la revisión `957ef262b83d3512d6b193741c1046c667105d21`, con verificación superada para los 33.166 tensores. Se añadieron `chat_template.jinja`, `tokenizer.json` y los ficheros FITQ. La innovación técnica destacable es el propio formato FITQ: empaquetado a 4 bits con rotaciones por bloques que preserva la distribución de salida del original (perplejidad 3,096 frente a 3,093, un +0,11 %). El motor TensorFold admite además un drafter de decodificación especulativa (Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw) que acelera la generación.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento (thinking) activable y desactivable.
- Razonamiento matemático y resolución de problemas, verificado en las pruebas del autor.
- Generación de código, con alta fidelidad de cuantización en el dominio de código (KL 0,0068, 98,37 % de coincidencia).
- Soporte de tool calling / function calling, probado en las pruebas del autor.
- Procesamiento de contexto largo: localización de una línea concreta en un texto de 24.500 tokens.
- Capacidades multilingües limitadas a inglés y japonés según la model card.
- Capacidad de agente y razonamiento multi-paso (dominio "agentic" evaluado con KL 0,0162).
- Visión: no probada según el autor; no confirmada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar el comportamiento de modelos con la formación de seguridad eliminada, comparando respuestas frente a la versión original censurada y midiendo tasas de rechazo y contenido dañino en entornos controlados.
- Evaluación de técnicas de cuantización extrema: al incluir métricas de KL y coincidencia de token por dominio, es un caso de referencia para validar pipelines de compresión a 4 bits en arquitecturas MoE.
- Generación de código en local: con 390 tokens/s en código y 22 GB de VRAM, puede integrarse en un flujo de autocompletado o revisión de código en una estación de trabajo con RTX 50 series, sin depender de la nube.
- Asistente conversacional en japonés e inglés: adecuado para prototipos de chat multi-turno con contexto de hasta 32.768 tokens en ambos idiomas, aunque la fidelidad multilingüe es la más baja del pack (KL 0,0593, 90,93 %).
- Agentes con tool calling: el soporte de function calling y el dominio agentic evaluado permiten construir prototipos de agentes que invocan APIs y ejecutan pasos encadenados en local.
- Procesamiento de documentos largos: la ventana de 32.768 tokens y la capacidad demostrada de localizar información concreta en textos de 24.500 tokens lo hacen útil para extracción y resumen de documentos extensos.
- Experimentación con decodificación especulativa: combinado con el drafter DFlash2, sirve para medir aceleraciones en hardware Blackwell dentro del motor TensorFold.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente al original de 16 bits, medidas con `fitq eval` (converter 1.0.3) sobre 84 documentos y 202.089 tokens evaluados:

| Dominio | KL (menor es mejor) | Mismo token superior |
|---|---:|---:|
| Todos los tokens | 0,0228 | 95,30 % |
| Código | 0,0068 | 98,37 % |
| Estructurado | 0,0129 | 98,20 % |
| Ciencia y matemáticas | 0,0095 | 97,17 % |
| Agéntico | 0,0162 | 95,25 % |
| Contexto largo | 0,0234 | 95,11 % |
| Chat | 0,0227 | 94,29 % |
| Multilingüe | 0,0593 | 90,93 % |

Datos adicionales: perplejidad 3,096 frente a 3,093 del original (+0,11 %); en tokens donde el original tenía probabilidad ≥ 0,9, el pack eligió otro token en 41 de 112.311 casos (0,04 %). El ruido de referencia (original contra sí mismo con otro tamaño de lote, sobre 12 documentos) es KL 0,0146. No se incluye el error de empaquetado de las tablas de embeddings n-gram. No se midieron tasas de rechazo en este pack. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 22 GB de memoria GPU libre para cargar el modelo completo en la tarjeta; en las pruebas se usaron entre 20 y 23 GB.
- GPU compatible: exclusivamente NVIDIA Blackwell (RTX 50 series, RTX PRO Blackwell). Los kernels FITQ no funcionan en tarjetas anteriores.
- Cabe en GPU de consumo: sí, en una RTX 50 series con 24 GB o más (probado en RTX PRO 4000 Blackwell de 24 GB).
- Motor de despliegue: TensorFold con soporte FITQ (único motor probado); no es compatible con llama.cpp ni Ollama por no ser GGUF. La aplicación qwen-fitq ofrece una interfaz de chat de escritorio con API compatible con OpenAI.
- Aceleración: drafter de decodificación especulativa Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw.
- Rendimiento medido: aproximadamente 170 tokens/s en prosa y 390 tokens/s en código en ejecuciones cortas individuales, con thinking activado y desactivado, matemáticas, código, japonés, tool calling y contexto largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (FITQ 4,00 bpw) | 35B totales / 3B activos | 32.768 | FITQ | Apache 2.0 | Solo TensorFold, GPU Blackwell |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (original 16 bits) | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Requiere ~106 GB; motores estándar |
| Qwen/Qwen4-35B-A3B (base censurado) | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Motores estándar |
| Versión GGUF del modelo original (citada por el autor) | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | llama.cpp, Ollama |

No se dispone de datos de rendimiento comparativo (benchmarks estándar) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la mayor parte de su formación de seguridad fue eliminada, por lo que es más propenso que los modelos estándar a generar texto dañino, falso, sesgado u ofensivo. Requiere salvaguardas propias antes de exponerlo a terceros.
- Uso previsto exclusivamente para investigación y experimentación; el uso corre en riesgo del usuario.
- Compatibilidad de hardware muy restringida: solo GPU NVIDIA Blackwell; no funciona en generaciones anteriores.
- Compatibilidad de software restringida: solo el motor TensorFold con soporte FITQ; no carga en llama.cpp, Ollama ni otros motores habituales.
- Idiomas limitados a inglés y japonés; el dominio multilingüe es el de menor fidelidad de cuantización (KL 0,0593).
- Riesgo de alucinación inherente al modelo base; no se han publicado métricas de veracidad.
- No se midieron tasas de rechazo en este pack; las cifras del autor corresponden a su versión GGUF.
- La capacidad de visión no fue probada.
- El error de empaquetado de las tablas de embeddings n-gram no está incluido en las métricas de fidelidad.
- Licencia Apache 2.0, que permite uso comercial, pero las advertencias de contenido y la ausencia de alineación de seguridad desaconsejan su uso en producción sin moderación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riagentic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-FITQ-4.00bpw
- Modelo base (OS-Software): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Swift-Qwen4-35B-A3B (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 FITQ: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Aplicación qwen-fitq: https://github.com/riagentic/qwen-fitq
- Conversor model2fitq: https://github.com/riagentic/model2fitq
- Motor TensorFold (aktor-lab): https://github.com/aktor-lab/TensorFold
- Motor TensorFold (ashhart): https://github.com/ashhart/TensorFold
- FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Heretic (p-e-w): https://github.com/p-e-w
