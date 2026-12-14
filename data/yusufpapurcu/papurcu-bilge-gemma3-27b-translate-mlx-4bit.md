# yusufpapurcu/papurcu-Bilge-gemma3-27b-translate-mlx-4bit

## Resumen
`papurcu-Bilge-gemma3-27b-translate-mlx-4bit` es una cuantizacion de 4 bits en formato MLX del modelo `BILGEM-AI/Bilge-gemma3-27b-translate`, un modelo de traduccion basado en Gemma 3 de 27.000 millones de parametros y desarrollado por BILGEM-AI. El modelo original esta orientado a tareas de traduccion en la direccion turco-ingles e ingles-turco, y esta version cuantizada busca reducir el espacio en disco y la memoria necesaria para ejecutarlo en hardware de Apple Silicon mediante el framework MLX.

La relevancia de esta ficha radica en que el modelo esta publicado con acceso restringido (gated) y cuenta con muy poca traccion en la comunidad (4 descargas, 0 likes en el momento de la consulta), por lo que conviene tratarlo como un artefacto experimental derivado de un modelo base de terceros. La cuantizacion a 4 bits con precision mixta reduce el peso del repositorio a 31,7 GB, un tamano coherente con un modelo de 27B comprimido, pero no hay informacion publicada sobre la perdida de calidad derivada de la cuantizacion.

Al estar construido sobre Gemma 3, hereda la licencia Gemma y las limitaciones de uso asociadas, ademas de las restricciones propias del acceso gated en Hugging Face. No se dispone de datos sobre el proceso de cuantizacion concreto, los parametros exactos de calibracion ni evaluaciones de rendimiento del modelo cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base derivado de Gemma 3, transformer) |
| Parametros totales | No disponible (no verificado; el nombre indica 27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit, precision mixta (mixed-precision) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento
No se ha publicado informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base `BILGEM-AI/Bilge-gemma3-27b-translate`. Por el nombre y el tag `gemma3`, se infiere que deriva de la familia Gemma 3 de Google, pero no se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La unica informacion tecnica concreta disponible es que esta version ha sido cuantizada a 4 bits con precision mixta y exportada al formato MLX, lo que permite su ejecucion en el framework MLX de Apple. No se especifica el metodo de cuantizacion (por ejemplo, GPTQ, AWQ o cuantizacion nativa de MLX), ni los parametros de calibracion, ni el impacto medido en la calidad de traduccion respecto al modelo original en precision completa.

## Capacidades
- Traduccion de texto entre turco e ingles en ambas direcciones.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de conversaciones multi-turno segun los tags del modelo.
- Capacidad de ejecucion en hardware Apple Silicon mediante MLX.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modos de pensamiento.

## Casos de uso
- Traduccion turco-ingles en aplicaciones de escritorio para macOS: el formato MLX permite ejecutar el modelo localmente en equipos Apple Silicon, lo que resulta adecuado para herramientas de traduccion offline con requisitos de privacidad.
- Localizacion de contenidos turcos a ingles: el modelo puede integrarse en pipelines de traduccion de documentacion, articulos o interfaces para mercados turcohablantes.
- Traduccion de soporte al cliente: para equipos que gestionan tickets en turco e ingles, el modelo puede preprocesar y traducir conversaciones antes de su analisis o escalado.
- Prototipado de asistentes conversacionales bilingues: el tag `conversational` sugiere que el modelo puede mantener dialogos multi-turno, util para pruebas de concepto de chatbots turco-ingles.
- Investigacion academica sobre cuantizacion: al ser una cuantizacion 4-bit de un modelo de traduccion de 27B, puede servir como objeto de estudio para medir el impacto de la compresion en tareas de traduccion.
- Evaluacion comparativa de modelos derivados de Gemma 3: util para investigadores que comparan variantes cuantizadas de Gemma 3 en tareas especificas de traduccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. El tamano del repositorio es de 31,7 GB, lo que da una referencia del espacio en disco necesario; la memoria en tiempo de ejecucion no ha sido documentada.
- GPU recomendadas: no disponible. El formato MLX esta orientado a hardware Apple Silicon (chips M1, M2, M3 y M4), no a GPU NVIDIA.
- Cabe en consumer GPU: no disponible. En Apple Silicon, el requisito real dependera de la memoria unificada del equipo, pero no se ha publicado una cifra minima.
- Opciones de despliegue: framework MLX (libreria `mlx`), segun la metadata del repositorio. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| papurcu-Bilge-gemma3-27b-translate-mlx-4bit | No disponible (nombre indica 27B) | No disponible | tr, en | Gemma | MLX (safetensors) | Gated |
| BILGEM-AI/Bilge-gemma3-27b-translate (modelo base) | No disponible (nombre indica 27B) | No disponible | tr, en | Gemma | No disponible | No disponible |
| Gemma 3 (familia original de Google) | No disponible en esta ficha | No disponible | Multilingue | Gemma | Safetensors, GGUF, MLX | Publico |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de traduccion turco-ingles como Helsinki-NLP/opus-mt-tc-big-tr-en o modelos NLLB, ya que no hay benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de poder descargar el modelo.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion que deben revisarse antes de utilizarlo en produccion.
- Cuantizacion 4-bit: la compresion a 4 bits con precision mixta puede degradar la calidad de traduccion respecto al modelo en precision completa; no hay evaluaciones publicadas que cuantifiquen esta perdida.
- Idiomas limitados: solo se declaran turco e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Sin benchmarks: no existen resultados publicados de MMLU, BLEU, COMET ni otras metricas que permitan validar el rendimiento.
- Traccion minima: 4 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que el artefacto haya sido validado por la comunidad.
- Formato MLX: no es compatible con ecosistemas de inferencia estandar como vLLM o llama.cpp, lo que limita su despliegue fuera de Apple Silicon.
- Riesgo de alucinacion: no documentado para este modelo concreto; debe asumirse el riesgo habitual de los modelos generativos en tareas de traduccion.
- Sesgos: no documentados; al derivar de Gemma 3, puede heredar los sesgos del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yusufpapurcu/papurcu-Bilge-gemma3-27b-translate-mlx-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Framework MLX: https://github.com/ml-explore/mlx
- Licencia Gemma: https://ai.google.dev/gemma/terms
