# Thox-ai/thox-micro-125m

## Resumen

thox-micro-125m es un modelo de lenguaje de tipo base/completion entrenado desde cero por THOX.ai LLC, con 123,6 millones de parámetros (123.587.328 según los pesos en safetensors). Se trata de un decoder transformer con arquitectura LlamaForCausalLM pensado para ejecución en dispositivo (edge/on-device) dentro del stack propietario de THOX, y no de un asistente alineado para instrucciones: para uso conversacional el autor remite a la variante instruct.

El modelo emplea una configuración compacta: 12 capas, dimensión oculta de 768, 12 cabezas de atención con MHA completo (sin GQA), FFN de 2048 y vocabulario de 50.304 tokens con embeddings atados. Su ventana de contexto máxima es de 1024 tokens, lo que lo sitúa en el rango bajo de los modelos actuales y lo orienta a completaciones cortas más que a razonamiento de contexto largo.

Es relevante por su planteamiento local-first: se distribuye con pesos safetensors y builds GGUF (Q4_0, Q4_K_M y F16) en el propio repositorio, además de un Modelfile para Ollama, bajo licencia Apache-2.0. Con un tamaño de repositorio de 0,7 GB y builds cuantizados de unos 80 MB, está diseñado para caber en dispositivos con presupuestos de memoria muy reducidos, incluidos los propios dispositivos de la familia THOX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder) |
| Parametros totales | 123.587.328 (123M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, F16; pesos safetensors en float16 |
| Idiomas soportados | en (ingles; calidad inferior en otros idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (Q4_0, Q4_K_M, F16), Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso con la arquitectura LlamaForCausalLM: 12 capas, hidden size de 768, 12 cabezas de atención (12 KV heads, es decir, MHA completo sin grouped-query attention), FFN con dimensión intermedia de 2048, vocabulario de 50.304 tokens y embeddings atados. Los pesos se publican en float16. No incorpora innovaciones de atención lineal, decodificación especulativa ni mecanismos híbridos SSM.

Según la model card, fue entrenado desde cero por THOX.ai LLC como parte de su línea de investigación de modelos pequeños, sin modelo base externo. La card no detalla el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron fases de RLHF o DPO; únicamente indica que el corpus y el procedimiento son los descritos en la propia card en el momento del lanzamiento. El mejor loss de validación reportado es 2,6099. El autor indica que no se ha publicado ningún resultado de THOX GATE49 para este modelo.

## Capacidades

- Generación de texto de tipo completion (continuación de texto), no diálogo instruido: el modelo base no está alineado como asistente.
- Razonamiento y conocimiento factual limitados por su tamaño; la propia card advierte de fiabilidad factual débil.
- Generación de código y matemáticas: no se documentan capacidades específicas ni evaluaciones en estas áreas.
- Tool calling / function calling: no disponible según la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el modelo está entrenado mayoritariamente en inglés; el rendimiento en otros idiomas es inferior.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución local en dispositivo mediante GGUF y Ollama, con builds de ~80 MB en Q4.

## Casos de uso

- Autocompletado de texto en dispositivo: el modelo puede generar continuaciones de texto en aplicaciones locales con presupuesto de memoria mínimo, gracias a sus builds Q4 de unos 80 MB y su contexto de 1024 tokens.
- Prototipado de pipelines de generación: sirve como modelo de referencia ligero para validar infraestructura de inferencia (transformers, llama.cpp, Ollama) antes de escalar a modelos mayores.
- Investigación sobre modelos pequeños entrenados desde cero: su licencia Apache-2.0 y sus pesos completos permiten estudiar el comportamiento de un decoder de 123M parámetros en tareas de completion.
- Filtrado y clasificación de texto ligera: mediante generación condicionada se pueden construir clasificadores simples o etiquetadores de texto en entornos con recursos limitados.
- Experimentación con cuantización: al incluir Q4_0, Q4_K_M y F16 en el mismo repositorio, permite comparar la degradación de calidad entre niveles de cuantización en un modelo pequeño.
- Integración en dispositivos de la familia THOX: la card incluye una tabla de encaje por dispositivo (ThoxAir, ThoxMini, ThoxClip, ThoxUltra, ThoxKey) calculada a partir del tamaño de archivo frente al presupuesto de memoria de cada dispositivo.
- Generación de texto en entornos air-gapped o local-first: al ejecutarse con Ollama o llama.cpp sin dependencias de red, encaja en despliegues donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta un loss de validación de 2,6099 y señala que no existe resultado de THOX GATE49 para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,08 GB para los builds Q4_0 y Q4_K_M, y 0,23 GB para el build F16 (según los tamaños de archivo publicados).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con 1 GB o más de memoria libre es suficiente, e incluso la inferencia en CPU es viable.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, series GTX/RTX con al menos 1 GB de VRAM); también en CPU.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp mediante los GGUF, Ollama (Modelfile incluido y comando `ollama run hf.co/Thox-ai/thox-micro-125m:Q4_K_M`), y text-generation-inference según los tags del repositorio.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.
- Encaje por dispositivo según la card: ThoxAir (4 GB), ThoxMini (12 GB), ThoxClip (12 GB), ThoxUltra (16 GB) y ThoxKey (host con 4 GB+ de RAM) admiten los tres builds; estas cifras están calculadas a partir del tamaño de archivo, no medidas en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| thox-micro-125m | 123M | 1024 | Apache-2.0 | Hugging Face, GGUF, Ollama | Base/completion desde cero, solo inglés |
| Modelos de ~125M de la familia GPT-2 | ~124M | 1024 | MIT (GPT-2) | Amplia | Referencia histórica de tamaño similar; no se dispone de comparación de rendimiento publicada con thox-micro-125m |
| Modelos tipo TinyLlama (1.1B) | 1.1B | 2048 | Apache-2.0 | Amplia | Aproximadamente 9 veces más parámetros; categoría superior en tamaño |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría; la comparación anterior es únicamente de especificaciones publicadas.

## Limitaciones y advertencias

- Es un modelo base de completion, no un asistente alineado: no debe desplegarse como asistente público sin barreras de seguridad adicionales, según la propia card.
- Fiabilidad factual débil y riesgo elevado de alucinación por su tamaño; el autor recomienda verificar las respuestas importantes.
- Sesgos y comportamiento reflejan los datos de entrenamiento, mayoritariamente en inglés; la calidad en otros idiomas es inferior.
- Contexto máximo de 1024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- La cuantización degrada la precisión; los archivos de menor número de bits pierden más calidad.
- Uso fuera de alcance según el autor: decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana, y control no supervisado de dispositivos físicos sin paso de confirmación.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se publica como modelo de investigación y sin resultados de benchmarks publicados.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-micro-125m
- Variante instruct: https://huggingface.co/Thox-ai/thox-micro-125m-instruct
- Repositorio GGUF: https://huggingface.co/Thox-ai/thox-micro-125m-GGUF
- Sitio del autor: https://www.thox.ai
- Resultados de búsqueda web: no se han encontrado enlaces adicionales relevantes (el único resultado devuelto fue la página de Microsoft Copilot, sin relación con el modelo).
