# steampunque/gpt-oss-20b-MP-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF de precisión mixta (mixed precision, MP) del modelo `openai/gpt-oss-20b`, publicada por el usuario steampunque. No es un modelo nuevo: es una reempaquetación en formato GGUF pensada para ejecución local con llama.cpp, en la que cada capa del transformer recibe un nivel de cuantización distinto (mayoritariamente MXFP4, con capas seleccionadas en Q8_0 y embeddings/salida en Q4_0) con el objetivo declarado de estabilizar la generación con decodificación greedy.

El modelo base, gpt-oss-20b de OpenAI, es un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 20.900 millones de parámetros totales y alrededor de 3.600 millones activos por token, entrenado con un modo de razonamiento explícito y licencia Apache 2.0. Este fork hereda esas características y añade una capa de cuantización híbrida que, según el autor, busca mitigar problemas de inestabilidad numérica observados en llama.cpp.

La relevancia de esta ficha es doble: por un lado documenta una alternativa de despliegue local de un modelo abierto de OpenAI; por otro, advierte de un problema técnico serio y documentado por el propio autor (bucles de repetición con muestreo greedy) que afecta a la viabilidad del artefacto en producción. El repositorio tiene 2.295 descargas y 1 like en el momento de la consulta, y un tamaño de 37,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), cuantizado a GGUF con precisión mixta por capa |
| Parametros totales | 20.914.757.184 (≈20,9 B) |
| Parametros activos | ≈3,6 B por token (dato del modelo base; el repositorio no lo explicita) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base soporta 131.072 tokens; no confirmado aquí) |
| Tipos de cuantizacion | MXFP4 (capas 0-1 y 3-22), Q8_0 (capas 2 y 23), token embedding Q4_0, output tensor Q4_0; variante E quant Q4_E_H con mezcla Q4_0/Q4_K/Q5_K/Q6_K/Q8_0/F16/F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 37,8 GB |
| Fecha de creación | 2025-08-06 |
| Última actualización | 2026-12-05 |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer con capas de atención y bloques MoE (expertos con proyecciones `ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`), tal como se deduce de las definiciones de capas incluidas en la model card. Incluye además un componente SSM (`ssm` aparece como tipo de tensor en la definición E quant), lo que sugiere una arquitectura híbrida atención/SSM, aunque el repositorio no detalla la proporción ni el diseño exacto. El modelo base fue entrenado por OpenAI con datos no especificados en esta información, e incorpora un modo de razonamiento con etiquetas think y tokens de formato de generación.

La contribución de este repositorio no es el entrenamiento, sino la cuantización. El autor aplica una estrategia de precisión mixta capa a capa: la mayoría de capas en MXFP4, dos capas en Q8_0 (2 y 23) y embeddings/salida en Q4_0. El objetivo declarado es introducir un nivel controlado de no linealidad que compense un supuesto bug en las layer norms de llama.cpp para este modelo, que según el autor satura las distribuciones de probabilidad de salida y provoca bucles de repetición. No hay datos de número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno (el repositorio está etiquetado como `conversational`).
- Razonamiento explícito mediante etiquetas think, heredado del modelo base.
- Generación de código y matemáticas (capacidad del modelo base gpt-oss-20b; no verificada específicamente en este cuantizado).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo tras una API compatible con OpenAI.
- Soporte de tool calling / function calling: no confirmado en la información de este repositorio; el modelo base lo soporta.
- Capacidades multilingües: no disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en este artefacto.
- Capacidad de visión o audio: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el formato GGUF y la cuantización MXFP4/Q4_0 permiten cargar los ~21 B de parámetros en dos RTX 4070 (configuración usada por el propio autor con offload CUDA y RPC), útil para prototipado sin depender de la nube.
- Experimentación con razonamiento explícito: el modo think del modelo base permite probar cadenas de razonamiento en tareas de matemáticas y lógica, siempre con temperatura 1.0 y top-k 1 para evitar los bucles de repetición documentados.
- Servicio conversacional de baja concurrencia: con `endpoints_compatible` puede exponerse tras una API tipo OpenAI para chatbots internos, aunque la inestabilidad con greedy sampling limita su uso en producción sin supervisión.
- Evaluación comparativa de cuantizaciones: el repositorio documenta con detalle las capas y flags usados, lo que lo convierte en un caso de estudio para investigar el impacto de la precisión mixta en la estabilidad de la decodificación.
- Investigación sobre estabilidad numérica: útil para reproducir el supuesto bug de layer norms en llama.cpp y comparar con la variante E quant Q4_E_H.
- Generación de código asistida en local: si el modelo base conserva sus capacidades de código tras la cuantización, podría integrarse en editores o pipelines de CI/CD, aunque no hay benchmarks que lo confirmen en este artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona mediciones de perplejidad (PPL) que empeoran con el tiempo en llama.cpp, pero no proporciona valores numéricos concretos.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 37,8 GB, aunque el autor reporta ejecución con offload completo en 2× RTX 4070 (24 GB de VRAM total) más RPC, lo que sugiere que la cuantización efectiva es menor que el tamaño del repo (que incluye múltiples variantes).
- GPU recomendadas: el autor valida con 2× RTX 4070; para offload completo sin RPC se necesitaría una GPU con ≥24 GB (RTX 3090/4090, A100 40 GB, H100).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con offload parcial o en 2× RTX 4070; también en CPU pura con `-ot exps=CPU`.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (si se importa el GGUF), y servidores compatibles con endpoints. vLLM y TGI no soportan GGUF de forma nativa para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| steampunque/gpt-oss-20b-MP-GGUF | 20,9 B (≈3,6 B activos) | No disponible | Apache 2.0 | GGUF | Cuantización MP inestable con greedy; requiere temp=1.0 |
| openai/gpt-oss-20b | 20,9 B (≈3,6 B activos) | 131.072 (según modelo base) | Apache 2.0 | safetensors | Modelo original, referencia de estabilidad |
| Qwen3-30B-A3B (referencia del autor) | 30 B (≈3 B activos) | 131.072 | Apache 2.0 | safetensors/GGUF | El autor lo cita como ejemplo de buena estabilidad con greedy sampling |

## Limitaciones y advertencias

- Inestabilidad numérica grave: el autor documenta que el modelo entra en bucles de repetición con decodificación greedy en todos los prompts, y que solo funciona aceptablemente con TEMP=1.0 y TOPK=1.
- Posible bug en llama.cpp: el autor atribuye el problema a las layer norms y al swiglu con clip del modelo base; no hay confirmación oficial de OpenAI ni del equipo de llama.cpp en esta información.
- Regresión observada: en la actualización de diciembre de 2026 el autor reporta que la cuantización MXFP4_H es ahora significativamente más inestable que antes y con mayor perplejidad, lo que sugiere una regresión en llama.cpp.
- Riesgo de alucinación: inherente al modelo base; no cuantificado en este repositorio.
- Idiomas: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el estado técnico del artefacto desaconseja su uso en producción sin validación exhaustiva.
- Sesgos: no documentados en la información proporcionada.
- El repositorio incluye una variante E quant (Q4_E_H) descrita como más estable, pero la información disponible está truncada y no se detallan sus resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steampunque/gpt-oss-20b-MP-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
