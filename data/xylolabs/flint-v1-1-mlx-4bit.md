# Xylolabs/flint-v1.1-MLX-4bit

## Resumen

Flint v1.1 MLX 4-bit es una conversión cuantizada del modelo RecursiveSI/flint-v1.1, un transformer decoder-only de tipo mezcla de expertos (MoE) desarrollado por Recursive para tareas de agentes de código. El modelo original cuenta con 39.800 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, lo que lo sitúa en una categoría de eficiencia computacional interesante: capacidad de un modelo grande con coste de inferencia de uno mucho menor. Esta versión concreta, publicada por Xylolabs, adapta los pesos a formato MLX para su ejecución en Apple Silicon mediante mlx-lm, aplicando cuantización de 4 bits con 6 bits en las 167 proyecciones más sensibles a la cuantización.

El modelo está diseñado específicamente para investigar bases de código, corregir errores, implementar funcionalidades y escribir tests, con soporte de razonamiento, uso de herramientas multi-turno y generalización entre distintos arneses de agentes de código. La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 40.000 millones de parámetros en equipos de consumo con memoria unificada, algo impensable en su formato BF16 original, a costa de una degradación medible pero moderada en calidad (KL de divergencia de 0,81 en WikiText-2 y 74,33 % de acuerdo top-1 frente al modelo BF16).

La licencia Apache 2.0 y la disponibilidad de pesos en safetensors facilitan su uso comercial y su integración en pipelines locales. El repositorio ocupa 25 GB y está pensado para Mac Studio con 48 GB de memoria unificada o superiores, con una ventana de contexto documentada de 256K tokens en la configuración de 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) |
| Parámetros totales | 39.785.285.888 (39,8B) |
| Parámetros activos | Aproximadamente 2,5B por token, incluyendo la cabeza de salida |
| Longitud de contexto | 256K tokens (configuración documentada para la variante de 4 bits) |
| Tipos de cuantización | 4 bits con 6 bits en 167 proyecciones sensibles; existe variante MLX 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |
| Capas | 49: 2 densas seguidas de 47 MoE |
| Atención | 35 capas de ventana deslizante y 14 de atención completa |
| Ventana deslizante | 513 tokens (token actual y 512 precedentes) |
| Cabezas de atención | 32 cabezas de consulta y 4 de clave/valor; dimensión de cabeza 128 |
| Normalización de atención | RMSNorm QK por cabeza y sumideros de atención aprendidos por cabeza |
| Codificación posicional | RoPE en capas de ventana deslizante; sin codificación posicional en capas de atención completa |
| Expertos por capa MoE | 256 expertos enrutados, 6 seleccionados por token, más un experto compartido siempre activo |
| Tamaño del repositorio | 25,0 GB |
| Librería | mlx (mlx-lm) |

## Arquitectura y entrenamiento

Flint 1.1 es un transformer decoder-only con mezcla de expertos. Consta de 49 capas: las dos primeras son densas y las 47 restantes son capas MoE con 256 expertos enrutados cada una, de los cuales se seleccionan 6 por token, además de un experto compartido siempre activo. La atención combina 35 capas de ventana deslizante de 513 tokens con 14 capas de atención completa, lo que reduce el coste computacional en secuencias largas. Emplea 32 cabezas de consulta y 4 de clave/valor con dimensión de cabeza 128, normalización RMSNorm QK por cabeza y sumideros de atención aprendidos. La codificación posicional es RoPE en las capas de ventana deslizante y ausente en las capas de atención completa.

El modelo original se distribuye en BF16 con checkpoint, configuración, tokenizer, plantilla de chat y un kit de servicio SGLang. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card del modelo base menciona mejoras en codificación agéntica, uso de herramientas y generalización entre arneses respecto a Flint, así como una mayor robustez a la cuantización: la cuantización NVFP4 de 4 bits reduce la tasa de resolución en 1,2 puntos en Flint 1.1 frente a 3,4 puntos en Flint. Esta conversión MLX aplica 4 bits con 6 bits en las 167 proyecciones más sensibles, un esquema de cuantización mixta que busca preservar la calidad en las capas críticas.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Codificación agéntica: investigación de bases de código, corrección de errores, implementación de funcionalidades y escritura de tests.
- Uso de herramientas multi-turno (tool calling / function calling), con soporte para múltiples arneses de agentes (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex).
- Generalización entre arneses de codificación con bajas tasas de errores de llamada a herramientas (≤0,4 % en BF16).
- Razonamiento y resolución de tareas de búsqueda amplia (WideSearch) y seguimiento de instrucciones (IFEval).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito: la model card menciona soporte de razonamiento, aunque no se detalla el mecanismo (no se confirma el uso de etiquetas think en esta conversión).

## Casos de uso

