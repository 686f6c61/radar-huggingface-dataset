# trinadin/DeepSeek-V4.1-Flash-TP3-3x-DGX-Spark

## Resumen

Este repositorio no contiene pesos de un modelo, sino una receta de despliegue (`serving-recipe`) para servir el checkpoint MoonMath 1214 (derivado de DeepSeek-V4.1-Flash-1214-uncensored) sobre tres nodos NVIDIA DGX Spark GB10 con paralelismo tensorial de grado 3 (TP=3). La publica el usuario `trinadin` bajo licencia MIT y su objetivo es habilitar una ventana de contexto de 1.048.576 tokens con 64 secuencias concurrentes sobre hardware de serie, sin modificaciones de kernel, driver, swap, THP ni MOK.

La capa de configuración se apoya en una revisión fijada de un fork denominado spark-ds41f (release 1221 más cinco backports al motor), que incluye un build propio de vLLM 0.35 con 44 parches ligeros, kernels en TileLang y una pila de serving. El repositorio aporta la configuración de sitio, una pequeña capa de gestión de memoria dentro del contenedor, una "válvula" de página-caché y el registro de validación empírica de cada versión.

La relevancia actual radica en que documenta con medidas reales cómo llevar un modelo de contexto extremo a tres equipos de escritorio con memoria unificada, incluyendo políticas de admisión de peticiones (backfill y *aged-head relief*), contabilidad de reservas retenidas y umbrales de memoria libre (`MemAvailable`) calibrados frente a la línea de guarda de 1 GiB del host. El tamaño del repositorio es de 0.0 GB, por lo que no aloja artefactos de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion del repositorio (checkpoint base MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored; receta vLLM con TP=3 sobre 3x DGX Spark GB10) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M), con 64 secuencias concurrentes |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica: el repositorio no contiene pesos (receta de serving; libreria vLLM) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre número de capas, tipo de atención, composición del dataset, tokens de entrenamiento ni si hubo RLHF o DPO. Lo que sí documenta es la arquitectura del sistema de serving: un motor vLLM 0.35 con 44 parches, kernels TileLang, paralelismo tensorial de grado 3 repartido entre tres GB10, y una capa en contenedor que contabiliza y libera reservas de memoria.

Las innovaciones técnicas descritas son de gestión de admisión y memoria, no de modelado. En la versión 2.19.0 se introduce un libro de retención FIFO que conserva el 10 % de la reserva de una petición finalizada (tope de 32 MiB) hasta que un *trim* libera al menos 32 MiB atribuidos o pasan 60 s de recuperación en reposo; la condición de admisión pasa a ser `MemAvailable >= 1400 + reservas activas + reserva retenida + reserva entrante`. En la 2.20.0 se añade admisión *work-conserving* con backfill: la cola ya no exige que la cabeza encaje para admitir peticiones posteriores, sino que admite la espera más antigua cuya reserva encaje; un cabeza que no encaja más de 300 s y con nada activo recibe prioridad con un suelo 100 MiB más bajo (1300 MiB, unos 276 MiB por encima de la línea de guarda de 1 GiB del host). El backfill viene desactivado por defecto; esta receta lo habilita junto con un alivio de 100 MiB/300 s.

## Capacidades

- Servicio de inferencia de texto con contexto de 1.048.576 tokens: la validación reporta decodificación de aproximadamente 75–80 tok/s a 1M de contexto tras unos 157–159 s, y prefill de 8,5K–8,0K tok/s entre 64K y 940K tokens.
- Concurrencia alta: 64 secuencias simultáneas con rendimiento de unos 975–979 tok/s (mediana en nueve repeticiones de 999–1008 tok/s en c64), frente a 65 tok/s en c1.
- Paralelismo tensorial de grado 3 (TP=3) repartido en tres nodos DGX Spark GB10 sobre hardware de serie (páginas de 4 KiB, kernel y driver estándar, sin swap ni THP).
- Gestión de admisión con contabilidad de reservas por petición, libro de retención acotado a 32 MiB, política de backfill y alivio de cabeza envejecida.
- Capacidad de sostener chats muy largos en condiciones de memoria baja: tras una prueba de 410K tokens por chat con base de 2,43 GiB se devolvieron 9 de 9 conversaciones sin tiempos de espera agotados.
- El repositorio no declara capacidades del modelo base sobre razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; no disponible.

## Casos de uso

- Despliegue de contexto de un millón de tokens sobre hardware de escritorio: la receta permite servir el checkpoint 1214 completo en tres DGX Spark GB10 sin modificar el host, útil para equipos que quieren evaluar contexto largo sin clústeres de GPU de centro de datos.
- Procesado de documentos extensos en una sola pasada: los resultados medidos (prefill de 8,0K tok/s a 940K y decodificación de unos 80 tok/s a 1M tras 159 s) indican que es viable ingerir contratos, expedientes o libros completos sin troceado, aunque con latencias de primer token elevadas.
- Atención al cliente o asistentes multi-turno con 64 sesiones concurrentes: el perfil c64 (unos 979 tok/s agregados y 64 secuencias simultáneas) cuadra con cargas de chat en las que el coste por petición debe repartirse entre usuarios activos.
- Entorno de laboratorio para reproducir políticas de admisión: el repositorio expone contadores de backfill y alivio, el libro de retención (charged = retained + retired + evicted) y el umbral `MemAvailable`, lo que permite experiments controlados con peticiones de tamaños mixtos.
- Investigación sobre modelos sin censura derivados: el checkpoint base es `MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored`, por lo que la receta sirve para evaluar comportamiento de modelos sin filtros en contexto largo, siempre que se apliquen las políticas legales y de contenido pertinentes.
- Pruebas de resistencia de larga duración: la model card documenta un *soak* de seis oleadas con 24 de 24 peticiones completadas, memoria mínima de 1,89 GiB y cero tiempos de espera agotados, modelo de pruebas válido para validar sistemas antes de producción.
- Planificación de capacidad: los datos de la versión 2.19.0 y 2.20.0 (suelo de 1400 MiB, 376 MiB sobre la línea de muerte de 1 GiB; retención máxima de 32 MiB) sirven para dimensionar solicitudes máximas y concurrencia en despliegues similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. Las únicas cifras son medidas de rendimiento del sistema de serving:

