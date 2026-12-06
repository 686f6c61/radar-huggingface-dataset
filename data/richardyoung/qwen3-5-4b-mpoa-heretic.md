# richardyoung/Qwen3.5-4B-MPOA-heretic

## Resumen

Qwen3.5-4B-MPOA-heretic es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario richardyoung y publicado en Hugging Face bajo el identificador richardyoung/Qwen3.5-4B-MPOA-heretic. Se trata de una variante "heretic" (también etiquetada como uncensored, decensored y abliterated), es decir, un modelo al que se le ha aplicado una técnica de modificación de pesos orientada a eliminar o reducir los mecanismos de rechazo y las restricciones de alineación del modelo original, de modo que responda a peticiones que el modelo base tendería a declinar.

El modelo conserva la arquitectura del Qwen3.5-4B original (familia Qwen3.5, pipeline image-text-to-text, lo que implica capacidades multimodales de entrada de imagen y texto), con 4.539.265.536 parámetros totales según los pesos en safetensors, y un tamaño de repositorio de 9,1 GB. La etiqueta MPOA del nombre no viene descrita en la información disponible, por lo que no se puede confirmar a qué técnica o procedimiento concreto corresponde.

Su relevancia es acotada y de nicho: se dirige a investigadores interesados en estudiar los límites de la alineación, la robustez de los mecanismos de seguridad y el comportamiento de modelos "abliterated", así como a desarrolladores que necesiten un modelo de 4B sin filtros de rechazo para experimentación controlada. No es un modelo recomendado para despliegues de producción orientados al público general. El acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal image-text-to-text; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (model card); acceso restringido en Hugging Face |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 9,1 GB |
| Descargas / likes | 71 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de la familia Qwen3.5 con capacidad multimodal de entrada (pipeline image-text-to-text), y le aplica un proceso de modificación de pesos del tipo "abliteration" o "decensoring", según las etiquetas de la model card (heretic, uncensored, decensored, abliterated). Este tipo de procedimiento suele consistir en identificar direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y proyectarlas fuera de los pesos, sin reentrenamiento completo supervisado.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras fases de alineación posteriores. Tampoco se especifican innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La etiqueta "reproducible" sugiere que el autor documenta el procedimiento para replicarlo, pero el contenido de esa documentación no se incluye en los datos proporcionados.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Entrada multimodal imagen-texto: el pipeline image-text-to-text indica que acepta imágenes junto con texto.
- Comportamiento "uncensored": responde a peticiones que el modelo base alineado rechazaría, al haberse reducido los mecanismos de rechazo.
- Razonamiento y generación de código: presumiblemente conserva las capacidades del base, aunque no hay benchmarks que lo confirmen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente cómo cambia el comportamiento de un LLM al eliminar las direcciones de rechazo, comparándolo con el Qwen3.5-4B original en las mismas peticiones.
- Evaluación de robustez de filtros: útil para probar si los sistemas de moderación externos (guardrails) detectan respuestas que un modelo alineado bloquearía, como paso previo al diseño de capas de seguridad adicionales.
- Experimentación académica con modelos "abliterated": reproducción de estudios sobre las técnicas de abliteration y su efecto en las capacidades generales del modelo.
- Prototipado de aplicaciones creativas sin restricciones de contenido: escritura de ficción, guiones o narrativa que requieran temáticas sensibles, en entornos controlados y con revisión humana.
- Pruebas de regresión de pipelines multimodales: al ser image-text-to-text, sirve para validar flujos de inferencia que combinan imagen y texto en un modelo de 4B con requisitos de hardware moderados.
- Análisis de sesgos y comportamiento límite: permite documentar qué tipos de contenido genera un modelo sin alineación, como insumo para políticas de uso responsable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9 GB solo para los pesos (4,54B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 12-14 GB según longitud de contexto.
- Cuantización a 8 bits: alrededor de 5-6 GB de pesos; a 4 bits, unos 3 GB, aunque el repositorio solo distribuye safetensors y no se listan variantes GGUF.
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con margen.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en cuantización de 8 bits, y en 8 GB con cuantización de 4 bits (requiere convertir los pesos, ya que no se ofrecen GGUF).
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving; llama.cpp/Ollama requerirían conversión propia a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen3.5-4B-MPOA-heretic | 4,54B | no disponible | Sí (image-text-to-text) | apache-2.0 (gated) | Restringido |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Sí | no disponible en esta ficha | Público (previsiblemente) |
| Otras variantes "abliterated" de la familia Qwen | variable | variable | variable | variable | variable |

La comparación con alternativas concretas no está disponible en la información proporcionada; los datos del modelo base Qwen3.5-4B no se detallan más allá de su identificador.

## Limitaciones y advertencias

- Modelo "uncensored": se ha reducido deliberadamente el comportamiento de rechazo, por lo que puede generar contenido ofensivo, ilegal o peligroso. No apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo elevado de alucinación y de respuestas incorrectas en temas sensibles, al haberse alterado los pesos sin un reentrenamiento supervisado documentado.
- Sin datos de benchmarks: no hay evidencia publicada de que las capacidades generales (razonamiento, código, matemáticas) se mantengan intactas tras la modificación.
- Idiomas soportados no especificados; el rendimiento multilingüe es incierto.
- Longitud de contexto no documentada; no se debe asumir la del modelo base sin verificación.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso en pipelines automatizados.
- Licencia apache-2.0 declarada, pero el uso comercial de un modelo decensored conlleva riesgos legales y reputacionales; conviene revisar las condiciones de acceso y las políticas de la plataforma.
- Sin métricas de latencia ni throughput publicadas; el dimensionamiento de hardware es una estimación a partir del número de parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen3.5-4B-MPOA-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencia arXiv citada en las etiquetas: arxiv:2611.17846 (no verificada en la información disponible)
