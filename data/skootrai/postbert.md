# SkootrAI/PostBERT

## Resumen

PostBERT es un clasificador de texto desarrollado por SkootrAI, afinado a partir de ModernBERT-base, cuyo objetivo es detectar si el cuerpo de un correo electrónico en inglés ha sido escrito por una persona o generado por un modelo de lenguaje. Devuelve una puntuación continua de 0 (humano) a 100 (IA) en una sola pasada de hasta 1.024 tokens, lo que equivale aproximadamente a 750 palabras. Su propuesta diferencial frente a detectores genéricos es que está entrenado y normalizado específicamente para correos reales, incluyendo formatos habituales, respuestas cortas y firmas que suelen provocar falsos positivos en otros sistemas.

El modelo cuenta con 149.605.633 parámetros y se distribuye con licencia Apache-2.0, con pesos en safetensors y una versión ONNX en media precisión de unos 300 MB. Esa compacidad le permite ejecutarse localmente en CPU, GPU o incluso dentro del navegador mediante WebGPU o WebAssembly, de modo que el contenido del correo no abandona el dispositivo del usuario. Es relevante ahora porque ofrece una alternativa privada y de bajo coste a los detectores basados en API, con umbrales de decisión configurables en tres tramos.

La arquitectura subyacente es ModernBERT, un transformer encoder con atención de soporte largo y sin componente generativo. PostBERT no genera texto: es un clasificador de secuencia que produce un único logit transformado mediante sigmoide en una puntuación de 0 a 100. El modelo está pensado para correo en inglés de 25 palabras o más y declara un rendimiento del 94,8 % de detección sobre familias de modelos de IA no vistas durante el entrenamiento, con una tasa de falsa alarma de 1 por cada 500 correos humanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) para clasificación de secuencias |
| Parametros totales | 149.605.633 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens por pasada (unas 750 palabras); ventanas solapadas para correos mas largos |
| Tipos de cuantizacion | ONNX en media precisión (fp16, unos 300 MB); safetensors en precisión completa; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

PostBERT parte de answerdotai/ModernBERT-base, un encoder transformer de 149,6 M de parámetros, y se afina como modelo de clasificación de secuencias con una única salida logit. La inferencia aplica una sigmoide sobre ese logit y multiplica por 100 para obtener la puntuación `ai_score`. Antes de la tokenización es obligatorio aplicar la función `normalize()` incluida en el repositorio, que estandariza tipografía, espaciado y saltos de línea, y sustituye URL, direcciones de correo y números de teléfono por marcadores fijos para que el modelo se centre en la autoría y no en el formato.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; al ser un clasificador, el ajuste se realiza mediante aprendizaje supervisado sobre ejemplos etiquetados como humanos o generados por IA. El conjunto de evaluación es un test held-out de noviembre de 2026 con 16.080 correos humanos anteriores a noviembre de 2022, 1.690 correos con IA mixta y 1.209 correos íntegramente generados por IA, ninguno usado en entrenamiento. La innovación destacable es la normalización específica para correo y la calibración de umbrales en tres tramos para controlar la tasa de falsos positivos.

## Capacidades

- Clasificación binaria continua de autoría (humano frente a IA) sobre cuerpos de correo en inglés, con salida de 0 a 100.
- Detección en una sola pasada de hasta 1.024 tokens y puntuación por ventanas solapadas para correos más largos.
- Umbrales configurables en tres tramos: Likely human (0-10), Potentially AI (10-51) y Likely AI (51-100).
- Mayor robustez que los detectores genéricos ante formato de correo, respuestas cortas y firmas.
- Capacidad de generalización a familias de modelos de IA no vistas durante el entrenamiento.
- Ejecución local en CPU, GPU o navegador (WebGPU, WebAssembly) sin llamadas a API.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un clasificador, no un modelo generativo.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento explícito.

## Casos de uso

- Filtrado de correo entrante en pasarelas de correo: puntuar cada mensaje nuevo antes de la entrega y aplicar reglas de cuarentena o etiquetado según los tramos 0-10, 10-51 y 51-100, con una tasa de falsa alarma declarada de 1 por cada 500 correos humanos.
- Detección de phishing y fraude por correo generado: los correos de ingeniería social suelen redactarse con IA; una puntuación alta en el tramo Likely AI puede activar revisión humana o análisis adicional de enlaces y remitentes.
- Moderación de plataformas de mensajería y soporte: clasificar respuestas de agentes o textos enviados por usuarios para verificar que no se está haciendo pasar contenido generado por IA como escrito por una persona.
- Cumplimiento y auditoría de comunicaciones: revisar lotes históricos de correos para estimar la proporción de contenido asistido por IA en flujos regulados, aprovechando la puntuación continua para ordenar por riesgo.
- Integración en herramientas de cliente de correo: ejecutar el modelo ONNX en el navegador con WebGPU o WebAssembly para avisar al usuario antes de enviar un correo, sin que el contenido salga del dispositivo.
- Detección de reescrituras de IA en correos largos: para mensajes de 401 a 3.500 palabras, puntuar ventanas solapadas de 1.022 tokens y combinar los resultados; la model card reporta detección del 100 % de correos íntegramente generados por IA y generados a partir de un resumen en ese conjunto.
- Investigación sobre detección de texto generado: servir como línea base reproducible y local para comparar detectores, gracias a su licencia Apache-2.0 y a sus pesos abiertos.

