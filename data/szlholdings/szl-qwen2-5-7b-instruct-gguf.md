# SZLHOLDINGS/SZL-Qwen2.5-7B-Instruct-GGUF

## Resumen

SZL-Qwen2.5-7B-Instruct-GGUF es una republicación en formato GGUF del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, cuantizado en Q4_K_M por la comunidad de LM Studio y redistribuido por SZL Holdings. No se trata de un modelo nuevo ni de un fine-tune: el propio autor declara explícitamente que no hay entrenamiento, ajuste, mezcla ni evaluación de calidad añadida, y que los pesos son los originales de Qwen2.5-7B-Instruct.

El propósito declarado del repositorio es servir como paquete de revisión local sin clave ("keyless reviewer package") para un flujo interno denominado szl-ouroboros, fijando un único archivo GGUF con hash SHA-256 verificable. Con 7.615.616.512 parámetros en los metadatos del Hub y un único archivo Q4_K_M de 4.683.073.952 bytes, el paquete está pensado para inferencia local con llama.cpp u Ollama, no para despliegue en producción.

Su relevancia es limitada pero concreta: ofrece una copia reproducible y verificable de un modelo instructivo de 7B ampliamente conocido, con licencia Apache-2.0 heredada del upstream, útil para quien necesite fijar una versión exacta de los pesos en un pipeline de evaluación o auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct; no se detalla en la model card) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el repo) |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento: el repositorio es una republicación de pesos ya existentes. Segun la información disponible, los pesos proceden de Qwen/Qwen2.5-7B-Instruct (Apache-2.0, equipo Qwen de Alibaba), pasados por la cuantización Q4_K_M publicada por lmstudio-community, y posteriormente duplicados y podados por SZL Holdings a un único archivo.

El autor indica que no se ha realizado entrenamiento, fine-tune, merge ni evaluación de calidad sobre estos pesos, y que la pérdida de precisión inherente a Q4_K_M frente al bf16 original no ha sido medida. La única "innovación" declarada es operativa: fijar el archivo `Qwen2.5-7B-Instruct-Q4_K_M.gguf` con recuento de bytes y SHA-256 (`3e357ab3eda2c442f25c0080bb8998eedc05fd16ce1728eacff9ccc5c3d240c6`) para que un carril de revisión local pueda verificar la procedencia.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat instructiva heredada de Qwen2.5-Instruct.
- Razonamiento y resolución de problemas de complejidad media, según las capacidades del modelo base (no verificadas en este repositorio).
- Generación de código y matemáticas, heredadas del modelo base (no evaluadas en esta republicación).
- Soporte de tool calling / function calling: no documentado en la model card de esta republicación; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Capacidades multilingües: los metadatos declaran únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en esta información.

## Casos de uso

- Evaluación y auditoría reproducible de pesos: el paquete permite fijar un GGUF con SHA-256 conocido para comparar resultados entre ejecuciones o máquinas, gracias a que el archivo y su hash están documentados.
- Inferencia local sin clave en estaciones de trabajo: con llama.cpp u Ollama se puede levantar un servidor local (`llama-server -m ... -c 8192`) para pruebas de prompts y plantillas de chat sin depender de APIs externas.
- Carriles de revisión interna ("continuous frontier review"): el caso de uso declarado por el autor, donde un revisor local consume un modelo fijo para validar pasos de un pipeline propio.
- Prototipado de asistentes conversacionales en inglés: el modelo base es instructivo y admite conversación multi-turno; útil para probar interfaces de chat antes de pasar a un modelo mayor.
- Benchmarking de cuantizaciones: al ser una copia Q4_K_M de un modelo conocido, sirve como referencia para medir el impacto de la cuantización frente al bf16 original en tareas concretas.
- Docencia y experimentación con llama.cpp: ejemplo práctico de despliegue GGUF con verificación de integridad de archivos y arranque de servidor compatible con la API de OpenAI.
- Generación de borradores de código o texto en entornos aislados: aprovechando la licencia Apache-2.0 y la ausencia de dependencias de red, para tareas de baja criticidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no existe evaluación de calidad asociada a esta republicación y que la pérdida por cuantización Q4_K_M no ha sido medida.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB para el archivo Q4_K_M de 4,68 GB, más overhead de contexto KV (dependiente de la longitud de contexto configurada).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para contexto moderado; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con contexto razonable; en 6 GB puede requerir reducir contexto o usar offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama create` con Modelfile), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SZL-Qwen2.5-7B-Instruct-GGUF | 7,6 B | No disponible | GGUF Q4_K_M | Apache-2.0 | Republicación de un solo archivo, sin evaluación propia |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | No disponible en esta ficha | safetensors (bf16) | Apache-2.0 | Modelo original de Alibaba Qwen |
| lmstudio-community/Qwen2.5-7B-Instruct-GGUF | 7,6 B | No disponible en esta ficha | GGUF (varias cuantizaciones) | Apache-2.0 | Fuente directa de esta republicación; incluye más variantes de cuantización |

La diferencia principal frente a los dos anteriores no es técnica sino de propósito: este repositorio contiene un único archivo Q4_K_M con hash fijado, mientras que el original ofrece pesos bf16 y la versión de lmstudio-community ofrece un conjunto más amplio de cuantizaciones.

## Limitaciones y advertencias

- No es un modelo nuevo: es una copia de Qwen2.5-7B-Instruct; cualquier limitación del modelo base aplica aquí.
- El autor declara explícitamente que no está destinado a despliegue en producción.
- No hay evaluación de calidad ni medición de la pérdida por cuantización Q4_K_M.
- Los metadatos declaran únicamente inglés; el rendimiento en otros idiomas no está garantizado por esta ficha.
- Sesgos conocidos: no documentados en la información disponible; heredados del modelo base.
- Riesgo de alucinación: no cuantificado en esta republicación.
- Longitud de contexto: no especificada en la model card; el ejemplo de arranque usa 8192 tokens, pero no debe asumirse como máximo del modelo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor restringe el uso previsto a investigación y revisión local; conviene revisar la licencia del upstream Qwen para detalles.
- El repositorio incluye enlaces a artefactos internos del "estate" SZL (ledger de recibos, auditorías) que no forman parte del modelo en sí y no deben interpretarse como validación técnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Fuente de la cuantización: https://huggingface.co/lmstudio-community/Qwen2.5-7B-Instruct-GGUF
- Ledger de recibos del autor: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
