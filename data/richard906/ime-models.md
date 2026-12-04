# Richard906/ime-models

## Resumen

`Richard906/ime-models` es un repositorio de modelos GGUF cuantizados y ajustados (fine-tuning) para corrección semántica en un sistema de entrada (IME) de chino tradicional con teclado zhuyin (bopomofo), orientado al mercado de Taiwán. Lo desarrolla el usuario Richard906 (referido también como RichardTsai906 en la model card) y se distribuye bajo licencia Apache-2.0. El repositorio contiene dos variantes derivadas de la familia Qwen3.5: una de 0,8B parámetros (aproximadamente 510 MB en Q4_K_M) pensada para CPU y equipos modestos, y otra de 4B parámetros (aproximadamente 2,6 GB en Q4_K_M) para equipos con GPU dedicada o Apple Silicon con memoria suficiente.

El problema que resuelve es concreto: la desambiguación de homófonos y la corrección semántica de candidatos en la conversión de zhuyin a caracteres chinos tradicionales. En lugar de un diccionario estático de conversión, el modelo actúa como un corrector de lenguaje que elige la secuencia de caracteres más probable dado el contexto de la frase, incluyendo neologismos y expresiones coloquiales de Taiwán. El paquete se distribuye junto con lanzadores para Windows, macOS y Linux que descargan y verifican el modelo por SHA-256 en la primera configuración.

La relevancia actual es de nicho pero clara: los IME basados en modelos pequeños cuantizados permiten corrección contextual local, sin enviar pulsaciones a la nube, con latencia baja en CPU. El repositorio tiene un volumen de descargas modesto (397) y un único "like", lo que sugiere un proyecto personal o de comunidad pequeña más que un modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5); detalles de atención y capas no disponibles |
| Parametros totales | 752.393.024 en la variante de 0,8B (safetensors); la variante de 4B no reporta cifra exacta |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras |
| Idiomas soportados | chino (zh), con foco en chino tradicional de Taiwán; resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (inferencia); safetensors en el modelo base de 0,8B |

## Arquitectura y entrenamiento

Ambas variantes son ajustes de la familia Qwen3.5 (0,8B y 4B), una arquitectura transformer decoder-only, y se publican exclusivamente como GGUF cuantizado en Q4_K_M. La model card no detalla el proceso de ajuste: no se especifica el volumen de datos de entrenamiento, la composición del corpus (presumiblemente pares de entrada zhuyin y salida en caracteres tradicionales, con correcciones semánticas), ni si se emplearon técnicas de RLHF, DPO o supervisión pura. Tampoco se documenta ninguna innovación arquitectónica propia: el valor añadido está en el ajuste de la tarea y en el empaquetado multiplataforma, no en cambios de arquitectura.

El repositorio incluye los ficheros `LICENSE-Apache-2.0.txt` y `NOTICE.txt`, lo que confirma que la distribución respeta las obligaciones de atribución del modelo base. La model card menciona dos modelos base (`Qwen/Qwen3.5-0.8B` y `Qwen/Qwen3.5-4B`), correspondientes a las dos variantes publicadas. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Corrección semántica de candidatos en la conversión de zhuyin (bopomofo) a caracteres chinos tradicionales, resolviendo homófonos por contexto.
- Manejo de neologismos y expresiones coloquiales de Taiwán, según la model card.
- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Ejecución local en Windows, macOS y Linux mediante lanzadores propios que verifican el modelo por SHA-256.
- Selección de variante en tiempo de ejecución (0,8B o 4B) desde un menú de modelos en la interfaz local.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere exposición mediante una API compatible con el formato de Hugging Face.
- Soporte de tool calling, capacidades de agente, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües más allá del chino: no disponible.

## Casos de uso

- Corrección de entrada zhuyin en escritorio: el modelo recibe la secuencia de candidatos generada por el IME y devuelve la frase más probable según el contexto; la variante de 0,8B en Q4_K_M (unos 510 MB) permite hacerlo en CPU sin latencia perceptible en equipos de gama media.
- Despliegue en portátiles sin GPU: la variante pequeña está pensada explícitamente para "portátiles normales, CPU pura o uso ligero diario", lo que la hace adecuada para entornos corporativos con hardware heterogéneo.
- Escritura con jerga y neologismos taiwaneses: la model card destaca que la variante de 4B mejora la precisión en homófonos y palabras nuevas, útil para usuarios que escriben en registros coloquiales o con terminología reciente.
- Procesamiento local con privacidad: al ejecutarse en el equipo del usuario mediante GGUF, las pulsaciones y el texto no salen del dispositivo, requisito habitual en herramientas de teclado.
- Integración en un pipeline de IME existente: los lanzadores aceptan `--model-from` y `--tier`, de modo que un desarrollador puede automatizar la instalación y el cambio de modelo en un flujo de despliegue.
- Servicio de corrección vía API local: la etiqueta `endpoints_compatible` indica que puede exponerse como endpoint, lo que permitiría conectarlo a otras aplicaciones de escritura o a un front-end web local.
- Evaluación comparativa de variantes: al poder colocar ambos GGUF en la carpeta `models/`, un equipo puede medir calidad frente a coste computacional antes de fijar la variante de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión de conversión, perplejidad ni comparaciones cuantitativas entre las variantes de 0,8B y 4B.

