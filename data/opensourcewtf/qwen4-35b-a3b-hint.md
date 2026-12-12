# OpensourceWTF/Qwen4-35B-A3B-HINT

## Resumen

Qwen4-35B-A3B-HINT es un pack de cuantización del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen. La publicación corre a cargo de OpensourceWTF, que emplea su propia librería de kernels int8 para GPU y herramientas de cuantización, TurboNAX, para generar el pack. El modelo base es un MoE de aproximadamente 40.580 millones de parámetros totales según los safetensors del repositorio, del que se activan 3.000 millones por token (designación A3B).

El pack combina dos formatos propietarios: HINT4L, un formato de 4 bits con tabla de búsqueda (lookup table) aplicado a los expertos enrutados, y HINT8, un formato de 8 bits con rotación de Hadamard aplicado al tronco (las capas lineales fuera de los expertos). La cuantización de los códigos se seleccionó con GPTQ a partir de las matrices de Hessian del modelo BF16 sobre texto de RedPajama. El objetivo es reducir el peso en disco y el coste de inferencia manteniendo una divergencia baja respecto al modelo original.

La relevancia de este pack es doble: por un lado, demuestra una estrategia de cuantización mixta por tipo de capa (4 bits para expertos, 8 bits para el tronco); por otro, está atado a un ecosistema muy concreto, mlx-serve sobre Apple silicon, con un plugin que explota los aceleradores neuronales (NAX) de los chips Apple M5. El pack ocupa 63,41 GB en disco, de los cuales 40,96 GB corresponden a una tabla n-gram en BF16 que no se ha cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con cabeza MTP (multi-token prediction) |
| Parametros totales | 40.581.572.243 (40,58 mil millones) |
| Parametros activos | 3.000 millones (designación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HINT4L (4 bits con tabla de búsqueda) en expertos enrutados; HINT8 (8 bits con rotación de Hadamard) en el tronco; tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 archivos), con metadatos en `config.json` (bloque `hint4l_quant`) y `hint4l_report.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos por capa y proyecciones `gate_up_proj` y `down_proj` apiladas sobre los expertos. El pack cuantizado conserva 82 bancos de expertos (dos de ellos en la cabeza MTP) y 441 matrices en el tronco (425 en el modelo principal y 16 en la cabeza MTP). La tabla n-gram del embedding por capa de la capa 1 se almacena como 128 tensores BF16 con 20.480 millones de valores, sin cuantizar.

La cuantización HINT8 multiplica cada bloque de 256 pesos por una matriz de Hadamard con signo de 256 puntos y almacena un código int8 por peso más una escala f32 por bloque (`s = max(a/127, 1e-20)`). HINT4L aplica la misma rotación, ajusta las escalas a los pesos en lugar de usar la regla de HINT8 y almacena un código de 4 bits por peso más un selector de 4 bits por cada grupo de 16 pesos que elige una fila de una tabla int8 fija de 16 filas; los kernels de TurboNAX contienen las tablas, por lo que el pack no las almacena. Los códigos GPTQ se calcularon a partir de los Hessianos del modelo BF16 sobre RedPajama. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el pack hereda las capacidades del modelo base Qwen4-35B-A3B, aunque la model card no detalla tareas concretas.
- Cabeza MTP (multi-token prediction): el pack incluye dos bancos de expertos y 16 matrices del tronco en la cabeza MTP, lo que sugiere soporte de decodificación especulativa o predicción multi-token.
- Tabla n-gram de 20.480 millones de valores en el embedding de la capa 1, orientada a la recuperación de patrones léxicos o de secuencias.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple silicon de gama alta: el pack está diseñado para mlx-serve con el plugin `qwen4_hint8`, que ejecuta los productos int8 en los aceleradores neuronales de los chips Apple M5; es adecuado para entornos de desarrollo y prototipado sobre macOS con hardware M5.
- Despliegue de un MoE de 40.000 millones de parámetros con huella reducida: los 63,41 GB en disco (22,45 GB sin la tabla n-gram) permiten alojar el modelo en máquinas con memoria unificada grande, evitando el peso del BF16 completo.
- Evaluación de estrategias de cuantización mixta: sirve como referencia para estudiar el impacto de cuantizar expertos a 4 bits y el tronco a 8 bits, con métricas de KLD y coincidencia top-1 publicadas.
- Investigación sobre formatos con tabla de búsqueda: el formato HINT4L, con selector de 4 bits por grupo de 16 pesos, es un caso práctico para comparar con GPTQ, AWQ o GGUF en términos de calidad y velocidad.
- Generación de texto con recuperación léxica: la tabla n-gram BF16 del embedding de la capa 1 puede emplearse en tareas donde los patrones de secuencia importan, como completado de texto o recuperación de entidades.
- Servicio de inferencia experimental con mlx-serve: el plugin `qwen4_hint8` sirve todos los packs HINT del modelo, lo que facilita probar distintas variantes (HINT4, HINT4L, HINT8) sobre la misma infraestructura.

## Benchmarks y rendimiento

| Metrica | HINT4L (este pack) |
|---|---|
| KLD medio ± error estandar | 0,039183 ± 0,000824 |
| Coincidencia top-1 ± error estandar | 92,21 ± 0,12 % |
| Ratio de perplejidad ± error estandar | 1,000051 ± 0,000710 |
| KLD p99 | 0,4358 |
| KLD maximo | 8,693 |

La medición se realizó sobre el conjunto de test Wikitext-2, preparado como en el código de OPTQ (GPTQ), en 36 ventanas de 8.192 tokens, puntuando 294.876 posiciones sobre el vocabulario completo. La referencia es la release BF16 de Qwen4-35B-A3B ejecutada en oMLX 0.8.5, y el pack se ejecutó en el plugin `qwen4_hint8` en el commit `0ffd0893` con TurboNAX en `13e349fc`. La medición se hizo en un Apple M5 Ultra con 512 GB el 11 de diciembre de 2026. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La velocidad no se midió en este pack; la model card remite a una medición de una build anterior del repositorio que no se detalla.

## Requisitos de hardware

- VRAM/memoria estimada: el pack ocupa 63,41 GB en disco, de los cuales 40,96 GB son la tabla n-gram BF16; sin la tabla, 22,45 GB. La memoria necesaria para inferencia no se detalla en la información disponible.
- GPU recomendadas: Apple M5-family con aceleradores neuronales (NAX), según el plugin `qwen4_hint8`; la medición de calidad se hizo en un Apple M5 Ultra con 512 GB.
- Compatibilidad con GPU consumer: no disponible; el pack está orientado a Apple silicon M5, no a GPU NVIDIA o AMD convencionales.
- Opciones de despliegue: mlx-serve con el plugin de la comunidad `qwen4_hint8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en este pack.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HINT (este pack) | 40,58 mil millones | 3.000 millones | no disponible | Apache 2.0 | safetensors HINT4L/HINT8 |
| Qwen4-35B-A3B (BF16, base) | 40,58 mil millones | 3.000 millones | no disponible | Apache 2.0 | safetensors BF16 |
| Otras variantes HINT del mismo modelo | no disponible | 3.000 millones | no disponible | Apache 2.0 | safetensors HINT |

