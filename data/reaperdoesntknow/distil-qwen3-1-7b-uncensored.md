# reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored

## Resumen

DiStil-Qwen3-1.7B-uncensored es un modelo de lenguaje de 2.031.739.904 parámetros (aproximadamente 2,03B, con 1,7B efectivos según el autor) desarrollado por reaperdoesntknow bajo la división de investigación de Convergent Intelligence LLC. Se trata de un ajuste supervisado (SFT) sobre el modelo TopologicalQwen, a su vez derivado de la familia Qwen3, orientado a eliminar los comportamientos de rechazo impuestos por el alineamiento manteniendo las capacidades de razonamiento y generación del modelo base. El modelo se presenta como la base de una cadena de destilación que continúa en Disctil-Qwen3-1.7B.

La propuesta central es un modelo "sin censura" (uncensored) que responde a la instrucción tal cual se formula, sin filtrar mediante heurísticas de seguridad que, según el autor, fallan con frecuencia en consultas técnicas, analíticas y de investigación legítimas. Arquitectónicamente es un transformer denso tipo Qwen3ForCausalLM, sin modificaciones estructurales respecto al modelo base: la intervención es puramente SFT sobre la superficie de respuesta.

Es relevante ahora por su orientación a despliegue en el borde (edge) gracias a su tamaño reducido y a una ventana de contexto de 40.960 tokens, y por formar parte de una serie de destilación con metodología propia (Discrepancy Calculus, DISC) publicada con DOI. No obstante, la información pública disponible es escasa: no hay benchmarks, licencia declarada ni idiomas especificados, lo que limita seriamente su evaluación para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer denso, decoder-only) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos según el autor) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en esta ficha; existe una variante GGUF del modelo paralelo DistilQwen3-1.7B-uncensored |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Hidden size | 2.048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Intermediate size | 6.144 |
| Vocabulario | 151.936 tokens |
| Modelo base | reaperdoesntknow/TopologicalQwen |
| Tamano del repositorio | 8,1 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Qwen3ForCausalLM del modelo base sin modificaciones: 28 capas, hidden size de 2.048, atención con grouped-query attention (16 cabezas de consulta y 8 de clave-valor) y una capa intermedia de 6.144. El vocabulario es de 151.936 tokens, coherente con el tokenizador de Qwen3. La ventana de contexto es de 40.960 tokens. No se trata de un modelo MoE: todos los parámetros están activos en cada paso de inferencia.

El entrenamiento consistió en un ajuste supervisado (SFT) con TRL sobre datos de instrucciones sin censura, con el objetivo declarado de desplazar la distribución de respuestas del modelo base lejos de los patrones de rechazo. El autor no documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card enmarca el trabajo en un marco teórico propio, Discrepancy Calculus (DISC), que descompone la distribución del profesor en componentes suaves, de salto y de Cantor mediante la Mesh Fundamental Identity, y define un operador de discrepancia que cuantifica el desajuste estructural local que la divergencia KL promedia. No se aportan métricas que validen empíricamente este marco en el modelo.

## Capacidades

