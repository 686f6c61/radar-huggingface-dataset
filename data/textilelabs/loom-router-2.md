# textilelabs/Loom-Router-2

## Resumen

Loom Router 2 es un modelo de clasificación de intenciones extremadamente pequeño (1.435.040 parámetros, 2,8 MB) desarrollado por Textile Labs. Su función es recibir un mensaje de usuario en inglés y devolver, en un único token, la ruta o herramienta que debería gestionarlo entre 17 posibles: 13 herramientas (`search`, `calc`, `time`, `weather`, `calendar`, `reminder`, `email`, `notes`, `maps`, `translate`, `convert`, `define`, `music`) y 4 rutas de control (`answer`, `clarify`, `unknowable`, `refuse`).

El modelo está pensado como enrutador de bajo coste en pipelines agénticos: en lugar de invocar un LLM grande para decidir qué herramienta usar, se consulta este clasificador de 1,4 M de parámetros que cabe en CPU y responde en un token. Se entrenó desde pesos aleatorios en 60 segundos sobre una única GPU T4, con 54.916 mensajes derivados de MASSIVE y CLINC150 más ejemplos sintéticos para las rutas más difíciles.

Su relevancia radica en la eficiencia: sirve como primera etapa de decisión en sistemas de agentes, con una precisión del 88,2 % sobre 2.969 peticiones reales retenidas, superando a su predecesor Loom Router 1 (86,5 %) en la mayoría de rutas, aunque empeora en `reminder`. La licencia MIT y el tamaño reducido facilitan su despliegue en cualquier entorno, incluido Ollama sobre CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style (transformer decoder-only), 4 capas, 160 de dimensión |
| Parametros totales | 1.435.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | GGUF (publicado en el repo); cuantizaciones específicas no disponibles |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Loom Router 2 es un transformer decoder-only de estilo Llama con 4 capas, anchura de 160, vocabulario de 2.048 tokens (reutiliza el tokenizador de Router 1) y una ventana de contexto de 256 tokens. El modelo se entrenó desde pesos aleatorios en 60 segundos sobre una sola GPU T4: 495 pasos con lotes de 512 mensajes, optimizador AdamW y aproximadamente 4,6 pasadas sobre el conjunto de datos.

El conjunto de entrenamiento consta de 54.916 mensajes: peticiones de MASSIVE (Amazon, CC BY 4.0, derivado de SLURP) y CLINC150 (CC BY 3.0), junto con ejemplos generados nuevos para las rutas `clarify`, `unknowable`, `refuse` y para peticiones de clima sin la palabra "weather". SNIPS (CC0) se reservó solo para evaluación. Se entrenaron tres variantes de un minuto (una continuando desde Router 1, una desde pesos aleatorios del mismo tamaño y otra del doble de tamaño) y se seleccionó la mejor según los resultados de test; se eliminaron del entrenamiento todos los mensajes que coincidían con los de test. No se menciona RLHF ni DPO.

## Capacidades

- Clasificación de intención en una sola pasada: devuelve un token `<route:NOMBRE>` entre 17 rutas posibles.
- Enrutamiento de herramientas (13 rutas): `search`, `calc`, `time`, `weather`, `calendar`, `reminder`, `email`, `notes`, `maps`, `translate`, `convert`, `define`, `music`.
- Rutas de control (4): `answer` (no requiere herramienta), `clarify` (pedir aclaración), `unknowable` (solo el usuario lo sabe), `refuse` (rechazar).
- Integrable en sistemas agénticos como primera etapa de decisión antes de invocar un LLM grande.
- Procesa un mensaje cada vez; no mantiene conversación ni lee resultados de herramientas.
- Solo inglés.
- No genera texto libre: su salida debe interpretarse como una etiqueta de ruta.

## Casos de uso

- Enrutamiento previo en agentes de IA: dado un mensaje del usuario, el modelo devuelve la herramienta a invocar en un único token, lo que permite ahorrar una llamada a un LLM grande en el paso de decisión y reducir latencia y coste.
- Asistentes de voz o chat de bajo coste: integrado en un `harness` que, tras recibir la ruta, ejecuta la herramienta correspondiente o pide aclaración (ruta `clarify`), incluso en dispositivos sin GPU.
- Implementación de function calling ligero en microservicios: se despliega con Ollama en CPU (88,2 % de acierto en las 2.969 peticiones de test desde GGUF en CPU) y sirve como filtro de entrada a APIs de herramientas.
- Control de tráfico entre backends: clasificar por intención y redirigir a distintos modelos especializados (uno para matemáticas, otro para búsqueda, etc.) según la ruta elegida.
- Detección de peticiones que requieren conocimiento del usuario (`unknowable`) o aclaración (`clarify`), evitando llamadas innecesarias a herramientas caras cuando el modelo puede decidir que un LLM grande debe responder directamente (`answer`).
- Filtrado preliminar de contenido no gestionable (`refuse`) como pista de enrutado, útil para desplegar flujos con paso de seguridad posterior.

## Benchmarks y rendimiento

