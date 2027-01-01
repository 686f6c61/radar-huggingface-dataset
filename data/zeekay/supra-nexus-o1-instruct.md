# zeekay/supra-nexus-o1-instruct

## Resumen

Supra Nexus o1 Instruct es un modelo de generacion de texto de 4B parametros, de arquitectura densa tipo transformer, orientado a seguir instrucciones y al razonamiento. Segun la model card, ha sido desarrollado por Supra Foundation LLC y el autor del repositorio en Hugging Face es zeekay. La informacion publicada indica que el ajuste se realizo mediante LoRA con MLX, sin detallar el modelo base sobre el que se aplico.

El modelo se presenta como una opcion de bajo coste computacional para tareas de instruccion directa y respuestas concisas, con licencia Apache 2.0 y soporte declarado solo para ingles. En el momento de esta ficha el repositorio registra 0 descargas y 0 likes, y la model card contiene una salida de ayuda de ImageMagick en lugar de instrucciones de uso, por lo que los datos verificables disponibles son muy limitados.

Su relevancia practica es reducida frente a modelos abiertos de tamano similar con documentacion completa y benchmarks publicados. La ficha recoge exclusivamente los datos disponibles y marca como "no disponible" todo aquello que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 4B (segun model card) |
| Parametros totales | 4B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No especificado; repositorio con libreria transformers (posible safetensors, no confirmado) |

## Arquitectura y entrenamiento

La model card indica una arquitectura de transformer denso de 4B parametros con ajuste fino mediante LoRA usando MLX. No se especifica el modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido, pese a que el modelo incluye la etiqueta "reasoning".

No hay informacion sobre tokenizador, funcion de activacion, numero de capas ni dimensiones de atencion. La libreria declarada es transformers y el pipeline text-generation, lo que sugiere compatibilidad con la pila estandar de Hugging Face, pero no se confirma el formato de los pesos.

## Capacidades

- Generacion de texto y seguimiento de instrucciones directas, segun la model card.
- Respuestas concisas, optimizado para tal fin segun el autor.
- Razonamiento y resolucion de problemas, declarado de forma generica en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Clasificacion y etiquetado de texto en ingles: por su tamano de 4B puede ejecutarse en GPUs de gama media y usarse para tareas de clasificacion o extraccion en lotes, aunque la ausencia de benchmarks impide garantizar calidad frente a alternativas.
- Generacion de respuestas concisas en asistentes internos: el modelo declara estar optimizado para respuestas breves, lo que encaja en asistentes de consulta rapida con prompts cortos, siempre que se valide el contexto real soportado.
- Prototipado en entornos locales con Apple Silicon: el ajuste con MLX sugiere que el flujo del autor se realizo en hardware Apple, por lo que puede ser una opcion para pruebas en Mac con MLX o llama.cpp si se publican pesos compatibles.
- Generacion de texto en pipelines de transformacion: integrable mediante transformers en scripts de procesamiento por lotes para tareas de reescritura o resumen en ingles.
- Experimentacion academica con LoRA: al documentarse un ajuste LoRA, puede servir como punto de partida para reproducir el proceso en entornos de investigacion.
- Evaluacion comparativa interna: util como linea base en pruebas controladas de seguimiento de instrucciones en ingles, dado su tamano reducido y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para 4B parametros, mas la memoria del contexto; cifra estimada, no confirmada por el autor.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones genericas para 4B, no publicadas para este modelo).
- GPU recomendadas: no disponibles en la documentacion. Por tamano, cabria en RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100, siempre que el formato de pesos publicado sea compatible.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 8 GB o mas en FP16 y con 4-6 GB si se cuantiza, aunque no hay confirmacion.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados al no especificarse formato de pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Supra Nexus o1 Instruct | 4B | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Sin benchmarks publicados |
| Qwen2.5-3B-Instruct | 3B | 32K tokens (segun documentacion publica) | Apache 2.0 | Hugging Face | Benchmarks publicados por el autor |
| Llama 3.2 3B Instruct | 3B | 128K tokens (segun documentacion publica) | Llama 3.2 Community License | Hugging Face | Benchmarks publicados por el autor |
| Phi-3.5-mini-instruct | 3.8B | 128K tokens (segun documentacion publica) | MIT | Hugging Face | Benchmarks publicados por el autor |

La comparativa se basa en datos publicos de los modelos alternativos; Supra Nexus o1 Instruct no publica contexto ni resultados, por lo que la comparacion de rendimiento no puede establecerse.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en instrucciones, razonamiento o codigo.
- Contexto no documentado: se desconoce la ventana maxima, lo que impide planificar casos de uso con entradas largas.
- Solo ingles declarado: no hay soporte multilingue documentado ni evaluado.
- Model card incompleta: la seccion de uso contiene una salida de ayuda de ImageMagick en lugar de instrucciones, lo que indica un repositorio mal mantenido.
- Trazabilidad limitada: no se indica el modelo base ni el dataset de ajuste LoRA, lo que dificulta evaluar sesgos heredados y riesgos de alucinacion.
- Popularidad nula en el momento de la ficha (0 descargas, 0 likes): sin comunidad que valide su comportamiento en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar de forma independiente el cumplimiento de las licencias del modelo base y del dataset de ajuste.
- Riesgo de alucinacion no evaluado: al no haber pruebas publicadas, no se puede recomendar su uso en tareas sensibles sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/supra-nexus-o1-instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