## Benchmarks y rendimiento

Resultados declarados en el test held-out de noviembre de 2026 con los umbrales recomendados:

| Grupo de correo | Cantidad | Likely human (0-10) | Potentially AI (10-51) | Likely AI (51-100) | AUROC |
|---|---:|---:|---:|---:|---:|
| Humano | 16.080 | 98,0 % | 1,8 % | 0,2 % | - |
| IA completa (>100 palabras) | 386 | 0,3 % | 1,0 % | 98,7 % | 0,9998 |
| IA completa (25-100 palabras) | 823 | 2,8 % | 1,8 % | 95,4 % | 0,996 |
| IA completa (familias no vistas) | 343 | 2,6 % | 2,6 % | 94,8 % | 0,994 |
| IA mixta (todas) | 1.690 | 7,2 % | 18,3 % | 74,5 % | 0,988 |
| Mixta: IA a partir de resumen | 938 | 3,4 % | 5,8 % | 90,8 % | 0,995 |
| Mixta: reescritura de IA sobre correo humano | 752 | 12,0 % | 33,9 % | 54,1 % | 0,980 |

En el conjunto adicional de correos largos (674 humanos, 123 reescrituras de IA, 142 generados a partir de resumen y 121 íntegramente generados por IA), 0 de 674 correos humanos cayeron en Likely AI y el 100 % de los correos íntegramente generados por IA y de los generados a partir de resumen fueron detectados, con AUROC de 1,000 para ambos y 0,996 para las reescrituras.

Latencia mediana por correo en Apple M1 Ultra (`model_fp16.onnx` para ONNX y navegador, `model.safetensors` para PyTorch MPS):

| Runtime | 64 tokens | 128 tokens | 256 tokens | 512 tokens | 1.024 tokens |
|---|---:|---:|---:|---:|---:|
| PyTorch (MPS GPU) | 14 ms | 16 ms | 18 ms | 30 ms | 63 ms |
| Chrome (WebGPU) | 78 ms | 78 ms | 96 ms | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: unos 300 MB para la versión ONNX en fp16; en torno a 600 MB para los pesos safetensors en fp32, más el overhead de activaciones.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de memoria libre; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090 y GPUs integradas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en CPU de portátil.
- Opciones de despliegue: transformers con PyTorch (CPU, CUDA o MPS), ONNX Runtime, ejecución en navegador con WebGPU o WebAssembly, y text-embeddings-inference según los tags del repositorio.
- Latencia y throughput: 14-63 ms por correo en PyTorch MPS según longitud (64 a 1.024 tokens) y 78-96 ms en Chrome WebGPU para 64 a 256 tokens. El throughput no se documenta de forma explícita, pero la latencia por debajo de 100 ms permite procesar varios mensajes por segundo en un solo dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PostBERT (SkootrAI) | 149,6 M | 1.024 tokens | Detección de IA especializada en correo | Apache-2.0 | Pesos abiertos en Hugging Face |
| ModernBERT-base (answerdotai) | 149,6 M | 8.192 tokens | Encoder generalista, base de PostBERT | Apache-2.0 | Pesos abiertos en Hugging Face |
| Detectores genéricos de texto IA | no disponible | no disponible | Detección de IA sobre texto general | no disponible | Principalmente API cerradas |

ModernBERT-base es el modelo del que deriva PostBERT; comparte tamaño y licencia, pero es un encoder generalista sin la normalización ni el ajuste específicos para correo, y su ventana de contexto es mayor (8.192 tokens). Los detectores genéricos de texto generado por IA suelen distribuirse como servicios cerrados; no se dispone de datos verificables de parámetros, contexto ni licencia en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no se ha validado en otros idiomas.
- Requiere aplicar `normalize()` antes de la tokenización; omitirlo degrada la clasificación.
- Los correos de menos de 25 palabras no contienen señal suficiente para una puntuación fiable.
- La detección de reescrituras de IA sobre correo humano es la categoría más débil: solo el 54,1 % cae en Likely AI y el 12,0 % se clasifica como humano.
- La puntuación es una señal probabilística, no una prueba forense; no debe usarse como única evidencia en decisiones disciplinarias o legales.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y negativos; la tasa declarada es de 1 falsa alarma por cada 500 correos humanos en el umbral 51.
- Los umbrales recomendados están calibrados sobre un test concreto de noviembre de 2026; pueden requerir ajuste en dominios de correo distintos.
- El modelo se entrenó con correos humanos anteriores a noviembre de 2022, lo que puede introducir sesgos hacia estilos de escritura de esa época.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El repositorio tiene pocas descargas (26) y likes (2); la validación independiente es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkootrAI/PostBERT
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
