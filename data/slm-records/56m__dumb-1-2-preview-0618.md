# SLM-Records/56m__Dumb-1.2-Preview-0618

## Resumen
Dumb-1.2-Preview-0618 es un modelo de lenguaje de muy pequeno tamano (34.611.072 parametros) desarrollado por SLM-Records, publicado en Hugging Face. Segun sus propios autores, se trata de "un nuevo modelo dumb" entrenado en aproximadamente una hora y con una arquitectura identica a la de una variante previa denominada Dumb-1.2-Exp-0616. La nomenclatura de la etiqueta del repositorio indica "30M" y "56m" en el identificador, aunque los metadatos del Hub reportan 34,6 millones de parametros, por lo que existen discrepancias entre la etiqueta y los pesos reales.

El modelo esta orientado a ingles (idioma declarado: "en") y se distribuye bajo licencia Apache 2.0 en formato safetensors con arquitectura tipo Llama. Su relevancia es limitada: se trata de un experimento de modelos de lenguaje micro (SLM/micro) con capacidad de generacion basica, cuyos propios benchmarks muestran rendimientos muy bajos (MMLU ~23,7%, HellaSwag ~26,4%, WinoGrande ~51,5%), cercanos a la aleatoriedad probabilistica en muchas tareas. Sirve como objeto de estudio de pipelines de entrenamiento ultrarrápidos y de modelos de juguete, no como candidato para despliegues serios de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`) |
| Parametros totales | 34.611.072 (metadatos del Hub); la etiqueta dice `30M` y el ID dice `56m` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican cuantizaciones GGUF en la informacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La model card indica que la arquitectura es la misma que la del modelo Dumb-1.2-Exp-0616. El tag del repositorio identifica arquitectura `llama`, es decir, un transformer autoregresivo con atencion por capas clasica, aunque no se detalla el numero de capas, dimension de embebidos, cabeceras, ni el mecanismo de atencion (MHA/GQA) en la informacion proporcionada. Tampoco se publica la ventana de contexto, el tokenizador exacto, ni la composicion del dataset.

El entrenamiento habria durado aproximadamente una hora, segun la model card, y se compara contra dos configuraciones previas de fecha 06-18: una primera de 6000 segundos, una segunda de 26000 segundos descrita como "easymaxxed", y una tercera "balanced" que corresponde a esta publicacion. No se mencionan tipos de datos, optimizadores, numero de tokens vistos, ni tecnicas de alineacion (RLHF, DPO) o innovaciones como decodificacion especulativa.

## Capacidades
- Generacion de texto autoregresiva muy basica, con calidad limitada por el tamano del modelo y la brevedad del entrenamiento (~1 hora).
- Razonamiento de sentido comun y conocimiento enciclopedico minimos: los benchmarks publicados estan cerca del azar en varias tareas.
- Idiomas: solo ingles declarado.
- No se documentan capacidades de codigo, matematicas, vision, audio ni tool calling / function calling.
- No se documentan capacidades de agentes ni razonamiento multi-paso, ni modo "thinking" con etiquetas think.
- No se documenta soporte de conversacion con plantilla de chat especifica.

## Casos de uso
- Estudio y docencia de pipelines de entrenamiento de LLM: el modelo ilustra un ciclo completo de preentrenamiento en ~1 hora con un transformer de 34,6M parametros, util para demostrar conceptos de tokenizacion, perdida y evaluacion en un curso.
- Experimentos de investigacion sobre metodos de entrenamiento eficiente: comparar la configuracion "balanced" con las variantes "1st" y "2nd easymaxxed" permite estudiar el efecto del tiempo de entrenamiento y del balance del dataset sobre metricas como MMLU o HellaSwag.
- Referencia baseline para articulos: si se esta construyendo un articulo sobre modelos micro, este modelo puede servir como linea base de comparacion reproducible con pesos abiertos y licencia Apache 2.0.
- Pruebas de infraestructura y pipelines MLOps: al ocupar apenas ~0,1 GB en el repositorio, se puede usar como carga de humo para validar pipelines de descarga, cuantizacion, empaquetado GGUF y despliegue con llama.cpp, Ollama o vLLM en entornos modestos.
- Prototipado rapido de aplicaciones didacticas: generar continuaciones de texto cortas para demos y talleres en los que se quiera mostrar el funcionamiento de un SLM sin coste de GPU.
- Pruebas de cuantizacion y analisis de degradacion: utilizar el modelo para medir como afectan distintas cuantizaciones (por ejemplo, q4_0 o q8_0) a la perplejidad en un modelo diminuto y con pocos benchmarks disponibles.

## Benchmarks y rendimiento
La model card incluye una tabla de benchmarks comparativa entre tres variantes de entrenamiento del 06-18. Se reproduce tal cual:

| Benchmark | 06-18 1st (6000s) | 06-18 2nd (26000s, easymaxxed) | Dumb-1.2-Preview-0618 (3rd, balanced) |
|---|---|---|---|
| MMLU (acc) | 23,21% | 23,18% | 23,71% |
| HellaSwag (acc_norm) | 26,31% | 26,67% | 26,43% |
| ARC-Easy (acc_norm) | 30,39% | 32,03% | 30,77% |
| PIQA (acc) | 55,98% | **55,55%** | 54,90% |
| SciQ (acc_norm) | 35,40% | **38,50%** | 38,00% |
| ARC-C (acc_norm) | **22,53%** | 20,90% | 21,76% |
| WinoGrande (acc) | 49,09% | **51,54%** | 51,46% |
| OpenBookQA (acc_norm) | 24,00% | 24,80% | **25,20%** |

Nota: los datos de la tabla se presentan tal como aparecen en la model card; donde la fila original marca en negrita dos valores, se conserva solo el valor destacado de referencia. No se publican otros benchmarks (HumanEval, GSM8K, etc.) ni comparativas frente a modelos externos.

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,1 GB en precision completa (pesos de 34,6M parametros en FP32 ~ 138 MB; en BF16/FP16 ~ 69 MB). Con cuantizacion 4 bits, por debajo de los 30 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, incluso en tarjetas muy modestas o en CPU sola, y en dispositivos con pocos GB de RAM.
- Opciones de despliegue: llama.cpp (conversion a GGUF), Ollama, vLLM (si la arquitectura `llama` es compatible), Transformers de Hugging Face. No se publican pesos GGUF ni cuantizaciones pregeneradas en la informacion proporcionada.
- Latencia y throughput: no disponible. Dado el tamano, en CPU deberia ser muy rapido, pero no hay mediciones publicadas.

## Comparativa con modelos similares
No se han encontrado comparativas directas publicadas en la informacion proporcionada. Como referencia cualitativa de modelos diminutos de corte similar:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dumb-1.2-Preview-0618 | 34,6M | No disponible | Apache 2.0 | Entrenado ~1h, calidad muy baja, solo ingles |
| Dumb-1.2-Exp-0616 | No disponible (mismo linaje) | No disponible | Apache 2.0 | Variante previa; arquitectura identica |
| 06-18 1st / 2nd | No disponible | No disponible | No disponible | Variantes de entrenamiento comparadas en la model card |

Comparativa externa: no disponible en la informacion proporcionada (no hay datos de modelos como SmolLM, TinyLlama o Gemma en la fuente, por lo que no se ofrecen numeros).

## Limitaciones y advertencias
- Rendimiento muy limitado: los resultados en MMLU (~23,7%), HellaSwag (~26,4%) y WinoGrande (~51,5%) indican que el modelo esta cerca del azar en varias tareas; no es apto para uso en produccion.
- Riesgo alto de alucinacion y de texto incoherente: no se documenta alineacion (RLHF/DPO) y el entrenamiento duro solo ~1 hora.
- Solo ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- La etiqueta del repo dice `30M` y el ID dice `56m`, pero los metadatos del Hub dan 34,6M parametros; las cifras no son consistentes, hay que verificar al cargar el modelo.
- No se documenta plantilla de chat ni configuracion de generacion recomendada.
- La model card no especifica el dataset, por lo que no se puede evaluar sesgo ni composicion de los datos.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace impractical cualquier uso en produccion.
- Dependencias de la arquitectura `llama`: conviene comprobar compatibilidad del config.json con la version de transformers/llama.cpp que se use.
- La model card menciona imagenes (`bm1.jpeg`, `bmgraph.jpeg`, `bm2.jpeg`) que no se ha podido verificar su contenido en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/56m__Dumb-1.2-Preview-0618
- Modelo de referencia (mismo linaje, mencionado en la model card): no disponible como URL en la informacion proporcionada (Dumb-1.2-Exp-0616)
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
