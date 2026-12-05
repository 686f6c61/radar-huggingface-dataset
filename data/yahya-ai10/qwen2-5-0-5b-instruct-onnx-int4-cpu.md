# yahya-ai10/qwen2.5-0.5b-instruct-onnx-int4-cpu

## Resumen

Qwen2.5-0.5B-Instruct ONNX INT4 for CPU es una exportación cuantizada del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, preparada por Yahya Majrashi (yahya-ai10) mediante el model builder de ONNX Runtime GenAI con la configuración `-p int4 -e cpu`. El resultado es un paquete listo para inferencia en CPU con `og.Model(folder)`, sin necesidad de GPU ni de PyTorch en tiempo de ejecución.

El modelo base es un transformer decoder-only de 0,5 mil millones de parámetros con 32.768 tokens de contexto, ajustado con instrucciones y orientado a conversación. Esta versión conserva esa arquitectura y solo cambia el formato de pesos y la precisión: pesos INT4 para CPU, lo que reduce el tamaño en disco de 1,00 GB (fp32) a 0,33 GB.

Su relevancia es acotada pero clara: es un artefacto de despliegue en el borde (edge), pensado para entornos sin GPU, con un rendimiento medido de 3,3 tokens por segundo en CPU de Colab, frente a 1,9 del original en fp32. Se trata de un proyecto de estudiante (capstone de Tuwaiq Academy), con cero descargas y cero likes en el momento de la consulta, por lo que debe evaluarse como experimento reproducible más que como artefacto de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), exportado a ONNX Runtime GenAI |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | INT4 (generada con `-p int4 -e cpu` del model builder de ONNX Runtime GenAI) |
| Idiomas soportados | arabe (ar) e ingles (en) declarados en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime onnxruntime-genai), INT4 para CPU |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención por causalidad completa, normalización RMSNorm, activación SwiGLU y sesgos QKV, tal como publica el equipo de Qwen para la familia 2.5. No hay innovaciones propias en esta ficha: el trabajo del autor se limita a la exportación y cuantización con ONNX Runtime GenAI, que genera un grafo ONNX con operadores fusionados y pesos INT4 empaquetados para ejecución en CPU.

No se dispone de información sobre el proceso de entrenamiento del modelo base en la documentación proporcionada (número de tokens, composición del dataset, etapas de SFT/DPO/RLHF). Lo que sí está documentado es la evaluación del artefacto: 30 preguntas de comprensión lectora en árabe del dataset `hsseinmz/arcd`, ejecutadas en una CPU de Colab, comparando PyTorch fp32 contra esta versión ONNX INT4. No se mencionan técnicas de decodificación especulativa, atención lineal ni modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés y árabe.
- Comprensión lectora en árabe, evaluada sobre el dataset `hsseinmz/arcd` (30 preguntas).
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 0,5B.
- Generación de código y matemáticas elementales (capacidad heredada del modelo base, no verificada en esta ficha).
- Ejecución local en CPU sin GPU, mediante `og.Model(folder)` de ONNX Runtime GenAI.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think en la información disponible.

## Casos de uso

- Despliegue en el borde sin GPU: el paquete ONNX INT4 de 0,33 GB se ejecuta con ONNX Runtime GenAI en CPU, lo que permite integrarlo en dispositivos con recursos limitados o en contenedores sin acelerador.
- Prototipado rápido de asistentes conversacionales: al cargarse con `og.Model(folder)` y no requerir PyTorch, sirve para validar flujos de chat multi-turno en entornos de desarrollo con CPU.
- Procesamiento de texto en árabe: la model card declara soporte de árabe y lo evalúa con comprensión lectora, por lo que encaja en tareas de respuesta a preguntas sobre documentos en ese idioma.
- Clasificación y extracción de información en pipelines por lotes: con 3,3 tokens/s en CPU de Colab, es viable para tareas de baja concurrencia donde la latencia no es crítica.
- Educación y experimentación: al ser un proyecto de estudiante con licencia Apache 2.0, sirve como referencia reproducible de exportación ONNX INT4 para cursos y talleres.
- Filtrado o preprocesado ligero en local: resúmenes cortos, reformulación de consultas o generación de etiquetas en aplicaciones de escritorio sin conexión.
- Base para comparativas de cuantización: permite medir la pérdida de calidad (F1 0,30 frente a 0,36 en fp32) y la ganancia de velocidad (3,3 frente a 1,9 tokens/s) en un caso concreto.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre 30 preguntas de comprensión lectora en árabe (`hsseinmz/arcd`), en CPU de Colab:

| Metrica | PyTorch fp32 | ONNX INT4 (este modelo) |
|---|---|---|
| F1 frente a la respuesta gold | 0,36 | 0,30 |
| Tokens por segundo | 1,9 | 3,3 |
| Tamano en disco (GB) | 1,00 | 0,33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo está diseñado para CPU; el repo ocupa 0,3 GB en disco.
- GPU recomendadas: no aplica; no se ha validado en GPU en la información disponible.
- Cabe en cualquier CPU consumer moderna con al menos ~0,5 GB de RAM libre para los pesos y el runtime de ONNX Runtime GenAI.
- Opciones de despliegue: ONNX Runtime GenAI (`og.Model(folder)`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,3 tokens/s medidos en una CPU de Colab; el autor no especifica el modelo de CPU ni el número de hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-0.5B-Instruct ONNX INT4) | 0,5B | 32.768 | ONNX INT4 CPU | Apache 2.0 | 0,33 GB, 3,3 tok/s en CPU de Colab |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | safetensors (fp32/bf16) | Apache 2.0 | Original en PyTorch, 1,00 GB en fp32 |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | safetensors | Apache 2.0 | Mayor calidad, requiere más memoria |
| Qwen/Qwen2.5-0.5B | 0,5B | 32.768 | safetensors | Apache 2.0 | Variante base sin ajuste de instrucciones |

No se dispone de datos de benchmarks comparativos con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El tamaño de 0,5B limita la calidad en razonamiento complejo, matemáticas y código; el F1 de 0,30 en comprensión lectora en árabe es bajo en términos absolutos.
- La cuantización INT4 degrada la calidad respecto a fp32 (F1 0,36 → 0,30 en la evaluación del autor), con solo 30 preguntas de muestra, lo que da una estimación con alta varianza.
- Riesgo de alucinación inherente a modelos pequeños; no se documentan mitigaciones específicas.
- Idiomas declarados: árabe e inglés; el rendimiento en castellano no está verificado.
- Cero descargas y cero likes en el momento de la consulta: artefacto sin validación por la comunidad.
- Proyecto de estudiante (capstone), sin mantenimiento ni garantías documentadas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece soporte ni asume responsabilidad sobre el comportamiento del modelo.
- No se documenta soporte de tool calling ni de agentes; no asumir esas capacidades en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yahya-ai10/qwen2.5-0.5b-instruct-onnx-int4-cpu
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/hsseinmz/arcd
- LinkedIn del autor: https://www.linkedin.com/in/yahya-majrashi-756974291/
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
