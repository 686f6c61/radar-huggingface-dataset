# RockTheBoat/olmicro-810m-OPRD-D32-100

## Resumen
OlMicro 810M · OPRD D32 · step 100 es un modelo experimental de destilación de conocimiento derivado de allenai/olmicro-810m-base, publicado por el usuario RockTheBoat en Hugging Face. Cuenta con 810.354.816 parámetros y un tamaño de repositorio de 1,6 GB en formato safetensors. Se trata de un resultado negativo declarado por el propio autor: tras 100 actualizaciones de AdamW, la NLL en WikiText-2 raw test empeoró de 3,22285 a 10,64726 en 128 ventanas fijas de 512 tokens.

La relevancia actual del modelo no radica en su rendimiento, sino en que documenta un fallo reproducible de un procedimiento de destilación OPRD (Objective-Preserving Representation Distillation, según el acrónimo empleado). El modelo parte de un checkpoint intermedio del alumno (stage1-step0004000) y utiliza un profesor congelado (stage1-step0191000), con la norma final y la LM head congeladas durante el entrenamiento. La model card advierte explícitamente de que el código personalizado debe revisarse antes de habilitar trust_remote_code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer derivado de allenai/olmicro-810m-base; detalles no especificados) |
| Parametros totales | 810.354.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con ventanas de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se bene del checkpoint allenai/olmicro-810m-base y se somete a un procedimiento de destilación OPRD definido por el autor. El alumno parte de stage1-step0004000 y el profesor congelado de stage1-step0191000. El entrenamiento emplea MSE raw sobre 15 bloques de las continuaciones del alumno a prefijos del conjunto de entrenamiento de WikiText-2 (dataset Salesforce/wikitext), con la norma final y la LM head congeladas. Hiperparámetros declarados: batch 64, LR pico 1e-05 y 100 actualizaciones de AdamW.

El resultado declarado es un deterioro severo: la NLL del alumno pasa de 3,22285 a 10,64726 en 128 ventanas fijas de 512 tokens de WikiText-2 raw test, frente a una NLL de 2,82884 para el profesor. El autor no detalla innovaciones adicionales ni composición completa del dataset más allá de WikiText-2. El código de entrenamiento está publicado en el repositorio enlazado (carpeta olmicro).

## Capacidades
- Generación de texto autoregresiva heredada del modelo base OlMicro 810M.
- Evaluación de likelihood (NLL) sobre secuencias fijas de 512 tokens.
- No se documentan capacidades de razonamiento, código, matemáticas, visión o audio en la información disponible.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles.

## Casos de uso
- Reproducción de experimentos de destilación: el modelo sirve como caso control para replicar el procedimiento OPRD incompleto y confirmar el degradado de NLL reportado.
- Estudio de fallos en destilación con capas congeladas: útil para investigar por qué congelar norma final y LM head con MSE en 15 bloques provoca un colapso de la likelihood en apenas 100 pasos.
- Benchmarking de métricas de divergencia: referencia para calibrar reportes de NLL en WikiText-2 raw con ventanas fijas de 512 tokens.
- Auditoría de seguridad de código personalizado: al requerir trust_remote_code, es un caso práctico para validar flujos de revisión de model cards y código embebido antes de ejecutar en entornos aislados.
- Enseñanza y divulgación: ejemplo didáctico de cómo un resultado negativo documentado aporta más información que un checkpoint aparentemente funcionando.
- Tests de regresión en pipelines de entrenamiento: puede integrarse como caso de prueba que debe fallar (NLL superior a 10) para detectar cambios no deseados en el código de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Alumno inicial | Alumno tras 100 pasos | Profesor |
|---|---|---|---|
| WikiText-2 raw test NLL (128 ventanas de 512 tokens) | 3,22285 | 10,64726 | 2,82884 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada en inferencia: aproximadamente 1,6 GB en float32 o bfloat16; el tamaño del repositorio es de 1,6 GB.
- GPU recomendadas: cabe en cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.); también en A100, H100 o T4 para entornos de servidor.
- Despliegue: al ser un modelo de código personalizado (custom_code), requiere trust_remote_code en transformers; no se confirma compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WikiText-2 NLL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/olmicro-810m-OPRD-D32-100 | 810M | no disponible (ventanas de 512) | 10,64726 (raw test) | no disponible | Hugging Face, experimental |
| allenai/olmicro-810m-base | 810M | no disponible | no disponible | no disponible | Hugging Face |
| OlMicro 810M (checkpoint stage1-step0004000) | 810M | no disponible | 3,22285 (raw test) | no disponible | referenciado en la model card |

No se dispone de datos públicos de otros modelos comparables de 810M en esta ficha para una comparación cuantitativa; el único punto de referencia es el propio linaje del modelo.

## Limitaciones y advertencias
- Resultado negativo declarado: la NLL en WikiText-2 raw test se degrada de 3,22285 a 10,64726, lo que invalida el modelo para generación de texto de calidad.
- Licencia no disponible: no se especifica si se permite uso comercial; asumir con cautela.
- El modelo requiere trust_remote_code por utilizar custom_code; el autor recomienda revisar el código personalizado antes de habilitarlo.
- Idiomas soportados no disponibles; el entrenamiento se limita a WikiText-2 en inglés.
- No hay evaluación de sesgos, alucinación, seguridad ni capacidades más allá de la penalización de likelihood.
- El modelo está etiquetado como experimental y acumula 0 descargas y 0 likes en el momento de la ficha; no debe desplegarse en producción.
- Contexto máximo no documentado; la evaluación se realizó con ventanas de 512 tokens, por lo que no hay garantía de funcionamiento en longitudes mayores.

## Enlaces
- Hugging Face: https://huggingface.co/RockTheBoat/olmicro-810m-OPRD-D32-100
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/main/olmicro
- Modelo base: https://huggingface.co/allenai/olmicro-810m-base
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
