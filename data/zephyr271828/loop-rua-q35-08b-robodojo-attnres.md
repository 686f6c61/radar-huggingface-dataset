# Zephyr271828/loop-rua-q35-08b-robodojo-attnres

## Resumen

loop-rua-q35-08b-robodojo-attnres es un modelo de vision-lenguaje (VLM) orientado a robótica, desarrollado por Zephyr271828. Se construye a partir de Qwen/Qwen3.5-0.8B (post-entrenado) como modelo base, al que se le aplica una transformación a arquitectura bucleada LoopRes y un ajuste fino supervisado sobre episodios de rodaje (rollouts) del proyecto RoboDojo.

La arquitectura LoopRes recicla los bloques 6 a 17 de las 24 capas del modelo base, ejecutándolos tres veces con residuales de atención por bloque (attn_res). El modelo tiene 853.181.504 parámetros totales en los pesos y un tamaño de repositorio de 1,7 GB en formato safetensors.

Su relevancia radica en la aplicación de arquitecturas bucleadas (looped transformers) a tareas robóticas de multimodalidad con ventanas de contexto muy largas, ya que el entrenamiento utilizó filas de hasta 128K tokens. Su publicación es reciente (diciembre de 2026) y no cuenta aún con descargas ni evaluaciones publicadas en el split de test de RoboDojo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopRes (transformer bucleado sobre Qwen3.5-0.8B; bloques 6-17 de 24 ejecutados 3 veces con atn_res como residual de atención) |
| Parametros totales | 853.181.504 |
| Parametros activos | No es MoE |
| Longitud de contexto | Filas de entrenamiento de hasta 128K tokens (contexto efectivo no especificado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer bucleado de tipo LoopRes. Sobre las 24 capas del base Qwen3.5-0.8B, los bloques 6 a 17 se ejecutan tres veces con residuales de atención por bloque (`loop_residual: attn_res`), lo que permite compartir pesos y aumentar la profundidad efectiva sin incrementar el número de parámetros. El `model_type` es `loopres_qwen3_5`, que requiere importar `loopres.qwen35` del repositorio loop-rua para registrarlo en transformers; el código de modelado no se distribuye en este repositorio.

El ajuste fino se realizó con supervisión sobre todas las episodios exitosos de rollouts de RoboDojo (generados con un profesor Qwen3.8-27B en el harness HexaShell), durante una época, con 3,44B de tokens de secuencia supervisada y filas de hasta 128K tokens. Se emplearon 6.173 pasos de optimizador con 8 episodios por paso, tasa de aprendizaje 3e-5 (10x para los parámetros de bucle), decaimiento coseno hasta 0,1x, calentamiento del 3 %, AdamW (0,9, 0,95), weight decay 0,01, recorte de norma de gradiente 1,0, torre de visión congelada (merger entrenado), bf16 y 8x H200. La pérdida de validación final sobre filas reservadas de RoboDojo fue 0,772.

## Capacidades

- Generación de texto y razonamiento multimodal (VLM) orientado a entornos robóticos.
- Percepción visual a través de torre de visión congelada con merger entrenado.
- Interpretación de episodios de manipulación robótica en el harness RoboDojo.
- Capacidad de procesar secuencias de hasta 128K tokens, adecuada para historiales largos de episodios.
- Soporte de ejecución en transformers mediante registro del modelo con el módulo `loopres.qwen35`.
- No se documentan capacidades de tool calling, function calling, agentes o multilingüismo en la información disponible.

## Casos de uso

- Evaluación de políticas robóticas: el modelo puede procesar rollouts completos de RoboDojo con hasta 128K tokens de contexto para analizar trayectorias de manipulación.
- Ajuste de imitación para brazos robóticos: al haberse entrenado sobre episodios exitosos, sirve como base para clonar políticas de control visual-motor.
- Análisis de trayectorias largas: su ventana de contexto permite ingerir secuencias extensas de observaciones y acciones para identificar fallos o patrones en tareas de manipulation.
- Generación de datos sintéticos: puede actuar como generador de trayectorias de referencia a partir de descripciones visuales en el harness RoboDojo.
- Investigación en transformers bucleados: permite experimentar con el paradigma LoopRes y medir el impacto de la recursión de bloques y los residuales de atención en tareas robóticas.
- Prototipado en simulación robótica: al ser un modelo de 0,85B parámetros en safetensors, puede integrarse en pipelines de inferencia en el bucle de un simulador para pruebas de política.
- Fine-tuning de dominio: su bajo tamaño y licencia Apache 2.0 lo hacen adecuado como base para ajustes finos sobre conjuntos propios de trayectorias robóticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La evaluación en el split de test de RoboDojo figura como pendiente en la model card. El único dato de rendimiento disponible es la pérdida de validación final de 0,772 sobre filas reservadas de RoboDojo durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 853M parámetros y safetensors de 1,7 GB, la inferencia en bf16 cabría en un consumer GPU de 4-8 GB, pero no se han publicado medidas.
- GPU recomendadas: no disponibles. El entrenamiento se realizó con 8x H200, lo que no es indicativo de requisitos de inferencia.
- Compatibilidad con consumer GPU: por tamaño (853M parámetros), previsiblemente compatible con tarjetas de 8 GB o superiores, aunque no está verificado por el autor.
- Opciones de despliegue: transformers con el módulo `loopres.qwen35` importado desde el repositorio loop-rua; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loop-rua-q35-08b-robodojo-attnres | 853M | hasta 128K tokens en entrenamiento | LoopRes sobre Qwen3.5-0.8B + SFT RoboDojo | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | ~0,8B (no especificado en detalle) | no disponible | Modelo base post-entrenado | no disponible | Hugging Face |
| Otros VLM robóticos de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El model_type `loopres_qwen3_5` requiere código externo del repositorio loop-rua; sin ese código el modelo no carga en transformers.
- La evaluación en el split de test de RoboDojo está pendiente, por lo que no hay evidencia publicada de generalización fuera del conjunto de validación.
- El modelo se ajustó exclusivamente sobre episodios exitosos de RoboDojo, lo que puede limitar su comportamiento ante trayectorias fallidas o distribuciones distintas.
- La torre de visión se mantuvo congelada durante el ajuste; la calidad visual depende de la torre del base Qwen3.5-0.8B.
- No se documentan idiomas soportados ni sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero dada la falta de evaluación y la dependencia de código de modelado externo, no es recomendable su despliegue en producción sin validación adicional.
- No hay descargas ni likes registrados (0/0), lo que indica un modelo recién publicado sin validación comunitaria.
- El contexto máximo efectivo no está especificado; las filas de entrenamiento llegaban a 128K tokens pero no se garantiza ese límite en inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Zephyr271828/loop-rua-q35-08b-robodojo-attnres
- Conjunto de datos de rollouts RoboDojo: https://huggingface.co/datasets/Zephyr271828/loop-rua-robodojo-rollouts
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
