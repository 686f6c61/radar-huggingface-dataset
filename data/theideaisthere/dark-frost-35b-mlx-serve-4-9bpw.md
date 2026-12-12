# theideaisthere/Dark-Frost-35B-MLX-Serve-4.9bpw

## Resumen

Dark-Frost-35B-MLX-Serve-4.9bpw es un checkpoint experimental de investigación publicado por el usuario theideaisthere, consistente en una recuantización calibrada con imatrix del modelo Blackfrost-AI/Dark-Frost-35B, que a su vez deriva del Qwen/Qwen4-35B-A3B en BF16. El pack está empaquetado en formato mlx-serve para ejecución en Apple Silicon y conserva la cabeza MTP (multi-token prediction) completa de 70 tensores del modelo Qwen4 original. La arquitectura es un transformer MoE de tipo qwen4_moe con 40 capas, dimensión oculta 2048, 256 expertos enrutados y enrutamiento top-8, combinando atención lineal gated-delta en 30 capas con atención completa y un indexador QSA en las 10 restantes.

El modelo está afinado con PLE (probablemente "prompt-level engineering" o un ajuste de preferencias específico del autor, no detallado en la información disponible) y orientado explícitamente a ciberseguridad, investigación oficial, OSINT, forense digital, inteligencia de amenazas y red team autorizado. Su rasgo diferencial declarado es una menor fricción de rechazo que Cyber-Frost-35B, lo que lo posiciona como herramienta para profesionales de seguridad en entornos controlados.

