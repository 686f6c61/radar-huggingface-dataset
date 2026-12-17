# pb09204048/Qwen3.5-397B-A17B-2layer-TPU

## Resumen

Qwen3.5-397B-A17B-2layer-TPU es una copia no oficial y reducida en profundidad del modelo Qwen/Qwen3.5-397B-A17B, publicada por el usuario pb09204048 en Hugging Face. Se trata de un checkpoint de prueba de solo dos capas del decodificador, creado para tests de integración de software, no para inferencia de calidad. El autor advierte explícitamente de que omitir capas destruye el cómputo entrenado y que la salida será pobre.

El modelo conserva la arquitectura Qwen3.5 MoE del original, con atención lineal Gated DeltaNet y atención completa, expertos enrutados y compartidos, y pesos a ancho completo (15.627.410.928 parámetros en el repo, 31,3 GB en safetensors). Las capas de decodificador de origen [0, 3] se mapean a [0, 1] en numeración cero; las capas auxiliares de predicción del siguiente token se omitieron y los tensores retenidos mantienen sus valores, anchos, expertos y formatos de almacenamiento originales.

Su relevancia es puramente de ingeniería: sirve para validar runtimes, pipelines de CI y compatibilidad de formatos con un modelo de la familia Qwen3.5 sin necesidad de cargar el checkpoint completo de 397B. No debe usarse para comparativas de calidad ni como modelo desplegado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal Gated DeltaNet y atencion completa (Qwen3.5 MoE) |
| Parametros totales | 15.627.410.928 (checkpoint reducido a 2 capas; el modelo base declara 397B totales / 17B activos en su nombre) |
| Parametros activos | No disponible (el modelo base es MoE A17B; el checkpoint reducido no documenta activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors a ancho completo; sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3.5-397B-A17B, un modelo MoE de la familia Qwen3.5 con atención lineal Gated DeltaNet combinada con atención completa, y con expertos enrutados y compartidos. La copia publicada conserva únicamente las capas de decodificador con IDs de origen [0, 3], remapeadas a [0, 1], actualizando la profundidad del decodificador, los schedules de capas y los nombres de tensores. Las capas auxiliares de predicción del siguiente token fueron omitidas.

Los tensores retenidos mantienen sus valores originales, anchos, número de expertos y formatos de almacenamiento. El archivo selection.json del repositorio fija la revisión del modelo base, el mapeo de capas y los hashes SHA-256. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base empleó RLHF o DPO; el autor no documenta ningún proceso de entrenamiento adicional, ya que se trata de un recorte de pesos, no de un fine-tuning.

## Capacidades

- Generación de texto: nominalmente heredada de la arquitectura Qwen3.5, pero el autor advierte de que la salida será pobre al haber eliminado capas.
- Razonamiento, código, matemáticas y capacidades multilingües: no verificables en este checkpoint; el modelo base las soporta según su familia, pero el recorte a 2 capas invalida cualquier evaluación de calidad.
- Tool calling / function calling: no disponible en este checkpoint.
- Agentes y razonamiento multi-paso: no disponible en este checkpoint.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada para esta copia.
- Uso previsto: test de integración de software, validación de runtimes y pipelines de CI con pesos de la familia Qwen3.5.

## Casos de uso

- Tests de integración de runtimes: cargar el checkpoint en un runtime compatible (por ejemplo, un servidor de inferencia que soporte qwen3_5_moe) para verificar que el parser de configuración, el mapeo de tensores y la carga de safetensors funcionan sin cargar los 397B del modelo original.
- Validación de pipelines de CI: fijar la revisión del snapshot con la CLI de Hugging Face y ejecutar tests repetibles que comprueben la compatibilidad de formatos y nombres de tensores tras cambios en el código del runtime.
- Verificación de soporte de arquitectura híbrida: comprobar que el runtime maneja correctamente la combinación de Gated DeltaNet y atención completa, y la presencia de expertos enrutados y compartidos, en un modelo de tamaño manejable.
- Pruebas de mapeo de capas y schedules: usar selection.json y los hashes SHA-256 para validar herramientas de conversión de checkpoints (por ejemplo, exportadores a otros formatos) que dependan del mapeo de IDs de decodificador.
- Benchmark de memoria y precisión de carga: medir el consumo de VRAM y el tiempo de carga de pesos a ancho completo (31,3 GB en safetensors) antes de abordar el checkpoint completo.
- Desarrollo de herramientas de inspección de modelos: analizar la estructura de tensores, anchos y número de expertos de la familia Qwen3.5 sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no debe usarse para comparativas de calidad de inferencia ni como modelo desplegado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 31,3 GB en safetensors a ancho completo, por lo que la carga en memoria requiere al menos esa cantidad más overhead del runtime.
- GPU recomendadas: no disponible; el autor indica que se compruebe la memoria del acelerador y el soporte del modelo original y su precisión antes de ejecutar. Por tamaño, encaja en A100 80GB o H100 80GB en una sola GPU; en consumer GPU solo con cuantización, que no está publicada para este checkpoint.
- Cabe en consumer GPU: no con los pesos a ancho completo publicados; requeriría cuantización no disponible.
- Opciones de despliegue: runtimes compatibles con qwen3_5_moe y safetensors; el autor advierte de que esta subida por sí sola no establece compatibilidad de entrenamiento ni de serving en TPU. No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| pb09204048/Qwen3.5-397B-A17B-2layer-TPU | 15,6B en checkpoint (2 capas) | No disponible | apache-2.0 | Hugging Face, 3 descargas | Checkpoint de test, salida pobre |
| Qwen/Qwen3.5-397B-A17B | 397B totales / 17B activos (según nombre) | No disponible | No disponible en la información | Hugging Face (modelo base) | Modelo completo de referencia |
| Otros modelos de la familia Qwen3.5 | No disponible | No disponible | No disponible | No disponible | No hay datos en la información proporcionada |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría; el propio autor desaconseja comparar la calidad de salida de este checkpoint.

## Limitaciones y advertencias

- Checkpoint no oficial: no lo publica Qwen y no está respaldado por el equipo original.
- Calidad de salida pobre por diseño: al omitir capas se destruye el cómputo entrenado; el autor advierte explícitamente de que no se use para comparativas de calidad ni como modelo desplegado.
- Solo dos capas del decodificador: las capas de origen [0, 3] se mapean a [0, 1]; las capas auxiliares de predicción del siguiente token se omitieron.
- Sin datos de contexto, idiomas, cuantización ni benchmarks: no disponibles en la información proporcionada.
- Compatibilidad TPU no establecida: el nombre incluye TPU, pero el autor aclara que la subida no establece compatibilidad de entrenamiento ni de serving en TPU.
- Pesos a ancho completo: 31,3 GB en safetensors; verificar memoria del acelerador antes de cargar.
- Código remoto: el autor recomienda revisar cualquier archivo Python del upstream antes de permitir la ejecución de código remoto.
- Licencia: apache-2.0 según los metadatos; los términos upstream están en el archivo LICENSE del repo y el crédito corresponde a Qwen.
- Sesgos y alucinación: no evaluables en este checkpoint; heredados nominalmente del modelo base pero sin documentación específica.
- Uso comercial: la licencia apache-2.0 lo permitiría, pero el modelo no es apto para producción por su naturaleza de test.

## Enlaces

- Hugging Face: https://huggingface.co/pb09204048/Qwen3.5-397B-A17B-2layer-TPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B/tree/8472618112abcbd45acbcdc58436aff4233c23f7
- selection.json (mapeo de capas y hashes SHA-256): incluido en el repositorio del checkpoint
- LICENSE (términos upstream): incluido en el repositorio del checkpoint
