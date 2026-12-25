# SicariusSicariiStuff/Luna_Sanguinea_12B_GPTQ_4-bit-128_AutoRound

## Resumen

Luna_Sanguinea_12B_GPTQ_4-bit-128_AutoRound es una cuantización de 4 bits en formato GPTQ, generada con AutoRound, del modelo base Luna_Sanguinea_12B desarrollado por SicariusSicariiStuff. Se trata de un modelo de generación de texto de tipo conversacional, alineado con la arquitectura Mistral según las etiquetas del repositorio, pensado para ejecutarse con la librería transformers y compatible con text-generation-inference.

El propósito de esta versión es reducir la huella de memoria y el coste de inferencia del modelo original de 12 mil millones de parámetros mediante cuantización a 4 bits con grupo de 128, manteniendo la compatibilidad con ecosistemas de despliegue estándar (transformers, TGI y endpoints compatibles). El repositorio ocupa aproximadamente 8,4 GB en disco.

La información pública disponible es mínima: la model card no incluye detalles de arquitectura, datos de entrenamiento, licencia ni resultados de benchmarks, y el modelo registra cero descargas y cero likes en el momento de la consulta. La única información declarada explícitamente es el idioma (inglés) y el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (según etiquetas del repositorio); detalles concretos no disponibles |
| Parametros totales | 12B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ de 4 bits con grupo de 128, generada con AutoRound |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (formato GPTQ para transformers) |

## Arquitectura y entrenamiento

El modelo base, Luna_Sanguinea_12B, parece basarse en la arquitectura Mistral, según la etiqueta `mistral` del repositorio. No se dispone de información sobre el número de capas, dimensiones de atención, mecanismos de atención (por ejemplo, GQA), tokenizador ni ventana de contexto.

La versión publicada es una cuantización de 4 bits con GPTQ y AutoRound, un método de cuantización post-entrenamiento que ajusta los pesos con una optimización basada en gradientes para reducir el error respecto a la cuantización clásica. Se desconoce si el modelo base fue entrenado con datos propietarios o sintéticos, si recibió ajuste por instrucciones, RLHF o DPO, y qué volumen de tokens se utilizó.

## Capacidades

- Generación de texto en inglés.
- Orientación conversacional, según las etiquetas del repositorio.
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de generación.
- Ejecución mediante la librería transformers con pesos cuantizados en GPTQ.
- No se documentan capacidades de razonamiento específicas, código, matemáticas, visión, tool calling ni modo de pensamiento con etiquetas think.

## Casos de uso

- Prototipado de chatbots conversacionales en inglés: el modelo puede integrarse en transformers para generar respuestas multi-turno en entornos de pruebas, con un coste de memoria mucho menor que el modelo original de 12B.
- Despliegue de propósito general en entornos con GPU de gama media: la cuantización a 4 bits reduce la VRAM necesaria frente a los pesos de precisión completa, permitiendo servir el modelo en tarjetas con 8 a 12 GB.
- Evaluación comparativa de métodos de cuantización: sirve como referencia para medir cómo GPTQ con AutoRound afecta a la calidad de generación frente a otras técnicas.
- Inferencia con text-generation-inference: el repositorio está marcado como compatible con TGI, lo que facilita su uso en stacks de servicio con batching y streaming.
- Generación de texto de dominio general en inglés: redacción asistida de borradores, resúmenes o respuestas a preguntas cuando no se requiere una licencia comercial clara, previa verificación de la licencia del modelo base.
- Experimentación de investigación en ajuste fino de modelos cuantizados: el formato GPTQ permite trabajar con técnicas de cuantización que necesitan inferencia rápida en memoria reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 a 10 GB con cuantización de 4 bits, incluyendo el tamaño del repositorio (8,4 GB) y la caché KV; el tamaño de la ventana de contexto no está disponible, por lo que la memoria de la caché no puede estimarse con precisión.
- GPU recomendadas: tarjetas con al menos 12 GB de VRAM (por ejemplo, RTX 3060 12GB, RTX 3080 12GB, RTX 4070 Ti, RTX 4090) para una ejecución cómoda; A100 o H100 para despliegues con batching y contextos largos.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más, siempre que se resuelva la caché KV para el contexto elegido.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles; los kernels GPTQ de 4 bits requieren GPU NVIDIA con soporte de CUDA, por lo que no se recomienda su uso en CPU o Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luna_Sanguinea_12B_GPTQ_4-bit-128_AutoRound | 12B (cuantizado a 4 bits) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| Luna_Sanguinea_12B (modelo base) | 12B (precisión completa) | No disponible | No disponible | No disponible | Hugging Face |
| Modelos Mistral de tamaño comparable (por ejemplo, Mistral 7B/12B) | No disponible en la búsqueda | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia no está declarada en la model card, por lo que no se puede confirmar si su uso comercial está permitido; conviene consultar la licencia del modelo base antes de desplegarlo en producción.
- El modelo solo declara soporte para inglés; el rendimiento en castellano u otros idiomas no está documentado.
- No hay información sobre datos de entrenamiento ni ajuste, lo que impide valorar sesgos conocidos, riesgo de alucinación o robustez frente a instrucciones maliciosas.
- La cuantización a 4 bits introduce pérdida de calidad numérica frente al modelo original; no hay datos públicos que cuantifiquen esa degradación.
- El repositorio registra cero descargas y cero likes, lo que sugiere que no ha sido validado por la comunidad.
- No hay datos sobre longitud de contexto, por lo que no debe asumirse un contexto largo en producción.
- El tamaño de parámetros no está verificado; el valor 12B proviene solo del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/SicariusSicariiStuff/Luna_Sanguinea_12B_GPTQ_4-bit-128_AutoRound
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Luna_Sanguinea_12B