No se dispone de datos de rendimiento de tareas para comparar con modelos de la misma categoría. La model card menciona que el plugin sirve todos los packs HINT del modelo (HINT4, HINT4L, HINT8), pero no se publican sus métricas en esta información.

## Limitaciones y advertencias

- Dependencia de hardware muy específica: el pack requiere mlx-serve y el plugin `qwen4_hint8` sobre chips Apple M5 con aceleradores neuronales; no es portable a GPU NVIDIA, AMD ni a otros backends.
- La tabla n-gram BF16 de 40,96 GB representa cerca de dos tercios del tamaño del pack y no está cuantizada, lo que limita la reducción de memoria.
- La métrica de calidad (KLD medio 0,0392) incluye rutas int8 en tiempo de ejecución del plugin (indexador de atención y router), por lo que no mide solo los pesos.
- El KLD máximo de 8,693 y el p99 de 0,4358 indican que en algunas posiciones la divergencia respecto al BF16 es alta, con riesgo de degradación en generaciones largas o dominios alejados de Wikitext-2.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0, que permite uso comercial, pero el despliegue práctico está condicionado por el soporte del plugin y del hardware Apple M5.
- El repositorio tiene 62 descargas y 0 likes, con fecha de creación en diciembre de 2026; se trata de una publicación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- mlx-serve: https://github.com/ddalcu/mlx-serve
