# TriPrism/ShortStack-5M-2.0-Ultra

## Resumen

ShortStack 5M 2.0 Ultra es un modelo de lenguaje causal compacto desarrollado por TriPrism, publicado en el Hub de Hugging Face con identificador `TriPrism/ShortStack-5M-2.0-Ultra`. Se trata de un transformer decoder-only de tipo GPT-2 con 4.639.104 parámetros (aproximadamente 4,64 millones), pensado para experimentación, inferencia ligera, uso educativo e investigación sobre el comportamiento de modelos de lenguaje de tamano reducido.

La version Ultra es el nivel superior de la familia ShortStack, que se organiza en tres releases: Base (`TriPrism/ShortStack-5M`), 1 Medium (`TriPrism/ShortStack-5M-1-Medium`, del que deriva este modelo) y 2.0 Ultra. Las etiquetas de version describen la estructura de publicaciones de la familia y no deben interpretarse como recuentos de parametros.

Su relevancia es fundamentalmente metodologica: muestra cuanta capacidad de modelado linguistico puede obtenerse con un presupuesto de parametros muy limitado, y lo hace con licencia Apache 2.0, lo que facilita su uso en docencia, prototipado y estudios comparativos sobre modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), modelo de lenguaje causal autorregresivo |
| Parametros totales | 4.639.104 (aproximadamente 4,64 M) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo declara formatos safetensors y ONNX; no se especifican esquemas de cuantizacion) |
| Idiomas soportados | Ingles y frances (el ingles es el idioma principal; el frances aparece como idioma de documentacion adicional) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX, con libreria transformers |
| Modelo base | TriPrism/ShortStack-5M-1-Medium |
| Framework de inferencia | Hugging Face Transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia GPT-2, con 4.639.104 parametros, entrenado con objetivo de modelado linguistico autorregresivo. El modelo base declarado es `TriPrism/ShortStack-5M-1-Medium`, lo que indica una cadena de iteraciones dentro de la familia ShortStack. No se proporciona informacion sobre numero de capas, dimensiones de atencion, heads, ni sobre la longitud de contexto nativa.

Los datasets listados en la model card como material de entrenamiento son `HuggingFaceFW/fineweb`, `openai/gsm8k`, `roneneldan/TinyStories`, `open-web-math/open-web-math` y `wikimedia/wikipedia`, lo que sugiere una mezcla de texto web general, cuentos sinteticos breves, matematicas y enciclopedia. No se detallan el numero de tokens, la composicion exacta del dataset, la mezcla por pesos ni si se aplicaron etapas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autorregresiva en ingles y frances.
- Modelado de continuaciones cortas de tipo narrativa, coherente con la inclusion de TinyStories en los datos.
- Razonamiento aritmetico basico muy limitado, con resultados evaluados en ArithMark-2.0 y ArithMark-3.0.
- Evaluacion de conocimiento comun elemental (HellaSwag, ARC-Easy, ARC-Challenge, PIQA).
- Capacidad de inferencia en entornos muy restringidos por su tamano de 4,64 M de parametros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades multilingues: limitadas a ingles y frances segun los metadatos del modelo.

## Casos de uso

