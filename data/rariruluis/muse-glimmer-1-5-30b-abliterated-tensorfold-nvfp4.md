# rariruluis/Muse-Glimmer-1.5-30B-abliterated-TensorFold-NVFP4

## Resumen
Muse Glimmer 1.5 30B abliterated TensorFold NVFP4 es una cuantización experimental del modelo multimodal Muse Glimmer 1.5 30B de Meta, en su variante "abliterated" publicada por el usuario mrfakename. La reproducimos aquí en su conversión a formato TensorFold NVFP4 (W4A4) realizada por rariruluis, que reduce los pesos de texto de 55,7 GB en BF16 a 19,5 GB en NVFP4 manteniendo el codificador de visión en BF16.

El modelo acepta texto e imágenes y genera texto. Su pipeline declarado es image-text-to-text y soporta hasta cuatro imágenes por petición con un presupuesto de 4.096 tokens de imagen, con una ventana de contexto por defecto de 1.048.576 tokens. La cuantización va acompañada de decodificación especulativa mediante el asistente DFlash-2.

Es relevante porque demuestra la viabilidad de cuantización NVFP4 en GPUs Blackwell (SM 120) para modelos multimodales de 30B, con un runtime propio (TensorFold parcheado) que no es compatible con Transformers, ModelOpt ni TensorFold estándar. Su licencia Apache 2.0 permite uso comercial, aunque la variante abliterated elimina mecanismos de rechazo del modelo original, algo a valorar cuidadosamente en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (52 capas de lenguaje + codificador de visión BF16) |
| Parametros totales | 16.845.652.096 (según metadatos del Hub; 30B nominales en el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por defecto (configurable a 65.536) |
| Tipos de cuantizacion | NVFP4 W4A4 (E2M1 con escalas E4M3 por 16 elementos + escala FP32 por matriz) para 416 matrices de atención y MLP; BF16 para embeddings, head, normalizaciones, encoder de visión y KV cache |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato propietario `tensorfold_nvfp4_v1` |

## Arquitectura y entrenamiento
Se trata de un transformer multimodal con 52 capas de lenguaje cuyos pesos originales en BF16 provienen de la versión de mrfakename del Muse Glimmer 1.5 30B de Meta. La cuantización NVFP4 afecta a 416 matrices de atención y MLP, dejando en BF16 el encoder de visión (809 tensores, unos 3,84 GB), el adaptador, la capa de proyección, embeddings, head de salida, normalizaciones y KV cache. Los residuos y acumuladores se mantienen en FP32. El runtime cuantiza además las activaciones de entrada a NVFP4 durante la inferencia.

No hubo entrenamiento adicional durante la conversión: es únicamente una cuantización post-entrenamiento. La variante abliterated procede del checkpoint base y elimina direcciones de rechazo del modelo original. El runtime incorpora decodificación especulativa con el asistente DFlash-2 de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`), lo que acelera la generación a costa de VRAM adicional. La cuantización W4A4 y la decodificación especulativa son las innovaciones técnicas destacables del checkpoint.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno con ventanas de hasta 1.048.576 tokens.
- Comprensión de imágenes (PNG, JPEG, WebP) hasta cuatro imágenes por petición, compartiendo 4.096 tokens de imagen. El autor verificó lectura de texto en imágenes (`CODE-4829`), identificación de formas geométricas y lectura de gráficos (`B = 80`).
- Generación de código y matemáticas (inferido por su categoría de modelo de lenguaje; sin benchmarks publicados en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: posible, pero no documentado en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa con asistente DFlash-2 para acelerar la generación.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso
- Análisis de capturas y documentos con OCR: el modelo puede transcribir texto en imágenes (verificado con `CODE-4829`) y responder sobre hasta cuatro imágenes por petición, lo que permite procesar páginas de facturas o capturas de pantalla en un único turno.
- Atención al cliente multimodal: con una ventana de 1.048.576 tokens, puede mantener conversaciones extensas incorporando capturas de error o fotos de producto que el cliente envíe, manteniendo todo el historial en un solo contexto.
- Lectura de gráficos y paneles de métricas: el autor verificó la lectura de valores concretos en gráficos (`B = 80`), lo que permite usarlo para resumir dashboards en formato imagen.
- Asistencia a desarrolladores con capturas de error: combinación de razonamiento sobre texto largo (hasta 1M tokens) y comprensión de imágenes para analizar trazas de pila o salidas de terminal en captura.
- Generación de código en pipelines de CI/CD: la ventana de contexto permitiría analizar repositorios completos en inferencia, aunque el despliegue exige GPUs Blackwell y un runtime propietario que limita su integración estándar.
- Prototipado de agentes multimodales sobre hardware Blackwell: al combinar cuantización NVFP4 con decodificación especulativa, sirve como banco de pruebas para medir rendimiento de agentes con contexto muy largo en GPUs de la generación SM 120.
- Uso de investigación en ablación y alineamiento: al ser una variante abliterated, permite estudiar cómo la cuantización NVFP4 interactúa con modificaciones de pesos ya aplicadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- GPU obligatoria con compute capability 12.0 (SM 120): NVIDIA Blackwell (por ejemplo, B100, B200 o RTX 5090). No funciona en Ampere, Ada ni Hopper.
- VRAM estimada: el servidor usa 52.104 MiB tras el arranque antes de añadir visión, incluyendo el asistente, dos KV caches en BF16 de 1.048.576 tokens y búferes temporales. Es decir, se recomienda al menos 64 GB de VRAM para la configuración por defecto; se puede reducir con `CONTEXT=65536`.
- La visión añade unos 3,84 GB de pesos en BF16 respecto a la versión solo texto.
- No cabe en GPUs de consumo con menos VRAM; puede caber en RTX 5090 (32 GB) solo con contexto reducido y KV cache recortado, algo no verificado en la documentación.
- Despliegue: exclusivamente mediante el runtime TensorFold parcheado incluido en el repositorio (`runtime/build.sh`, `runtime/serve.sh`). No se puede cargar con Transformers, ModelOpt, vLLM, llama.cpp, Ollama ni TensorFold estándar.
- Requiere descargar el asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` (revisión `f8417c12`) para la decodificación especulativa.
- Espacio en disco: unos 29 GB para el modelo y el asistente, más espacio temporal para la compilación (descarga Zig 0.17.0, CUDA 13.1.1 y el código fuente de TensorFold).
- Latencia y throughput: no disponibles en la información proporcionada.
- El servidor escucha en `127.0.0.1:8080`, requiere API key y, por defecto, gestiona dos peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B abliterated TensorFold NVFP4 (este) | 16,85B en metadatos (30B nominales) | 1.048.576 tokens | NVFP4 W4A4 + BF16 en visión | Apache 2.0 | TensorFold parcheado, solo SM 120 |
| mrfakename/Muse-Glimmer-1.5-30B-abliterated (BF16) | 30B nominales | no disponible | BF16 | Apache 2.0 (según base) | Inferencia estándar BF16, requiere ~56 GB de pesos |
| rariruluis/Muse-Glimmer-1.5-30B-abliterated-TensorFold-NVFP4 (solo texto) | 30B nominales | 1.048.576 tokens | NVFP4 W4A4 | Apache 2.0 | Mismo runtime, sin visión |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No especificado | No especificado | No especificado | No especificada en la información | Requerido por la decodificación especulativa |

## Limitaciones y advertencias
- El modelo está "abliterated": se han eliminado direcciones de rechazo respecto al Muse Glimmer 1.5 original, por lo que puede producir contenido que el modelo base rechazaría. Su uso en producción con usuarios finales exige filtros y políticas de moderación adicionales.
- Sesgos conocidos: no disponibles en la información proporcionada, pero hereda los del modelo base multimodal de Meta (no documentados aquí).
- Riesgo de alucinación: no cuantificado en la información disponible; como la cuantización NVFP4 introduce pérdida de precisión, es esperable cierta degradación respecto al BF16, aunque el autor no publica evaluación comparativa.
- Compatibilidad de contexto: el contexto por defecto (1.048.576 tokens) solo es viable en GPUs con 64 GB o más de VRAM; con GPUs de menor VRAM es necesario reducir a 65.536 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial; sin embargo, el runtime TensorFold está bajo la licencia del proyecto original y las librerías CUDA que se descargan durante la compilación están regidas por los términos de NVIDIA.
- El formato `tensorfold_nvfp4_v1` no es portable: no se puede cargar en Transformers, ModelOpt ni TensorFold estándar.
- Solo funciona en GPUs Blackwell SM 120; el parche de CUDA incluido en `runtime/` debe aplicarse con la versión exacta indicada (CUDA 13.1.1, Zig 0.17.0).
- El modelo acepta imágenes, pero no vídeo.
- La cuantización del asistente DFlash-2 no está especificada; se descarga por separado y consume VRAM adicional.
- El número de descargas (124) y likes (0) indica que el checkpoint es muy reciente y poco validado en la comunidad; hay que tratarlo como experimental.
- La model card advierte explícitamente de que las pruebas de visión cubren un conjunto pequeño de ejemplos, por lo que la robustez visual no está garantizada.
- El autor recomienda usar `CONTEXT=65536` para prompts cortos con el fin de reducir la memoria asignada al KV cache.

## Enlaces
- Checkpoint en Hugging Face: https://huggingface.co/rariruluis/Muse-Glimmer-1.5-30B-abliterated-TensorFold-NVFP4
- Modelo base (BF16 abliterated): https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated/tree/ab706eaaf09371da243405ac1c270a35347b28ca
- Assistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c
- Scripts de compilación y parches CUDA: https://huggingface.co/rariruluis/Muse-Glimmer-1.5-30B-abliterated-TensorFold-NVFP4/tree/main/runtime
- Versión solo texto del checkpoint: https://huggingface.co/rariruluis/Muse-Glimmer-1.5-30B-abliterated-TensorFold-NVFP4/tree/44e1a83298778e6b2e0f5a8925e8167a93e46019
- Repositorio TensorFold (código fuente): https://github.com/ashhart/TensorFold/tree/2b97c0eda16c4bbe7e5750edc8f232e949356582
- Imágenes de muestra de TensorFold para la visión: https://github.com/ashhart/TensorFold/tree/2b97c0eda16c4bbe7e5750edc8f232e949356582/zig/tests/muse_glimmer/fixtures
- README en japonés: https://huggingface.co/rariruluis/Muse-Glimmer-1.5-30B-abliterated-TensorFold-NVFP4/blob/main/README_JA.md
- CLI de Hugging Face (instrucciones de uso): https://huggingface.co/docs/huggingface_hub/guides/cli
