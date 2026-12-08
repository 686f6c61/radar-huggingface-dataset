# reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored

## Resumen

DiStil-Qwen3-1.7B-uncensored es un modelo de lenguaje de 2.031.739.904 parámetros (1,7B efectivos) desarrollado por reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Se trata de un ajuste supervisado (SFT) sobre Qwen3-1.7B cuyo objetivo declarado es eliminar los comportamientos de rechazo impuestos por el alineamiento, preservando las capacidades de razonamiento y generación del modelo base. La intervención se presenta como puramente superficial: no hay modificaciones arquitectónicas ni cambios en el tokenizador.

El modelo forma parte de una cadena de destilación propietaria basada en lo que el autor denomina "Discrepancy Calculus" (DISC), un marco de teoría de la medida que descompone la distribución del profesor en componentes suaves, de salto y de Cantor para cuantificar el desajuste estructural local que la divergencia KL promedia. Según la model card, el entrenamiento se realizó con TRL sobre datos de instrucción sin censura, partiendo del modelo TopologicalQwen del mismo autor.

Su relevancia práctica es limitada pero específica: ofrece una ventana de contexto de 40.960 tokens en un tamaño de 1,7B parámetros, lo que lo sitúa en el segmento edge, y está pensado para consultas técnicas, analíticas y de investigación donde los filtros de seguridad de los modelos alineados suelen producir falsos positivos. La licencia no está declarada en la información disponible, lo que constituye un obstáculo relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible (existe una variante GGUF del modelo paralelo DistilQwen3-1.7B-uncensored, no de este) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Hidden size | 2.048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Intermediate size | 6.144 |
| Vocabulario | 151.936 |
| Modelo base | reaperdoesntknow/TopologicalQwen |
| Tamano del repo | 8,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de la familia Qwen3, con 28 capas, hidden size de 2.048, atención con grouped-query attention (16 cabezas de consulta y 8 de clave/valor) y una capa intermedia de 6.144. El vocabulario es de 151.936 tokens y la ventana de contexto alcanza los 40.960 tokens. No se trata de un modelo MoE ni híbrido SSM: es un transformer denso convencional.

El entrenamiento consistió en un ajuste supervisado (SFT) con TRL sobre datos de instrucción sin censura, partiendo del modelo TopologicalQwen. La model card insiste en que no hubo modificaciones arquitectónicas ni cambios en el tokenizador: la intervención se limita a desplazar la distribución de respuestas del modelo alejándola de los patrones de rechazo. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO. El marco teórico DISC que el autor asocia al modelo se describe como una herramienta de análisis de la discrepancia entre distribuciones, pero no se aportan métricas de su aplicación efectiva en este checkpoint concreto.

## Capacidades

- Generación de texto y razonamiento general heredados de Qwen3-1.7B, con la distribución de respuestas desplazada para reducir rechazos.
- Respuesta a consultas técnicas, analíticas y de investigación sin los filtros de seguridad que el autor considera propensos a falsos positivos.
- Soporte de plantilla de chat mediante `apply_chat_template` con roles de usuario y asistente.
- Capacidad multilingüe: no declarada explícitamente; el modelo base Qwen3 tiene cobertura multilingüe, pero no se confirma para este checkpoint.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking o razonamiento extendido: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (es un modelo de texto).
- Soporte de agentes y razonamiento multi-paso: no documentado por el autor.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo varía la distribución de respuestas al eliminar el SFT de rechazo, sirviendo como contrapunto controlado frente a Qwen3-1.7B alineado en experimentos de evaluación de sesgos y robustez.
- Análisis técnico y redacción especializada: para consultas de ingeniería, matemáticas aplicadas o revisión de literatura donde los modelos alineados añaden disclaimers innecesarios, el modelo responde directamente con 40.960 tokens de contexto para documentos largos.
- Generación de documentación interna: con 1,7B parámetros y contexto de 40K, puede procesar especificaciones y manuales extensos en una sola pasada en hardware de gama media.
- Prototipado rápido en edge: el tamaño reducido permite desplegarlo en GPUs de consumo para pruebas de concepto de asistentes conversacionales sin dependencia de API.
- Extracción y resumen de información en corpus técnicos: la ventana de 40K tokens facilita tareas de resumen de patentes, papers o informes sin troceado agresivo.
- Evaluación comparativa de cadenas de destilación: como eslabón base de la cadena DiStil → Disctil, sirve para medir el impacto incremental de las técnicas DISC frente al SFT convencional.
- Generación de código en entornos controlados: aunque no se documenta tool calling, el modelo base Qwen3 tiene competencia en código; conviene validar la calidad tras el SFT antes de usarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 5 y 6 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: unos 2,1 GB de pesos; en 4 bits, alrededor de 1,1 GB.
- GPU recomendadas: A100 o H100 para throughput alto en BF16; RTX 4090, RTX 3090 o RTX 4080 para inferencia interactiva en BF16 con contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16; en 4 bits cabría en GPUs de 4-6 GB, aunque no se distribuye una variante GGUF oficial de este checkpoint.
- Opciones de despliegue: transformers (según el ejemplo de la model card), vLLM y TGI para servir en BF16; llama.cpp u Ollama requerirían conversión a GGUF, no publicada para este modelo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DiStil-Qwen3-1.7B-uncensored | 2,03B | 40.960 | no disponible | Hugging Face (436 descargas) | SFT sin censura sobre TopologicalQwen |
| Qwen3-1.7B (oficial) | 1,7B | 32.768 (ampliable) | Apache 2.0 | Hugging Face, ampliamente distribuido | Modelo base alineado, con rechazos |
| DistilQwen3-1.7B-uncensored | 1,7B | no disponible | no disponible | Hugging Face (351 descargas) | Variante paralela del mismo autor, con GGUF disponible |
| Disctil-Qwen3-1.7B | 1,7B | no disponible | no disponible | Hugging Face (286 descargas) | Refinamiento DISC de este modelo |

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar comportamientos de rechazo, lo que implica un riesgo elevado de generar contenido dañino, sesgado o inexacto sin salvaguardas. No es apto para aplicaciones orientadas al usuario final sin capas adicionales de moderación.
- La licencia no está declarada, por lo que no se puede confirmar si el uso comercial está permitido; esto es un bloqueante para producción empresarial.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de que el SFT sin censura preserve las capacidades del modelo base; la afirmación de "preservar el razonamiento" es del autor y no está verificada de forma independiente.
- El marco teórico DISC y la cadena de destilación son propietarios y poco documentados fuera de la model card; la reproducibilidad es limitada.
- Riesgo de alucinación inherente a un modelo de 1,7B parámetros, agravado por la ausencia de datos de evaluación.
- Idiomas soportados no declarados; el comportamiento multilingüe puede degradarse respecto al Qwen3 original tras el SFT.
- El modelo base es TopologicalQwen, no Qwen3 oficial, por lo que las comparaciones directas con Qwen3-1.7B deben tomarse con cautela.
- No hay variante GGUF oficial de este checkpoint, lo que limita el despliegue en CPU o en hardware muy restringido.
- El repositorio incluye referencias a una publicación con DOI y a un paper de 2026 que no se han podido verificar de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo base TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Refinamiento DISC (Disctil-Qwen3-1.7B): https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante paralela (DistilQwen3-1.7B-uncensored): https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Variante GGUF del modelo paralelo: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodología "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Perfil del autor: https://huggingface.co/reaperdoesntknow