- Docencia e investigacion sobre modelos de lenguaje: por su tamano de 4,64 M de parametros y su licencia Apache 2.0, es adecuado para laboratorios donde se estudia el efecto de la escala, la tokenizacion o las curvas de aprendizaje con recursos de computo minimos.
- Prototipado de pipelines de generacion de texto: sirve como sustituto barato durante el desarrollo de un sistema antes de cambiar a un modelo mayor, ya que la API de Transformers es identica.
- Pruebas de infraestructura de despliegue: al caber en CPU y en cualquier GPU consumer, permite validar configuraciones de vLLM, TGI o llama.cpp y medir latencias sin consumir presupuesto de GPU.
- Generacion de texto en dispositivos o entornos embebidos: el modelo puede ejecutarse en CPU o en hardware muy limitado para experimentos de generacion offline.
- Evaluacion comparativa de benchmarks pequenos: proporciona una linea base de referencia en HellaSwag, ARC, PIQA y pruebas aritmeticas para contextualizar resultados de modelos de mayor tamano.
- Investigacion sobre el comportamiento de modelos pequenos en tareas de sentido comun y matematica elemental: los resultados publicados (por ejemplo 31,2 en ArithMark-3.0 o 55,44 en PIQA) permiten analizar donde falla un modelo de ~4,6 M de parametros.
- Generacion de narrativas muy cortas en ingles: el entrenamiento incluye TinyStories, por lo que puede producir continuaciones breves y simples, utiles para demostraciones educativas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| HellaSwag | Normalized Accuracy | 29,53 |
| ARC-Easy | Normalized Accuracy | 36,70 |
| ARC-Challenge | Normalized Accuracy | 25,43 |
| PIQA | Accuracy | 55,44 |
| ArithMark-3.0 | Experimental Sum Scoring | 31,20 |
| ArithMark-2.0 | Experimental Sum Scoring | 25,84 |
| Tiny Theory of Mind | Custom Evaluation | 31,50 |
| BananaMind Base Bench 1.1 | Accuracy | 32,57 |
| BananaMind Base Bench 1.1 | Weighted Accuracy | 30,84 |
| BananaMind Base Bench 1.1 | Overall Elo | 860 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 4.639.104 parametros, el peso en precision completa (fp32) ronda los 18,6 MB, y en fp16 aproximadamente 9,3 MB, mas el overhead de activaciones y cache KV, que sera minimo si la longitud de contexto es corta (no disponible). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En caso de usar GPU, cualquier modelo consumer (por ejemplo GTX 1650, RTX 3060, RTX 4090) es mas que suficiente. GPU de datacenter como A100 o H100 no aportan ventaja significativa dado el tamano.
- Cabe en consumer GPU: si, en practicamente cualquier GPU, y tambien en CPU.
- Opciones de despliegue: Transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y con conversion a partir de safetensors/ONNX es compatible con llama.cpp, Ollama y vLLM. El repo incluye pesos en safetensors y ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera que la inferencia sea muy rapida en CPU y practicamente instantanea en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables con documentacion suficiente para una comparativa rigurosa. Como referencia cualitativa de la misma categoria (modelos causales muy pequenos de codigo abierto):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ShortStack 5M 2.0 Ultra | 4.639.104 | No disponible | Apache 2.0 | Hugging Face (TriPrism) |
| Modelos de la familia ShortStack (Base, 1 Medium) | Misma familia, tamano no especificado | No disponible | Apache 2.0 | Hugging Face (TriPrism) |
| Alternativas de la misma categoria (~5M) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no se incluye tabla de benchmarks comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no hay documentacion sobre sesgos del modelo en la informacion disponible; al entrenarse con fineweb y Wikipedia, es esperable heredar sesgos de esas fuentes, aunque no han sido auditados.
- Riesgo de alucinacion: alto, por su tamano de 4,64 M de parametros y por los resultados en tareas de conocimiento y sentido comun (por ejemplo 29,53 en HellaSwag y 25,43 en ARC-Challenge).
- Limitaciones de contexto: la longitud de contexto no esta documentada; se desconoce la ventana maxima soportada.
- Limitaciones de idioma: solo ingles y frances segun los metadatos; el frances aparece como idioma de documentacion y el ingles como idioma principal. No hay garantia de calidad en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con las obligaciones habituales de mantener el aviso de licencia y el archivo NOTICE si existiera.
- Caveats para produccion: todos los resultados de benchmark del model-index figuran como no verificados (`verified: false`). El modelo se presenta explicitamente como experimental y orientado a investigacion y educacion, no como un modelo listo para producción. No hay datos de contexto, cuantizacion, instrucciones de entrenamiento ni seguridad alineada documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TriPrism/ShortStack-5M-2.0-Ultra
- Organizacion TriPrism: https://huggingface.co/TriPrism
- Modelo base: https://huggingface.co/TriPrism/ShortStack-5M-1-Medium
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Datasets de evaluacion (ArithMark-3.0, ArithMark-2.0, Tiny Theory of Mind): https://huggingface.co/AxiomicLabs
