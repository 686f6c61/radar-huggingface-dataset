# SlayerLab/Slayer1B-1.09-checkpoints

## Resumen

Slayer1B 1.09 es un modelo de lenguaje de aproximadamente 1.074 millones de parametros (1,073,912,851 exactamente) desarrollado por Fabryka AI (SlayerLab), un equipo polaco. Se trata de un transformer denso de 20 capas y anchura 2.048, entrenado principalmente sobre datos en polaco e ingles, y orientado a demostrar que es posible entrenar modelos de lenguaje competitivos en una lengua de recursos medios como el polaco partiendo de cero. El modelo es la continuacion de la saga Slayer1B, que arranco con la version 1.00 y ha ido evolucionando mediante preentrenamiento continuado.

El repositorio que nos ocupa no contiene el modelo final listo para inferencia, sino los checkpoints nativos de entrenamiento de la version 1.09: archivos PyTorch escritos directamente por el entrenador, no un paquete de Transformers/safetensors. Incluye un checkpoint de solo pesos cada 5.000 actualizaciones (desde la 5.000 hasta la 95.000) y un unico checkpoint de estado completo (pesos mas estado del optimizador) en la actualizacion 35.000. El entrenamiento se cerro el 25 de noviembre de 2026 en la actualizacion 95.000, tras procesar aproximadamente 99.600 millones de posiciones de entrenamiento.

Su relevancia es doble: por un lado, documenta de forma inusualmente transparente el proceso de entrenamiento (curva de perdida, metricas en held-out, cambios de hardware, decisiones de schedule); por otro, sirve como material de estudio para quien quiera analizar la dinamica de entrenamiento de un modelo de ~1B en un contexto multilingue polaco-ingles. No es un modelo pensado para uso directo en produccion, sino un artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only) con SwiGLU, RMSNorm, RoPE base 500.000, QK normalization y value residuals |
| Parametros totales | 1.073.912.851 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en float32) |
| Idiomas soportados | Polaco e ingles (asignacion objetivo de datos: 20/80 hasta update 75.000, 30/70 desde update 75.001) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch nativo (`.pt`), float32; no safetensors ni GGUF |

Otros datos tecnicos: 20 capas, anchura 2.048, 16 cabezas de atencion, tokenizer v6 con vocabulario de 32.768 (sha256 `0640d3bd…`), entrenador `train_gpt_ref` r24.2 y definicion del modelo en `train_gpt_ref_r23.py`.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de 1.074 millones de parametros con 20 capas y anchura 2.048. Incorpora SwiGLU como activacion en las capas feed-forward, RMSNorm para la normalizacion, RoPE con base 500.000 para la codificacion posicional, QK normalization (normalizacion de las proyecciones query-key antes del producto escalar) y value residuals (conexiones residuales sobre las proyecciones de valor). El tokenizer es la version v6 con 32.768 tokens, heredado de Slayer1B 1.08.

El entrenamiento consistio en un preentrenamiento continuado desde los pesos finales de Slayer1B 1.08 (revision `5f854a0c`) con estado del optimizador reiniciado. Se ejecutaron 95.000 actualizaciones, cada una con 256 secuencias de 4.096 tokens (1.048.576 tokens por actualizacion), lo que arroja aproximadamente 99.600 millones de posiciones procesadas en esta fase. El schedule combino Muon (peak lr 0,02) y AdamW (peak lr 0,0006) con un warmup de 2.000 actualizaciones y tasa de aprendizaje constante hasta el final; estaba configurado para 120.000 actualizaciones con decaimiento desde la 96.000, pero el run se cerro antes en la 95.000 y el estado completo del optimizador se elimino el 25 de noviembre de 2026, por lo que no se reanudara. La composicion de datos fue 20% polaco / 80% ingles en asignacion objetivo hasta la actualizacion 75.000 y 30% polaco / 70% ingles desde la 75.001. El entrenamiento se ejecuto en hardware heterogeneo (8x B200, 8x H200, 2x RTX 4090, 8x B300, 8x RTX PRO 6000 Blackwell) con instancias spot y reanudaciones desde checkpoints completos; el autor documenta comprobaciones de consistencia de la perdida entre cambios de hardware con diferencias medias inferiores a 0,0002.

## Capacidades

- Generacion de texto autoregresiva en polaco e ingles, con contexto de 4.096 tokens.
- Razonamiento basico y generation de codigo (no se documentan capacidades especificas ni evaluaciones en la model card).
- Capacidades multilingues limitadas a los dos idiomas de entrenamiento (polaco e ingles); no se declara soporte para otras lenguas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision ni audio.
- Capacidad de servir como material de estudio del proceso de entrenamiento gracias a la publicacion de checkpoints intermedios y curva de perdida.

