# pb09204048/Qwen3.5-35B-A3B-2layer-TPU

## Resumen

Qwen3.5-35B-A3B-2layer-TPU es un checkpoint derivado de Qwen/Qwen3.5-35B-A3B, publicado por el usuario pb09204048 en Hugging Face. Se trata de una copia no oficial con profundidad reducida a dos capas, creada específicamente para pruebas de integración de software (CI) y no para uso en producción ni para evaluar calidad de inferencia. El autor advierte explícitamente de que omitir capas destruye el cómputo entrenado y que la salida será de baja calidad.

El modelo conserva la arquitectura MoE (mixture of experts) del original, con atención lineal Gated DeltaNet y atención completa, ambas con expertos enrutados y compartidos. Los pesos retenidos mantienen sus valores, anchuras, número de expertos y formatos de almacenamiento originales. El repositorio ocupa 6,3 GB y contiene 3.142.639.024 parámetros según los metadatos del Hub, aunque al tratarse de un recorte de profundidad estas cifras reflejan los tensores efectivamente almacenados, no el modelo completo.

Su relevancia es limitada: sirve como fixture reproducible para pipelines de integración que necesitan validar la carga de pesos, el mapeo de capas y el soporte de arquitecturas Qwen3.5 MoE en runtimes compatibles sin descargar el modelo completo. No aporta capacidades de inferencia útiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal Gated DeltaNet y atención completa (recorte a 2 capas del modelo base) |
| Parametros totales | 3.142.639.024 (según metadatos del Hub; pesos recortados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3.5-35B-A3B, un modelo MoE de la familia Qwen3.5 que combina capas de atención lineal Gated DeltaNet con capas de atención completa, ambas con expertos enrutados y compartidos. El recorte mapea los decodificadores de origen [0, 3] a [0, 1] en numeración base cero, actualiza la profundidad, los calendarios de capas y los nombres de tensores, y omite las capas auxiliares de predicción del siguiente token. Los tensores retenidos conservan sus valores, anchuras, expertos y formatos de almacenamiento originales.

No se ha realizado entrenamiento adicional: es un subconjunto de pesos del modelo base. El autor indica que se omitieron capas y que esto destruye el cómputo entrenado, por lo que no debe usarse para comparativas de calidad ni como modelo desplegado. El archivo selection.json del repositorio documenta la revisión fijada, el mapeo y los hashes SHA-256.

## Capacidades

- No dispone de capacidades de generación de texto, razonamiento, código o matemáticas utilizables: el recorte de capas invalida el cómputo entrenado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Uso previsto: validación de carga de pesos, mapeo de capas y compatibilidad de runtimes con la arquitectura Qwen3.5 MoE en pipelines de CI.

## Casos de uso

- Pruebas de integración en CI: el checkpoint permite validar que un runtime compatible carga correctamente safetensors con arquitectura qwen3_5_moe, verificando nombres de tensores y mapeo de capas sin descargar el modelo completo.
- Validación de mapeo de capas: selection.json y los hashes SHA-256 permiten comprobar de forma determinista que el pipeline de carga respeta la correspondencia [0, 3] a [0, 1].
- Fixture de regresión para parsers de model cards y metadatos del Hub: útil para testear herramientas que leen tags, base_model y licencia.
- Pruebas de memoria y precisión en aceleradores: al ser pesos de ancho completo en safetensors, sirve para comprobar que el runtime detecta correctamente el formato y la precisión antes de escalar al modelo completo.
- Validación de compatibilidad TPU: el tag tpu indica que el checkpoint se publicó para probar flujos de integración en TPU, aunque el autor aclara que la subida por sí sola no establece compatibilidad de entrenamiento ni de servicio en TPU.
- Verificación de licencias y atribución: el repositorio incluye LICENSE con los términos upstream y permite testear flujos de cumplimiento de licencia apache-2.0 en catálogos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte explícitamente de que no debe usarse para comparativas de calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 6,3 GB en safetensors, pero al ser pesos de ancho completo conviene verificar memoria del acelerador antes de ejecutar.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: cualquier runtime compatible con la arquitectura qwen3_5_moe y safetensors; el autor no especifica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota del autor: comprobar el soporte de memoria del acelerador y del modelo original y su precisión antes de ejecutar; esta subida no establece compatibilidad de entrenamiento ni de servicio en TPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| pb09204048/Qwen3.5-35B-A3B-2layer-TPU | 3.142.639.024 (recortados) | no disponible | apache-2.0 | Hugging Face | Recorte a 2 capas para tests; salida de baja calidad |
| Qwen/Qwen3.5-35B-A3B | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | Hugging Face | Modelo base oficial; arquitectura MoE con Gated DeltaNet y atención completa |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- El recorte de capas destruye el cómputo entrenado: la salida será de baja calidad y no debe usarse como modelo desplegado.
- No debe emplearse para comparativas de calidad de inferencia.
- Es un checkpoint no oficial; el crédito corresponde a Qwen.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma porque el modelo no es apto para inferencia.
- Restricciones de licencia: apache-2.0 según los metadatos; revisar el archivo LICENSE del repositorio con los términos upstream antes de cualquier uso.
- Revisar cualquier archivo Python upstream antes de permitir ejecución de código remoto.
- El autor indica que la subida por sí sola no establece compatibilidad de entrenamiento ni de servicio en TPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pb09204048/Qwen3.5-35B-A3B-2layer-TPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B/tree/2508b2437e382c605eb0fc52b83f5545960f6b4a
- Archivo de mapeo y hashes: selection.json (en el repositorio del checkpoint)
- Licencia: LICENSE (en el repositorio del checkpoint)