| Metrica | v2.19.0 | v2.20.0 |
|---|---|---|
| Rondas concurrentes c1/c8/c16/c32/c48/c64 (tok/s) | 65 / 225 / 411 / 529 / 649 / 791 | 65 / 224 / 412 / 529 / 642 / 820 |
| c64 media de nueve repeticiones | 975 tok/s (mediana ~1008) | ~979 tok/s (mediana ~999) |
| Prefill | ~8,5K tok/s a 64K; ~8,0K a 940K | ~7,7K–8,3K tok/s |
| Decodificacion a 1M de contexto | ~75 tok/s tras ~157 s | ~80 tok/s tras ~159 s |
| Suelo de `MemAvailable` en tarjeta | ~1,66 GiB | ~1,79 GiB |
| Soak de seis oleadas | 24/24, minimo ~1,94 GiB, cero timeouts | 24/24, minimo ~1,89 GiB, cero timeouts |
| Retencion maxima | <=32 MiB | <=32 MiB |
| Prueba posterior a bajo uso base (410K/chats) | no disponible | 9/9, retencion maxima ~197 s, minimo de sampler ~1,54 GiB |

## Requisitos de hardware

- VRAM: no disponible; el sistema utiliza memoria unificada de tres GB10 con un suelo operativo de `MemAvailable` de 1400 MiB y una línea de guarda del host de 1 GiB.
- GPU: exactamente tres nodos NVIDIA DGX Spark GB10 con paralelismo tensorial de grado 3 (TP=3). No es un despliegue pensado para una sola tarjeta.
- GPU de consumo: el hardware DGX Spark no es una GPU de escritorio convencional, aunque sí es equipamiento compacto de sobremesa; no se documenta compatibilidad con A100, H100, RTX 4090 ni similares.
- Modificaciones del host: ninguna. Funciona con páginas de 4 KiB de serie, kernel y driver estándar, sin swap, THP ni cambios de MOK.
- Despliegue: vLLM 0.35 con 44 parches, kernels TileLang, una capa de memoria dentro del contenedor y la válvula de página-caché provista por la receta. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 65 tok/s por secuencia en c1, ~979 tok/s agregados en c64, prefill de 7,7K–8,5K tok/s, y entre 75 y 80 tok/s de decodificación a 1M de contexto tras ~159 s.
- Memoria: la retención de reservas está limitada a 32 MiB; en el soak de seis oleadas el mínimo observado fue de ~1,89 GiB y en la prueba posterior a bajo uso base se llegó a un mínimo de sampler de ~1,54 GiB.

## Comparativa con modelos similares

No se han identificado alternativas comparables en la informacion proporcionada. El repositorio no declara modelos de referencia de su misma categoría (recetas de serving de contexto extremo sobre tres nodos GB10) ni de su mismo checkpoint base.

| Criterio | DeepSeek-V4.1-Flash-TP3-3x-DGX-Spark | Alternativas |
|---|---|---|
| Categoria | Receta de serving vLLM (TP=3, 3x GB10) | no disponible |
| Contexto | 1.048.576 tokens | no disponible |
| Parametros | no disponible | no disponible |
| Licencia | MIT | no disponible |
| Disponibilidad | Publico en Hugging Face; 0 descargas; 1 like | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código propio: es una capa de configuración sobre una revisión fijada (1221) más cinco backports al motor. Cualquier cambio aguas arriba en vLLM o en el fork spark-ds41f puede invalidar la receta.
- La ruta de backfill y alivio de cabeza envejecida de la 2.20.0 solo está cubierta por la suite unitaria. No se ejecutó una sonda controlada de peticiones de tamaños mixtos ni una prueba completa de nueve chats tras recuperación.
- La observación de larga duración de 24 horas y las pruebas A/B quedan abiertas según la propia model card.
- En los tests de 2.20.0, todos de tamaño uniforme, los contadores de backfill y alivio permanecieron a cero porque la admisión ordinaria resolvió cada encaje; el beneficio de esas rutas en producción está sin medir.
- Las latencias de primer token a 1M de contexto son altas: aproximadamente 159 s antes de comenzar la decodificación.
- Se observó un coste de concurrencia acotado: con solo seis reservas grandes simultáneas, `wait_count` subió en 3 en lugar de en 2.
- La línea de guarda del host (1 GiB) ya mató una configuración previa con suelo en 1100 MiB tras unas 16 h de carga viva; operar cerca de los umbrales descritos conlleva riesgo de terminación del proceso.
- El checkpoint base es un modelo "uncensored" derivado de DeepSeek-V4.1-Flash; no se documenta el proceso de fine-tuning ni la retirada o atenuación de salvaguardas, lo que exige controles propios de contenido en producción.
- No se declaran idiomas soportados, cuantizaciones ni arquitectura del modelo base; cualquier cifra sobre calidad, sesgos o alucinación no está respaldada en la información disponible.
- La licencia MIT se aplica al repositorio de la receta; no se especifica cómo interactúa con las licencias del modelo base ni del fine-tuning intermedio.
- Repositorio con 0 descargas: la validación es autorreportada y no consta replicación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/trinadin/DeepSeek-V4.1-Flash-TP3-3x-DGX-Spark
- Modelo base: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles en la informacion proporcionada.
