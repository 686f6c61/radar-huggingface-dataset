# yujiepan/mobius-1-flash-tiny-random

## Resumen
`yujiepan/mobius-1-flash-tiny-random` es un checkpoint de prueba de tamaño mínimo derivado de `vllm-sr/mobius-1-flash`, pensado exclusivamente para depurar y validar el flujo de datos, la API y el esquema de salida de la arquitectura Mobius. No es un modelo entrenado: sus pesos son inicializaciones aleatorias y el propio autor advierte de que no existe ninguna afirmación de precisión semántica sobre sus salidas.

Mobius no es un modelo de chat causal, sino un modelo de decisión bidireccional cuya interfaz principal es `decide(state, questions, assets)`, que devuelve valores de tipo `choice`, `noul`, `score` y `set`, además de seis extensiones de tarea (`extract`, `span`, `verify`, `relation`, `box`, `track`). La arquitectura combina capas de atención completa con capas recurrentes gated-delta, un encoder visual para entrada imagen-texto y adaptadores de rango 16 para las extensiones.

La versión "tiny" recorta la anchura oculta a 1 (la menor anchura positiva válida) y conserva el vocabulario de 248.320 entradas, el rango de lectura de 255 opciones y la matriz completa de esquemas y modalidades. Su utilidad práctica es servir de banco de pruebas reproducible para integraciones, no de modelo de producción.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer bidireccional con recurrencia gated-delta y encoder de visión; requiere `custom_code` |
| Parametros totales | No disponible. El recuento de parámetros no está verificado; el autor indica 399,33K elementos BF16 + 116,52K F32 en el checkpoint tiny (el modelo original registra 8,39B BF16 + 279,56M F32) |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 para núcleo y visión, F32 para adaptadores, cabezas y lectura) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (15 archivos, 1,31 MB en la variante tiny; 18 archivos, 17,90 GB en el original) |

Otras especificaciones relevantes recogidas por el autor:

| Parametro | Original | Tiny |
|---|---|---|
| Capas de texto / recurrencia | 32; capas 4–16 aplicadas dos veces | 4; una pasada, bloque [1,3] dos veces |
| Anchura oculta / MLP | 4.096 / 12.288 | 1 / 16 |
| Cabezas Q / KV de atención completa, head_dim | 16 / 4 / 256 | 1 / 1 / 32 |
| Cabezas y dimensiones gated-delta key / value | 16 / 32; 128 / 128 | 1 / 2; 32 / 32 |
| Vocabulario / embeddings atados | 248.320 / false | Igual |
| Profundidad / anchura / cabezas de visión | 27 / 1.152 / 16 | 1 / 32 / 4 |
| Rango de lectura / pointer | 255 opciones / 256 | Igual |
| Extensiones | extract, span, verify, relation, box, track | Las seis; LoRA de rango 16 |
| MTP | Campo de configuración sin pesos de backbone MTP | No añadido |
| Precisión | BF16 núcleo y visión; F32 adaptadores, cabezas y lectura | Igual |

## Arquitectura y entrenamiento
El modelo sigue un diseño bidireccional con dos tipos de capas: atención completa (16 cabezas de query y 4 de key/value con `head_dim` 256 en el original) y capas recurrentes gated-delta (16 cabezas de key y 32 de value, dimensiones 128 y 128). Las capas 4 a 16 se recorren dos veces, lo que introduce profundidad efectiva sin duplicar pesos. La torre de visión tiene 27 capas, anchura 1.152 y 16 cabezas, y el modelo procesa texto, imagen, PDF y vídeo a través de la misma llamada `decide`.

La salida no es texto libre, sino una estructura con `choice`, `noul`, `score`, `set` y seis extensiones implementadas mediante adaptadores LoRA de rango 16 (`extract`, `span`, `verify`, `relation`, `box`, `track`). La lectura se resuelve sobre un espacio de 255 opciones con un pointer de rango 256. El vocabulario tiene 248.320 entradas con embeddings no atados.

No hay información disponible en la documentación proporcionada sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni el uso de RLHF, DPO u otras técnicas de alineamiento. La variante tiny no fue entrenada: sus pesos son aleatorios y su finalidad es verificar el flujo de datos y el esquema de respuestas.