- Investigación de bases de código: el modelo puede recorrer un repositorio, localizar funciones relevantes y responder preguntas sobre la arquitectura gracias a su ventana de contexto de 256K tokens y a su entrenamiento específico en tareas de exploración de código.
- Corrección automática de errores en producción: integrado en un arnés de agentes como Mini-SWE-Agent, puede recibir un informe de fallo, reproducir el error y proponer un parche, con una tasa de resolución del 76,6 % en SWE-bench Verified según la model card del modelo base.
- Implementación de funcionalidades a partir de especificaciones: el modelo traduce descripciones en lenguaje natural a cambios de código multi-archivo, apoyándose en su capacidad de razonamiento multi-paso y en el uso de herramientas para leer y escribir ficheros.
- Generación de tests unitarios: dado un módulo existente, el modelo puede inspeccionar sus dependencias y producir pruebas que cubran los casos límite, aprovechando su entrenamiento en tareas de escritura de tests.
- Asistente de terminal autónomo: con Terminal-Bench 2.1 como referencia (64,5 %), puede ejecutar comandos, interpretar la salida y encadenar acciones en un entorno de shell, adecuado para tareas de administración de sistemas y automatización de CI/CD.
- Ejecución local en Apple Silicon para desarrollo offline: al caber en 48 GB de memoria unificada en formato MLX 4-bit, permite disponer de un agente de código sin conexión ni coste de API en un Mac Studio, útil para entornos con requisitos de privacidad.
- Búsqueda y síntesis de información técnica: con 66,6 % en WideSearch (Item F1), puede rastrear documentación y repositorios para responder consultas de ingeniería con citas de fuentes.

## Benchmarks y rendimiento

Resultados del modelo base Flint 1.1 (BF16) según la model card del autor. No se han publicado resultados de benchmarks específicos para esta conversión MLX 4-bit más allá de las métricas de divergencia frente al BF16.

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 | 64,5 % |
| SWE-bench Pro v2 | 91,5 % |
| SWE-bench Verified | 76,6 % |
| MCP-Atlas (filtrado) | 66,8 % |
| WideSearch (Item F1) | 66,6 % |
| IFEval | 96,2 % |

Métricas de fidelidad de la cuantización MLX frente a Flint 1.1 BF16 (chunks de 512 tokens de WikiText-2, chat y texto reservado):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 42,30 GB | 0,290489 | 87,07 % | 0,214646 | 89,98 % | 0,276756 | 87,82 % |
| MLX 4-bit mix | 24,94 GB | 0,812588 | 74,33 % | 0,611345 | 80,43 % | 0,765404 | 75,95 % |

## Requisitos de hardware

- VRAM estimada: 24,9 GB para la variante MLX 4-bit; 42,3 GB para la variante MLX 8-bit.
- GPU recomendadas: Apple Silicon con memoria unificada. La model card cita Mac Studio M5 Max (40 núcleos de GPU) con 48 GB o 64 GB, Mac Studio M5 Ultra con 96 GB, 256 GB o 512 GB (80 núcleos de GPU).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de al menos 48 GB para la variante de 4 bits. No se documenta soporte para GPU NVIDIA en esta conversión concreta; el modelo base ofrece un kit de servicio SGLang y variantes cuantizadas para NVIDIA preparadas por separado.
- Opciones de despliegue: mlx-lm (requiere la rama main posterior a la etiqueta v0.32.2, commit 2d4df8d9, y MLX 0.32.5). Comandos: `mlx_lm.generate` y `mlx_lm.chat`. Para el modelo base, SGLang.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card menciona comparaciones internas con Flint (versión anterior) en robustez a cuantización y en tasas de resolución entre arneses, pero no ofrece una tabla comparativa con modelos de otros desarrolladores. Se indica "no disponible" para una comparativa externa fiable.

## Limitaciones y advertencias

- Degradación por cuantización: la variante de 4 bits pierde aproximadamente 13 puntos de acuerdo top-1 en WikiText-2 frente a la de 8 bits (74,33 % frente a 87,07 %) y presenta una KL de 0,81, lo que puede afectar a tareas que requieran precisión fina.
- Contexto efectivo reducido: aunque se documentan 256K tokens, la combinación de ventana deslizante de 513 tokens en 35 capas y atención completa en 14 capas puede limitar el rendimiento en dependencias de largo alcance; conviene validar en el caso de uso concreto.
- Idiomas: no se especifican los idiomas soportados, por lo que no se garantiza un rendimiento multilingüe más allá del inglés técnico.
- Sesgos: no se documentan análisis de sesgos en la información proporcionada.
- Alucinación: como todo modelo generativo, puede producir código o referencias inexistentes; en tareas agénticas conviene validar los parches y comandos antes de aplicarlos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el fichero NOTICE con el registro de conversión y cuantización.
- Dependencia de versión: requiere una versión concreta de mlx-lm (posterior a v0.32.2) y MLX 0.32.5; otras versiones pueden no cargar el modelo correctamente.
- Errores de llamada a herramientas: aunque la model card reporta tasas ≤0,4 % en BF16, en la variante de 4 bits no se documentan métricas específicas de errores de tool calling, solo la fidelidad global frente a BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Organización Recursive en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentación de Recursive: https://docs.recursive.com/getting-started
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm (commit usado): https://github.com/ml-explore/mlx-lm/tree/2d4df8d94a80c0f9f8794e54fafee08728b04fc6
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