La relevancia técnica del pack reside en su política de cuantización: solo los expertos enrutados se cuantizan a 4 bits (4.5 bpw en esa masa, 4.91 bpw ponderado global), mientras que el resto de componentes (hiperconexiones, proyecciones de atención lineal, experto compartido, cabezas de atención, embeddings y lm_head) se mantienen en 8 bits o BF16. El resultado ocupa 45,99 GB en disco, con 22,95 GB residentes al cargar, gracias a que la tabla ngram de 23,04 GB se mapea en memoria en lugar de residir en RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE con atención híbrida: gated-delta linear attention + full attention con indexador QSA) |
| Parametros totales | no disponible (el repo base Qwen4-35B-A3B sugiere ~35B totales, no confirmado en la información) |
| Parametros activos | no disponible (top-8 sobre 256 expertos; A3B sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit g8 (expertos enrutados, 4.5 bpw), 8-bit g16 (mayoría de componentes), 8-bit g32 (tabla ngram), BF16 (router, normas, conv1d, block_inject, shared_expert_gate) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (mlx-serve), más sidecar `ngram_table.bin` |

## Arquitectura y entrenamiento

El modelo base es un qwen4_moe de 40 capas con dimensión oculta 2048, 256 expertos enrutados y enrutamiento top-8. La arquitectura combina dos tipos de atención: 30 capas usan una ruta de atención lineal gated-delta (GDN), y las 10 restantes usan atención completa con un indexador QSA. Incorpora además hiperconexiones (hyper-connections), un experto compartido, una cabeza MTP (multi-token prediction) de 70 tensores y una tabla ngram como sidecar para decodificación especulativa o embedding ngram. El modelo base Qwen4-35B-A3B tiene 1.466 tensores en BF16; Dark-Frost-35B es la versión PLE-tuned de Blackfrost AI fusionada en BF16 (113,65 GB, 33 shards).

La cuantización de este pack se realizó con una imatrix calibrada sobre los propios pesos BF16 del checkpoint, con un corpus de 402.618 tokens y la siguiente composición: agente 100.344, código 101.281, prosa 100.804, matemáticas 100.189. La recolección se hizo capa a capa con `qwen4_imatrix_collect.py` sobre `Qwen4MoeTextConfig` de transformers, con holdout de cada décimo documento y 255–256 de 256 expertos activados por capa, en 26,4 minutos. El conversor aplicó búsqueda de `(scale, bias)` por mínimos cuadrados ponderados por activación media cuadrática por canal de entrada, reportando `weighted 605 / plain 20`. La política de cuantización deja solo los expertos enrutados en 4 bits (89,8% de los valores cuantizados, 32.212.254.720 valores), y el resto en 8 bits o BF16 según componente. No se aplicó delta alguno sobre el BF16 de origen.

## Capacidades

- Generación de texto conversacional multi-turno con pipeline `image-text-to-text`.
- Procesamiento de imagen y texto combinados (torre de visión de 446.571.248 valores en BF16, `model-vision.safetensors` de 0,89 GB).
- Razonamiento orientado a ciberseguridad: OSINT, inteligencia de amenazas, forense digital, red team autorizado e investigación oficial.
- Capacidad declarada de menor fricción de rechazo que Cyber-Frost-35B, orientada a trabajo de seguridad legítimo.
- Soporte de decodificación con cabeza MTP y tabla ngram sidecar (8-bit g32) para generación especulativa.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el corpus de calibración incluye un segmento de "agente" (100.344 tokens).

## Casos de uso

- Investigación OSINT asistida: el modelo puede procesar consultas e imágenes en un mismo flujo (pipeline image-text-to-text) para correlacionar fuentes abiertas, con un corpus de calibración que incluye un 25,2% de código para manejar consultas técnicas y scripts de recolección.
- Análisis forense digital: dado su ajuste PLE y su orientación a forense, puede resumir artefactos, interpretar trazas y asistir en la reconstrucción de incidentes, manteniendo la cabeza MTP para generación rápida de informes largos.
- Inteligencia de amenazas: adecuado para resumir y clasificar IoCs, informes de actores y campañas, gracias a su ventana de contexto (no confirmada) y a la calibración con prosa técnica y agente.
- Red team autorizado: puede generar y revisar cargas de prueba, explicar técnicas de explotación en entornos controlados y asistir en la redacción de informes de hallazgos, con menor fricción de rechazo declarada que su predecesor.
- Asistente de desarrollo de herramientas de seguridad: el segmento de código del corpus de calibración (101.281 tokens) hace que los expertos enrutados estén calibrados para tráfico de código y tool-calls, útil para generar scripts de análisis y automatizaciones.
- Procesamiento de documentación técnica con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas de red o paneles de control junto con texto asociado en flujos de investigación.
- Despliegue local en Apple Silicon para analistas: el formato mlx-serve y los 22,95 GB residentes permiten ejecutar el modelo en equipos Mac de gama alta sin GPU dedicada, útil para trabajo de campo con datos sensibles que no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM residente estimada: 22,95 GB al cargar (23 trunk shards de 22,06 GB + visión de 0,89 GB); la tabla ngram de 23,04 GB se mapea en memoria y no reside, por lo que el pico real puede acercarse a 46 GB si el sistema la pagina.
- Espacio en disco: 45,99 GB totales del pack.
- GPU recomendadas: no disponible para CUDA; el pack es específico de mlx-serve, orientado a Apple Silicon (M-series con memoria unificada). No se especifican modelos concretos de Apple.
- Cabe en GPU de consumo: no aplica en el sentido CUDA; requiere un Mac con al menos ~46 GB de memoria unificada para margen seguro (no confirmado por el autor).
- Opciones de despliegue: `mlx-serve --model theideaisthere/Dark-Frost-35B-MLX-Serve-4.9bpw --serve`, con mlx-serve ≥ 26.11.4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Dark-Frost-35B-MLX-Serve-4.9bpw | no disponible (~35B, MoE top-8/256) | no disponible | 4.9 bpw mixto (4-bit expertos) | apache-2.0 | Pack mlx-serve, orientado a ciberseguridad, 22,95 GB residentes |
| Blackfrost-AI/Dark-Frost-35B | no disponible (~35B, MoE) | no disponible | BF16 (113,65 GB) | no disponible | Modelo base PLE-tuned del que deriva este pack |
| Qwen/Qwen4-35B-A3B | no disponible (~35B, MoE A3B) | no disponible | BF16 (1.466 tensores) | no disponible | Modelo stock original de Qwen |
| Cyber-Frost-35B | no disponible | no disponible | no disponible | no disponible | Predecesor con mayor fricción de rechazo según el autor |

## Limitaciones y advertencias

- Checkpoint 100% experimental: el propio autor lo etiqueta como "experimental" y "PLE-tuned"; no está validado para producción.
- Menor fricción de rechazo: diseñado para reducir negativas, lo que aumenta el riesgo de generar contenido sensible si se usa fuera del ámbito autorizado (investigación oficial, OSINT, forense, red team con permiso).
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks; el corpus de calibración es pequeño (402.618 tokens) y no representa todos los dominios.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Longitud de contexto no disponible: no se debe asumir una ventana concreta sin verificar el config del modelo base.
- Dependencia estricta de mlx-serve ≥ 26.11.4 y de hardware Apple Silicon; no es portable a CUDA sin reconversión.
- El sidecar ngram (23,04 GB) se mapea en memoria; en sistemas con poca RAM unificada puede provocar paginación y degradar la latencia.
- Licencia apache-2.0 declarada, pero el modelo base Qwen4 y el ajuste de Blackfrost pueden imponer condiciones adicionales no reflejadas en esta ficha; conviene verificar las licencias de los modelos de origen antes de uso comercial.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/Dark-Frost-35B-MLX-Serve-4.9bpw
- Modelo base Blackfrost: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Modelo stock Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
