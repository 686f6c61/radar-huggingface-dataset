# zdh2026/TALA-Paper-Checkpoints

## Resumen

TALA-Paper-Checkpoints es un archivo de checkpoints de investigación publicado por el usuario zdh2026 en Hugging Face, asociado al artículo arXiv:2611.39694v2 (Zheng et al., 2026) y al repositorio de código github.com/ddshif/TALA. No es un modelo único listo para producción, sino un conjunto de experimentos de ablación («non-scaling experiments») agrupados por familia, modelo y paso de optimización, con pesos en FP32, configuración de inferencia y un manifiesto SHA-256 por carpeta.

El checkpoint documentado en la model card corresponde a la Figura 6a del artículo: un control de arquitectura LT-MLA (posiblemente multi-head latent attention con recursión) de 144 millones de parámetros, entrenado durante 5.722 actualizaciones, con 2 bucles de recurrencia y un ancho latente de 96. El repositorio completo ocupa 46,7 GB y los pesos están en formato safetensors.

Su relevancia es académica: permite reproducir resultados de ablación del artículo y verificar la equivalencia numérica entre el modelo original y el exportado. El autor indica que el modelo original y el exportado coincidieron en 147 tensores, en cuatro pasos greedy, en los logits y en la pérdida de siguiente token para dos entradas cortas. La card advierte explícitamente de que son modelos de investigación, con salidas potencialmente inexactas, sesgadas o inseguras, y excluye el estado de entrenamiento y los datos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención latente multi-cabeza recursiva (LT-MLA; siglas del artículo, arquitectura exacta no detallada en la card) |
| Parametros totales | 144 millones (checkpoint de ejemplo, Figura 6a) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), con manifiesto SHA-256 y configuración de inferencia por carpeta |

Detalles adicionales del checkpoint documentado: 2 bucles de recurrencia, ancho latente 96, 5.722 pasos de entrenamiento, revisión fija f1e72cf92ee14d3380422bd6b73bfb09b1e6abba.

## Arquitectura y entrenamiento

La model card identifica la arquitectura como LT-MLA con recursión configurable (2 loops) y dimensión latente de 96 en el control de 144M parámetros. Se trata de una variante de atención con representaciones latentes compartidas entre cabezas y aplicación recursiva de bloques, orientada a estudiar el efecto de la profundidad recursiva y del ancho latente en el entrenamiento. No se especifican en la información disponible la composición del conjunto de datos, el número de tokens vistos, la longitud de secuencia de entrenamiento ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones; la card excluye explícitamente el estado de entrenamiento y los datos del archivo publicado.

El repositorio agrupa experimentos «non-scaling» por familia de modelo y paso de optimización, de modo que la extracción se hace por carpeta individual. El autor recomienda descargar una carpeta a la vez con una revisión fija, durante la cual el total del repositorio (46,7 GB) excede ampliamente el tamaño de cualquier checkpoint individual. La carga se realiza con la función `tala.release.load_pretrained` del repositorio GitHub. Como verificación de reproducibilidad, el autor documenta que, con la entrada [42, 17, 42], los cuatro primeros tokens greedy son [17, 42, 17, 42], y que modelo original y exportado coinciden en 147 tensores, cuatro pasos greedy, logits y pérdida de siguiente token en dos entradas cortas.

## Capacidades

- Generación de texto autoregresiva a nivel de tokens (modelo base, sin ajuste por instrucciones documentado).
- Verificación de reproducibilidad numérica: el autor publica un test de equivalencia con tokens greedy deterministas para la entrada [42, 17, 42].
- Ejecución de inferencia mediante el paquete de código `tala.release` del repositorio GitHub.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multietapa, modo de pensamiento, visión, audio ni capacidades multilingües.
- No se documentan habilidades específicas de código o matemáticas; no disponible.

## Casos de uso