## Capacidades
- Decisión estructurada sobre texto: preguntas de tipo `choice`, `noul`, `score` y `set` con criterios definidos por el usuario.
- Extracción de valores (`extract`) con tipos declarados, como números.
- Localización de fragmentos (`span`) sobre criterios con nombre.
- Verificación de afirmaciones (`verify`) con roles de contexto y respuesta.
- Extracción de relaciones (`relation`) entre cabeza y cola.
- Detección de cajas (`box`) sobre imágenes.
- Seguimiento de objetos en vídeo (`track`) con marcas temporales, cajas y puntuaciones de confianza.
- Entrada multimodal: texto, imagen, PDF (requiere `pypdfium2==5.16.0`) y vídeo (requiere `opencv-python-headless`).
- Ejecución en un único dispositivo, sin paralelismo de tensor TP=4.
- No es un modelo de chat causal: no genera texto conversacional libre.
- Soporte de tool calling, agentes y modo de razonamiento: no disponibles.

## Casos de uso
- Validación de integraciones: el checkpoint permite comprobar que el pipeline de carga, la firma de `decide` y el esquema de respuestas funcionan antes de conectar el modelo real de 8,39B.
- Pruebas de extracción documental: procesar un PDF de factura con preguntas `extract` y `span` para verificar que el conector de PDF devuelve las claves esperadas.
- Enrutado de tickets de soporte: usar preguntas `choice` para clasificar un mensaje en categorías como devoluciones o facturación, y `score` para estimar intensidad emocional en una escala de criterios.
- Verificación de respuestas: comprobar con `verify` si una respuesta está respaldada por un contexto dado, útil en pipelines de evaluación de RAG.
- Análisis visual básico: preguntas `choice` y `noul` sobre una imagen más `box` para localizar un objeto, lo que permite probar el flujo multimodal de extremo a extremo.
- Seguimiento de objetos en clips cortos: llamadas `track` con tasa de muestreo configurable para validar el conector de vídeo y el formato de pistas devuelto.
- Pruebas de regresión en CI: el modelo tiny ocupa 1,31 MB, por lo que puede ejecutarse en CPU en cada commit para detectar roturas de esquema.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las salidas de pesos aleatorios no tienen ninguna pretensión de precisión semántica.

## Requisitos de hardware
- VRAM para la variante tiny: inferior a 1 GB; el repositorio pesa 1,31 MB y puede ejecutarse en CPU.
- GPU recomendadas para la variante tiny: no se requieren; cualquier CPU o GPU con soporte de BF16, como RTX 4090, A100 o H100, funciona.
- VRAM para el modelo original: no disponible. Los pesos publicados ocupan 17,90 GB en BF16 (más los adaptadores en F32), pero no se dispone de mediciones de memoria en inferencia.
- Cabe en GPU de consumo: sí en el caso tiny. Para el original no hay datos suficientes.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, `AutoModel.from_pretrained` y `device_map`; el autor indica que el runtime oficial carga en un solo dispositivo en lugar de TP=4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se han proporcionado modelos comparables de la misma categoría (decisión bidireccional multimodal con interfaz `decide`). La única referencia interna es el propio `vllm-sr/mobius-1-flash`, del que este checkpoint es una versión recortada y sin entrenar.

## Limitaciones y advertencias
- Pesos aleatorios: las salidas son semánticamente arbitrarias; el modelo sirve para validar el esquema, nunca para obtener respuestas correctas.
- No es un modelo conversacional: la interfaz es `decide` con preguntas estructuradas, no generación de texto libre.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor del modelo base `vllm-sr/mobius-1-flash`.
- Idiomas no declarados: no hay garantía de cobertura multilingüe.
- Longitud de contexto no documentada: no se han publicado límites de ventana.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código remoto antes de ejecutarlo en producción.
- Dependencias específicas para PDF (`pypdfium2==5.16.0`) y vídeo (`opencv-python-headless`), con versiones fijadas.
- Anchura oculta de 1 en la variante tiny: cualquier comportamiento observado puede no reproducirse en el modelo original.
- Los campos SHA-256 de adaptadores y cabezas se regeneran para el paquete tiny, por lo que no coinciden con los del modelo original.
- No hay pesos de backbone MTP pese a existir el campo de configuración.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/yujiepan/mobius-1-flash-tiny-random
- Modelo base: https://huggingface.co/vllm-sr/mobius-1-flash
