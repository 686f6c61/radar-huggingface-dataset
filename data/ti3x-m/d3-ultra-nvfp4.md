# ti3x-m/d3-ultra-NVFP4

## Resumen

D3 Ultra NVFP4 es una conversión independiente y experimental del modelo vllm-sr/d3-ultra a formato NVFP4 (FP4 de NVIDIA con escalas de calibración), publicada por el usuario ti3x-m. No se trata de un modelo entrenado desde cero, sino de una cuantización de un checkpoint base de aproximadamente 26.085 millones de parámetros (26,08 mil millones), orientada a su ejecución nativa en hardware Blackwell mediante el motor vllm-srun. El modelo base pertenece a la familia qwen3_5 según las etiquetas del repositorio, y se distribuye bajo licencia Apache 2.0.

La particularidad funcional de este modelo es que no está pensado para generar respuestas conversacionales libres, sino para producir decisiones estructuradas y distribuciones de probabilidad sobre opciones. La model card lo etiqueta como decision-model y como zero-shot-classification, y los ejemplos publicados muestran salidas del tipo "billing, probabilidad 0.99999348" ante una consulta de enrutamiento de facturas. También incorpora capacidades multimodales, con pruebas de clasificación de estilo pictórico y de detección de objetos sobre imágenes.

Es relevante ahora porque demuestra la viabilidad de ejecutar un modelo de 26 mil millones de parámetros en FP4 sobre un único NVIDIA DGX Spark con GB10 y 128 GB de memoria compartida, con un peso en tiempo de ejecución de 17,2 GB. La model card advierte explícitamente de que no es una release oficial de vllm-sr ni una submission validada de benchmarks, y que los resultados publicados son mediciones puntuales, no comparaciones controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de la familia qwen3_5 (modelo base vllm-sr/d3-ultra); detalles internos de capas y atención no disponibles |
| Parametros totales | 26.085.330.160 (26,08 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA con escalas de activación calibradas), empaquetado con compressed-tensors; el checkpoint original es BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, cuantización NVFP4 con compressed-tensors; librería vllm-srun |
| Tamano del repositorio | 17,2 GB |
| Memoria en tiempo de ejecucion | 17.200.653.920 bytes (17,20 GB / 16,02 GiB), métrica de memoria del modelo, no pico de inferencia |
| Hardware de referencia | NVIDIA DGX Spark / GB10 (SM121), 128 GB de memoria de sistema compartida |
| Pipeline declarado | zero-shot-classification |
| Modelo base | vllm-sr/d3-ultra (revision 52ba9e7a00402f9560c7fba8c039608e7ddee7fb) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base vllm-sr/d3-ultra: la model card de esta conversión no describe el número de capas, el tipo de atención ni la composición del dataset de entrenamiento. Las etiquetas del repositorio apuntan a la familia qwen3_5, y el modelo base se ejecuta con un wrapper propio denominado D3 System One Transformers con kernels de referencia Gated DeltaNet, lo que sugiere el uso de capas de atención lineal o híbrida del tipo Gated DeltaNet, aunque el autor no lo confirma explícitamente.

Lo que sí está documentado es el proceso de cuantización. Se verificaron las 11 shards del checkpoint BF16 original contra el manifiesto SHA-256 de origen, se completaron 512 peticiones de validación de texto para la calibración, y se empaquetaron 400 proyecciones y 400 escalas de activación. La verificación del paquete nativo incluyó hashes, identidad del modelo y recuento de parámetros. No hay información sobre RLHF, DPO ni sobre el volumen de tokens de entrenamiento del modelo base.

## Capacidades

