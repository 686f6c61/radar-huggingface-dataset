# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16

## Resumen
Qwen4-35B-A3B-AntiOverthink-Preview-BF16 es un finetune comunitario del modelo MoE Qwen/Qwen4-35B-A3B, desarrollado por TeamUNLa (comunidad de estudiantes de la Licenciatura en Sistemas de la UNLa). El ajuste tiene como objetivo reducir el exceso de razonamiento (overthinking) del modelo base, es decir, la tendencia a extender innecesariamente los bloques de pensamiento etiquetados con las etiquetas think, lo que se traduce en un menor tiempo de cómputo sin degradar la calidad de las respuestas.

El modelo base es una arquitectura MoE con 35B parámetros totales, 20B parámetros adicionales de embeddings n-gram y 2B para Multi-Token Prediction (MTP), con aproximadamente 3B parámetros activos por token. Se distribuye en formato safetensors BF16 con un tamaño de descarga de 105,8 GB y está orientado a despliegue local mediante TabbyAPI con servidor compatible con la API de OpenAI.

En el momento de la consulta el repositorio no registra descargas ni likes, y se trata de una versión preliminar (preview). El autor indica que la versión final v1.0, con mejoras en el ajuste, la plantilla de chat, las cabezas MTP y un modelo borrador DFlash dedicado, se publicará a principios de enero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con Mixture of Experts), con embeddings n-gram y modulo MTP |
| Parametros totales | 35B (mas 20B de embeddings n-gram y 2B de MTP segun el model card del modelo base) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta variante); el autor ofrece cuantizaciones EXL3 en su indice de modelos LLMs-UNLa |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), 105,8 GB |

## Arquitectura y entrenamiento
Este checkpoint es un finetune del modelo Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con 35B parametros totales, 20B de embeddings n-gram y 2B para Multi-Token Prediction (MTP), de los cuales unos 3B estan activos por token. El modelo base se publico originalmente en formato Hugging Face Transformers y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

El ajuste realizado por TeamUNLa se centra en corregir el comportamiento de overthinking: se reduce la longitud de los bloques de razonamiento etiquetados con las etiquetas think para que el modelo entregue resultados iguales o mejores que el modelo base en una fraccion del tiempo de computo. El autor menciona como pendientes para la version final v1.0 la mejoras en el ajuste, la plantilla de chat y las cabezas MTP. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades
- Generacion de texto en espanol e ingles.
- Razonamiento con bloques de pensamiento (etiquetas think) mas concisos gracias al ajuste anti-overthinking.
- Capacidades esperadas del modelo base (arquitectura MoE con embeddings n-gram y MTP), aunque el detalle de solo texto y no multimodal es lo unico confirmado por la informacion disponible.
- Uso como agente en entornos de desarrollo: el model card lo describe como adecuado para emplearlo como agente de programacion en VS Code y otros IDE mediante TabbyAPI.
- Servido como API local compatible con la API de OpenAI.

## Casos de uso
- Asistente de programacion en el IDE: el modelo se levanta con TabbyAPI como endpoint compatible con OpenAI y se conecta a VS Code u otros IDE como agente de codigo, aprovechando la reduccion de overthinking para obtener respuestas mas rapidas en cada iteracion.
- Atencion al cliente automatizada: las capacidades multilingues (es, en) y el menor tiempo de generacion permiten conversaciones multi-turno con latencia reducida en entornos desplegados en local.
- Generacion de codigo en local: el checkpoint BF16 es compatible con Transformers, vLLM y SGLang, por lo que puede integrarse en pipelines de generacion o autocompletado de codigo.
- Despliegue en equipos domesticos: el autor indica que la VRAM minima recomendada es de 16 GB repartiendo capas/expertos entre VRAM y RAM, lo que permite ejecutar el modelo en GPU consumer con offloading.
- Evaluacion e investigacion sobre razonamiento: el ajuste anti-overthinking permite comparar la calidad y la longitud de respuesta frente al modelo base en tareas de razonamiento.
- Prototipado de agentes con herramientas: el uso previsto como agente en IDE sugiere su aplicacion en flujos de razonamiento multi-paso, aunque el detalle de soporte de tool calling no esta confirmado en la informacion disponible.
- Servicio de API local para desarrollo: el formato compatible con la API de OpenAI permite sustituir llamadas a servicios en la nube durante el desarrollo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El model card del modelo base menciona que la actualizacion del modulo MTP (2026/12/07) mejora la velocidad de generacion, pero no se proporcionan cifras concretas.

## Requisitos de hardware
- VRAM minima recomendada: 16 GB segun el autor, repartiendo capas/expertos entre VRAM y RAM.
- Memoria total recomendada (VRAM + RAM): aproximadamente 128 GB.
- Tamano de descarga del checkpoint BF16: 105,8 GB.
- GPU compatibles con TabbyAPI: CUDA (cualquier GeForce GTX 10 en adelante con VRAM suficiente) y ROCm (RX 7000 o superior; RX 6800 de la serie RX 6000 deberian funcionar aunque no estan probadas).
- GPU Intel: no soportadas por TabbyAPI.
- Opciones de despliegue: TabbyAPI para servidor local compatible con OpenAI; el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed.
- Cuantizaciones alternativas: el autor ofrece cuantizaciones EXL3 en su indice de modelos LLMs-UNLa para TabbyAPI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AntiOverthink-Preview-BF16 | 35B totales (MoE, ~3B activos) | no disponible | no disponible (sin benchmarks) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales (MoE, ~3B activos) | no disponible | no disponible | no disponible en esta informacion | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Version preliminar (preview): el autor advierte que la version final v1.0, con mejoras en el ajuste, la plantilla de chat y las cabezas MTP, se publicara a principios de enero; los resultados actuales pueden variar.
- Riesgo de alucinacion: no se documenta en la informacion disponible; aplica el riesgo general de los modelos generativos de texto.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Idiomas: solo espanol e ingles.
- Licencia: Apache 2.0, lo que permite uso comercial segun los terminos de dicha licencia.
- Requisitos de memoria: el checkpoint BF16 ocupa 105,8 GB, por lo que para ejecutarlo en GPU consumer se requiere offloading y al menos 16 GB de VRAM y unos 128 GB de memoria total.
- Compatibilidad limitada de hardware: TabbyAPI solo soporta CUDA y ROCm; las GPUs Intel no estan soportadas.
- Proyecto comunitario independiente: el autor aclara que no representa una publicacion institucional oficial de la universidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Indice de modelos LLMs-UNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Servicio API oficial de Qwen: https://www.qwencloud.com
