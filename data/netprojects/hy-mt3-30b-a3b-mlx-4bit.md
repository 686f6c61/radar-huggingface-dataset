# netprojects/Hy-MT3-30B-A3B-MLX-4bit

## Resumen
Hy-MT3-30B-A3B-MLX-4bit es una conversión cuantizada a 4 bits del modelo de traducción multilingüe tencent/Hy-MT3-30B-A3B (revisión `08ae9ac`), publicada por el usuario netprojects para su ejecución en Apple Silicon mediante la librería MLX. El modelo original, de arquitectura de mezcla de expertos (30B parámetros totales y unos 3B activos por token, con 128 expertos), está especializado en traducción entre aproximadamente 100 idiomas y dialectos, e incluye las 33 lenguas de Hy-MT2, cinco lenguas minoritarias y dialectos chinos y 64 idiomas añadidos como griego, rumano, húngaro, nórdicos y bálticos.

El problema que resuelve esta build es la ejecución local del modelo en equipos Mac con memoria limitada: la cuantización affine de 4 bits con grupo 64 reduce el peso a 16,9 GB, lo que permite cargarlo en máquinas con 32 GB de memoria unificada o más. En la tabla comparativa del autor, esta build reproduce el mismo siguiente token que la versión bf16 en el 97,1 % de los casos y obtiene 10/10 en una prueba rápida de traducción.

El autor advierte de que esta build está superada por Hy-MT3-30B-A3B-LayerFit-MLX-4bit, del mismo tamaño y con un error KL un 38 % menor que el 4 bits simple, por lo que esta versión se mantiene en línea únicamente para configuraciones existentes.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (`hy_v3`): 128 expertos, un experto compartido, primera capa densa, router sigmoide con sesgo de puntuación por experto y RMSNorm q/k por cabeza |
| Parametros totales | 30B (según el nombre del modelo y la model card; recuento de parámetros no verificado) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible como dato oficial; la model card recomienda entradas de hasta unos 8K tokens y hasta 4.096 tokens nuevos de salida |
| Tipos de cuantizacion | 4 bits affine con grupo de 64; los pesos del router permanecen en float32 sin cuantizar |
| Idiomas soportados | Aproximadamente 100 idiomas y dialectos (33 de Hy-MT2, cinco lenguas minoritarias y dialectos chinos, 64 nuevos como griego, rumano, húngaro, nórdicos y bálticos) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors, con implementación propia en `hy_v3.py` |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 128 expertos, un experto compartido y la primera capa densa, lo que queda un total de 30B parámetros con unos 3B activos por token. La implementación MLX incluida (`hy_v3.py`) reproduce las particularidades de la arquitectura `hy_v3`: RMSNorm q/k por cabeza, router sigmoide con sesgo de puntuación de experto y el experto compartido. La implementación se validó frente a la referencia `HYV3` de Hugging Face Transformers sobre un modelo pequeño aleatorio, con una diferencia relativa máxima de 3e-7 y decodificación con caché idéntica a una pasada completa.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo original. Según Tencent, frente a Hy-MT2 sobre datos del mundo real, Hy-MT3 reduce las mistraducciones un 43 %, las omisiones o adiciones un 74 % y los errores de seguimiento de instrucciones un 40 %. La cuantización de esta build fue realizada con mlx-lm (affine, grupo 64) y no aplica reentrenamiento.

## Capacidades
- Traducción multilingüe entre aproximadamente 100 idiomas y dialectos, incluidos griego, rumano, húngaro y las lenguas nórdicas y bálticas.
- Traducción de lenguas minoritarias y dialectos chinos.
- Seguimiento de instrucciones de traducción: estilo requerido, preferencias personales, listas de terminología («`term` translates to `translation`») y traducción preservando delimitadores.
- Traducción de datos estructurados (JSON, XML) manteniendo la estructura.
- Modo no-thinking: Tencent afirma que Hy-MT3-30B-A3B obtiene los mejores resultados globales de todos los modelos evaluados en modo sin razonamiento explícito.
- Plantillas de prompt de chat (apply_chat_template), sin prompt de sistema por defecto.
- No se detallan en la información disponible capacidades de tool calling, agentes, visión o audio.

## Casos de uso
- Traducción local en Mac: el modelo se ejecuta con mlx-lm en Apple Silicon (por ejemplo, un MacBook Pro M5 Max de 128 GB), ideal para quien necesita traducir documentos sin enviar datos a servicios en la nube.
- Traducción de documentación técnica: usando las plantillas de terminología del modelo, se puede fijar cómo debe traducirse cada término especializado y mantener la coherencia en manuales y guías.
- Localización de ficheros JSON y XML: la capacidad de preservar delimitadores permite traducir cadenas de recursos de interfaz sin romper la estructura del fichero.
- Servicio de traducción con API compatible con OpenAI: `mlx_lm.server` expone un endpoint local en el puerto 8000 que puede integrarse en una aplicación existente sin reescribir el cliente.
- Traducción de correo y comunicación corporativa: con entradas de hasta unos 8K tokens y salidas de hasta 4.096 tokens, cubre hilos de conversación o informes de longitud media.
- Traducción a lenguas de baja cobertura: los 64 idiomas añadidos en Hy-MT3 (nórdicos, bálticos, griego, rumano, húngaro) permiten tratar contenidos que los traductores automáticos genéricos suelen cubrir peor.
- Traducción de textos con estilo controlado: la model card indica que los prompts de estilo requerido y preferencias personales funcionan sin cambios con estas builds, útil para contenidos de marketing o correspondencia formal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta comprobaciones de fidelidad de la conversión:

