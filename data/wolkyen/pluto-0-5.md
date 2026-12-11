# Wolkyen/Pluto-0.5

## Resumen

Pluto 0.5 es un modelo de lenguaje de 350 millones de parametros desarrollado por Wolkyen, ajustado para seguir instrucciones y publicado con pesos abiertos bajo licencia Apache 2.0. Se presenta como el primer miembro de la familia Pluto y como la base sobre la que el autor planea construir modelos de mayor escala. Su propuesta de valor es la eficiencia: un modelo muy compacto pensado para inferencia rapida en hardware limitado, incluidos dispositivos de borde como una Raspberry Pi.

El modelo esta orientado a generacion de texto conversacional en ingles y se distribuye principalmente en formato GGUF, lo que facilita su despliegue con llama.cpp y herramientas derivadas como Ollama. El repositorio ocupa aproximadamente 0,2 GB, coherente con el tamano de sus pesos cuantizados. La model card no detalla la arquitectura interna, el volumen de datos de entrenamiento ni el pipeline de alineacion, por lo que buena parte de las especificaciones tecnicas queda como no disponible.

Su relevancia actual reside en el nicho de los modelos sub-500M: permiten ejecutar asistentes conversacionales en local, sin GPU dedicada y con latencia baja, a cambio de una capacidad de razonamiento y conocimiento factual muy limitada en comparacion con modelos de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje tipo transformer, no confirmado en la model card) |
| Parametros totales | 350 millones |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en GGUF; no se detallan los niveles concretos) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del repositorio: 0,2 GB) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura concreta mas alla de describirlo como un modelo de lenguaje de 350M parametros ajustado por instrucciones. No se indica si emplea atencion completa estandar, atencion lineal, atencion con ventana deslizante, capas recurrentes hibridas ni ninguna otra variante. Tampoco se documenta el tokenizador, el vocabulario ni la longitud de contexto nativa.

En cuanto al entrenamiento, no hay informacion publica sobre el numero de tokens utilizados, la composicion del corpus, la mezcla de datos de preentrenamiento ni las tecnicas de alineacion aplicadas (RLHF, DPO, SFT u otras). El unico dato tecnico verificable es el ajuste por instrucciones, que la model card presenta como caracteristica principal. Cualquier afirmacion adicional sobre el proceso de entrenamiento seria especulativa.

## Capacidades

- Generacion de texto en ingles con orientacion conversacional y seguimiento de instrucciones en lenguaje natural.
- Respuestas de un solo turno y conversaciones simples de corta extension, segun el uso previsto en la model card.
- Inferencia de baja latencia en CPU y dispositivos de recursos limitados gracias a su tamano reducido.
- Despliegue local y en el borde (edge), incluida la ejecucion en una Raspberry Pi segun el autor.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad de vision, audio, modo de razonamiento explicito ni etiquetas think.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.

## Casos de uso

- Asistente conversacional local en escritorio: con 350M parametros y pesos GGUF, el modelo puede ejecutarse en CPU mediante llama.cpp u Ollama para responder consultas simples y mantener conversaciones cortas sin conexion a internet.
- Prototipado rapido de interfaces de chat: util para validar pipelines de generacion, formateo de prompts y flujos de UI antes de invertir en modelos mayores, gracias a su baja huella de memoria y a la licencia Apache 2.0.
- Despliegue en dispositivos de borde: el autor indica compatibilidad con Raspberry Pi, lo que permite integrar respuestas de texto en dispositivos domoticos, kioscos o terminales sin GPU dedicada.
- Filtrado y clasificacion ligera de texto: para tareas de etiquetado simple o reformulacion de frases en ingles donde no se requiere razonamiento profundo y prima la latencia.
- Educacion y demostraciones de IA: adecuado para ensenar los fundamentos de la inferencia de modelos de lenguaje en entornos con hardware modesto, sin costes de API.
- Base para ajuste fino experimental: al ser un modelo pequeno con licencia permisiva, sirve como punto de partida para fine-tuning en dominios concretos con presupuestos de computo reducidos.
- Generacion de texto auxiliar en herramientas de desarrollo: autocompletado de descripciones, resumenes breves o mensajes plantilla en ingles dentro de aplicaciones locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 350M parametros, los pesos en precision completa ocuparian del orden de 1,4 GB en FP32 y unos 0,7 GB en FP16; las cuantizaciones GGUF de 4 bits reducirian la huella a una fraccion de esa cifra, aunque el autor no publica medidas concretas.
- GPU recomendadas: no especificadas. El modelo esta disenado para funcionar sin GPU dedicada; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) seria mas que suficiente.
- Compatibilidad con GPU consumer: si, previsiblemente en cualquier GPU consumer con unos pocos GB de memoria, e incluso en CPU.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; tambien podria servirse con vLLM o TGI si se dispone de pesos en safetensors, aunque estos no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo afirma inferencia rapida y requisitos computacionales minimos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pluto 0.5 | 350M | no disponible | Apache 2.0 | Hugging Face, formato GGUF | Ajustado a instrucciones, solo ingles |
| SmolLM2-360M-Instruct (Hugging Face) | 360M | 8K (segun su model card publica) | Apache 2.0 | Hugging Face | Alternativa de referencia en el rango sub-500M |
| Qwen2.5-0.5B-Instruct | 500M | 32K (segun su model card publica) | Apache 2.0 | Hugging Face | Multilingue y con contexto amplio |
| TinyLlama-1.1B-Chat | 1,1B | 2K (segun su model card publica) | Apache 2.0 | Hugging Face | Mayor tamano y algo mas de capacidad |

Los datos de los modelos comparables provienen de sus model cards publicas y pueden variar; para Pluto 0.5 no hay benchmarks que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Capacidad limitada por el tamano: con 350M parametros, es previsible una tasa alta de errores en razonamiento, matematicas y conocimiento factual, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinacion: al ser un modelo pequeno y solo ajustado por instrucciones, puede generar afirmaciones incorrectas con apariencia de verosimilitud.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide planificar su uso en tareas con documentos largos.
- Sesgos: no se documentan evaluaciones de sesgo ni filtros de seguridad; el modelo puede reproducir sesgos presentes en sus datos de entrenamiento.
- Produccion: no hay benchmarks, informes de evaluacion ni documentacion de seguridad, por lo que no se recomienda su uso en aplicaciones criticas sin validacion previa.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero no exime de cumplir las obligaciones de atribucion de la licencia.
- Madurez: es el primer modelo de la familia Pluto y el repositorio tiene un volumen de descargas muy bajo, lo que reduce la probabilidad de que los problemas hayan sido detectados por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wolkyen/Pluto-0.5
- Sitio web del autor: https://wolkyen.com/pluto