| Test | Router 1 | Router 2 |
|---|---:|---:|
| 2.969 peticiones reales retenidas (MASSIVE, CLINC150) | 86,5 % | 88,2 % |
| 500 peticiones de SNIPS (fuente no vista en entrenamiento) | 73,6 % | 76,8 % |
| Mensajes de control enviados incorrectamente a una herramienta (menor es mejor) | 20,2 % | 12,7 % |
| 121 mensajes escritos a mano por los autores, rutas difíciles | 26,4 % | 59,5 % |

Desglose por ruta sobre las 2.969 peticiones (Router 1 vs Router 2):

| Ruta | Router 1 | Router 2 |
|---|---:|---:|
| `search` | 520/599 | 530/599 |
| `music` | 345/368 | 344/368 |
| `calendar` | 304/342 | 306/342 |
| `maps` | 211/238 | 215/238 |
| `email` | 177/202 | 182/202 |
| `notes` | 155/163 | 153/163 |
| `reminder` | 117/134 | 111/134 |
| `time` | 110/123 | 110/123 |
| `define` | 88/104 | 89/104 |
| `weather` | 106/113 | 104/113 |
| `translate` | 21/21 | 20/21 |
| `convert` | 58/64 | 59/64 |
| `calc` | 23/32 | 27/32 |
| `answer` | 314/335 | 313/335 |
| `clarify` | 5/41 | 6/41 |
| `unknowable` | 4/54 | 20/54 |
| `refuse` | 9/36 | 29/36 |

El GGUF probado en Ollama sobre CPU obtuvo 88,2 % en las 2.969 peticiones, con todas las salidas como ruta válida.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en fp32 (modelo de 1,4 M de parámetros, ~5,7 MB en fp32; ~2,8 MB en el GGUF publicado).
- GPU recomendada: T4 (utilizada en entrenamiento); cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650) por sobrada capacidad; funciona correctamente en CPU.
- Cabe en cualquier GPU consumer y también en Raspberry Pi o dispositivos sin GPU.
- Opciones de despliegue: transformers, Ollama (`ollama pull hf.co/textilelabs/Loom-Router-2`), llama.cpp (GGUF), text-embeddings-inference (según tags del Hub) y endpoints compatibles.
- Latencia y throughput: no hay datos medidos publicados; el entrenamiento requirió 60 segundos en una T4 para 495 pasos de 512 mensajes, lo que sugiere una inferencia extremadamente rápida (un solo token de salida, temperatura 0, máximo 4 tokens en Ollama).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---:|---:|---|---|
| Loom Router 2 | 1,4 M | 256 | Enrutamiento de 17 rutas | MIT |
| Loom Router 1 | 1,4 M (mismo tamaño) | 256 | Enrutamiento (mismas rutas) | MIT |
| LLM generales (p. ej. Llama 3.1 8B) como router | 8.000 M+ | 128k+ | Clasificación/razonamiento | según modelo |
| Clasificadores de intención tipo MASSIVE/CLINC150 | decenas de M a cientos de M | variable | Clasificación de intención | variable |

La comparativa más directa es con Loom Router 1: mismo tamaño, tokenizador y contexto, con mejoras en `refuse` (29/36 vs 9/36), `unknowable` (20/54 vs 4/54) y control de falsos positivos (12,7 % vs 20,2 %), pero peor en `reminder` (111/134 vs 117/134). Frente a usar un LLM grande como router, Loom Router 2 reduce drásticamente el coste por consulta pero solo cubre la tarea de selección de ruta. No están disponibles comparativas con otros clasificadores de intención más allá de los benchmarks propios.

## Limitaciones y advertencias

- Solo inglés; no admite otros idiomas.
- Procesa un único mensaje cada vez y con contexto de 256 tokens; no mantiene conversación ni lee resultados de herramientas.
- Las rutas `clarify` (6/41, ~15 %) y `unknowable` (20/54, ~37 %) tienen una precisión muy baja.
- Errores conocidos: "remind me to call mum at 6" se clasifica como `calendar`; "who painted the mona lisa" va a `notes`; "did i leave the oven on" va a `search`.
- La ruta `refuse` falla en 7 de 36 casos de test; es una pista de enrutado, no un sistema de seguridad.
- Empeora en `reminder` respecto a Router 1; si esa ruta es crítica, el autor recomienda Router 1.
- El código del `harness.py` debe encargarse de interpretar la salida `<route:...>` y de invocar la herramienta correspondiente; el modelo por sí solo no ejecuta acciones.
- Las evaluaciones de 121 mensajes escritos a mano están sesgadas por haber sido escritas por los mismos autores del entrenamiento.
- No se han publicado resultados de benchmarks en la información disponible más allá de los tests internos descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Router-2
- Loom Router 1: https://huggingface.co/textilelabs/Loom-Router-1
- Dataset MASSIVE (referencia en la model card, sin URL directa)
- Dataset CLINC150 (referencia en la model card, sin URL directa)
- Attributions: `ATTRIBUTION.md` dentro del repositorio de Hugging Face