- Generación de texto e instrucciones generales, heredadas del modelo base Qwen3.
- Razonamiento y generación de código y matemáticas, presumiblemente conservados del base, aunque no hay evaluaciones publicadas que lo confirmen.
- Respuesta directa a consultas técnicas y analíticas sin rechazos por heurísticas de seguridad (propósito declarado del ajuste).
- Soporte de plantilla de chat mediante `apply_chat_template` con roles de sistema, usuario y asistente.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponible (no documentado).

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve como contrapunto controlado para estudiar cómo el SFT sin censura altera la distribución de respuestas y qué capacidades se preservan, comparándolo con el Qwen3 original y con TopologicalQwen.
- Generación de documentación técnica sensible: para redactar análisis de vulnerabilidades, guías de explotación en entornos de laboratorio o material de formación en ciberseguridad donde los filtros de seguridad de modelos alineados suelen bloquear consultas legítimas.
- Procesamiento de textos largos en el borde: con 40.960 tokens de contexto y ~2B parámetros, es viable para resumir y analizar documentos extensos en hardware modesto, sin depender de la nube.
- Asistente de código en local: integrable en entornos de desarrollo con restricciones de privacidad, donde el código no puede salir de la máquina; su tamaño permite ejecución en GPU de consumo.
- Generación creativa sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas adultos o controvertidos, donde los modelos alineados aplican rechazos.
- Base para destilación e investigación metodológica: al ser el primer eslabón de la cadena DiStil → Disctil, sirve como punto de partida para experimentos de destilación con la metodología DISC descrita por el autor.
- Evaluación comparativa de robustez: útil para medir la degradación de capacidades (razonamiento, código) tras eliminar el alineamiento, un aspecto poco documentado en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 4,1 GB solo para pesos (2,03B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 5 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~2,1 GB de pesos; en 4 bits: ~1,1 GB de pesos, con margen adicional para contexto.
- GPU recomendadas: A100, H100 o L40S para despliegue de alta concurrencia; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia individual en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16; en cuantización de 4 bits puede ejecutarse en GPUs de 4-6 GB e incluso en CPU.
- Opciones de despliegue: transformers (según el ejemplo de la model card), vLLM y TGI para servidor; llama.cpp y Ollama requerirían una conversión a GGUF, ya que el repositorio solo publica safetensors (existe una variante GGUF del modelo paralelo DistilQwen3-1.7B-uncensored).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DiStil-Qwen3-1.7B-uncensored | ~2,03B | 40.960 | no disponible | Hugging Face (453 descargas) | SFT sin censura sobre TopologicalQwen |
| Qwen3-1.7B (original) | ~2,03B | 32.768 (según versión) | Apache 2.0 (según la familia Qwen3) | Hugging Face, ampliamente disponible | Modelo base alineado, con benchmarks publicados |
| Disctil-Qwen3-1.7B | ~2,03B | no disponible | no disponible | Hugging Face (286 descargas) | Refinamiento DISC de este mismo modelo |
| DistilQwen3-1.7B-uncensored | ~2,03B | no disponible | no disponible | Hugging Face (351 descargas), con variante GGUF | Variante paralela de destilación sin censura |

La comparación con Qwen3-1.7B original es la más relevante: comparten arquitectura y tamaño, pero el modelo original cuenta con licencia Apache 2.0, benchmarks publicados y soporte oficial, mientras que este modelo no declara licencia ni ofrece evaluaciones. Las alternativas de la misma serie (Disctil, DistilQwen3) son variantes del mismo autor con el mismo vacío documental.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que las capacidades de razonamiento, código o matemáticas se hayan preservado tras el SFT sin censura; la afirmación del autor no está respaldada por métricas.
- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido; en la práctica, esto bloquea su adopción en producción sin aclaración del autor.
- Idiomas no especificados: se desconoce el soporte multilingüe real más allá de lo que herede de Qwen3.
- Riesgo elevado de contenido dañino: al eliminar los comportamientos de rechazo, el modelo puede generar instrucciones peligrosas, contenido ilegal o desinformación sin filtro; requiere moderación externa en cualquier despliegue público.
- Riesgo de alucinación: no cuantificado; los modelos de ~2B tienden a alucinar más que los grandes, y la eliminación de rechazos no corrige este problema.
- Linaje poco documentado: el modelo base TopologicalQwen no está descrito en detalle en la información disponible, y el marco DISC no cuenta con validación empírica pública en esta ficha.
- Sesgos: no evaluados; el dataset de SFT sin censura puede introducir o amplificar sesgos presentes en los datos de instrucciones.
- Contexto de 40.960 tokens: aunque amplio, no hay evidencia de que el modelo mantenga calidad en ventanas largas; la degradación en contextos extensos no está medida.
- Repositorio de 8,1 GB para un modelo de ~2B en safetensors: sugiere la presencia de múltiples checkpoints o pesos en varios formatos, lo que conviene verificar antes de descargar.
- Fecha de creación futura (2026-03-28) y actualizaciones posteriores: metadatos atípicos que conviene contrastar con el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo base TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Refinamiento Disctil-Qwen3-1.7B: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante paralela DistilQwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Variante GGUF: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodología "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Perfil del autor: https://huggingface.co/reaperdoesntknow
