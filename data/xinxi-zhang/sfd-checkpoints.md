# Xinxi-Zhang/sFD-checkpoints

## Resumen

sFD-checkpoints es un repositorio de la autora Xinxi-Zhang que agrupa checkpoints de estudiante destilados para generacion de imagenes texto-a-imagen (text-to-image), entrenados con una funcion de perdida denominada FD-Loss. No se trata de un modelo unico, sino de un conjunto de tres ficheros `.pth` que corresponden a checkpoints completos de entrenamiento (incluyen `model`, `model_ema`, `optimizer` y `fd_queue_states`), copiados sin modificar desde el trainer.

Los checkpoints cubren tres backbones distintos: PRX 7B, FLUX.2-klein-base-9B y AsymFLUX.2-klein-9B. El objetivo de la destilacion es reducir el numero de pasos de muestreo a cuatro pasos con CFG 1 y resolucion 1024x1024, lo que resulta relevante para despliegues de generacion de imagenes con baja latencia.

El repositorio ocupa 105,0 GB, no registra descargas ni likes en el momento de la consulta, y su licencia figura como "other" sin texto adicional disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion texto-a-imagen (backbones PRX 7B, FLUX.2-klein-base-9B y AsymFLUX.2-klein-9B); detalles internos no disponibles |
| Parametros totales | 7B (PRX) y 9B (FLUX.2-klein-base y AsymFLUX.2-klein) segun backbone |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (sin texto de licencia publicado en la model card) |
| Formato de pesos | Checkpoints `.pth` de PyTorch (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Los tres checkpoints son estudiantes destilados de cuatro pasos entrenados con FD-Loss. Cada fichero incluye el estado completo del trainer: pesos del modelo, pesos EMA, estado del optimizador y colas de estados de FD (`fd_queue_states`). Las configuraciones de perdida varian por backbone:

- PRX 7B: FD + LPIPS con peso 0,2 + SAM2 GAN con peso 0,01; 6000 pasos completados (run W&B `944b1ac4`, con parent `7ea4f4a4` en 5k).
- FLUX.2-klein-base-9B: FD + LPIPS con peso 0,2; 5500 pasos (final), run W&B `7c3aa82e`.
- AsymFLUX.2-klein-9B: FD + LPIPS con peso 0,02; 5000 pasos, run W&B `057eed58`.

La evaluacion se realizo con 4 pasos de muestreo, CFG 1 y resolucion 1024x1024. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen en 4 pasos de muestreo con CFG 1.
- Destilacion de backbones de difusion de 7B y 9B parametros.
- Resolucion de evaluacion de 1024x1024.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion rapida de imagenes en produccion: al requerir solo 4 pasos con CFG 1, el modelo reduce el coste computacional frente a un muestreo completo de difusion, lo que resulta adecuado para servicios con requisitos de baja latencia.
- Prototipado de pipelines de destilacion: los checkpoints incluyen optimizador y estados EMA, por lo que sirven como punto de partida para reanudar o comparar entrenamientos con FD-Loss.
- Investigacion en perdidas de destilacion: la combinacion FD + LPIPS y, en PRX, SAM2 GAN con peso 0,01 permite estudiar el efecto de cada termino de perdida en la calidad final.
- Evaluacion comparativa de backbones: al disponer de checkpoints para PRX 7B, FLUX.2-klein-base-9B y AsymFLUX.2-klein-9B bajo la misma receta de evaluacion (4 pasos, CFG 1, 1024x1024), se pueden comparar directamente.
- Integracion en herramientas de generacion de imagen bajo demanda: el formato `.pth` es cargable en frameworks de PyTorch, aunque requiere extraer los pesos del modelo del checkpoint completo.
- Reproducibilidad de experimentos: los SHA-256 publicados por fichero permiten verificar la integridad de los checkpoints en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por tamano de backbone (7B y 9B) se situaria en el rango de decenas de GB en precision completa, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los checkpoints son `.pth` de PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia y throughput: no disponibles; la evaluacion emplea 4 pasos con CFG 1, lo que sugiere menor coste que un muestreo estandar, pero sin cifras publicadas.
- Almacenamiento: el repositorio completo ocupa 105,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sFD-checkpoints (PRX 7B) | 7B | 4 (CFG 1) | No disponible | other | Hugging Face |
| sFD-checkpoints (FLUX.2-klein-base-9B) | 9B | 4 (CFG 1) | No disponible | other | Hugging Face |
| sFD-checkpoints (AsymFLUX.2-klein-9B) | 9B | 4 (CFG 1) | No disponible | other | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other" sin texto publicado: no se aclaran las condiciones de uso comercial ni de redistribucion.
- Los ficheros son checkpoints completos de entrenamiento (incluyen optimizador y estados EMA), no pesos de inferencia limpios; su uso en produccion exige extraer el estado del modelo.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma.
- No hay informacion sobre la composicion del dataset de entrenamiento ni sobre posibles restricciones derivadas de los backbones subyacentes (PRX, FLUX.2-klein, AsymFLUX.2-klein).
- El repositorio no registra descargas ni likes, y no se ha publicado documentacion adicional sobre calidad o estabilidad de los checkpoints.
- El formato `.pth` no es directamente compatible con herramientas de inferencia habituales para modelos de difusion sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xinxi-Zhang/sFD-checkpoints
