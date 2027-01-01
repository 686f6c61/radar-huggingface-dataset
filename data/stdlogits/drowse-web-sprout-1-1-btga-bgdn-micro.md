# stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro

## Resumen

`drowse-web-sprout-1.1-btga-bgdn-micro` es un checkpoint cuantizado del modelo base `stdlogits/sprout-1.1` (variante `micro-DBC-s1`), publicado por stdlogits como artefacto para ejecución en navegador. Su propósito no es el despliegue en servidor, sino alimentar a drowse.ai, una aplicación que lo ejecuta en el dispositivo mediante WebGPU y expone su interior —lentes de activaciones, neuronas de atención y mapas geométricos de conceptos— para su lectura y control durante la generación. Es, por tanto, un modelo orientado a interpretabilidad y a experimentación interactiva más que a producción convencional.

El artefacto combina los pesos en cuantización `q4f32_1` (4 bits con cómputo en float32), el tokenizador y un "core geometry pack" que incluye estadísticas neutras y manifold de conceptos por defecto para cada contexto, además de paquetes de lentes R y S y de atribución de neuronas de atención. Las ventanas admitidas son de 2048 y 4096 tokens y el motor encargado es melatonin, el runtime WebGPU del propio proyecto.

Su relevancia actual reside en el nicho que ocupa: la licencia es mixta por componentes (`mixed-artifact-licenses`), el repositorio pesa 1,2 GB y se distribuye a través del catálogo de drowse.ai con verificación por SHA-256 de cada fichero. No está pensado para uso general en API, sino como pieza de un pipeline de análisis computacional de modelos dentro del navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Base `micro-DBC-s1` de `stdlogits/sprout-1.1`; el autor menciona proyecciones DeltaNet (`a_proj`, `b_proj`) y mapas bilineales |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | Weights 4-bit con computo en float32 (`q4f32_1`), GPTQ en grupos de 32 con escala float16; `a_proj`/`b_proj` y mapas bilineales se mantienen en float16 |
| Idiomas soportados | No disponible |
| Licencia | Mixta por componentes (`other` / `mixed-artifact-licenses`; ver LICENSES.md) |
| Formato de pesos | No disponible de forma explicita; el repo contiene pesos, tokenizador y packs de geometria |

## Arquitectura y entrenamiento

La arquitectura procede del modelo base `stdlogits/sprout-1.1`, identificado por el autor como `micro-DBC-s1`. La model card no detalla el número de capas, dimensiones ni número de parámetros, pero sí cita componentes arquitectónicos concretos cuya estructura delata al menos un bloque basado en DeltaNet: proyecciones `a_proj` y `b_proj` (típicas de variantes de atención lineal con estado recurrente) y mapas bilineales. También menciona neuronas de atención por canal de query y key, lo que indica que el modelo conserva mecanismo de atención manual sobre esa base.

No hay información sobre datos de entrenamiento, número de tokens vistos, composición del dataset ni etapas de ajuste (RLHF, DPO, SFT). La cuantización documentada es GPTQ en grupos de 32 con escala float16 por grupo; las proyecciones DeltaNet y los mapas bilineales se conservan en float16 para no degradar el estado recurrente. Los packs de lentes (R y S) y de neuronas de atención fueron ajustados por drowse sobre FineWeb-Edu (`sample-10BT`, revisión `87f09149`), específicamente sobre 1.200 pasajes de 256 tokens para la atribución de neuronas. Los manifiestos registran el corpus exacto y su hash, y los packs contienen matrices ajustadas, no texto del corpus.

## Capacidades

- Generación de texto en modo `raw-completion` (base model, sin formato conversacional estabilizado).
- Razonamiento y generación de código y matemáticas: no documentados explícitamente en la información disponible.
- Tool calling y function calling: no documentados.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Inspección interna durante la generación: lentes R (lectura de lo que un vector inclina al modelo a decir) y lentes S (qué tokens de entrada parece haber leído), aplicadas en tiempo real sobre las activaciones.
- Atribución de neuronas de atención: para cada canal de query y key, qué tokens dispararon la activación y qué tokens quedaron al otro extremo.
- Control y direccionamiento del modelo durante el decodificado, mediado por los manifiestos de conceptos del core geometry pack.
- Ejecución en cliente vía WebGPU a través del motor melatonin, sin requisitos de servidor para inferencia.

## Casos de uso

