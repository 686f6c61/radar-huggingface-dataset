# thu-pacman/Puro-2B-Dolma3-Baseline

## Resumen

Puro-2B-Dolma3-Baseline es un modelo de lenguaje autoregresivo de tipo base desarrollado por el grupo thu-pacman (Universidad de Tsinghua), con 2.031.739.904 parametros y una ventana de contexto de 4.096 tokens. Se construye mediante entrenamiento continuado sobre Puro-2B-Base, empleando aproximadamente 116.530 millones de tokens de entrada del corpus Dolma3/Dolmino (allenai/dolma3_dolmino_mix-100B-1125). Su proposito no es el uso comercial directo, sino servir como control experimental emparejado para estudiar el calculo de retroalimentacion (feedback computation) frente a su modelo hermano Puro-2B-Dolma3-FBT.

La relevancia del modelo es metodologica: comparte inicializacion, corpus y calendario de optimizacion con la variante FBT, lo que permite aislar el efecto de la maquinaria de feedback en las evaluaciones. No ha recibido ajuste por instrucciones ni dispone de plantilla de chat, por lo que debe utilizarse con prompts de completado en crudo. La licencia Apache 2.0 facilita su reutilizacion y su inspeccion en investigacion.

Arquitectonicamente es un transformer decoder-only de 28 capas, con dimension oculta de 2.048, dimension feed-forward de 6.144, 16 cabezas de atencion y 8 cabezas clave-valor (GQA), y un vocabulario de 151.936 tokens. Los pesos se distribuyen en BF16 y el repositorio ocupa 4,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo (Qwen3) |
| Parametros totales | 2.031.739.904 (2.03B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | BF16 en los pesos originales; no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

Especificaciones adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Capas del decoder | 28 |
| Dimension oculta / feed-forward | 2.048 / 6.144 |
| Cabezas de atencion / clave-valor | 16 / 8 |
| Tamano de vocabulario | 151.936 |
| Precision de pesos | BF16 |
| Tokens de entrenamiento continuado | 116,53B |
| Pasos de entrenamiento | 13.892 |
| Longitud de secuencia en entrenamiento | 4.096 tokens |
| Tamano de batch global | 2.048 secuencias |
| Modelo base | thu-pacman/Puro-2B-Base |
| Dataset de entrenamiento | allenai/dolma3_dolmino_mix-100B-1125 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3, con 28 capas y atencion de tipo grouped-query (16 cabezas de consulta y 8 de clave-valor), lo que reduce el coste de memoria de la cache KV durante la inferencia. La dimension oculta es de 2.048 y la feed-forward de 6.144, con un vocabulario de 151.936 entradas. Los pesos se almacenan en BF16.

El entrenamiento consiste en un preentrenamiento continuado sobre Puro-2B-Base durante 13.892 pasos, con secuencias de 4.096 tokens y un batch global de 2.048 secuencias, sumando aproximadamente 116,53B tokens de entrada del corpus Dolma3/Dolmino (coincidente con el ingrediente 1 del dataset referenciado; la revision exacta del dataset upstream no quedo registrada). La validacion emplea 1.536 secuencias empaquetadas fijas procedentes de un shard retenido independiente. No se documenta RLHF, DPO ni ajuste por instrucciones; es un modelo puramente base. La innovacion experimental del par Baseline/FBT es la comparacion controlada del calculo de feedback con identico presupuesto de datos, aunque el entrenamiento de feedback consume computo adicional.

## Capacidades

- Generacion de texto autoregresiva mediante completado en crudo, sin plantilla de chat.
- Razonamiento basico y respuesta a preguntas de opcion multiple (MMLU, ARC, BoolQ, CommonsenseQA).
- Razonamiento aritmetico y matematico de nivel escolar y preuniversitario (GSM8K, MATH).
- Generacion de codigo en Python (HumanEval, MBPP).
- Razonamiento de sentido comun y fisico (HellaSwag, PIQA, SocialIQA, WinoGrande).
- Razonamiento multi-paso de tipo BBH.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Control experimental en investigacion sobre feedback computation: sirve como referencia emparejada frente a Puro-2B-Dolma3-FBT para medir el efecto aislado de la maquinaria de feedback con identica inicializacion, corpus y calendario.
- Evaluacion de tecnicas de preentrenamiento continuado: al estar entrenado sobre Dolma3/Dolmino con un presupuesto de tokens documentado (116,53B), permite reproducir y comparar recetas de entrenamiento a escala 2B.
- Generacion de texto en crudo para tareas de completado: adecuado para experimentos de continuacion de texto, resumen extractivo o generacion de borradores donde no se requiere seguir instrucciones.
- Investigacion en eficiencia de inferencia: su configuracion GQA (16/8 cabezas) y sus 2B parametros lo hacen util para estudiar latencia y memoria de cache KV en GPUs de consumo.
- Punto de partida para ajuste fino supervisado: al ser un modelo base con licencia Apache 2.0, puede servir de inicializacion para SFT o DPO en dominios concretos.
- Evaluacion comparativa de decodificacion: la model card documenta diferencias entre rutas de decodificacion (K2 frente a Fused) en tareas de generacion, lo que lo hace util para estudiar el impacto del esquema de decoding.
- Docencia y prototipado: su tamano (4,1 GB en BF16) permite desplegarlo en una unica GPU de consumo para practicas de evaluacion de modelos base.

## Benchmarks y rendimiento

Resultados de la evaluacion primaria en FP16 (porcentajes, dos decimales; media calculada sobre puntuaciones sin redondear). Se comparan Baseline, FBT K2 y FBT Fused:

| Benchmark | Baseline | FBT K2 | FBT Fused |
|---|---:|---:|---:|
| GSM8K | 70,81 | 70,58 | 71,27 |
| MATH | 33,90 | 34,04 | 34,10 |
| MBPP | 53,31 | 54,47 | 53,31 |
| HumanEval | 28,05 | 21,34 | 20,73 |
| MMLU | 55,22 | 56,81 | 56,81 |
| MMLU-Pro | 24,14 | 26,08 | 26,11 |
| ARC-C | 70,17 | 75,25 | 75,25 |
| ARC-E | 81,31 | 84,66 | 84,66 |
| BoolQ | 77,55 | 80,09 | 80,09 |
| CommonsenseQA | 64,46 | 68,47 | 68,47 |
| HellaSwag | 59,67 | 63,09 | 63,09 |
| PIQA | 75,79 | 76,88 | 76,88 |
| SocialIQA | 63,51 | 68,88 | 68,88 |
| WinoGrande | 61,96 | 63,14 | 63,14 |
| BBH | 42,47 | 42,27 | 42,85 |
| Media (15 tareas) | 57,49 | 59,07 | 59,04 |

En la evaluacion suplementaria de HumanEval sin vallas de codigo (tres ejemplos), los resultados son 34,76 / 35,98 / 36,59 para Baseline / K2 / Fused. Las medias solo de generacion son 42,11 / 41,46 / 41,39.

Evaluacion adicional en BF16 (protocolo distinto; Fused no medido):

| Benchmark | Baseline | FBT K2 |
|---|---:|---:|
| GSM8K | 69,90 | 72,40 |
| MATH | 33,10 | 33,56 |
| MBPP | 49,03 | 51,75 |
| HumanEval | 30,49 | 32,32 |
| MMLU | 52,59 | 54,71 |
| MMLU-Pro | 20,79 | 22,54 |
| ARC-C | 69,88 | 74,06 |
| ARC-E | 84,09 | 87,42 |
| BoolQ | 75,81 | 79,97 |
| CommonsenseQA | 66,34 | 68,06 |
| HellaSwag | 60,86 | 62,62 |
| PIQA | 76,82 | 77,31 |
| SocialIQA | 62,85 | 68,58 |
| WinoGrande | 56,27 | 54,85 |
| BBH | 32,54 | 24,27 |
| Media (15 tareas) | 56,09 | 57,63 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB en BF16 solo para pesos; con cache KV y activaciones para 4.096 tokens, el consumo practico ronda 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en BF16 (RTX 3070/4060 Ti o superiores); A100 y H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes.
- Opciones de despliegue: Hugging Face Transformers (probado con 4.57.1 y PyTorch 2.9.1 con CUDA 13.0, atencion SDPA); compatible con text-generation-inference y endpoints segun los tags del repositorio. No se documentan variantes GGUF ni soporte explicito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada. La comparacion mas directa disponible es interna, con los modelos del mismo autor:

| Modelo | Parametros | Contexto | Media FP16 (15 tareas) | Licencia |
|---|---:|---:|---:|---|
| Puro-2B-Dolma3-Baseline | 2,03B | 4.096 | 57,49 | Apache 2.0 |
| Puro-2B-Dolma3-FBT (K2) | 2,03B | 4.096 | 59,07 | Apache 2.0 |
| Puro-2B-Dolma3-FBT (Fused) | 2,03B | 4.096 | 59,04 | Apache 2.0 |

Comparativa con modelos de otras familias (Qwen, Llama, Gemma de tamano similar): no disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene conversaciones; requiere prompts de completado en crudo.
- Sin plantilla de chat: no debe usarse con formatos conversacionales esperados por modelos instruct.
- Ventana de contexto limitada a 4.096 tokens; prompts y completados deben mantenerse dentro de ese limite.
- Riesgo de alucinacion inherente a un modelo base de 2B sin alineamiento.
- Sesgos potenciales heredados del corpus Dolma3/Dolmino; no se documenta auditoria de sesgos.
- Idiomas soportados no declarados; el rendimiento fuera del ingles no esta garantizado.
- Rendimiento modesto en generacion de codigo (HumanEval 28,05 en el protocolo primario) y en matematicas (MATH 33,90); no apto para tareas de alta exigencia sin ajuste adicional.
- El modelo esta pensado como control experimental; su uso en produccion no es el objetivo declarado por el autor.
- La revision exacta del dataset upstream no quedo registrada, lo que limita la reproducibilidad exacta del entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin alineamiento, cualquier despliegue comercial requiere evaluacion y posible ajuste previos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thu-pacman/Puro-2B-Dolma3-Baseline
- Modelo base: https://huggingface.co/thu-pacman/Puro-2B-Base
- Modelo companero (FBT): https://huggingface.co/thu-pacman/Puro-2B-Dolma3-FBT
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1125