- Clasificación zero-shot y selección de opciones: el modelo devuelve distribuciones de probabilidad finitas que suman uno sobre un conjunto de opciones, lo que lo hace adecuado para tareas de decisión estructurada.
- Enrutamiento y tool routing: los benchmarks BFCL v3, ToolRet y RouterBench evalúan su capacidad para seleccionar la herramienta o ruta correcta ante una consulta.
- Multimodalidad: la model card documenta peticiones con imagen, incluyendo clasificación de estilo pictórico y localización de objetos con cajas normalizadas.
- Razonamiento y conocimiento: evaluado en GPQA Diamond, ARC-Challenge, ARC-Easy, WinoGrande y SimpleBench mediante selección de opciones.
- Razonamiento aritmético: GSM8K evaluado en formato de elección múltiple, no como generación libre de operaciones.
- Comprensión de código: CRUXEval evaluado con el mismo interfaz de elección estructurada.
- Comprensión de humor y matices: Humicroedit y emparejamiento de subtítulos de The New Yorker.
- Interfaz HTTP: las pruebas de humo se ejecutaron como peticiones HTTP tras el arranque, con latencias individuales registradas.
- No se documenta soporte de agentes multi-paso, thinking mode, audio ni tool calling en formato estándar de función; la interfaz es de decisión estructurada, no de chat completions.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica una consulta entrante entre categorías predefinidas y devuelve la probabilidad de cada una. La prueba de humo de facturación devolvió "billing" con probabilidad 0.99999348 en 257 ms, lo que lo hace apto para triaje en tiempo real.
- Enrutamiento de errores de software: la prueba de humo devolvió "tech" con probabilidad 0.99999658 en 218 ms, útil para dirigir incidencias al equipo correspondiente dentro de un pipeline de observabilidad.
- Selección de herramientas en agentes: con un nDCG@10 de 0.7069 en ToolRet y 97,93 % de exactitud de caso en BFCL v3, puede actuar como router de funciones en sistemas de agentes que necesitan elegir entre APIs disponibles.
- Clasificación de imágenes por estilo o contenido: la prueba sobre una pintura devolvió "pointillism" con probabilidad 0.99972183 en 2,498 s, aplicable a catalogación automática de colecciones de arte o moderación de contenido visual.
- Detección y localización de objetos: la petición de caja delimitadora sobre una imagen devolvió una caja normalizada válida con confianza 0.2889535 en 2,490 s, útil para anotación asistida o búsqueda visual, aunque la confianza baja sugiere que conviene revisar los resultados.
- Filtrado y moderación de contenido: la interfaz de elección con probabilidades permite umbralizar decisiones de forma explícita, lo que facilita auditar por qué se tomó una decisión en producción.
- Evaluación comparativa de modelos de decisión: al publicar resultados sobre Decision Index 0.3, RouterBench y ToolRet, sirve como referencia para equipos que comparan routers o clasificadores sobre el mismo conjunto de tareas.

## Benchmarks y rendimiento

Resultados de texto sobre Decision Index 0.3 con los pesos NVFP4 calibrados, motor vllm-srun nativo, NVIDIA GB10 e imagen pre-FLA:

| Dataset | Peticiones | Metrica | Puntuacion |
|---|---:|---|---:|
| BFCL v3 (Live Multiple, Simple, Live Simple) | 1.694 | Exactitud exacta de caso | 97,93 % |
| SimpleBench | 10 | Exactitud | 30,00 % |
| GPQA Diamond | 196 | Exactitud | 56,63 % |
| New Yorker caption matching | 528 | Exactitud | 83,71 % |
| CRUXEval | 570 | Exactitud | 87,89 % |
| ARC-Challenge | 1.172 | Exactitud | 97,53 % |
| WinoGrande | 1.267 | Exactitud | 95,50 % |
| ARC-Easy | 2.376 | Exactitud | 99,28 % |
| Humicroedit | 2.628 | Exactitud | 66,70 % |
| GSM8K | 2.638 | Exactitud | 82,94 % |

Comparación BF16 frente a NVFP4 sobre los mismos diez datasets (13.079 peticiones por ejecución, misma imagen pre-FLA y mismo GB10):

| Dataset | BF16 | NVFP4 | Diferencia (BF16 − NVFP4) |
|---|---:|---:|---:|
| BFCL v3 | 97,34 % | 97,93 % | −0,59 pp |
| SimpleBench | 40,00 % | 30,00 % | +10,00 pp |
| GPQA Diamond | 60,71 % | 56,63 % | +4,08 pp |
| New Yorker caption matching | 84,47 % | 83,71 % | +0,76 pp |
| CRUXEval | 89,30 % | 87,89 % | +1,40 pp |
| ARC-Challenge | 97,53 % | 97,53 % | 0,00 pp |
| WinoGrande | 96,13 % | 95,50 % | +0,63 pp |

Benchmarks de enrutamiento de herramientas:

| Benchmark / ejecucion | Peticiones | Metrica | Puntuacion | Runtime |
|---|---:|---|---:|---|
| ToolRet | 685 | nDCG@10 | 0,7069 | Candidato FLA optimizado |
| RouterBench, runtime base (pre-FLA) | 10.000 | Calidad seleccionada | 0,7923 | Runtime base |
| RouterBench, candidato FLA optimizado | 10.000 | Calidad seleccionada | 0,7931 | FLA optimizado; procedencia mixta |

