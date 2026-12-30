# psychometrics-ai/seedling-124m-llama-seed2015-training

## Resumen

`seedling-124m-llama-seed2015-training` es un repositorio de estado de entrenamiento (no un modelo listo para inferencia) publicado por la organizacion psychometrics-ai. Contiene el checkpoint final de la serie Seedling de 124 millones de parametros con arquitectura tipo Llama, tras 76.293 pasos de entrenamiento, junto con el estado del optimizador AdamW, la posicion del cargador de datos y el estado del generador de numeros aleatorios. Su proposito es permitir reanudar exactamente el entrenamiento donde se detuvo, reproducibilidad incluida.

El modelo asociado pertenece a un proyecto de psicometria aplicada a LLM: la serie Seedling entrena variantes con la misma receta (datos, semillas, horario) pero distinta arquitectura, para estudiar variables experimentales del proceso de aprendizaje. Este repositorio concreto corresponde a una ejecucion con semilla inicial 2015 y semillas de datos, entrenamiento y muestreo 1974, orientada a un flujo de datos FineWeb-mix de aproximadamente 40.000 millones de tokens en un horario "dense".

Es relevante para investigadores interesados en trazabilidad completa del entrenamiento, analisis de metricas por paso (perdida, tasa de aprendizaje, norma del gradiente, throughput) y verificacion de conversiones de checkpoint. No esta pensado como modelo de produccion: la model card indica explicitamente que para usar el modelo se debe cargar el repositorio del modelo, no este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (segun nombre del repositorio y codigo asociado) |
| Parametros totales | 124 millones (segun denominacion `124m`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio de entrenamiento, no de inferencia) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`latest.pt` cargado con `torch.load(path, weights_only=False)`) |

## Arquitectura y entrenamiento

El repositorio contiene `latest.pt`, que incluye los pesos del modelo, el estado del optimizador AdamW, la posicion del data-loader y el estado de numeros aleatorios correspondientes al paso 76.293. Junto a el se publican artefactos de traza: `run/run.json` con configuracion, semillas y calendario de checkpoints; `run/metrics.jsonl` con perdida, tasa de aprendizaje, norma del gradiente y throughput por paso; `run/evals.jsonl` con perdida de validacion cada 250 pasos, desglose de perdida por posicion y muestras de texto; `run/attention/` con resumenes de atencion cada 250 pasos; y `run/verification/` con la comprobacion de conversion de cada checkpoint.

El entrenamiento se realizo sobre un flujo de tokens construido a partir de `fineweb-mix` con 40e9 tokens (`python tokenization.py --source fineweb-mix --tokens 40e9`), usando versiones fijadas de los datasets para reproducibilidad. La configuracion de reanudacion es: tamano `small`, horario `dense`, semilla inicial 2015 y semillas de datos, entrenamiento y muestreo 1974. El manifiesto de datos comun a la serie Seedling esta en el repositorio `seedling-124m-gpt2-training`. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Reproduccion y reanudacion exacta de entrenamiento: pesos, estado AdamW, posicion del data-loader y estado RNG.
- Trazabilidad completa de metricas por paso: perdida, LR, norma del gradiente y throughput.
- Evaluacion de validacion cada 250 pasos con perdida por posicion y muestras de texto.
- Analisis de patrones de atencion mediante resumenes periodicos.
- Verificacion de conversion de checkpoint en `run/verification/`.
- Generacion de texto en ingles en el modelo asociado (pipeline `text-generation`), sujeta a la longitud de contexto no documentada.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible.

## Casos de uso

