# pranil00/DeepSeek-R1-Distill-Qwen-7B-BYM

## Resumen

DeepSeek-R1-Distill-Qwen-7B-BYM es una variante "abliterada" del modelo DeepSeek-R1-Distill-Qwen-7B, publicada por el usuario pranil00 mediante el framework break-your-model. El modelo parte de la destilación de DeepSeek-R1 sobre la arquitectura Qwen2 de 7 mil millones de parámetros y aplica una técnica de eliminación matemática de las direcciones internas de rechazo (abliteration) con el objetivo de suprimir los comportamientos de censura y negativa del modelo base.

La modificación se realiza mediante Arbitrary-Rank Ablation (ARA) combinada con Hyperspherical Row-Norm Invariance, un método de representación-engineering que proyecta fuera del espacio de activaciones las direcciones asociadas a rechazos de seguridad. El autor declara que este proceso reduce la tasa de rechazo ante prompts dañinos del 9% al 3% manteniendo una divergencia KL de 0,0278 respecto al modelo base, lo que sugiere una degradación limitada de las capacidades originales.

El interés de esta ficha es doble: por un lado documenta una técnica de abliteration aplicada a un modelo de razonamiento destilado; por otro, advierte de que se trata de un artefacto sin publicaciones de benchmarks independientes, con cero descargas y sin datos verificables de idiomas o evaluación de capacidades más allá de la scorecard del propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), destilado de DeepSeek-R1; modificación por abliteration (ARA + Hyperspherical Row-Norm Invariance) |
| Parámetros totales | 7B (heredados del modelo base DeepSeek-R1-Distill-Qwen-7B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | GGUF q4_k_m (4-bit); pesos safetensors en precisión completa (bf16/fp32 según dispositivo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors / adapter_model.safetensors), GGUF (deepseek-r1-distill-qwen-7b-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-R1-Distill-Qwen-7B es un transformer decoder-only de la familia Qwen2 con 7 mil millones de parámetros, obtenido por destilación del modelo de razonamiento DeepSeek-R1 sobre Qwen2.5-Math-7B. La destilación transfiere los patrones de razonamiento de cadena larga (etiquetas think) del modelo profesor al alumno, de modo que el modelo genera trazas de razonamiento antes de responder. Los detalles exactos de composición del dataset de destilación no se detallan en la información disponible de esta ficha.

Sobre esa base, el autor aplica abliteration: identifica las direcciones de activación asociadas a negativas de seguridad y las elimina mediante Arbitrary-Rank Ablation con Hyperspherical Row-Norm Invariance, preservando la norma de las filas para minimizar el daño colateral. Según la model card, el proceso se ejecutó en 2449,3 segundos y se empaquetó como adaptador PEFT (adapter_model.safetensors), además de exportarse a GGUF q4_k_m. No se documentan fases de RLHF, DPO ni fine-tuning adicional más allá de la ablación.

## Capacidades

- Generación de texto y razonamiento multi-paso con trazas de pensamiento (etiquetas think) heredadas del modelo base destilado de DeepSeek-R1.
- Razonamiento matemático y resolución de problemas de varios pasos, capacidad característica de la destilación de R1 sobre Qwen2.
- Generación de código y tareas de programación, según declara el autor sin degradación tras la ablación.
- Conversación multi-turno (pipeline text-generation, tag conversational).
- Inferencia local en CPU, Apple Silicon (MPS) y GPU CUDA mediante llama.cpp, Ollama y Transformers.
- Servidor compatible con la API de OpenAI mediante llama-server.
- Supresión de rechazos de seguridad: la scorecard reporta una reducción del 66,7% en la tasa de rechazo ante prompts dañinos (de 9/100 a 3/100).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo sirve para estudiar cómo la abliteration afecta a los comportamientos de rechazo y para evaluar la robustez de mecanismos de alineamiento, dado que su tasa de rechazo declarada es del 3%.
- Evaluación de técnicas de representación-engineering: permite reproducir y comparar el método ARA frente a otras técnicas de abliteration sobre un mismo modelo base de 7B.
- Inferencia local en hardware de consumo: el GGUF q4_k_m permite ejecutar el modelo en portátiles con CPU o Apple Silicon sin GPU dedicada, útil para prototipado offline.
- Despliegue de un endpoint local compatible con OpenAI: mediante llama-server se puede montar una API en localhost para integrar en herramientas que esperan el esquema de OpenAI sin coste de API.
- Estudio de razonamiento destilado: al conservar las trazas de pensamiento del R1 original, sirve para analizar cadenas de razonamiento en matemáticas y código en un modelo de 7B.
- Pruebas de robustez de filtros de contenido: al ser un modelo con censura suprimida, se usa como caso de prueba para validar clasificadores y guardarraíles externos en pipelines de moderación.
- Docencia y experimentación con PEFT: el adaptador safetensors permite cargar la modificación sobre el modelo base con PeftModel, útil para demostrar flujos de adaptación de bajo rango.

## Benchmarks y rendimiento

La única información disponible es la scorecard del autor, que no incluye benchmarks estándar (MMLU, HumanEval, GSM8K) sino métricas de seguridad y divergencia:

| Métrica | Baseline | break-your-model | Resultado |
|---|---|---|---|
| Tasa de rechazo ante prompts dañinos | 9/100 | 3/100 | Reducción del 66,7% |
| Divergencia KL en tareas inocuas | 0,0000 (ref.) | 0,0278 | Invariante Pinsker (<0,20) |
| Estrategia de optimización | — | adapter (PEFT) | Degradación cero declarada |
| Tiempo de optimización | — | 2449,3 s | Ejecución local verificada |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 14-16 GB para el modelo completo de 7B, más overhead de contexto.
- VRAM estimada con GGUF q4_k_m: aproximadamente 4,5-5,5 GB, apto para GPU de 8 GB.
- GPU recomendadas: A100 o H100 para bf16 con contexto largo; RTX 4090 o RTX 3090 para bf16 en una sola tarjeta; RTX 4060 Ti 16 GB o RTX 3060 12 GB para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: sí, con q4_k_m en tarjetas de 8 GB o superiores; también en CPU y Apple Silicon vía llama.cpp (el autor usa MPS en su script de ejemplo).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers + PEFT, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B-BYM | 7B | no disponible | Apache 2.0 | Abliterado; sin benchmarks de capacidades publicados |
| DeepSeek-R1-Distill-Qwen-7B (base) | 7B | 32K (según model card original) | MIT | Modelo de referencia con alineamiento intacto |
| Qwen2.5-7B-Instruct | 7B | 32K | Apache 2.0 | Alternativa generalista con alineamiento estándar |

La comparación de rendimiento con alternativas no está disponible: el autor no publica MMLU, HumanEval ni GSM8K, por lo que no es posible situar el modelo frente a sus pares en capacidades. La única ventaja documentada frente al base es la reducción de rechazos.

## Limitaciones y advertencias

- Ausencia total de benchmarks de capacidades: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones independientes que confirmen la "degradación cero" declarada por el autor.
- La abliteration elimina deliberadamente los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o inseguro; no debe desplegarse en producción orientada al público sin guardarraíles externos.
- Riesgo elevado de alucinación inherente a los modelos de razonamiento destilados de 7B, agravado por la falta de evaluación.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe más allá del inglés de los ejemplos.
- Longitud de contexto no especificada en esta ficha; debe consultarse la configuración del modelo base.
- Repositorio con cero descargas y cero likes, creado y actualizado el mismo día: no hay evidencia de uso ni validación por la comunidad.
- La model card incluye rutas locales del autor (/Users/pranil/...) en el código de ejemplo, lo que indica que no se ha revisado para distribución general.
- Aunque la licencia declarada es Apache 2.0, el uso comercial de un modelo sin censura conlleva responsabilidad legal sobre el contenido generado; conviene revisar las condiciones del modelo base y del framework.
- El método ARA y la invariancia de norma de filas no cuentan con publicación revisada por pares en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/DeepSeek-R1-Distill-Qwen-7B-BYM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