- Reproducción de ablaciones del artículo: descargar carpetas concretas por revisión fija y ejecutar la carga con `tala.release.load_pretrained` para replicar las curvas de la Figura 6a y otras figuras del artículo.
- Validación de exportaciones de pesos: comparar tensores, logits y pérdida de siguiente token entre el checkpoint original y el exportado usando el manifiesto SHA-256 como control de integridad.
- Investigación sobre atención latente recursiva: estudiar el efecto de 2 bucles de recurrencia y ancho latente 96 en modelos de 144M parámetros, dentro de un entorno académico controlado.
- Experimentos de investigación de mecanismos de atención: usar los checkpoints como referencia en estudios de ML interpretable sobre representaciones latentes multi-cabeza.
- Evaluación de pipelines de carga y despliegue de checkpoints FP32: validar scripts de descarga por revisión y carga desde disco local en entornos de I+D.
- No se recomienda su uso en aplicaciones orientadas al usuario o en producción: la propia card describe estos modelos como de investigación y señala que las salidas pueden ser inexactas, sesgadas o inseguras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evidencia cuantitativa de la card es la prueba de equivalencia entre el modelo original y el exportado (147 tensores, cuatro pasos greedy, logits y pérdida de siguiente token para dos entradas cortas).

## Requisitos de hardware

- VRAM estimada para inferencia de un checkpoint de 144M parámetros en FP32: alrededor de 576 MB solo para pesos, más activaciones y caché KV; estimación orientativa, el requisito exacto no está publicado.
- El repositorio completo (46,7 GB) requiere espacio en disco suficiente si se descarga entero; se recomienda descargar por carpeta y revisión fija.
- GPU recomendadas: cualquier GPU con suficiente memoria para un modelo de 144M en FP32 (estimación conservadora: 2-4 GB de VRAM); no hay recomendaciones de GPU publicadas.
- Cabe en GPU consumer (p. ej., RTX 3060, RTX 4060, RTX 4090) considerando la estimación de ~2-4 GB de VRAM; confirmarlo no está disponible.
- Opciones de despliegue: la documentada es el paquete `tala.release` del repositorio GitHub para cargar los safetensors. No se documenta vLLM, llama.cpp, Ollama ni TGI; la arquitectura personalizada LT-MLA puede requerir implementación específica fuera de los marcos estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Uso recomendado |
|---|---|---|---|---|---|
| TALA-Paper-Checkpoints (Figura 6a) | 144M | no disponible | no disponible (solo prueba de equivalencia numérica) | Apache 2.0 | Investigación y reproducción de ablaciones |
| Modelos base estándar de ~125-160M (p. ej., GPT-2, SmolLM2-135M) | 124M-135M | 1.024-8.192 tokens según el modelo | Benchmarks públicos disponibles | MIT / Apache 2.0 / custom según el modelo | Generación de texto general |
| Otros checkpoints de ablación del mismo repositorio | Variables por experimento | no disponible | no disponible | Apache 2.0 | Comparación interna de configuraciones |

La información disponible no permite comparar TALA con modelos similares en términos de rendimiento o capacidad; no disponible.

## Limitaciones y advertencias

- Modelos de investigación: la card advierte de que las salidas pueden ser inexactas, sesgadas o inseguras, y no están destinados a aplicaciones de usuario final.
- Ausencia de datos de entrenamiento y estado del optimizador: no es posible auditar el conjunto de datos ni reproducir el entrenamiento completo desde el archivo.
- No hay benchmarks publicados, por lo que no es posible evaluar su calidad frente a otras alternativas.
- Sin ajuste por instrucciones documentado: no se espera un buen comportamiento en formatos conversacionales o en tareas instruccionales.
- Idiomas soportados no disponibles.
- Riesgo de alucinación: inherente a los modelos base de este tamaño; la card no lo documenta explícitamente más allá de la advertencia general.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, pero el autor desaconseja el uso en producción.
- Descarga fragmentada: el repositorio pesa 46,7 GB; fijar revisión y descargar solo las carpetas necesarias para evitar descargas parciales o incoherentes.
- Requiere código específico del repositorio `tala` para cargar los checkpoints; no hay integración documentada con servidores de inferencia estándar.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints
- Artículo: https://arxiv.org/abs/2611.39694v2
- Repositorio de código: https://github.com/ddshif/TALA
- Script de carga (release.py): https://github.com/ddshif/TALA/blob/c21d902430ae15808b721544eadce13285ce4851/tala/release.py
- Colección de modelos TALA y controles apareados: https://huggingface.co/collections/zdh2026/tala-research-models
