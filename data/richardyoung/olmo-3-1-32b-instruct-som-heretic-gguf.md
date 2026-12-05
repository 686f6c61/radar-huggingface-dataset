# richardyoung/Olmo-3.1-32B-Instruct-SOM-heretic-GGUF

## Resumen

Olmo-3.1-32B-Instruct-SOM-heretic-GGUF es una cuantizacion en formato GGUF del modelo Olmo-3.1-32B-Instruct-SOM-heretic, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "heretic" (tambien etiquetada como "abliterated" y "uncensored") del modelo instructivo Olmo 3.1 de 32B parametros, sometida a un proceso de modificacion de pesos orientado a eliminar los mecanismos de rechazo aprendidos durante el ajuste por preferencias. El resultado es un modelo conversacional que responde a peticiones que el modelo original rechazaria.

El modelo conserva la arquitectura y el tamano del Olmo 3.1 base: 32.233.522.176 parametros totales, pesos en formato GGUF optimizados para llama.cpp y Ollama, y una ventana de contexto que no se especifica en la informacion disponible. La cuantizacion se ha generado con tecnicas de imatrix, lo que suele mejorar la calidad de los niveles de cuantizacion bajos respecto a una cuantizacion estandar.

Su relevancia es acotada y de caracter investigador: se distribuye bajo licencia Apache 2.0 pero con acceso restringido (gated) en Hugging Face, cuenta con 128 descargas y ningun "like", y esta pensado para estudios sobre alineacion, refusal behavior y evaluacion de modelos sin censura, no para despliegues de produccion convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Olmo 3.1; detalles no disponibles) |
| Parametros totales | 32.233.522.176 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Olmo 3.1 de 32B parametros en su variante instructiva, un transformer decoder-only. La informacion proporcionada no detalla la composicion del dataset de preentrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO en el modelo original; solo se indica que el modelo base es instructivo, lo que implica algun tipo de ajuste por instrucciones y preferencias.

La innovacion principal de esta publicacion es el proceso "heretic" (abliteration), una modificacion post-entrenamiento de los pesos que busca suprimir la direccion de activacion asociada al rechazo, de modo que el modelo deja de activar respuestas de negativa ante ciertas peticiones. La cuantizacion GGUF se ha generado con imatrix, una matriz de importancia calibrada que reduce la perdida de calidad en niveles de bits bajos. No se dispone de informacion sobre el conjunto de calibracion empleado ni sobre los niveles de cuantizacion exactos publicados.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Respuesta a peticiones que el modelo instructivo original rechazaria, por efecto del proceso de abliteration.
- Razonamiento y generacion de codigo heredados del modelo base Olmo 3.1 instructivo (sin datos especificos de rendimiento).
- Compatibilidad con llama.cpp, Ollama y endpoints compatibles con la API de OpenAI, segun las etiquetas del repositorio.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y refusal behavior: el modelo permite estudiar que tipos de peticiones deja de rechazar tras la abliteration y comparar las activaciones con el modelo original, en un entorno controlado de laboratorio.
- Evaluacion de robustez de filtros de seguridad: util para medir si los clasificadores de contenido externos detectan respuestas que un modelo alineado bloquearia, probando la eficacia de capas de seguridad independientes del modelo.
- Generacion de datos sinteticos para red teaming: el modelo puede producir ejemplos de respuestas no filtradas que sirvan para entrenar o validar clasificadores de toxicidad y sistemas de moderacion.
- Despliegue local en Ollama para experimentacion: al estar en GGUF, se puede ejecutar en estaciones de trabajo con llama.cpp u Ollama sin infraestructura de servidor, lo que facilita pruebas reproducibles.
- Estudio de cuantizacion con imatrix: comparar la degradacion de calidad entre niveles GGUF sobre un modelo de 32B permite analizar el impacto de la cuantizacion en tareas de razonamiento.
- Analisis de sesgos y contenido danino en corpus: investigadores de seguridad pueden generar respuestas a prompts sensibles para auditar la presencia de sesgos en el modelo base y en la variante modificada.
- Fine-tuning posterior sobre dominio especifico: la licencia Apache 2.0 permite adaptar los pesos, siempre que se asuma la responsabilidad legal del contenido generado sin las salvaguardas originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 32B en GGUF requiere aproximadamente 19-20 GB en cuantizacion Q4, 24-27 GB en Q5, 32-36 GB en Q6 y unos 64 GB en FP16. El repositorio ocupa 53,8 GB, lo que sugiere que incluye varios niveles de cuantizacion.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) para Q4 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion Q4 y contexto limitado; en GPUs de 16 GB solo con cuantizaciones de 3 bits o inferiores y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de OpenAI (segun las etiquetas del repositorio). vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Instruct-SOM-heretic-GGUF | 32,2B | no disponible | GGUF | Apache 2.0 | Restringido (gated) |
| Olmo-3.1-32B-Instruct (original) | 32,2B | no disponible | safetensors/GGUF | Apache 2.0 | Abierto |
| Variantes abliterated de Llama 3.x 70B | 70B | 8k-128k segun variante | GGUF/safetensors | Licencia Llama | Abierto con condiciones |
| Variantes heretic de Qwen2.5 32B | 32,5B | 32k-128k segun variante | GGUF/safetensors | Apache 2.0 | Abierto |

La comparativa se limita a categorias generales porque la informacion disponible no incluye datos de rendimiento del modelo ni de las alternativas. Frente al Olmo 3.1 instructivo original, la diferencia principal es la supresion del rechazo y el formato GGUF listo para llama.cpp; frente a otras variantes abliterated de la comunidad, comparte el mismo enfoque metodologico pero sobre la familia Olmo, con licencia Apache 2.0 mas permisiva que la de Llama.

## Limitaciones y advertencias

- El proceso de abliteration elimina las salvaguardas de rechazo: el modelo puede generar contenido danino, ilegal o inseguro sin aviso, lo que lo hace inadecuado para aplicaciones de cara al publico.
- Riesgo elevado de alucinacion, especialmente tras la modificacion de pesos y la cuantizacion, que puede degradar tareas de razonamiento y hechos verificables.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Acceso restringido en Hugging Face: requiere aceptar condiciones, lo que limita la reproducibilidad y la distribucion automatizada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del contenido generado recae en el usuario.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo original ni frente a alternativas.
- Modelo con muy poca traccion (128 descargas, 0 likes): no hay validacion de la comunidad ni informes de fallos conocidos.
- La etiqueta "SOM" del nombre no se explica en la informacion disponible; conviene verificar su significado antes de asumir un comportamiento concreto.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-SOM-heretic-GGUF
- Modelo base (no cuantizado): https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-SOM-heretic
- Referencia arXiv citada en las etiquetas: arxiv:2611.17846 (no verificada en la informacion disponible)
