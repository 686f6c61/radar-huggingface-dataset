# SlayerLab/Slayer1B-1.03-checkpoints

## Resumen

Slayer1B 1.03 es un modelo de lenguaje de aproximadamente 1000 millones de parámetros desarrollado por SlayerLab, entrenado principalmente sobre corpus en polaco. Este repositorio concreto no contiene los pesos finales del modelo, sino los checkpoints completos del entrenador (pesos más estado del optimizador) de la ejecución que produce la versión 1.03, que es a su vez una continuación del entrenamiento de Slayer1B 1.02 desde su checkpoint final `ckpt_5720.pt`.

El entrenamiento arranca con una tasa de aprendizaje constante de 6e-4 y recorre 7150 pasos totales, cada uno con un lote global de 1 048 576 tokens, lo que suma 7 497 318 400 tokens procesados; de ellos, 1430 pasos (1 499 463 680 tokens) corresponden a esta ejecución sobre el flujo pack-03 del dataset SlayerLab/slayer-pl-8x3b. El entrenamiento finalizó el 27 de octubre de 2026 a las 05:14:58 UTC con una pérdida de entrenamiento de 2,3955 en el paso 7150.

La relevancia de este repositorio es fundamentalmente de investigación y reproducibilidad: permite auditar la curva de entrenamiento, reanudar el run desde cualquier checkpoint intermedio y verificar la integridad de los estados guardados mediante los hashes SHA-256 publicados. No es un artefacto pensado para inferencia directa en producción, sino material de trazabilidad del proceso de preentrenamiento de la línea Slayer1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (definición sin cambios respecto a 1.00–1.02, clase `train_gpt_ref_r23.py`); detalles internos no disponibles |
| Parametros totales | aproximadamente 1000 millones (según el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el lote usa secuencias de 4096 tokens, pero no se especifica la ventana de contexto del modelo) |
| Tipos de cuantizacion | no disponible (los checkpoints están en precisión de entrenamiento) |
| Idiomas soportados | polaco (etiqueta `polish`); cobertura multilingüe no disponible |
| Licencia | Apache-2.0 para los checkpoints; los datos de entrenamiento incluyen fuentes CC BY-SA |
| Formato de pesos | diccionario `torch.save` con claves `model`, `opt`, `step`, `config` (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna, pero sí indica que la definición del modelo es la misma que en las versiones 1.00–1.02 (clase `train_gpt_ref_r23.py`), lo que apunta a un transformer decoder-only de aproximadamente 1000 millones de parámetros. El entrenamiento se realizó con paralelismo de datos distribuido (DDP): lote global de 256 secuencias de 4096 tokens, implementado como 4 rangos × micro-lote 2 × acumulación de gradiente 32. El optimizador combina Muon y AdamW, y el estado completo del optimizador se guarda junto con los pesos en cada checkpoint.

El régimen de aprendizaje es constante a 6e-4 hasta el final, sin decaimiento final: el autor difiere el decaimiento al final de toda la línea Slayer1B, cuando el preentrenamiento continúe sobre el corpus completo preparado. Los datos provienen del flujo pack-03 de SlayerLab/slayer-pl-8x3b (revisión `d50df04a`), concretamente los pasos 5721–7150. El cómputo se repartió entre 4 × RTX 4090 (24 GB) para los pasos 5721–6750 y 4 × L40S (48 GB) para los pasos 6751–7150, reanudando desde `ckpt_6750.pt` con el mismo trainer, receta, orden de datos y lote global; el orden de datos del reinicio se verificó comparando el hash de lote de las iteraciones 6751 y 7149 con la ejecución original. El trainer `train_gpt_ref_r24_1.py` incorpora la liberación de tensores del checkpoint de la memoria de la GPU tras reanudar, necesario en tarjetas de 24 GB.

## Capacidades

- Generación de texto en polaco: es la capacidad principal implícita en el corpus de entrenamiento (etiqueta `polish`).
- Modelo base de preentrenamiento: no se documenta ajuste por instrucciones (RLHF/DPO) en esta versión, por lo que las capacidades conversacionales y de seguimiento de instrucciones no están garantizadas.
- Razonamiento y conocimiento general: evaluado en la suite lm-eval 0.4.13 en modo 0-shot (BoolQ, MMLU, ARC), con la advertencia de solapamiento n-grama descrita más abajo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el foco declarado es el polaco.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de preentrenamiento: los checkpoints incluyen pesos y estado del optimizador, lo que permite reanudar el run exactamente desde cualquier paso (5850, 6000, …, 7150) y comparar curvas de pérdida con la publicada en el tracker.
- Investigación sobre schedules de learning rate: al mantenerse la tasa constante a 6e-4 sin decaimiento, el repositorio sirve para estudiar el efecto de posponer el decaimiento al final de la línea completa de modelos.
- Auditoría de integridad de artefactos: los SHA-256 registrados fuera del proceso de entrenamiento y verificados tras la descarga permiten validar la cadena de custodia de cada checkpoint en un pipeline de MLOps.
- Análisis de contaminación de benchmarks: junto con el dataset slayer-pl-8x3b, permite reproducir el escaneo de solapamiento n-grama sobre BoolQ, MMLU y ARC y evaluar el impacto del filtrado aplicado a partir de pack-04.
- Estudio de eficiencia en hardware consumer: el run se ejecutó parcialmente en 4 × RTX 4090 de 24 GB, por lo que los checkpoints son útiles para medir requisitos reales de memoria y estrategias de liberación de tensores en GPUs de gama alta consumer.
- Punto de partida para fine-tuning en polaco: al ser un modelo base de ~1B con licencia Apache-2.0, puede servir como inicialización para tareas downstream en polaco (clasificación, extracción, generación), aunque requeriría extraer los pesos del diccionario del trainer.
- Docencia y divulgación: la curva de entrenamiento pública y los checkpoints intermedios permiten ilustrar el comportamiento de la pérdida a lo largo de 7150 pasos con cambios de hardware a mitad del run.

## Benchmarks y rendimiento

La model card enlaza resultados de benchmarks para las versiones 1.00–1.03 (lm-eval 0.4.13, 0-shot) en el tracker externo, pero no incluye las cifras en el texto. Además, el autor advierte de un solapamiento n-grama con ítems de test de BoolQ (1428 documentos), MMLU (1429) y ARC (1345) en la parte inglesa compartida del superset de entrenamiento, y señala que la evaluación de contaminación está en curso. No se han publicado resultados numéricos de benchmarks en la información disponible.

| Benchmark | Slayer1B 1.03 | Notas |
|---|---|---|
| BoolQ (0-shot) | no disponible | cifra en tracker externo; caveat de solapamiento |
| MMLU (0-shot) | no disponible | cifra en tracker externo; caveat de solapamiento |
| ARC (0-shot) | no disponible | cifra en tracker externo; caveat de solapamiento |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; para un transformer de ~1B en fp16 se sitúa típicamente en torno a 2–4 GB solo de pesos, pero no hay confirmación oficial.
- Entrenamiento documentado: 4 × RTX 4090 (24 GB) para los pasos 5721–6750 y 4 × L40S (48 GB) para los pasos 6751–7150, con DDP y lote global de 256 × 4096 tokens.
- Cabe en GPU consumer: el entrenamiento ya se ejecutó en RTX 4090 de 24 GB con el trainer adaptado para liberar tensores del checkpoint; la inferencia en GPUs consumer es plausible pero no está documentada.
- Opciones de despliegue: no disponibles para este repositorio; los archivos son diccionarios `torch.save` con estado del optimizador, no pesos listos para vLLM, llama.cpp, Ollama o TGI. Sería necesario extraer la clave `model` y convertirlos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, se trata de un modelo base de ~1B parámetros centrado en polaco, pero no se han publicado datos que permitan una comparación rigurosa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Slayer1B 1.03 | ~1B | no disponible | Apache-2.0 | checkpoints en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio contiene checkpoints del entrenador con estado del optimizador (88,6 GB en total), no pesos finales optimizados para inferencia; requiere extraer la clave `model` del diccionario y convertir el formato.
- El modelo es un base de preentrenamiento sin ajuste por instrucciones documentado; no debe esperarse un comportamiento conversacional fiable sin fine-tuning posterior.
- Riesgo de alucinación: inherente a un modelo base de ~1B sin alineamiento; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no documentados; el corpus incluye fuentes CC BY-SA y una parte inglesa compartida, con posible infrarrepresentación de otros idiomas.
- Limitaciones de idioma: el foco declarado es el polaco; el rendimiento en castellano u otros idiomas no está evaluado.
- Caveat de benchmarks: el escaneo de contaminación detectó solapamiento n-grama con BoolQ, MMLU y ARC en los datos usados hasta 1.03; las cifras de esos benchmarks deben leerse con cautela. El filtrado solo se aplica desde pack-04 (paso nativo 7193 en adelante).
- Restricciones de licencia: los checkpoints son Apache-2.0, pero los datos de entrenamiento incluyen fuentes CC BY-SA (`shared/core_sa`, `shared/legal_sa`), cuyas condiciones deben revisarse en la ficha del dataset para uso comercial.
- El entrenamiento usa tasa de aprendizaje constante sin decaimiento final; los checkpoints no representan un modelo "terminado" en el sentido habitual, sino un estado intermedio de la línea Slayer1B.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/SlayerLab/Slayer1B-1.03-checkpoints
- Modelo base 1.02: https://huggingface.co/SlayerLab/Slayer1B-1.02
- Checkpoints de 1.02: https://huggingface.co/SlayerLab/Slayer1B-1.02-checkpoints
- Dataset de entrenamiento: https://huggingface.co/datasets/SlayerLab/slayer-pl-8x3b
- Curva de entrenamiento (run 1.03): https://track.fabryka.ai/run/7ca4f84f-3b07-4525-8cde-f3a936dc3425
- Benchmarks 1.00–1.03 (lm-eval 0.4.13, 0-shot): https://track.fabryka.ai/run/1426c0a8-2f07-5a03-80fc-92f7e922aa4b
- Continuación del entrenamiento (siguientes versiones): https://track.fabryka.ai/run/f056bb5c-f1da-56d5-9776-cc33063f10a5
