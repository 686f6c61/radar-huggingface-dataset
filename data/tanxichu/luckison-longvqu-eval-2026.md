# tanxichu/luckison-LongVQU-Eval-2026

## Resumen

LongVQU-Eval 2026 es un paquete de pesos y codigo publicado por el equipo `luckisondu` (autor de Hugging Face `tanxichu`) como participacion en el desafio VQualA 2026 LongVQU-Eval, centrado en evaluacion automatica de calidad de video (video quality assessment) sobre videos largos. No es un modelo entrenado desde cero, sino un conjunto de adaptadores QLoRA, un regresor de severidad y scripts de inferencia y fusion construidos sobre el modelo base Qwen/Qwen3-VL-32B-Instruct (modelo vision-lenguaje de 32 mil millones de parametros).

La relevancia del paquete es metodologica: documenta una solucion completa que obtuvo el segundo puesto en la clasificacion publica con una precision de 0,680 (204/300 respuestas correctas) en el conjunto de test del desafio, desglosada en 0,72 en LQU, 0,58 en CQR y 0,74 en GQU. La aproximacion combina adaptadores LoRA de rango 16, senales temporales por segundo extraidas de los videos, un ensemble de cinco regresores de gradiente boosting y una lista de 56 reglas de sobrescritura.

El paquete esta actualizado a 15 de diciembre de 2026 y corrige la primera version del 7 de noviembre, que contenia 203/300 aciertos en lugar de los 204/300 finales, al anadir un bloque de 7 respuestas LQU (4 del adaptador F29, 1 de la regla de duracion de localizacion y 2 de puntos de corte alternativos de severidad E1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores QLoRA de rango 16 sobre el modelo vision-lenguaje Qwen3-VL-32B-Instruct (transformer multimodal); el paquete no define arquitectura propia |
| Parametros totales | 32B en el modelo base; el tamano del repositorio es de 1,6 GB (adaptadores y artefactos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA (entrenamiento con base en 4-bit NF4); los adaptadores se aplican sobre el base cuantizado a 4-bit NF4 segun la model card |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA); el regresor E1 se distribuye como `segsev_bag5.pkl` (scikit-learn) |

## Arquitectura y entrenamiento

El paquete se apoya en `Qwen/Qwen3-VL-32B-Instruct` como modelo base congelado en 4-bit NF4, sobre el que se entrenan tres adaptadores QLoRA: `lora_f21_paraval` (rango 16) responde las preguntas LQU y CQR, `lora_f26` responde las preguntas GQU, y `lora_f29` se continua desde F21 anadiendo estadisticas por fotograma al prompt y aporta 4 respuestas LQU del bloque final. Ademas se usan dos variantes visuales de F26 (`pred_f26f24` y `pred_f26r640`) para un bloque de consenso.

El pipeline no depende solo del VLM: combina la inferencia de los adaptadores con un regresor de severidad E1 compuesto por cinco regresores de gradient boosting (scikit-learn) entrenados sobre 97 estadisticas de linea temporal por segmento, una linea temporal de distorsiones por segundo (`timeline.py`), reglas de localizacion basadas en pico z, reglas de deteccion y valoracion global, y un mecanismo de fusion (`final_fuse.py`, `apply_blocks.py`). La inferencia usa promediado sobre 4 permutaciones de opciones (`--perm-avg 4`) y contexto de 6 segmentos. Los datos de entrenamiento no estan detallados en la informacion disponible (se menciona `synth.py` para distorsiones sinteticas, sin cifras de tokens).

## Capacidades

- Evaluacion de calidad de video en videos largos dentro del marco LongVQUBench (grupos LQU, CQR y GQU).
- Preguntas de opcion multiple sobre calidad perceptual, localizacion temporal y severidad de distorsiones, con promediado sobre permutaciones de opciones.
- Extraccion y uso de senales temporales por segundo (distorsiones, cambios de fotograma, ratios de casi-duplicados) como contexto adicional al prompt.
- Regresion de severidad con un ensemble de cinco modelos de gradient boosting sobre 97 estadisticas de linea temporal.
- Filtrado por consenso entre variantes visuales y aplicacion de reglas deterministas de sobrescritura.
- Capacidades subyacentes del base Qwen3-VL-32B-Instruct (vision-lenguaje, razonamiento multimodal, instrucciones): no documentadas de forma especifica para este paquete.
- Soporte de tool calling, agentes o reasoning multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria automatizada de calidad en plataformas de video: el paquete evalua distorsiones a lo largo de videos completos usando la linea temporal por segundo y los adaptadores QLoRA, lo que permite priorizar revisiones humanas en piezas con severidad estimada alta.
- Localizacion de defectos en el tiempo: las reglas de localizacion basadas en pico z y el adaptador F29 localizan en que tramo del video aparece una degradacion concreta, util para inspeccion de transcodificaciones.
- Control de calidad en pipelines de compresion o transcodificacion: permite comparar calidad entre versiones de un mismo video y marcar regresiones automaticamente.
- Investigacion en evaluacion de calidad perceptual (VQA): con los logs de probabilidades por opcion, la linea temporal y el regresor E1 se puede reproducir y comparar la metodologia frente a otros enfoques del desafio VQualA 2026.
- Benchmarking interno de modelos de calidad: el paquete incluye scripts de permisos de opciones, consenso y fusion reutilizables para montar evaluaciones propias sobre LongVQUBench.
- Generacion de datos sinteticos de distorsion para entrenar o validar evaluadores: `synth.py` implementa distorsiones sinteticas que pueden reutilizarse como carga controlada en pruebas.
- Prototipado de evaluacion multimodelo: la arquitectura de adaptadores separados por grupo de preguntas (LQU/CQR y GQU) sirve de plantilla para especializar subadaptadores sobre un mismo VLM.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision global (test VQualA 2026 LongVQU-Eval) | 0,680 (204/300) |
| LQU | 0,72 |
| CQR | 0,58 |
| GQU | 0,74 |
| Posicion en clasificacion publica | 2.o (1.o: 0,683; 3.o: 0,650) |
| Version previa (7 de noviembre) | 203/300 aciertos |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU con 48 GB de VRAM para la reproduccion completa; el uso de inferencia estimado por el autor es de unos 24 GB con el base en 4-bit NF4.
- GPU recomendadas: no listadas explicitamente; por VRAM, encajan A100 80 GB, H100, L40S 48 GB o A6000 48 GB; modelos consumer de 24 GB quedarian al limite segun el autor.
- No cabe en una consumer GPU de 12-16 GB por el modelo base de 32B; en RTX 4090 (24 GB) podria ser posible solo con cuantizacion agresiva del base, algo no confirmado en la model card.
- Despliegue: inferencia con PyTorch + Transformers + PEFT + bitsandbytes + Accelerate (backend `hf_backend.py`); el regresor usa scikit-learn. No se contemplan vLLM, llama.cpp u Ollama.
- Tiempo: aproximadamente 7 s por pregunta y unos 35 minutos por adaptador para las 300 preguntas; la linea temporal tarda un minuto por video en CPU con 8 trabajos.
- Software: Python 3.11, transformers >= 4.57, ffmpeg en el PATH, CUDA.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Resultado en LongVQU-Eval 2026 | Licencia |
|---|---|---|---|---|---|
| luckison-LongVQU-Eval-2026 | Adaptadores QLoRA + regresor sobre Qwen3-VL-32B-Instruct | 32B base | No disponible | 0,680 (2.o) | Apache 2.0 |
| Qwen/Qwen3-VL-32B-Instruct | VLM base sin adaptadores ni pipeline | 32B | No disponible | No disponible | No disponible |
| 1.o del leaderboard (sin identificar) | No disponible | No disponible | No disponible | 0,683 | No disponible |
| 3.o del leaderboard (sin identificar) | No disponible | No disponible | No disponible | 0,650 | No disponible |

No hay mas modelos comparables identificados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; el paquete hereda los del base Qwen3-VL-32B-Instruct, sin analisis publicado.
- Riesgo de alucinacion: el VLM responde preguntas de opcion multiple con opciones fijas; el autor usa promediado sobre permutaciones y reglas de sobrescritura para mitigar la inestabilidad, pero el propio pipeline depende de reglas deterministas.
- Reproducibilidad: la model card advierte de que reejecutar la inferencia en otra GPU o pila de software puede cambiar algunas respuestas argmax; solo los logs archivados reproducen byte a byte el envio final (md5 `5f5639adc5affc9a93da9587629ec64c`).
- La primera version del 7 de noviembre no coincidia con el envio final (203/300 frente a 204/300); utilice siempre la actualizacion del 15 de diciembre.
- Restricciones de uso comercial: la licencia del paquete es Apache 2.0, pero el uso comercial depende en ultima instancia de la licencia del base Qwen3-VL-32B-Instruct, no disponible en la informacion proporcionada.
- El regresor `segsev_bag5.pkl` es un artefacto scikit-learn (pickle) que debe tratarse con precaucion; su carga ejecuta deserializacion.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado en Hugging Face; su soporte comunitario es inexistente.
- Los identificadores LQU, CQR y GQU son especificos de LongVQUBench y el pipeline no esta validado fuera de ese benchmark.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/tanxichu/luckison-LongVQU-Eval-2026
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Informe metodologico: `report/LongVQU_report.pdf` dentro del paquete (actualizado el 15 de diciembre de 2026)
- Desafio: VQualA 2026 LongVQU-Eval Challenge (plataforma Codabench; envio 1045117, paquete `final_1107`)
- Contacto del autor: luckisondu@gmail.com
- No se han encontrado en la busqueda web otros enlaces relevantes sobre este modelo (los resultados devueltos corresponden a fichas de Lidl Trelaze, sin relacion).