En RouterBench, la ejecución optimizada obtuvo una latencia mediana de 3,80 s frente a 4,23 s del runtime base (aproximadamente un 10 % menos), aunque la comparación es observacional y el resultado optimizado incluye 1.673 respuestas heredadas de procedencia no verificable. La model card advierte de que estas puntuaciones no constituyen una puntuación global de Decision Index y no son directamente comparables con informes que usen otras ediciones del suite, prompts o ajustes de inferencia.

## Requisitos de hardware

- Memoria en tiempo de ejecución: 17,20 GB (16,02 GiB) para los pesos NVFP4, según la métrica del modelo; no es el pico de memoria de inferencia.
- Hardware de referencia: NVIDIA DGX Spark con GB10 (SM121) y 128 GB de memoria de sistema compartida. El formato NVFP4 requiere hardware Blackwell para aprovechar las operaciones FP4 nativas.
- GPU consumer: no hay datos publicados sobre ejecución en RTX 4090 u otras GPU consumer; el formato NVFP4 y el motor vllm-srun están orientados a Blackwell, por lo que la compatibilidad con generaciones anteriores no está confirmada.
- Opciones de despliegue: motor vllm-srun nativo, con paquete verificado; no se documenta soporte de llama.cpp, Ollama, TGI ni vLLM estándar para estos pesos.
- Latencia observada en peticiones individuales tras el arranque: 257 ms (enrutamiento de facturación), 218 ms (enrutamiento de error de software), 2,498 s (clasificación de estilo de imagen) y 2,490 s (petición de caja delimitadora). No son mediciones de throughput ni un benchmark de latencia.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ti3x-m/d3-ultra-NVFP4 | 26,08 mil millones | no disponible | NVFP4 | Apache 2.0 | Conversion experimental, resultados en Decision Index 0.3 y ToolRet |
| vllm-sr/d3-ultra (BF16) | 26,08 mil millones | no disponible | BF16 | no disponible en la informacion | Modelo base; puntuaciones BF16 ligeramente superiores en GPQA y CRUXEval |
| Modelos de enrutamiento especializados | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de información sobre alternativas de la misma categoría (modelos de decisión estructurada o routers neuronales) con la que construir una comparativa rigurosa. La única comparación documentada es contra el propio checkpoint BF16 de origen.

## Limitaciones y advertencias

- La model card declara explícitamente que no es una release oficial de vllm-sr ni una submission validada de benchmarks; los resultados son mediciones puntuales del autor.
- La cuantización NVFP4 degrada algunas métricas respecto a BF16: SimpleBench cae 10 puntos porcentuales (de 40 % a 30 % sobre solo 10 peticiones), GPQA Diamond baja 4,08 pp y CRUXEval 1,40 pp. ARC-Challenge no varía.
- Los benchmarks se adaptaron a la interfaz de elección estructurada; GSM8K no mide aritmética libre y BFCL usa datos v3, no v4. No son comparables con informes que empleen otros prompts o ediciones del suite.
- SimpleBench se evalúa con solo 10 peticiones, por lo que su resultado tiene una varianza muy alta y no debe interpretarse como una estimación fiable.
- La comparación de latencia en RouterBench es observacional y no un experimento pareado con concurrencia controlada; además, la ejecución optimizada mezcla procedencia de respuestas.
- El modelo devuelve decisiones y probabilidades, no texto conversacional; no es adecuado para chat completions ni para generación libre.
- La confianza baja en la petición de caja delimitadora (0,2889535) sugiere que las tareas de localización visual requieren validación humana o umbrales conservadores.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de decisión; el riesgo de alucinación en la selección de opciones no está cuantificado más allá de las métricas publicadas.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversión no oficial conviene verificar la licencia y los términos del modelo base vllm-sr/d3-ultra antes de desplegarlo en producción.
- El despliegue depende del motor vllm-srun y de hardware Blackwell; no hay evidencia de compatibilidad con otros runtimes o generaciones de GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ti3x-m/d3-ultra-NVFP4
- Modelo base: https://huggingface.co/vllm-sr/d3-ultra
- Artefactos de resultados citados en la model card: native_nvfp4_smoke.json, native_vision_smoke.json, environment.json (incluidos en el repositorio)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
