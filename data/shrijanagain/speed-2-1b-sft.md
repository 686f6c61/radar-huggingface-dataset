# Shrijanagain/Speed-2-1B-SFT

## Resumen

Speed-2-1B-SFT es un ajuste fino supervisado (SFT) del modelo base SPEED2-V0-0B7-CPT-SFT-fp8cpt, un transformer de tipo mezcla de expertos (MoE) de aproximadamente 1B de parametros (0.7B en el checkpoint publicado) desarrollado por el usuario Shrijanagain. El modelo se ha entrenado sobre el dataset propio SPEED-2-COOKER mediante LoRA con rango 16 y alpha 32 aplicado a las capas de atencion, y posteriormente se han fusionado los pesos en fp16, de modo que el repositorio contiene pesos completos y no requiere cargar el adaptador por separado.

El entrenamiento cubre 29.000 pasos con 961,5 millones de tokens supervisados y 464.000 ejemplos vistos, con una longitud de secuencia de 4096 tokens, micro batch de 1 y acumulacion de gradientes de 16, lo que equivale a un batch efectivo de 16 secuencias. La perdida de validacion final es 3,8053 y la perplejidad de validacion 44,94, valores que indican un ajuste todavia imperfecto y que conviene interpretar con cautela en produccion.

La relevancia del modelo reside en su caracter experimental: es un MoE de escala reducida, con licencia Apache 2.0 y pesos en safetensors, pensado para explorar tecnicas de entrenamiento eficiente (LoRA, fp8 en el checkpoint base) en un rango de parametros que cabe en hardware de consumo. No obstante, la informacion publica es muy escasa: no se documentan idiomas, benchmarks ni detalles de la composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tags del autor; detalles de capas no disponibles |
| Parametros totales | 746.280.448 (pesos safetensors publicados); el autor describe el modelo base como "0B7" (~0.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (longitud de secuencia usada en el SFT; no se especifica contexto nativo maximo) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16 fusionado; el checkpoint base usa fp8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados en fp16, sin adaptador necesario) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint SPEED2-V0-0B7-CPT-SFT-fp8cpt, descrito por el autor como un MoE personalizado de aproximadamente 0,7B de parametros, preentrenado de forma continua (CPT) con 999,4 millones de tokens. Sobre esa base se aplico un SFT con LoRA de rango 16 y alpha 32 sobre las capas de atencion, con una tasa de aprendizaje de 2e-4, plantilla de chat basada en etiquetas y 29.000 pasos de entrenamiento. Los pesos resultantes se fusionaron en fp16.

El volumen de datos supervisados es notable para el tamano del modelo: 961,5 millones de tokens supervisados repartidos en 464.000 ejemplos, lo que sugiere un dataset de instrucciones amplio y posiblemente sintetico o mixto (SPEED-2-COOKER). No se documenta si hubo RLHF, DPO ni tecnicas de decodificacion especulativa. La perdida de validacion de 3,8053 y la perplejidad de 44,94 son relativamente altas para un SFT, lo que apunta a un ajuste incompleto o a un dataset muy heterogeneo.

## Capacidades

- Generacion de texto autoregresiva con un contexto de hasta 4096 tokens.
- Ajuste a formato de instrucciones mediante plantilla de etiquetas (template: tags).
- Entrenamiento con LoRA sobre atencion, lo que sugiere capacidad de seguir instrucciones conversacionales, aunque no se documenta su calidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Naturaleza MoE: en teoria permite activar solo una parte de los expertos por token, aunque no se publican detalles de routing ni de parametros activos.

## Casos de uso

