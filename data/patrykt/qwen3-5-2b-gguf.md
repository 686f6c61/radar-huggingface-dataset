# PatrykT/Qwen3.5-2B-GGUF

## Resumen

Qwen3.5-2B-GGUF es una conversión no oficial del modelo de texto Qwen/Qwen3.5-2B, desarrollado por el equipo Qwen de Alibaba Cloud y publicado bajo licencia Apache 2.0. La conversión la firma el usuario PatrykT y está pensada para Local Scribe, una aplicación Android de transcripción de voz que ejecuta el modelo en el propio teléfono para sugerir títulos y resúmenes opcionales de las conversaciones guardadas. El archivo incluido es una cuantización Q4_K_M de 1,29 GB que contiene únicamente el modelo de texto: el codificador de visión del modelo original no se ha incluido, por lo que este GGUF lee y escribe solo texto.

El modelo base tiene 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) y se distribuye en formato GGUF para su uso con llama.cpp. La conversión se realizó con `convert_hf_to_gguf.py --outtype bf16 --no-mtp`, es decir, sin la cabeza de predicción multi-token (MTP) del modelo original, y la cuantización se hizo con `llama-quantize` en Q4_K_M sin importance matrix. La plantilla de chat de Qwen se incrusta sin cambios.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización concreta y reproducible de un modelo pequeño orientado a tareas de generación de texto en dispositivos con recursos limitados; por otro, deja claro que se trata de un artefacto de conversión sin evaluación general publicada, cuyo único control de calidad es una prueba puntual sobre seis transcripciones. No hay datos de benchmarks del modelo base en la información disponible, ni idiomas declarados en la model card de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de texto de Qwen3.5; detalles completos de la arquitectura del modelo base no disponibles en esta conversión) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | No aplica (no es MoE segun los datos disponibles) |
| Longitud de contexto | No disponible en la model card de la conversión; el ejemplo de uso con llama.cpp emplea `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponibles en la model card de la conversión; la prueba puntual cubre ingles y polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-2B-Q4_K_M.gguf`, 1.290.270.816 bytes) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base más allá de identificarlo como el modelo de texto de Qwen3.5-2B. No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se documenta con precisión es el proceso de conversión: los pesos se tomaron de `Qwen/Qwen3.5-2B` en la revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`, se convirtieron a GGUF en bf16 con la cabeza MTP eliminada y se cuantizaron a Q4_K_M sin importance matrix. La mezcla de cuantización sigue el archivo Q4_K_M de Unsloth que Local Scribe evaluó: las proyecciones de salida de Gated DeltaNet y las proyecciones fusionadas QKV-gate en Q5_K, las proyecciones fusionadas beta/alpha en Q8_0, `attn_v` de los bloques de atención completa 3, 7, 11 y 23 en Q6_K, y los valores por defecto de Q4_K_M de llama.cpp para el resto. El cuantizador se ejecutó dos veces y produjo archivos idénticos byte a byte, lo que da reproducibilidad al artefacto.

La mención a Gated DeltaNet y a bloques de atención completa sugiere una arquitectura híbrida en el modelo base, con capas de atención lineal o recurrente combinadas con capas de atención completa, pero la model card de esta conversión no detalla la proporción ni el resto de componentes. Tampoco se documenta ninguna innovación de decodificación más allá de la eliminación de la cabeza MTP, que en el modelo original serviría para predicción multi-token. No hay información sobre datos de entrenamiento ni sobre el proceso de alineación.

## Capacidades

- Generación de texto conversacional: el modelo responde a mensajes con la plantilla de chat de Qwen incrustada, tal como demuestra el ejemplo de uso con llama.cpp.
- Generación de títulos y resúmenes: es el caso de uso verificado por el autor, con prompts de Local Scribe sobre transcripciones de reuniones y sesiones parlamentarias.
- Multilingüismo limitado y verificado solo parcialmente: la prueba puntual cubre inglés y polaco, y en ambos casos los títulos y resúmenes salieron en el idioma de la conversación.
- Modo thinking desactivable: el ejemplo de la model card usa `chat_template_kwargs` con `enable_thinking: false`, lo que indica que el modelo base soporta un modo de razonamiento que puede desactivarse.
- Sin visión: el codificador de visión no está incluido, por lo que este archivo no procesa imágenes.
- Sin tool calling ni capacidades de agente documentadas en esta conversión.
- Sin capacidades de audio documentadas en esta conversión.

## Casos de uso

- Titulado automático de transcripciones en una app móvil: el modelo recibe el texto de una conversación transcrita y genera un título corto en el mismo idioma, con un consumo de memoria medido de 1,58 GB en CPU. Es el caso de uso para el que se creó esta cuantización y el único verificado por el autor.
- Resumen opcional de conversaciones guardadas: con la misma entrada de transcripción, el modelo produce un resumen breve; la prueba puntual cubrió transcripciones de 2 minutos y de 32 a 40 minutos, lo que indica que maneja entradas relativamente largas dentro de la ventana configurada.
- Procesamiento de texto en dispositivos Android sin conexión: al ser un GGUF de 1,29 GB ejecutable con llama.cpp, puede integrarse en aplicaciones que necesitan generación de texto local sin enviar datos a la nube, un requisito habitual en aplicaciones de notas y transcripción.
- Etiquetado y clasificación de texto en pipelines ligeros: el modelo puede usarse para tareas de resumen y categorización de documentos cortos en servidores con poca VRAM o incluso solo CPU, como demuestra la prueba con llama-server en un Apple M2 Pro con 4 hilos.
- Generación de texto en entornos con restricciones de memoria: con 1,58 GB de pico de memoria en la prueba del autor, encaja en dispositivos de gama media y en contenedores con límites estrictos de RAM.
- Prototipado rápido de asistentes conversacionales: la plantilla de chat de Qwen y el soporte de llama-server permiten levantar un endpoint compatible con la API de chat en minutos, útil para validar flujos conversacionales antes de pasar a modelos mayores.
- Traducción o reformulación de textos cortos entre inglés y polaco: aunque no hay evaluación formal, la prueba puntual confirma que el modelo mantiene el idioma de la conversación en ambos idiomas, lo que lo hace apto para experimentos controlados en ese par de lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una prueba puntual de calidad: en un Apple M2 Pro (CPU, 4 hilos, llama-server, decodificación greedy, thinking desactivado), con los prompts de título y resumen de Local Scribe sobre seis transcripciones (3 en inglés y 3 en polaco; cuatro de 2 minutos y dos de 32 a 40 minutos), todos los títulos y resúmenes salieron en el idioma de la conversación y sobre el tema correcto, con un pico de memoria de 1,58 GB. El autor advierte explícitamente que se trata de una comprobación pequeña y no de una afirmación general de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el autor midió 1,58 GB de pico de memoria en CPU con el archivo Q4_K_M.
- GPU recomendadas: no disponibles en la información proporcionada. El único entorno probado es un Apple M2 Pro en CPU con 4 hilos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del archivo (1,29 GB) y el pico de memoria medido, aunque no hay prueba publicada en GPU.
- Opciones de despliegue: llama.cpp, en concreto `llama-server` con `--jinja -c 4096`; el formato GGUF también es compatible con otros runners de llama.cpp, aunque no se documentan.
- Latencia y throughput: no disponibles. No se publican tiempos de generación ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PatrykT/Qwen3.5-2B-GGUF (esta ficha) | 1,88 mil millones | No disponible (ejemplo con 4096) | Apache 2.0 | GGUF Q4_K_M | Conversión no oficial, solo texto, sin benchmarks publicados |
| Qwen/Qwen3.5-2B (modelo base) | 1,88 mil millones | No disponible en esta información | Apache 2.0 | Safetensors | Incluye codificador de visión y cabeza MTP; evaluación en su propia model card |
| Otras cuantizaciones Q4_K_M del mismo modelo base | 1,88 mil millones | No disponible | Apache 2.0 | GGUF | El autor menciona el archivo de Unsloth, cuantizado con importance matrix, como referencia de calidad |

No se dispone de datos suficientes para comparar rendimiento con alternativas de otros desarrolladores de tamaño similar.

## Limitaciones y advertencias

- Conversión no oficial: el equipo Qwen no ha revisado ni respalda este archivo; los problemas derivados de la conversión son responsabilidad del autor de la cuantización.
- Sin evaluación general: la única comprobación es una prueba puntual sobre seis transcripciones en dos idiomas; no hay benchmarks que permitan extrapolar calidad a otras tareas.
- Solo texto: el codificador de visión no está incluido, por lo que el archivo no puede procesar imágenes aunque el modelo base sí pueda.
- Sin cabeza MTP: la conversión se hizo con `--no-mtp`, de modo que no dispone de la predicción multi-token del modelo original.
- Idiomas no declarados: la model card de la conversión no enumera idiomas soportados; la evidencia empírica se limita a inglés y polaco.
- Riesgo de alucinación: no evaluado en esta conversión; como todo modelo generativo pequeño, puede producir títulos o resúmenes que no se ajusten al contenido, y el autor no publica métricas de fidelidad.
- Sesgos: no documentados en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero los derechos del modelo pertenecen al equipo Qwen y deben respetarse los términos del archivo `LICENSE` copiado del repositorio original.
- Contexto: la ventana real del modelo base no se documenta en esta conversión; el ejemplo usa 4096 tokens, y no se garantiza un comportamiento correcto con ventanas mayores.
- Reproducibilidad: el autor confirma que ejecutar el cuantizador dos veces produjo archivos idénticos, pero no se publican scripts de evaluación ni resultados intermedios.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/PatrykT/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revisión del modelo base usada en la conversión: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Aplicación Local Scribe: no disponible en la información proporcionada.