## Casos de uso

- Investigacion de dinamicas de entrenamiento: cargar `wagi_<update>.pt` con `torch.load(path, map_location="cpu", weights_only=True)` para estudiar la evolucion de los pesos y de las representaciones internas a lo largo de las 95.000 actualizaciones.
- Analisis de curricula y mezcla de datos: comparar checkpoints anteriores y posteriores a la actualizacion 75.001 para evaluar el efecto del cambio de mezcla 20/80 a 30/70 polaco/ingles sobre el comportamiento del modelo.
- Reproducibilidad y auditoria: el repositorio incluye checksums (sha256 y tamano) verificados tras la subida, lo que permite auditar la integridad de los artefactos y reproducir analisis sobre ellos.
- Estudio de estabilidad entre hardware: los checkpoints permiten analizar como afectan las reanudaciones en distintos tipos de GPU a la trayectoria de entrenamiento, dado que el autor documenta diferencias de perdida minimas entre plataformas.
- Base para fine-tuning experimental: partir de un checkpoint intermedio (por ejemplo, el de la actualizacion 35.000, que conserva estado del optimizador) para experimentos de ajuste en polaco o ingles con recursos moderados.
- Docencia y divulgacion: usar los checkpoints como ejemplo practico de un ciclo de entrenamiento completo de un modelo ~1B, incluyendo gestion de checkpoints, schedule y preemption en spot instances.
- Analisis de tokenizer: estudiar el tokenizer v6 (32.768 tokens) y su impacto en la eficiencia de representacion del polaco frente al ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la curva de entrenamiento y a las evaluaciones en el Track del proyecto (https://track.fabryka.ai/run/71cf98ec-7c60-54a8-ac47-0ea7a23f573a), pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni similares en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints se publican en float32 (4,3 GB por archivo de pesos), lo que requiere aproximadamente 4,3 GB solo para los pesos; en la practica, con overhead de activaciones y contexto de 4.096 tokens, se recomienda al menos 8-12 GB de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o mas para inferencia basica; A100, H100, B200 o RTX PRO 6000 para entrenamiento o analisis a gran escala.
- Cabe en GPU de consumidor: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 o RTX 4090, siempre que se conviertan los pesos a un formato adecuado.
- Opciones de despliegue: al no publicarse en safetensors ni GGUF, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion previa. El autor indica cargar los `.pt` con `torch.load` y la definicion del modelo en `train_gpt_ref_r23.py` del repositorio de 1.08.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Slayer1B 1.09 (checkpoints) | 1.074 M | 4.096 | Polaco, ingles | Apache 2.0 | PyTorch `.pt` |
| Slayer1B 1.08 | no disponible | no disponible | Polaco, ingles | Apache 2.0 | no disponible |
| Modelos ~1B multilingues de proposito general | ~1.000-1.500 M | 4.096-8.192 | Multiples | Variables | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo entre Slayer1B 1.09 y alternativas de la misma categoria en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio contiene checkpoints de entrenamiento, no un modelo empaquetado para inferencia; requiere cargar la definicion del modelo desde el codigo fuente del repositorio de 1.08.
- El entrenamiento se cerro prematuramente en la actualizacion 95.000 sin ejecutar el decaimiento de la tasa de aprendizaje previsto desde la 96.000, lo que puede dejar el modelo en un estado suboptimo respecto al schedule configurado.
- El estado completo del optimizador se elimino el 25 de noviembre de 2026; solo se conserva `ckpt_35000.pt`, por lo que no es posible reanudar el entrenamiento desde el punto final.
- Idiomas limitados a polaco e ingles; el rendimiento en otras lenguas no esta documentado y previsiblemente sera deficiente.
- Contexto de 4.096 tokens, insuficiente para tareas que requieran ventanas largas.
- No se documentan evaluaciones de sesgo, alucinacion ni seguridad; el modelo no ha pasado por un proceso documentado de RLHF o DPO.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de checkpoints de investigacion sin evaluaciones publicadas, no se recomienda su uso en produccion sin una validacion exhaustiva.
- El repositorio ocupa 90,5 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- El hardware de entrenamiento fue heterogeneo y con instancias spot; aunque el autor documenta comprobaciones de consistencia, existen riesgos residuales de discontinuidades en la trayectoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.09-checkpoints
- Modelo Slayer1B 1.09: https://huggingface.co/SlayerLab/Slayer1B-1.09
- Modelo Slayer1B 1.08: https://huggingface.co/SlayerLab/Slayer1B-1.08
- Data card: https://huggingface.co/SlayerLab/Slayer1B-1.09/blob/main/DATA_CARD.md
- Track de entrenamiento: https://track.fabryka.ai/run/71cf98ec-7c60-54a8-ac47-0ea7a23f573a
