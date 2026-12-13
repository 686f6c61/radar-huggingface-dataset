# zacking121113/dominion-own

## Resumen

Dominion Own es un ajuste fino (fine-tune) del modelo Qwen3-1.7B, publicado por el usuario zacking121113 en Hugging Face bajo licencia Apache 2.0. Se distribuye en formato GGUF y está etiquetado como "dominion-gpt", lo que sugiere que su propósito es servir como motor conversacional del sitio web Dominion GPT, donde según la model card se ejecuta directamente en el navegador. El modelo conserva la arquitectura y el tamaño del Qwen3-1.7B original: 1.720.574.976 parámetros totales y un repositorio de 1,1 GB, coherente con una cuantización GGUF de pocos bits.

La relevancia de esta ficha es limitada pero concreta: se trata de un derivado de un modelo base bien conocido (Qwen3-1.7B, de Alibaba), lo que permite razonar sobre sus capacidades a partir de la arquitectura heredada, aunque el autor no documenta el proceso de ajuste, los datos utilizados ni evaluaciones. No hay información publicada sobre idiomas soportados, pipeline de la tarea ni resultados de benchmarks.

Para desarrolladores e investigadores, Dominion Own es interesante principalmente como ejemplo de despliegue de un LLM pequeño en el navegador mediante GGUF, y como caso de fine-tune comunitario sobre Qwen3. Cualquier evaluación rigurosa debe hacerse contra el modelo base Qwen3-1.7B, ya que el autor no aporta evidencia de mejora.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el base Qwen3-1.7B soporta hasta 32.768 tokens, dato no confirmado para este fine-tune) |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-1.7B: un transformer decoder-only denso con atención por consultas agrupadas (GQA) y las innovaciones propias de la familia Qwen3, como el modo de razonamiento con etiquetas think y la alternancia entre modos de pensamiento y respuesta directa. El tamaño de 1.720 millones de parámetros coincide con el del modelo base, por lo que no hubo cambios estructurales en el ajuste.

No se dispone de información sobre el proceso de entrenamiento: ni el número de tokens de ajuste, ni la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT. La model card se limita a indicar que es un fine-tune de Qwen3-1.7B orientado a ejecutarse en el navegador dentro del sitio Dominion GPT. Tampoco se documenta ninguna innovación técnica adicional más allá de la cuantización GGUF para despliegue ligero.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Razonamiento en modo thinking mediante etiquetas think (capacidad del base Qwen3, no verificada en este fine-tune).
- Generación de código y resolución de problemas matemáticos básicos, dentro de las capacidades de un modelo de 1,7 mil millones de parámetros.
- Soporte de tool calling y function calling: el base Qwen3 lo incluye, pero no hay confirmación de que el ajuste lo preserve.
- Capacidades multilingües: no documentadas para este modelo; el base Qwen3 cubre más de 100 idiomas.
- Ejecución en navegador mediante GGUF, lo que permite inferencia local sin servidor.

## Casos de uso

- Asistente conversacional embebido en web: el formato GGUF permite cargar el modelo en el navegador del usuario mediante WebGPU o WASM, ofreciendo respuestas sin enviar datos a un servidor y con latencia dependiente del dispositivo del cliente.
- Chat de soporte en páginas estáticas: al ejecutarse en el cliente, se puede integrar en sitios sin backend de inferencia, reduciendo costes de infraestructura para consultas frecuentes y de baja complejidad.
- Demostraciones educativas de LLM en el navegador: útil para talleres y tutoriales donde se quiere mostrar el funcionamiento de un modelo de 1,7B sin instalación de software.
- Prototipado rápido de fine-tunes sobre Qwen3: sirve como plantilla para experimentar con ajustes comunitarios y comparar contra el base en tareas conversacionales.
- Generación de texto offline en aplicaciones de escritorio: con llama.cpp u Ollama, el GGUF se puede ejecutar en portátiles modestos para tareas de redacción y resumen de documentos cortos.
- Filtrado y clasificación de texto ligero: para etiquetado de mensajes o extracción de entidades en pipelines con recursos limitados, siempre que se valide la calidad frente al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 y 2,5 GB según la cuantización GGUF (Q4_K_M ronda 1,1 GB de pesos más overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen amplio.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más; también puede ejecutarse en CPU con llama.cpp a velocidades moderadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y entornos de navegador compatibles con GGUF (WebGPU/WASM). vLLM y TGI no son la vía natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput: no disponibles; en navegador dependerá del hardware del cliente y del backend WebGPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dominion Own | 1,72B | no disponible | Apache 2.0 | GGUF | Fine-tune comunitario de Qwen3-1.7B |
| Qwen3-1.7B | 1,72B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo base original, con benchmarks publicados |
| Llama 3.2 1B | 1,24B | 131.072 tokens | Llama 3.2 Community | safetensors, GGUF | Alternativa de tamaño similar con contexto mayor |
| Gemma 3 1B | 1B | 32.768 tokens | Gemma Terms | safetensors, GGUF | Modelo pequeño de Google con licencia restrictiva |

## Limitaciones y advertencias

- No hay información sobre sesgos: al ser un fine-tune no documentado, se desconocen los sesgos introducidos por los datos de ajuste.
- Riesgo de alucinación elevado: los modelos de 1,7B tienden a inventar hechos con más frecuencia que modelos mayores, y no hay evaluaciones que lo cuantifiquen.
- Idiomas no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas sin pruebas propias.
- Contexto no confirmado: aunque el base soporta 32.768 tokens, el ajuste podría haber reducido la ventana efectiva; conviene verificarlo.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-1.7B conviene revisar también los términos del modelo base.
- Sin adopción ni validación comunitaria: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de retroalimentación externa sobre su calidad.
- Fecha de creación inusual (2026) en los metadatos de Hugging Face; conviene tratar la información con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zacking121113/dominion-own
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
