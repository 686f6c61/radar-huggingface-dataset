# softandsweet/baidu-unlimited-svg-rngd-fxbex

## Resumen

Unlimited-SVG es un modelo de Baidu que convierte imágenes en código SVG vectorial: recibe una imagen rasterizada y genera el marcado SVG que la reproduce. Combina un codificador visual SAM, un codificador CLIP con proyector y un modelo de lenguaje DeepSeek-V2 en variante MoE con ventana de contexto de 32.768 tokens, todo orquestado para producir código SVG token a token.

El paquete publicado bajo el identificador `softandsweet/baidu-unlimited-svg-rngd-fxbex` no es el modelo original, sino una reempaquetación en BF16 optimizada para ejecutarse en una única NPU Furiosa RNGD. El autor (softandsweet) ha reubicado los pesos originales sin reentrenamiento, los ha compilado como unidades SDK y los ha encadenado en el dispositivo: el codificador SAM (8 unidades), CLIP más proyector (1 unidad), el prefill del LM (12 unidades) y el decode (6 unidades) se ejecutan íntegramente en la NPU, mientras que el host se encarga del preprocesado de imagen, la tokenización y el argmax.

La relevancia de este paquete es de infraestructura más que de modelado: demuestra que un pipeline multimodal con un LM MoE de DeepSeek-V2 puede servirse en hardware NPU no convencional (Furiosa RNGD) con un rendimiento medido de aproximadamente 17 ms por token generado, 0,16 s de codificación visual y 0,75 s de prefill sobre la muestra incluida. La licencia es MIT tanto para el modelo original como para el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: SAM (vision) + CLIP + proyector + LM DeepSeek-V2 MoE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el LM es MoE, pero no se detalla el reparto) |
| Longitud de contexto | 32.768 tokens de KV cache; 278 tokens de prompt fijo y hasta 32.490 tokens generados |
| Tipos de cuantizacion | BF16 (unico formato del paquete) |
| Idiomas soportados | no disponible (la salida es codigo SVG, no texto en lenguaje natural) |
| Licencia | MIT (modelo original y paquete) |
| Formato de pesos | paquete `.fxbx` (Runnable compilado SDK) con pesos BF16 reubicados; no safetensors ni GGUF |
| Tamano del repositorio | 12,4 GB |
| Hardware objetivo | Furiosa RNGD (NPU), SDK 2026.4.0, runtime fxbX 0.10.18 |
| Batch | 1 |
| Estrategia de decodificacion | greedy (solo se soporta argmax) |

## Arquitectura y entrenamiento

El modelo original de Baidu encadena tres componentes: un codificador de visión SAM que extrae características de la imagen, un codificador CLIP con proyector que alinea la representación visual con el espacio del lenguaje, y un LM basado en DeepSeek-V2 en configuración MoE con KV cache de 32.768 posiciones. La entrada se normaliza a 1024×1024 rellenando con gris (vista global, sin recorte) y el prompt es fijo: la etiqueta de imagen seguida de `SVG:`. La generación es puramente greedy y produce tokens que componen el documento SVG.

En este paquete no hay reentrenamiento: los pesos BF16 originales se han reubicado para encajar en las unidades compiladas del SDK. La innovación es de despliegue: prefill y decode mantienen copias separadas de los pesos del LM, lo que consume unos 12 GB de memoria NPU. El host gestiona el relleno y normalización de imagen, la tokenización, la búsqueda de embeddings, la disposición de filas de imagen, las tablas rotary, las máscaras y el argmax; el código fuente del modelo original y el compilador no se usan en tiempo de ejecución. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de código SVG a partir de una imagen de entrada (image-to-SVG).
- Codificación visual con SAM y alineamiento multimodal vía CLIP y proyector.
- Generación autorregresiva con LM MoE de tipo DeepSeek-V2 y contexto de 32.768 tokens.
- Salida estructurada: el paquete devuelve `svg`, `complete`, `valid_xml`, `tokens`, `finished` y `timing_ms`.
- Control del número de tokens generados mediante `max_new_tokens` (hasta 32.490).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta modo thinking, visión general, audio ni diálogo multi-turno.
- Solo decodificación greedy; no hay sampling, temperatura ni beam search.

## Casos de uso

- Vectorización automática de logotipos: se introduce un PNG de marca y el modelo devuelve el SVG correspondiente, útil para generar activos vectoriales editables a partir de material rasterizado existente.
- Conversión de iconografía para interfaces: a partir de capturas o exports de diseño se obtiene código SVG que puede integrarse directamente en un design system o en un repositorio de componentes.
- Digitalización de diagramas y esquemas: el modelo reproduce trazos y formas como paths SVG, lo que facilita la edición posterior en herramientas vectoriales.
- Generación de ilustraciones vectoriales para documentación técnica: al producir SVG válido (`valid_xml`), el resultado puede insertarse en manuales o webs sin conversión adicional.
- Pipeline de previsualización en herramientas de diseño: integrado vía el endpoint HTTP `/predict` del servidor fxbX, permite ofrecer al usuario una vista vectorial generada en segundos (0,16 s de visión, 0,75 s de prefill y ~17 ms por token).
- Procesamiento batch de activos gráficos en un host con NPU Furiosa RNGD: al ejecutarse por completo en el dispositivo con batch 1, encaja en flujos de conversión secuencial de imágenes a SVG.
- Evaluación de hardware NPU para pipelines multimodales: sirve como referencia para medir latencia y viabilidad de servir modelos MoE multimodales en Furiosa RNGD frente a CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye mediciones de latencia sobre la muestra `logo.png`:

