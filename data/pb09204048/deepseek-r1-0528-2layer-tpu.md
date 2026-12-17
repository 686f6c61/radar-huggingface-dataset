# pb09204048/DeepSeek-R1-0528-2layer-TPU

## Resumen

DeepSeek-R1-0528-2layer-TPU es un checkpoint no oficial y reducido en profundidad del modelo DeepSeek-R1-0528, publicado por el usuario pb09204048 en Hugging Face. No se trata de un modelo funcional para producción, sino de una copia de solo dos capas del decodificador original, creada específicamente para pruebas de integración de software (CI) en entornos TPU. El autor advierte explícitamente de que saltar capas destruye el cálculo entrenado y que la salida será pobre.

El modelo conserva los pesos de las capas seleccionadas con sus valores, anchuras, expertos y formatos de almacenamiento originales, pero omite las capas auxiliares de predicción del siguiente token. Con 13.944.134.912 parámetros en pesos completos y un tamaño de repositorio de 15,8 GB, el checkpoint mantiene el ancho completo del modelo original, lo que exige verificar la memoria del acelerador antes de ejecutarlo. Su relevancia es puramente técnica: sirve como fixture reproducible para validar runtimes, cargadores de pesos y pipelines de CI que deban soportar la arquitectura DeepSeek V3 en FP8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeepSeek V3 (transformer con MLA y MoE), reducida a 2 capas |
| Parámetros totales | 13.944.134.912 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (formato de almacenamiento original) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint deriva de deepseek-ai/DeepSeek-R1-0528 y conserva la arquitectura DeepSeek V3 con atención multi-cabeza latente (MLA). Según la model card, la cobertura de capas incluye primero una MLA con capa feed-forward densa y después una MLA con expertos enrutados y compartidos. Los IDs de decodificador originales [0, 3] se mapean en orden a [0, 1] con numeración base cero; se actualizaron la profundidad del decodificador, los horarios de capas y los nombres de tensores, y se omitieron las capas auxiliares de predicción del siguiente token.

No hubo entrenamiento adicional: los tensores retenidos mantienen sus valores originales, anchuras, expertos y formatos de almacenamiento. El archivo selection.json documenta la revisión fijada, el mapeo y los hashes SHA-256. Al tratarse de un recorte de profundidad, el modelo no reproduce el comportamiento del DeepSeek-R1-0528 original y no debe usarse para comparativas de calidad de inferencia ni como modelo desplegado.

## Capacidades

- Carga de pesos en formato safetensors con código personalizado (custom_code) para validar runtimes compatibles con DeepSeek V3.
- Pruebas de integración de software en pipelines de CI, con revisión fijada para reproducibilidad.
- Verificación de soporte de precisión FP8 en aceleradores y runtimes.
- Validación de mapeo de capas y nombres de tensores tras el recorte de profundidad.
- No ofrece capacidades funcionales de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, dado que el cálculo entrenado está destruido.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Pruebas de integración en CI: el checkpoint sirve para validar que un runtime carga correctamente pesos DeepSeek V3 con custom_code y FP8, fijando la revisión del snapshot para obtener resultados repetibles.
- Validación de cargadores de pesos: permite comprobar que el parser de safetensors y el mapeo de nombres de tensores tras el recorte de capas funcionan sin errores.
- Verificación de memoria en aceleradores: con 13,9 mil millones de parámetros en ancho completo, se usa para medir requisitos de VRAM/HBM antes de desplegar el modelo original.
- Pruebas de compatibilidad TPU: el tag tpu indica su uso previsto para comprobar si un stack de software TPU acepta la arquitectura, aunque el autor aclara que la subida no establece compatibilidad de entrenamiento ni de servicio.
- Auditoría de formatos de almacenamiento: permite inspeccionar cómo se conservan expertos enrutados y compartidos en FP8 dentro de un checkpoint reducido.
- Desarrollo de herramientas de inspección: útil para probar scripts que leen selection.json, verifican hashes SHA-256 y comprueban la correspondencia de IDs de decodificador.
- Regresión de código remoto: sirve para revisar que los archivos Python upstream se cargan de forma segura antes de habilitar código remoto en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no debe usarse para comparativas de calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 15,8 GB en FP8 y los pesos son de ancho completo, por lo que se requiere verificar la memoria del acelerador antes de ejecutar.
- GPU recomendadas: no disponible; el checkpoint está orientado a TPU según sus tags, aunque el autor no confirma compatibilidad de servicio.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: runtime compatible con DeepSeek V3 y safetensors con custom_code; descarga mediante Hugging Face CLI apuntando al directorio del snapshot.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-R1-0528-2layer-TPU | 13.944.134.912 | no disponible | MIT | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-0528 | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros recortes de prueba de DeepSeek V3 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recorte de capas destruye el cálculo entrenado; la salida es pobre y no debe usarse como modelo desplegado.
- No es apto para comparativas de calidad de inferencia.
- No se han documentado sesgos, pero tampoco capacidades funcionales que permitan evaluarlos.
- Riesgo de alucinación: no aplica de forma significativa porque el modelo no genera texto coherente.
- Restricciones de licencia: MIT, con términos upstream en el archivo LICENSE; se recomienda revisar los archivos Python upstream antes de permitir código remoto.
- El checkpoint no establece por sí solo compatibilidad de entrenamiento ni de servicio en TPU.
- Los pesos son de ancho completo, lo que puede exceder la memoria de aceleradores pequeños.
- Idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/pb09204048/DeepSeek-R1-0528-2layer-TPU
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528
- Revisión fijada del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528/tree/4236a6af538feda4548eca9ab308586007567f52