| Build | Tamano | Mismo siguiente token que bf16 | Prueba rápida de traducción | Memoria de Mac sugerida |
|---|---|---|---|---|
| Hy-MT3-30B-A3B-MLX-6bit (recomendada) | 24,4 GB | 100,0 % | 10/10 | 48 GB o más |
| Hy-MT3-30B-A3B-MLX-8bit | 32,0 GB | 100,0 % | 10/10 | 48 GB o más |
| Hy-MT3-30B-A3B-MLX-4bit (esta build) | 16,9 GB | 97,1 % | 10/10 | 32 GB o más |

La prueba de acuerdo con bf16 consistió en traducir 10 prompts (decodificación greedy, hasta 128 tokens) hacia griego, chino y otros idiomas sobre un MacBook Pro M5 Max de 128 GB con mlx-lm 0.32.2.

## Requisitos de hardware
- Memoria: 16,9 GB de pesos; el autor sugiere 32 GB de memoria unificada en Mac o más, y recomienda que la descarga no supere el 60 % de la memoria del equipo para dejar margen a macOS y prompts largos.
- Equipos Apple Silicon: Mac de 32 GB para esta build 4-bit; 48 GB para la 6-bit recomendada; 64 GB o más para la 8-bit.
- GPU NVIDIA: no se documenta soporte; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm (>= 0.32.2) con `--trust-remote-code` o `trust_remote_code=True`, y servidor compatible con OpenAI mediante `mlx_lm.server`.
- Parámetros de muestreo recomendados por Tencent: temperatura 0,7, top_p 1,0, top_k desactivado, penalización de repetición 1,0, hasta 4.096 tokens nuevos e entradas de hasta unos 8K tokens.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Cuantización/Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-MLX-4bit (este) | 30B totales, ~3B activos | No disponible oficial; uso recomendado ~8K entrada | 4-bit affine, MLX | Apache-2.0 | 97,1 % de acuerdo con bf16; sustituida por la build LayerFit |
| Hy-MT3-30B-A3B-LayerFit-MLX-4bit | 30B totales, ~3B activos | No disponible | 4-bit, MLX | Apache-2.0 | Mismo tamaño, error KL un 38 % menor según el autor |
| Hy-MT3-30B-A3B-MLX-6bit | 30B totales, ~3B activos | No disponible | 6-bit, MLX | Apache-2.0 | 24,4 GB, 100 % de acuerdo con bf16, recomendada para 48 GB o más |
| Hy-MT3-7B | 7B | No disponible | 4/6/8-bit MLX | Apache-2.0 | Alternativa para Mac de 8 a 16 GB (4,2-8,0 GB) |
| Hy-MT3-1.8B | 1,8B | No disponible | 4/8-bit MLX | Apache-2.0 | Alternativa para Mac de 8 GB (1,0-1,9 GB) |

## Limitaciones y advertencias
- Build superada: el autor indica que Hy-MT3-30B-A3B-LayerFit-MLX-4bit es mejor con el mismo tamaño y recomienda usar esta build solo por compatibilidad con configuraciones existentes.
- Fidelidad menor que 6 y 8 bits: el acuerdo de siguiente token con bf16 baja al 97,1 %, frente al 100 % de las builds de 6 y 8 bits.
- Implementación de arquitectura propia: `hy_v3.py` está escrita por NetProjects y requiere `--trust-remote-code`; conviene revisar el código antes de ejecutarlo en producción.
- Contexto: no hay longitud de contexto oficial publicada; la recomendación de hasta ~8K tokens de entrada y 4.096 de salida limita documentos muy largos.
- Riesgo de alucinación: no se aportan datos específicos; como todo modelo de traducción, puede omitir o añadir contenido, aunque Tencent reporta un 74 % menos de omisiones y adiciones frente a Hy-MT2.
- Sesgos: no disponible.
- Uso comercial: la licencia Apache-2.0 lo permite; debe verificarse igualmente la licencia y condiciones del modelo base tencent/Hy-MT3-30B-A3B.
- Hardware: solo Apple Silicon con la librería MLX; no es directamente utilizable en GPU NVIDIA sin conversión adicional.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Build sucesora: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Hy-MT3-7B (4-bit): https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Hy-MT3-7B (6-bit): https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Hy-MT3-7B (8-bit): https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Hy-MT3-1.8B (4-bit): https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Hy-MT3-1.8B (8-bit): https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Perfil del autor: https://huggingface.co/netprojects
- Informe técnico citado: arXiv 2611.27673
