# Oskaron/Oskaron-Nano-300M-GGUF

## Resumen

Oskaron Nano 300M es un modelo de chat de pequeno tamano (298.230.016 parametros) entrenado desde cero por Oskaron para generacion de texto conversacional en seis idiomas europeos: ingles, aleman, frances, espanol, italiano y portugues. Esta ficha cubre la version GGUF, publicada para su uso con llama.cpp y Ollama, que constituye el formato de distribucion practico del modelo base `Oskaron/Oskaron-Nano-300M`.

El modelo se posiciona en el segmento de modelos ultraligeros orientados a ejecucion local en hardware modesto. La model card indica explicitamente que el archivo bf16 (599 MB) funciona en un portatil convencional sin tarjeta grafica. Se distribuye unicamente en bf16, sin cuantizacion con perdida, lo que simplifica la validacion: el autor afirma que la tokenizacion coincide con la del modelo original en 120 textos de los seis idiomas y que las respuestas sin muestreo son identicas palabra por palabra en 13 de 14 conversaciones de prueba.

La relevancia actual del modelo reside en su licencia Apache 2.0 y su huella minima, que lo hacen adecuado para prototipos, entornos con recursos limitados y despliegues de privacidad por diseno donde los datos no salen del dispositivo. No obstante, con 300M de parametros sus capacidades de razonamiento, codigo y conocimiento factual son necesariamente limitadas frente a modelos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de lenguaje, entrenado desde cero; detalles no publicados en la informacion disponible) |
| Parametros totales | 298.230.016 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 unicamente (sin cuantizacion con perdida) |
| Idiomas soportados | en, de, fr, es, it, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Oskaron-Nano-1.2-bf16.gguf`, 599 MB); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: la model card remite a la ficha del modelo base `Oskaron/Oskaron-Nano-300M` para descripcion, benchmarks, datos de entrenamiento y limitaciones, y esos datos no se incluyen en la informacion proporcionada. Lo unico confirmado es que se trata de un modelo de lenguaje para generacion de texto y chat, entrenado desde cero (no es un fine-tuning de otro modelo) y con un total de 298.230.016 parametros.

En cuanto al proceso de conversion a GGUF, el autor documenta una verificacion de fidelidad: la tokenizacion reproduce la del modelo original en 120 textos repartidos entre los seis idiomas, la plantilla de chat es identica y las respuestas sin muestreo coinciden palabra por palabra con el original en 13 de 14 conversaciones de prueba (la restante diverge tras unas pocas palabras en un punto donde dos continuaciones son casi equiprobables). No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en seis idiomas europeos (ingles, aleman, frances, espanol, italiano y portugues).
- Chat con plantilla integrada en el propio archivo GGUF, con ajustes recomendados incluidos (temperatura 0.7, top-p 0.95, penalizacion de repeticion 1.1).
- Multilingueismo nativo declarado por el autor, con verificacion de tokenizacion en los seis idiomas.
- Inferencia en CPU sin GPU, segun las pruebas del autor con llama.cpp (build b12864) en Linux.
- Integracion directa con Ollama mediante `Modelfile` y `params` incluidos en el repositorio.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Asistente de chat local con privacidad por diseno: al ejecutarse integramente en el dispositivo (599 MB en bf16), ninguna conversacion sale del equipo; adecuado para entornos donde el tratamiento de datos personales debe permanecer local.
- Prototipado rapido de interfaces conversacionales: la instalacion de un solo comando (oskaron-app) y la disponibilidad en Ollama permiten tener un chat funcional en minutos para validar UX antes de invertir en modelos mayores.
- Generacion de texto en aplicaciones de escritorio o moviles con recursos limitados: el tamano reducido permite empaquetar el modelo junto a la aplicacion sin dependencias de red.
- Soporte multilingue basico en seis idiomas europeos: util para respuestas cortas, reformulaciones o clasificacion ligera de texto en entornos con usuarios de en, de, fr, es, it y pt.
- Educacion y experimentacion: modelo pequeno entrenado desde cero, con licencia Apache 2.0, apropiado para estudiar el comportamiento de LLM en entornos docentes o de investigacion con hardware modesto.
- Filtrado y preprocesado de texto en pipelines: tareas de normalizacion, resumen muy breve o generacion de etiquetas donde la latencia y el coste importan mas que la profundidad de razonamiento.
- Base para fine-tuning ligero: al ser Apache 2.0 y tener 300M de parametros, sirve como punto de partida para adaptaciones de dominio con presupuesto de computo minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base para los benchmarks, que no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en bf16 el archivo ocupa 599 MB y puede ejecutarse en CPU con memoria RAM convencional.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna puede alojar el modelo con holgura dado su tamano, aunque el autor lo valida en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en portatiles sin grafica dedicada, segun las pruebas del autor.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Oskaron/Oskaron-Nano-300M-GGUF:BF16`), Ollama (`ollama run hf.co/Oskaron/Oskaron-Nano-300M-GGUF:BF16`) y la aplicacion oskaron-app (instalador de un comando para macOS y Windows).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo confirma funcionamiento en CPU en un portatil sin tarjeta grafica.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni especificaciones de contexto que permitan una comparacion rigurosa con alternativas de la misma categoria (por ejemplo, otros modelos de ~300M parametros). Se recomienda consultar la ficha del modelo base `Oskaron/Oskaron-Nano-300M` para obtener benchmarks comparativos.

## Limitaciones y advertencias

- Con 298M de parametros, la capacidad de razonamiento, el conocimiento factual y el rendimiento en codigo y matematicas son estructuralmente limitados; no es adecuado para tareas que requieran precision factual alta.
- Riesgo de alucinacion elevado en preguntas factuales, como es habitual en modelos de esta escala; requiere verificacion en produccion.
- Longitud de contexto no documentada en la informacion disponible; no se debe asumir una ventana amplia para conversaciones o documentos largos.
- Cobertura limitada a seis idiomas (en, de, fr, es, it, pt); el rendimiento fuera de ellos no esta garantizado.
- La distribucion GGUF es solo bf16: no hay versiones cuantizadas de menor tamano, lo que limita optimizaciones de memoria en entornos muy restringidos.
- La model card no detalla sesgos conocidos, composicion del dataset ni evaluaciones de seguridad; se desconoce el comportamiento del modelo en dominios sensibles.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el usuario es responsable del cumplimiento normativo en su jurisdiccion.
- El autor advierte de que una de las 14 conversaciones de prueba difiere del modelo original tras unas palabras; diferencias menores de muestreo son esperables respecto al modelo base.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Oskaron/Oskaron-Nano-300M-GGUF
- Modelo base: https://huggingface.co/Oskaron/Oskaron-Nano-300M
- Sitio web del autor: https://oskaron.com
- Aplicacion de escritorio (instalador): https://github.com/Oskaron/oskaron-app
