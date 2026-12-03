# paloik/Ternary-Bonsai-2.5-27B-OpenVINO

## Resumen

Ternary-Bonsai-2.5-27B-OpenVINO es una conversión experimental al formato OpenVINO del modelo Ternary-Bonsai-2.5-27B, desarrollado originalmente por PrismML. El trabajo de conversión lo publica el usuario paloik en Hugging Face bajo licencia Apache 2.0. El objetivo es ofrecer una variante ternaria (pesos de muy baja precisión) del modelo base Qwen3.5 de 27B de parámetros, ejecutable mediante el runtime OpenVINO GenAI en hardware Intel.

El repositorio se encuentra en estado explícitamente roto y en desarrollo. La model card advierte que todas las ramas publicadas (`main`, `int4-universal` e `internary-u2-arc`) contienen conversiones defectuosas: la inferencia entra en bucles de repetición tras el eco del prompt y genera salidas corruptas. El autor mantiene la advertencia activa hasta que pasen pruebas automáticas estrictas de anti-bucle y coherencia.

Por tanto, esta ficha documenta un artefacto experimental no apto para producción. Su interés es principalmente técnico: explora la viabilidad de pesos ternarios sobre una arquitectura Qwen3.5 de 27B empaquetada para OpenVINO, con un tamaño de repositorio de 81 GB que sugiere múltiples variantes de cuantización almacenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 27B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (rama principal), int4 universal (`int4-universal`), 2-bit experimental (`internary-u2-arc`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (librería `openvino`, runtime `openvino-genai`) |

## Arquitectura y entrenamiento

El modelo base es Ternary-Bonsai-2.5-27B de PrismML, una variante ternaria de un modelo de la familia Qwen3.5 con 27.000 millones de parámetros. La model card no detalla la arquitectura interna más allá del tag `qwen3_5_text`, por lo que se asume un transformer decoder-only estándar de la familia Qwen, sin confirmación de detalles como atención lineal, MoE o número de capas.

No se dispone de información sobre el proceso de entrenamiento del modelo base: número de tokens, composición del dataset, uso de RLHF o DPO, ni la técnica concreta de ternarización aplicada. La conversión a OpenVINO es un trabajo de empaquetado y cuantización posterior, no un reentrenamiento. El repositorio incluye tres ramas con esquemas de precisión distintos (ternaria, int4 y 2-bit), lo que indica experimentación con múltiples configuraciones de compresión.

## Capacidades

- Generación de texto: capacidad esperada por herencia del modelo base Qwen3.5, aunque actualmente inutilizable por los bucles de repetición documentados.
- Razonamiento y código: presumibles en el modelo base, sin verificación en esta conversión.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

Ninguna de estas capacidades está validada en el artefacto publicado; el autor indica explícitamente que la inferencia produce salidas corruptas.

## Casos de uso

- Evaluación de viabilidad de pesos ternarios en OpenVINO: investigadores de compresión de modelos pueden inspeccionar las tres ramas para estudiar cómo se degrada la coherencia al bajar de int4 a 2 bits y a ternario.
- Desarrollo de pipelines de cuantización: el repositorio sirve como referencia de estructura de conversión OpenVINO IR para modelos de 27B, aunque el resultado sea defectuoso.
- Reproducción de fallos de bucle: equipos que trabajen en decodificación pueden usar este artefacto como caso de estudio de bucles de repetición tras eco de prompt.
- Pruebas de runtime OpenVINO GenAI: validar el comportamiento del runtime con pesos de muy baja precisión en hardware Intel.
- Benchmarking de hardware Intel: medir throughput y consumo de memoria de un modelo de 27B en formato ternario, aun con salidas incorrectas.
- Base para futuras correcciones: el autor planea publicar builds corregidas; este repositorio documenta el punto de partida del trabajo.

Ninguno de estos casos implica uso en producción ni servicio a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 81 GB, pero incluye varias ramas; una sola variante ternaria de 27B debería ocupar sustancialmente menos que los ~54 GB de pesos en FP16, aunque no se confirma el tamaño por rama.
- GPU recomendadas: el formato OpenVINO está orientado a hardware Intel (CPU, iGPU y GPU Arc). No se documentan requisitos para GPUs NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; la rama `internary-u2-arc` sugiere orientación a GPUs Intel Arc.
- Opciones de despliegue: OpenVINO GenAI (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Estado |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-OpenVINO (este) | 27B | no disponible | Ternaria / int4 / 2-bit | Apache 2.0 | Experimental, roto |
| Ternary-Bonsai-2.5-27B (PrismML, original) | 27B | no disponible | Ternaria | no disponible | Base de referencia |
| Modelos Qwen3.5 de 27B en FP16/BF16 | 27B | no disponible | 16-bit | no disponible | Estándar de comparación |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto roto: todas las ramas producen bucles de repetición y salidas corruptas; el autor prohíbe su uso.
- No apto para producción: no debe desplegarse en ningún servicio.
- Sin validación de capacidades: no hay evidencia de que el modelo base conserve razonamiento, código o multilingüismo tras la ternarización.
- Idiomas no declarados: se desconoce el soporte lingüístico real de esta conversión.
- Sesgos: no documentados; se heredarían los del modelo base, sin evaluación disponible.
- Riesgo de alucinación: elevado e incontrolable mientras persistan los bucles de repetición.
- Licencia Apache 2.0: permite uso comercial del artefacto, pero su estado defectuoso lo hace inviable.
- Hardware: dependencia del ecosistema OpenVINO e Intel; no hay soporte documentado para otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paloik/Ternary-Bonsai-2.5-27B-OpenVINO
- Modelo base (PrismML Ternary-Bonsai-2.5-27B): no disponible en la información proporcionada
- Documentación de OpenVINO GenAI: no disponible en la información proporcionada