- Exploración interactiva de interpretabilidad en el navegador: cargar el modelo en drowse.ai, leer las lentes R y S mientras genera y correlacionar activaciones con tokens concretos de la entrada. Es el caso de uso principal del artefacto.
- Investigación docente sobre mecanismos internos: usar la atribución de neuronas de atención de 1.200 pasajes para estudiar circuitos y heads de atención sin infraestructura GPU propia.
- Dirección de conceptos (steering): manipular los manifold del core geometry pack para observar cómo cambia la generación al empujar la activación hacia un concepto, útil como banco de pruebas de técnicas de interpretabilidad.
- Reproducción de experimentos de cuantización: el pipeline GPTQ en grupos de 32 permite comparar comportamiento con la versión sin cuantizar `stdlogits/sprout-1.1`, midiendo degradación en tareas concretas.
- Demo de inferencia on-device en navegador: integración en una web de demostración que ejecuta generaciones sin necesidad de subir datos a un servidor, mediante WebGPU.
- Análisis de sesgos y comportamiento en modelos pequeños: el bajo coste de ejecución del artefacto lo hace apto para probar prompts controlados y registrar activaciones en estudios de reproducibilidad.
- Ajuste de lentes y manifiestos: hojas de ruta para construir packs propios (R, S, atención) con datos seleccionados localmente y validar el ajuste con las scripts del repositorio `stdlogits/drowse.ai`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para `stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro` ni para su modelo base `stdlogits/sprout-1.1`.

## Requisitos de hardware

- VRAM estimada: para un modelo cuantizado a 4 bits cuyo repositorio total ocupa 1,2 GB (pesos + tokenizador + packs), la huella de pesos ronda ~1 GB; con activaciones, KV cache y buffers de cómputo en float32, se puede situar en el orden de 2-3 GB en ejecución, aunque el dato no se documenta oficialmente.
- GPU recomendadas: al estar el motor orientado a WebGPU, el requisito práctico es un navegador con soporte WebGPU y una GPU que lo exponga (integrada o dedicada). Para GPUs de servidor no hay recomendación oficial.
- GPU consumer: en principio cabe en GPUs consumer con WebGPU (por ejemplo integradas modernas y dedicadas de gama media), pero no hay cifras verificadas publicadas.
- Opciones de despliegue: el despliegue previsto es `drowse.ai` a través del motor `melatonin`; no se ofrecen GGUF, vLLM, llama.cpp, Ollama ni TGI de forma documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|---|
| `stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro` | no disponible | 2048 / 4096 | GPTQ 4-bit (grupos de 32, escala float16) | mixed-artifact-licenses | WebGPU on-device (melatonin / drowse.ai) | Con packs de lentes R/S y neuronas de atención |
| `stdlogits/sprout-1.1` | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo base sin cuantizar del que deriva este artefacto |
| Alternativas de "small model ejecutable en WebGPU" (p. ej. modelos de ~1 GB cuantizados a 4 bits) | ~1-2 GB | variable | Q4 | variable | llama.cpp Web / ONNX WebGPU | No hay en la información disponible un modelo concreto con el que comparar métricas |

No se dispone de datos verificados de benchmarks para realizar una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia mixta por componentes: los términos aplicables dependen de qué pieza del repositorio se use (pesos, tokenizador, packs de lentes, packs de atención, manifiestos). Es obligatorio revisar `LICENSES.md` antes de cualquier uso, incluido el comercial.
- El artefacto se distribuye y verifica desde el catálogo de drowse.ai; instalar por fuera de ese canal puede comprometer la integridad, ya que la verificación SHA-256 de cada fichero es responsabilidad del catálogo.
- Es un modelo base en modo `raw-completion`: no está ajustado para chat, ni para seguir instrucciones estructuradas, ni para tool calling; usarlo como asistente conversacional produce resultados pobres.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe.
- La cuantización a 4 bits implica una degradación de calidad respecto al modelo base sin cuantizar, no medida de forma pública.
- Riesgo de alucinación: inherente a un modelo de lenguaje pequeño y de dominio general; no se han publicado tasas ni evaluaciones.
- Menor previsibilidad en entornos sin WebGPU: la inferencia en navegador depende de la GPU y el navegador del cliente, lo que introduce variabilidad de latencia y de comportamiento.
- Los packs de lentes R y S se distribuyen como matrices ajustadas; si se omiten o se reemplazan por versiones propias, las conclusiones de interpretabilidad cambian y no son comparables con las del autor.
- No hay evidencia pública de uso en producción ni de dependencia mantenida a largo plazo: el repo lleva 0 descargas y 1 like en la fecha de consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro
- Modelo base `stdlogits/sprout-1.1`: https://huggingface.co/stdlogits/sprout-1.1
- Revisión fijada del modelo base: https://huggingface.co/stdlogits/sprout-1.1/tree/a292f078a01273756c7f90c229b0d27e14bf69e3
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro/blob/main/LICENSES.md
- Aplicación drowse.ai: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Repositorio de drowse.ai (scripts de conversión y packs): https://github.com/stdlogits/drowse.ai
- Corpus FineWeb-Edu (`sample-10BT`): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