| Metrica | Valor medido |
|---|---|
| Codificacion visual (SAM + CLIP) | ~0,16 s |
| Prefill del LM | ~0,75 s |
| Generacion por token | ~17 ms |
| Tokens generados en la muestra | 2.309 (hasta token de fin) |
| Memoria NPU estimada | ~12 GB |

La comparación con el modelo original en CPU BF16 (greedy) muestra coincidencia en los primeros 58 tokens y divergencia posterior por diferencias numéricas menores; la ejecución original en CPU repetía líneas y no terminaba en 4.096 tokens. No se han validado otras imágenes ni métricas de calidad.

## Requisitos de hardware

- NPU Furiosa RNGD (una unidad) con driver compatible, SDK 2026.4.0 y runtime fxbX 0.10.18.
- Memoria NPU estimada: ~12 GB (prefill y decode guardan copias separadas de los pesos del LM).
- Entorno de host: Python 3.11, Torch 2.10.0+cpu; el host ejecuta preprocesado, tokenización y argmax.
- No está pensado para GPU convencional (A100, H100, RTX 4090) ni para llama.cpp, Ollama, vLLM o TGI: el formato `.fxbx` es un Runnable compilado específico del SDK.
- Despliegue mediante `fxbx serve` (endpoint HTTP `/predict` en el puerto indicado) o `fxbx run` para ejecución puntual.
- Descarga del paquete: ~12,4 GB; verificación de integridad por SHA-256 del fichero de release.
- Latencia observada: ~0,16 s de visión, ~0,75 s de prefill y ~17 ms por token generado; throughput no disponible más allá de estas cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos image-to-SVG en la información proporcionada. La única referencia directa es el modelo original `baidu/Unlimited-SVG` (commit b6398465, MIT), del que este paquete deriva:

| Aspecto | Unlimited-SVG (original) | Este paquete (fxbx) |
|---|---|---|
| Hardware | CPU (BF16) en la comparación citada | Furiosa RNGD (NPU) |
| Formato | pesos HF originales | `.fxbx` compilado |
| Decodificacion | greedy | greedy |
| Latencia por token | no disponible (no terminó en 4.096 tokens en la prueba) | ~17 ms |
| Licencia | MIT | MIT |

## Limitaciones y advertencias

- Solo genera SVG a partir de imágenes; no es un modelo de chat ni de texto general.
- Únicamente decodificación greedy: no hay control de temperatura, sampling ni beam search.
- Batch fijo de 1; no apto para servir en paralelo de alta concurrencia sin replicar instancias.
- Entrada limitada a imágenes rellenadas a 1024×1024 con gris y sin recorte; imágenes de otras proporciones se deforman por el relleno.
- Prompt fijo (`<image> SVG:`); no se puede personalizar la instrucción.
- Calidad validada solo sobre la muestra `logo.png`; otras imágenes no han sido verificadas.
- Divergencia numérica respecto al modelo original a partir del token 58 en la comparación citada; riesgo de diferencias en la salida SVG.
- Riesgo de alucinación visual: el modelo puede generar paths o colores que no correspondan fielmente a la imagen de entrada.
- Dependencia estricta de hardware y SDK (Furiosa RNGD, SDK 2026.4.0, runtime 0.10.18); no ejecutable en GPU estándar.
- El paquete incluye kernels compilados y código de modelo empaquetado: solo debe cargarse desde fuentes de confianza.
- La model card advierte explícitamente de que no se ha verificado la inferencia en NPU más allá de lo descrito y de que deben revisarse todas las licencias incluidas.
- Licencia MIT permite uso comercial, pero se recomienda conservar los avisos de cambio incluidos en `licenses/`.

## Enlaces

- Repositorio del paquete en Hugging Face: https://huggingface.co/softandsweet/baidu-unlimited-svg-rngd-fxbex
- Modelo original: https://huggingface.co/baidu/Unlimited-SVG (commit b639846504cd82058351bd2db65da17c4a848b6c)
- Runtime fxbX: https://github.com/smallstep-zzz/fxbX
- Documentación de Furiosa RNGD y SDK: no disponible en la información proporcionada
- Paper de DeepSeek-V2: no disponible en la información proporcionada
- Paper de SAM: no disponible en la información proporcionada
- Paper de CLIP: no disponible en la información proporcionada