## Requisitos de hardware

- Variante 0,8B (`q08_v5.Q4_K_M.gguf`): aproximadamente 510 MB de pesos; cabe en CPU y en cualquier GPU de consumo con 2 GB o más de VRAM. Pensada para portátiles sin GPU dedicada.
- Variante 4B (`q4b_v5.Q4_K_M.gguf`): aproximadamente 2,6 GB de pesos; requiere GPU dedicada NVIDIA o AMD, o Apple Silicon con memoria unificada suficiente. Con 4 GB de VRAM o más debería ser viable en Q4_K_M, aunque el fabricante no publica cifras exactas.
- GPU recomendadas: no disponible. Por tamaño, una RTX 3060 de 12 GB o superior aloja la variante de 4B con holgura; una RTX 4090 o A100 no aportan ventaja para este tamaño de modelo.
- Despliegue: el proyecto usa GGUF, por lo que es compatible con llama.cpp y, previsiblemente, con Ollama; no se mencionan vLLM ni TGI, que no son la vía natural para GGUF en este rango de tamaño.
- Latencia y throughput: no disponible. Para un IME, la latencia por pulsación es el factor crítico y la model card no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Richard906/ime-models (0,8B) | 752 M | no disponible | Corrección IME zhuyin, GGUF Q4_K_M | Apache-2.0 | Hugging Face, 397 descargas |
| Richard906/ime-models (4B) | ~4 B (no confirmado) | no disponible | Corrección IME zhuyin, GGUF Q4_K_M | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 752 M | no disponible | Modelo generalista | Apache-2.0 (según base) | Hugging Face |
| Qwen3.5-4B (base) | ~4 B | no disponible | Modelo generalista | Apache-2.0 (según base) | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de corrección de IME. La comparación relevante es frente a los modelos base: este repositorio aporta el ajuste a la tarea y el empaquetado GGUF, no capacidades nuevas de arquitectura.

## Limitaciones y advertencias

- El ajuste está especializado en chino tradicional con zhuyin; su uso fuera de esa tarea degradará la calidad y no debe tratarse como un modelo conversacional generalista.
- No hay datos publicados sobre sesgos, tasas de alucinación ni evaluación de errores de conversión; en un IME, un error de corrección es directamente visible para el usuario.
- La model card no documenta la longitud de contexto, lo que impide planificar el uso con frases largas o párrafos completos.
- El repositorio tiene muy poca tracción (397 descargas, 1 like) y un único autor; no hay evidencia de mantenimiento continuado ni de auditoría externa.
- La licencia Apache-2.0 permite uso comercial, pero exige conservar los avisos de atribución incluidos (`LICENSE-Apache-2.0.txt` y `NOTICE.txt`).
- La discrepancia entre el ID del repositorio (`Richard906/ime-models`) y el enlace de la model card (`RichardTsai906/ime-models`) puede provocar fallos en descargas automatizadas o en scripts que fijen la URL.
- La variante de 4B no reporta el número exacto de parámetros en la información disponible; conviene verificar el tamaño real antes de dimensionar hardware.
- El modelo se distribuye solo en GGUF Q4_K_M; no hay pesos en precisión completa ni otras cuantizaciones para evaluar el impacto de la cuantización en la calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Richard906/ime-models
- Enlace alternativo citado en la model card: https://huggingface.co/RichardTsai906/ime-models
- Descarga variante 0,8B: https://huggingface.co/RichardTsai906/ime-models/resolve/main/q08_v5.Q4_K_M.gguf
- Descarga variante 4B: https://huggingface.co/RichardTsai906/ime-models/resolve/main/q4b_v5.Q4_K_M.gguf
- Modelo base 0,8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base 4B: https://huggingface.co/Qwen/Qwen3.5-4B