- Experimentacion academica con arquitecturas MoE de escala reducida: el modelo sirve como banco de pruebas para estudiar routing de expertos y eficiencia de inferencia en un rango de 0,7B de parametros, con pesos abiertos y licencia permisiva.
- Fine-tuning adicional sobre dominios concretos: al ser un SFT con licencia Apache 2.0 y pesos en safetensors, se puede reajustar con LoRA o QLoRA para tareas especificas (clasificacion, extraccion, resumen) sin restricciones comerciales.
- Generacion de texto en prototipos y demos: su tamano permite desplegarlo en una unica GPU de consumo para validar pipelines de inferencia antes de escalar a modelos mayores.
- Evaluacion de tecnicas de cuantizacion: al ser un MoE pequeno, es util para medir el impacto de cuantizar expertos y capas de atencion en calidad y latencia.
- Educacion y formacion: sirve para ilustrar el ciclo completo CPT + SFT + LoRA + fusion de pesos en un caso real y reproducible.
- Investigacion sobre calidad de datos de SFT: con 961,5M de tokens supervisados y una perplejidad de validacion de 44,94, permite analizar como afecta la composicion del dataset al ajuste en modelos pequenos.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas que requieran fiabilidad alta, dada la ausencia de benchmarks y la perdida de validacion reportada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la perdida de validacion (3,8053) y la perplejidad de validacion (44,94) al final del SFT.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,5 GB solo para pesos (746M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB para contexto de 4096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,8-1 GB para pesos; en 4 bits, unos 0,4-0,5 GB, mas activaciones.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6-8 GB de VRAM.
- Opciones de despliegue: transformers con safetensors; llama.cpp y Ollama requeririan conversion a GGUF (no se proporciona en el repo); vLLM y TGI son viables si se soporta la arquitectura MoE personalizada, lo cual no esta confirmado.
- Latencia y throughput estimados: no disponibles. Al ser un MoE de 0,7B, el throughput deberia ser alto en GPU consumer, pero la falta de datos de parametros activos impide estimarlo con rigor.
- Nota: el repositorio ocupa 541,9 GB, muy por encima de lo esperado para 746M parametros, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento; conviene revisar los archivos antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Speed-2-1B-SFT | 746M (MoE, activos no disponibles) | 4096 (entrenamiento) | Apache 2.0 | Hugging Face | Sin benchmarks publicados; perplejidad de validacion 44,94 |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face | Densificado, benchmarks publicados, multilingue |
| SmolLM2-1.7B | 1.700M | 8.192 | Apache 2.0 | Hugging Face | Densificado, benchmarks publicados, orientado a instrucciones |
| TinyLlama-1.1B | 1.100M | 2.048 | Apache 2.0 | Hugging Face | Densificado, ampliamente evaluado |

La comparacion es orientativa: Speed-2-1B-SFT no publica resultados que permitan situarlo frente a estos modelos en MMLU, HumanEval o GSM8K, y su naturaleza MoE con routing no documentado dificulta la comparacion directa.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia de calidad en tareas estandar, lo que desaconseja su uso en produccion sin evaluacion propia.
- Perplejidad de validacion alta (44,94) y perdida de validacion de 3,8053: indican un ajuste imperfecto y riesgo elevado de respuestas incoherentes o alucinaciones.
- Idiomas no declarados: no se puede asumir soporte multilingue ni siquiera un buen rendimiento en ingles.
- Dataset de SFT no documentado (SPEED-2-COOKER): se desconoce su composicion, procedencia y posibles sesgos, lo que impide evaluar riesgos de sesgo de genero, raza o ideologia.
- Arquitectura MoE personalizada con codigo propio (tag custom_code): puede requerir `trust_remote_code=True` y no estar soportada por herramientas estandar como vLLM, TGI o llama.cpp sin adaptaciones.
- Repositorio de 541,9 GB: el proceso de descarga puede ser costoso en almacenamiento y ancho de banda; verificar que archivos se necesitan realmente.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad sobre el comportamiento del modelo y sobre el cumplimiento de las licencias de los datos de entrenamiento, que no se detallan.
- Sin informacion sobre seguridad, alineamiento o filtros de contenido: no hay garantias frente a generacion de contenido nocivo.
- Fecha de creacion futura (2026-11-18) en los metadatos: conviene verificar la autenticidad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shrijanagain/Speed-2-1B-SFT
- Modelo base: https://huggingface.co/Shrijanagain/SPEED2-V0-0B7-CPT-SFT-fp8cpt
- Dataset de SFT (referenciado por el autor): https://huggingface.co/Shrijanagain/SPEED-2-COOKER
- Perfil del autor: https://huggingface.co/Shrijanagain
