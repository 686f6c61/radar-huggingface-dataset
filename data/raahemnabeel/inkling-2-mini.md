# raahemnabeel/inkling-2-mini

## Resumen

`raahemnabeel/inkling-2-mini` es un paquete de despliegue publicado en Hugging Face que sirve, sin modificar, el modelo `thinkingmachines/Inkling-2-Mini` de Thinking Machines Lab sobre aceleradores Tenstorrent. No se trata de un modelo entrenado por el autor del repositorio: es un empaquetado generado con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1) que incluye perfiles de servicio, contenedor Docker, plugin de vLLM y soporte para decodificación especulativa mediante el borrador DSpark del propio checkpoint (`mtp.safetensors`).

El modelo subyacente es un mixture-of-experts "looped" de 26,4B parámetros totales con 3,4B activos por token, 24 capas (12 de ellas ejecutadas tres veces), 128 expertos enrutados con top-8, atención de ventana deslizante y global con sesgo de posición relativa, y entrada de imagen. Su relevancia inmediata es de infraestructura: demuestra que un MoE de este tamaño puede servirse con contexto de hasta 1.048.576 tokens sobre hardware Tenstorrent (p100, p150, p150x2, p150x4, p300, p300x2) a través de una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts "looped" con atención de ventana deslizante y global y sesgo de posición relativa; 24 capas, de las cuales 12 se ejecutan tres pasadas; 128 expertos enrutados top-8 |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (perfil p300x2/p150x4); 491.520 en p300/p150x2; 131.072 en p100; 32.768 en p150; 57.344 en p150-long |
| Tipos de cuantizacion | bfp8 para expertos en p150/p300/p150x2/p150x4/p300x2; bfp4 en p100 (bfp8 no cabe en 28 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (incluye `mtp.safetensors` con el borrador DSpark); empaquetado como contenedor Docker con `tt-model-cache`/`tt-model-catalog` |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | text-generation |
| Entrada multimodal | Imagen (hasta 4.095 tokens por imagen, 1 token por parche de 40x40 píxeles); solo texto en el perfil p150-long |

## Arquitectura y entrenamiento

La arquitectura es un MoE con capas reutilizadas: 24 capas en total, de las cuales 12 se aplican en tres pasadas sucesivas, con 128 expertos enrutados y top-8 por token. Combina atención de ventana deslizante con atención global y un sesgo de posición relativa. El checkpoint incorpora un borrador DSpark (`mtp.safetensors`) pensado para decodificación especulativa con tres borradores por paso, aceptados con la regla estándar `min(1, p/q)` de modo que las muestras conservan la distribución del modelo objetivo.

El entrenamiento no está documentado en la información disponible: la model card remite explícitamente a la del modelo original (`thinkingmachines/Inkling-2-Mini`) para detalles de entrenamiento y evaluación. Tampoco se detalla el número de tokens, la composición del dataset ni si se empleó RLHF o DPO. En el plano de inferencia, el paquete aporta paralelismo tensorial en atención y expertos vía vLLM, caché de prefijos con instantáneas en fronteras de 64 tokens (16 instantáneas en 2 y 4 dies, 1 en un die, política LRU), muestreo en dispositivo, parsers separados de razonamiento y de tool calling (`--reasoning_parser inkling`, `--tool-call-parser inkling`).

## Capacidades

- Generación de texto y razonamiento: razona antes de responder por defecto con `reasoning_effort` de 0,9, con salidas de razonamiento de entre 10.000 y 50.000 tokens en preguntas difíciles; el esfuerzo es ajustable por petición (`"reasoning_effort": "none"` o un valor de 0,0 a 0,99).
- Código y agentes: soporte de tool calling activado mediante el parser `inkling`; una petición con `tools` devuelve `tool_calls` y `finish_reason: tool_calls`.
- Entrada de imagen en mensajes de chat como partes `image_url`, varias por mensaje e intercaladas con texto, hasta 4.095 tokens por imagen; las imágenes mayores se rechazan con HTTP 400. No disponible en el perfil p150-long.
- Decodificación especulativa con el borrador DSpark cuando la petición es la única en decodificación; con más peticiones concurrentes se decodifica un token por paso para todas.
- Caché de prefijos: un prompt de 512 tokens o más deja una instantánea y una petición posterior con el mismo prefijo reanuda desde ella.
- API compatible con OpenAI en `/v1` (chat completions, completions y `/v1/models`), con el identificador de pesos `thinkingmachines/Inkling-2-Mini`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente con conversaciones de varios turnos: el perfil p300x2 admite 32 secuencias concurrentes compartiendo un pool de KV de 1,7M tokens y hasta 1.048.576 tokens por petición, lo que permite arrastrar historiales e hilos documentales completos sin truncar.
- Análisis de documentos largos sobre p100: con 131.072 tokens de contexto y 4 secuencias, un único p100 puede procesar contratos o informes extensos con un coste de infraestructura reducido.
- Asistentes de programación con tool calling: el servidor devuelve `tool_calls` estructurados y separa el razonamiento en el campo `reasoning`, lo que permite integrarlo en flujos tipo ReAct contra herramientas de build, repositorios o APIs internas.
- Pipelines de agentes de múltiples pasos: la combinación de tool calling, razonamiento configurable y salida de razonamiento separada facilita orquestaciones con trazas auditables; conviene fijar `max_tokens` en el entorno de 65.536, ya que con 16.384 aproximadamente 1 de cada 6 respuestas sobre documentos largos se corta antes de contestar.
- Procesamiento de documentos con imágenes (facturas, formularios, capturas): la entrada multimodal con hasta 4.095 tokens por imagen cubre documentos de tamaño moderado; con varias imágenes intercaladas con texto se construyen flujos de extracción guiada.
- Evaluación y prototipado sobre Tenstorrent: los perfiles p150 y p100 permiten validar el modelo en un solo die (8 y 4 secuencias respectivamente) antes de escalar a p300x2.
- Repetición de consultas sobre el mismo corpus: la caché de prefijos reanuda desde la última frontera de 64 tokens, útil para preguntas sucesivas sobre un mismo documento o para el siguiente turno de un chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo base `thinkingmachines/Inkling-2-Mini` para datos de evaluación. El único dato de rendimiento explícito es el del perfil p100: aproximadamente 30 tok/s de decodificación y 145 tok/s de prefill.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p300x2 (4 dies, tensor parallel 4), p150x4 (4 dies), p300 (2 dies, tensor parallel 2), p150x2 (2 dies), p150 (1 die) y p100 (1 die, 7 bancos DRAM).
- Memoria y cuantización: en p150 los expertos en bfp8 ocupan 27 de los 31,5 GiB del die; en p100 los expertos bajan a bfp4 porque bfp8 no cabe en 28 GB.
- Concurrencia y contexto por perfil: p300x2 y p150x4 con 32 secuencias y 1.048.576 tokens; p300 y p150x2 con 16 secuencias y 491.520 tokens; p150 con 8 secuencias y 32.768 tokens con decodificación especulativa; p150-long con 8 secuencias, 57.344 tokens, solo texto y sin especulativa; p100 con 4 secuencias y 131.072 tokens con soporte de imagen y sin especulativa.
- No cabe en GPU de consumo: el paquete está construido sobre plataformas Tenstorrent y no incluye rutas de despliegue para CUDA.
- Despliegue: `tt serve raahemnabeel/inkling-2-mini` (requiere Tenstorrent CLI `tt`, Docker y GPU Tenstorrent) o `tt-model serve` sin el CLI; en p100 hay que añadir `--profile p100`. El servidor OpenAI-compatible escucha en el puerto 20000 o en el siguiente libre.
- Puesta en marcha: la primera ejecución compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Latencia y throughput: solo disponibles para p100 (unos 30 tok/s de decodificación y 145 tok/s de prefill); para el resto de perfiles, no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raahemnabeel/inkling-2-mini (paquete Tenstorrent) | 26,4B totales / 3,4B activos | Hasta 1.048.576 tokens | No disponible (solo ~30 tok/s decode y 145 tok/s prefill en p100) | Apache-2.0 | Hugging Face; requiere hardware Tenstorrent |
| thinkingmachines/Inkling-2-Mini (modelo base) | 26,4B totales / 3,4B activos | No disponible en la información proporcionada | No disponible | Apache-2.0 | Hugging Face (referenciado como modelo base) |

No se identifican en la información proporcionada otros modelos comparables de la misma categoría (MoE de ~26B con contexto de millón de tokens y despliegue sobre aceleradores no GPU); el resto de comparativas queda como no disponible.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un empaquetado recién publicado, sin validación de terceros documentada.
- La ficha no documenta el entrenamiento (datos, tokens, RLHF/DPO); cualquier evaluación de calidad o sesgos debe hacerse sobre la model card del modelo base.
- El razonamiento por defecto consume entre 10.000 y 50.000 tokens en preguntas difíciles: con `max_tokens` de 16.384 se truncan aproximadamente 1 de cada 6 respuestas largas. Es imprescindible dimensionar `max_tokens` o reducir `reasoning_effort`.
- La temperatura de muestreo por defecto del checkpoint es 1.
- Hardware exclusivo de Tenstorrent: no hay ruta de despliegue documentada con CUDA, vLLM convencional sobre GPU, llama.cpp u Ollama.
- La decodificación especulativa solo se aplica cuando hay una única petición en decodificación; con concurrencia se pierde la ganancia.
- Restricciones de memoria fuertes en p150 (expertos en bfp8 ocupan 27 de 31,5 GiB) y en p100 (expertos en bfp4), lo que condiciona contexto, concurrencia y calidad numérica.
- El perfil p150-long no admite entrada de imagen ni decodificación especulativa.
- Las imágenes de más de 4.095 tokens (parches de 40x40 píxeles) se rechazan con HTTP 400.
- Advertencia de uso de API: hay que pasar `"model": "thinkingmachines/Inkling-2-Mini"`, no el nombre del paquete.
- Licencia Apache-2.0: permite uso comercial según los términos de la licencia; no obstante, el modelo base y sus posibles condiciones adicionales deben verificarse en su propia model card.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de lo que documente el modelo base.

## Enlaces

- Repositorio del paquete: https://huggingface.co/raahemnabeel/inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