- Investigacion sobre dinamicas de entrenamiento: reanudar la ejecucion desde el paso 76.293 con `python training.py --size small --schedule dense --init-seed 2015 --data-seed 1974 --train-seed 1974 --sample-seed 1974 --out-dir <run folder> --resume` para prolongar el entrenamiento manteniendo exactamente el mismo flujo de datos.
- Reproduccion experimental por semillas: el uso de semillas fijadas (2015, 1974) y datasets versionados permite repetir la ejecucion y comparar resultados entre variantes de la serie Seedling.
- Analisis de estabilidad del entrenamiento: `run/metrics.jsonl` ofrece norma de gradiente, LR y perdida por paso, util para detectar inestabilidades y correlacionar con los resumenes de atencion.
- Estudio de la perdida por posicion: `run/evals.jsonl` desglosa la perdida por posicion cada 250 pasos, adecuado para analizar como cambia la prediccion a lo largo de la secuencia durante el entrenamiento.
- Auditoria de conversiones de checkpoint: `run/verification/` documenta la comprobacion de conversion de cada checkpoint, util para validar pipelines de empaquetado o migracion entre formatos.
- Comparacion arquitectonica controlada: al compartir manifiesto de datos con las variantes GPT-2 de la serie, este estado de entrenamiento sirve para contrastar aprendizaje entre arquitecturas con el mismo flujo de tokens.
- Ensenanza de pipelines de entrenamiento: el repositorio y el codigo en `part2-how-llms-learn/seedling/llama/seedling-124m-llama-seed2015` ilustran un flujo completo de tokenizacion, entrenamiento, evaluacion y verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas presentes son internas del entrenamiento: perdida, tasa de aprendizaje, norma del gradiente y throughput por paso en `run/metrics.jsonl`, y perdida de validacion cada 250 pasos en `run/evals.jsonl`, cuyos valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion (el repositorio almacena `latest.pt` con pesos y estado del optimizador AdamW; el tamano del repo es 1,5 GB).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; un modelo de 124 millones de parametros es inferior al de la mayoria de GPU actuales, pero no hay datos publicados de despliegue en este repositorio.
- Opciones de despliegue para inferencia: no disponibles para este repositorio; la model card remite al repositorio del modelo `seedling-124m-llama-seed2015` para su uso. Para reanudar entrenamiento se ejecuta el codigo de GitHub con PyTorch.
- Latencia y throughput: no disponible; el campo de throughput existe en `run/metrics.jsonl` pero sin valores publicados en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-llama-seed2015-training (este) | 124 M | no disponible | MIT | Repositorio de entrenamiento | Hugging Face |
| seedling-124m-llama-seed2015 | 124 M | no disponible | no disponible en la informacion | Modelo de inferencia | Hugging Face |
| seedling-124m-gpt2-training | no disponible | no disponible | no disponible en la informacion | Repositorio de entrenamiento y manifiesto de datos | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo para inferencia: la model card indica que los archivos sirven para continuar el entrenamiento y que para usar el modelo se cargue el repositorio del modelo.
- La carga de `latest.pt` requiere `torch.load` con `weights_only=False`, lo que implica ejecutar codigo no restringido durante la deserializacion; solo debe hacerse con fuentes de confianza.
- La reanudacion exige reconstruir el flujo de tokens con `tokenization.py --source fineweb-mix --tokens 40e9` y leer versiones fijadas de datasets, lo que puede requerir acceso y almacenamiento considerable.
- Idiomas: solo ingles (`en`); no hay evidencia de capacidades multilingues.
- Longitud de contexto no documentada en la informacion: cualquier uso de generacion larga requiere verificacion previa.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a modelos comparables.
- Riesgo de alucinacion y sesgos: no documentados en la informacion; un modelo de 124 millones entrenado desde cero sobre FineWeb-mix cabe esperar que tenga limitaciones importantes de coherencia y factualidad, pero no se aportan datos.
- Restricciones de licencia: MIT permite uso comercial, pero los datasets subyacentes (fineweb-mix) tienen sus propias condiciones que conviene revisar.
- Estado del autor: el repositorio tiene 0 descargas y 0 likes en la informacion, sin señales de validacion comunitaria.

## Enlaces

- Repositorio de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2015-training
- Repositorio del modelo: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2015
- Manifiesto de datos y orden de documentos: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo de entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama/seedling-124m-llama-seed2015
