# psychometrics-ai/seedling-124m-gpt2-seed2015-training

## Resumen

seedling-124m-gpt2-seed2015-training es un repositorio de estado de entrenamiento (training state) asociado al modelo seedling-124m-gpt2-seed2015, publicado por psychometrics-ai. Su contenido no es un modelo listo para inferencia, sino el conjunto de ficheros necesario para reanudar el entrenamiento de dicho modelo desde el punto exacto en el que se interrumpió: pesos del paso 76.293, estado del optimizador AdamW, posición del data loader y estado del generador de números aleatorios.

El modelo base es un GPT-2 de 124 millones de parámetros entrenado sobre un flujo de 40.000 millones de tokens derivados de un mix de FineWeb. El proyecto se enmarca en una línea de trabajo orientada a la psicometría de modelos, con semillas fijadas y trazabilidad completa de configuración, métricas, evaluaciones y verificaciones de conversión de cada checkpoint.

El repositorio ocupa 1,5 GB y se distribuye con licencia MIT. Es relevante para investigadores que necesiten reproducir o continuar la curva de entrenamiento de un GPT-2 pequeño con control exhaustivo de semillas (init-seed 2015, data-seed, train-seed y sample-seed 1974).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), segun el nombre del modelo y los ficheros de configuracion del run |
| Parametros totales | 124 millones (segun denominacion 124M del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en PyTorch .pt; no se mencionan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) |

## Arquitectura y entrenamiento

El repositorio contiene el estado completo de un entrenamiento de GPT-2 de 124 millones de parámetros con un schedule denominado "dense". El checkpoint final está en el paso 76.293 e incluye pesos del modelo, estado de AdamW, posición del data loader y estado aleatorio, lo que permite reanudar el entrenamiento de forma determinista. La configuración del run, las semillas y la cadencia de checkpoints están en `run/run.json`.

El flujo de datos se construye con `python tokenization.py --source fineweb-mix --tokens 40e9`, que lee versiones fijadas de los datasets para reconstruir exactamente el flujo con el que se entrenó el modelo (40.000 millones de tokens). El repositorio incluye métricas por paso (pérdida de entrenamiento, learning rate, norma del gradiente y throughput en `run/metrics.jsonl`), pérdida de validación cada 250 pasos con desglose por posición y muestras de texto (`run/evals.jsonl`), resúmenes de atención cada 250 pasos (`run/attention/`) y la verificación de conversión de cada checkpoint (`run/verification/`). No se menciona en la información disponible el uso de RLHF, DPO ni innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Reanudación determinista del entrenamiento: `latest.pt` conserva pesos, estado de AdamW, posición del data loader y estado aleatorio para continuar en el paso 76.293.
- Trazabilidad completa del run: configuración, semillas, cadencia de checkpoints, métricas por paso y evaluaciones periódicas de validación.
- Inspección de la dinámica de atención mediante resúmenes guardados cada 250 pasos.
- Verificación de conversión de cada checkpoint, útil para validar coherencia entre formatos.
- Reconstrucción exacta del flujo de tokens de entrenamiento a partir de versiones fijadas de los datasets.
- No se documentan capacidades de inferencia propias en este repositorio: el uso del modelo requiere cargar el repositorio del modelo (`seedling-124m-gpt2-seed2015`), no este.

## Casos de uso

- Reanudar el entrenamiento tras una interrupción: cargar `latest.pt` con `--resume` y continuar desde el paso 76.293 sin perder el estado de AdamW ni la posición del data loader.
- Reproducción de resultados: con las semillas fijadas (init-seed 2015, data-seed/train-seed/sample-seed 1974) y el flujo de tokens reconstruido a partir de versiones fijadas, se pueden replicar las métricas de entrenamiento y validación registradas.
- Estudios de estabilidad y varianza por semilla: al ser un run con semillas explícitas, sirve como punto de partida para experimentos comparativos sobre variabilidad del entrenamiento en GPT-2 de 124M.
- Análisis de la curva de aprendizaje: `run/metrics.jsonl` y `run/evals.jsonl` permiten estudiar pérdida por posición, evolución de la norma del gradiente y relación con el learning rate a lo largo de 76.293 pasos.
- Auditoría de checkpoints: la carpeta `run/verification/` permite comprobar la conversión de cada checkpoint y detectar regresiones de formato.
- Investigación psicométrica sobre el proceso de entrenamiento: los resúmenes de atención cada 250 pasos facilitan el estudio de cómo evolucionan los patrones de atención a lo largo del entrenamiento.
- Base para ablaciones de schedule: el run usa un schedule "dense" y semillas específicas, útil como referencia para comparar otros schedules o configuraciones de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este repositorio (no es un artefacto de inferencia). Para el modelo base de 124M de parámetros, el estado del repositorio (1,5 GB) incluye pesos más estado de AdamW, que duplica aproximadamente el espacio de los pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el entrenamiento de un GPT-2 de 124M con estado de AdamW es viable en GPU de consumo, pero no se documentan requisitos concretos.
- Opciones de despliegue: no aplica a este repositorio; el despliegue debe hacerse con el repositorio del modelo `seedling-124m-gpt2-seed2015`. Para reanudar el entrenamiento se usa el código del repositorio `seedling-suite-dev` (ruta `gpt2/seedling-124m-gpt2-seed2015`) con `training.py --resume`.
- Latencia y throughput estimados: el throughput por paso se registra en `run/metrics.jsonl`, pero no se proporcionan valores concretos en la información disponible.

## Comparativa con modelos similares

No disponible. No se ofrecen en la información proporcionada modelos comparables de estado de entrenamiento con las mismas características (GPT-2 124M, semillas fijadas, flujo de 40.000 millones de tokens y trazabilidad completa).

## Limitaciones y advertencias

- Este repositorio no es un modelo utilizable para inferencia: la propia model card indica que debe cargarse el repositorio del modelo (`seedling-124m-gpt2-seed2015`) para usar el modelo.
- `latest.pt` requiere `torch.load(..., weights_only=False)`, lo que implica ejecutar código de deserialización; conviene cargarlo solo desde fuentes de confianza.
- No se especifican idiomas soportados ni longitud de contexto en la información disponible.
- El repositorio no incluye el manifiesto de datos ni el orden de documentos: estos están en `seedling-124m-gpt2-training`, por lo que la reproducción completa depende de ese repositorio adicional.
- La licencia MIT permite uso comercial, pero se aplica al código y artefactos del repositorio; conviene revisar también la licencia del modelo base y de los datasets del flujo (fineweb-mix).
- No hay datos de sesgos, alucinación ni evaluación de calidad del modelo base en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2015-training
- Modelo base: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2015
- Repositorio de datos y manifiesto compartido: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Código del modelo (seedling-suite-dev): https://github.com/mistr3ated/seedling-suite-dev/tree/main/gpt2/seedling-124m-gpt2-seed2015
