# tysirai/FLAIR-IDRiD-DR

## Resumen

FLAIR-IDRiD-DR v2 es un modelo de clasificacion multiclase de imagenes de fondo de ojo para la gradacion de retinopatia diabetica (escala 0 a 4) publicado por TysirAI. No se trata de un modelo entrenado desde cero, sino de un "rebuild": utiliza como codificador congelado el modelo FLAIR v1 (un modelo vision-lenguaje de retina basado en el paper de Silva-Rodriguez et al., Medical Image Analysis 2025) y le anade una cabeza lineal de regresion logistica entrenada sobre el split oficial de entrenamiento de IDRiD (413 imagenes).

La relevancia practica del artefacto es que ofrece una interfaz tipada sencilla (imagen de entrada; logits, probabilidades y etiqueta de salida) reproducible mediante un pipeline declarativo de TysirAI ("probe/1"). En el split de test oficial de IDRiD alcanza un quadratic kappa de 0,774 (intervalo del 95 %: 0,650-0,867), con accuracy 0,660, balanced accuracy 0,526 y macro F1 0,531.

El modelo se distribuye bajo licencia Apache-2.0, con un tamano de repositorio de 0,1 GB y 355 descargas registradas en el momento de la consulta. Su uso esta explicitamente restringido a investigacion y no debe emplearse para diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen FLAIR v1 (congelado) + cabeza lineal de regresion logistica estandarizada sobre caracteristicas `enc:features` |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; no aplica contexto de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificacion de imagenes) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: varios (datasets publicos del paper FLAIR); IDRiD bajo CC-BY-4.0 |
| Formato de pesos | safetensors (`model.safetensors` descargado del repositorio original; `head.safetensors` con los tensores propios de la cabeza) |
| Tarea | `medical/classification/multiclass` (5 clases, grados 0 a 4) |
| Version | v2 (sin copia de los pesos del codificador; requiere release de TysirAI posterior a v0.1.6) |

## Arquitectura y entrenamiento

El modelo es un hibrido de dos componentes. Por un lado, el codificador `tysirai/FLAIR@v1`, cuyos pesos se cargan sin modificar desde el repositorio original de FLAIR (Apache-2.0). FLAIR es un modelo fundamentado de vision-lenguaje para retina presentado en Silva-Rodriguez et al., *A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision* (Medical Image Analysis 99, 103357, 2025), entrenado sobre los datasets publicos de fondo de ojo recogidos en dicho paper. Por otro lado, una cabeza de regresion logistica multiclase (5 clases) ajustada sobre las caracteristicas extraidas por el codificador, con estandarizacion incorporada en la propia cabeza.

El ajuste de la cabeza sigue la receta `probe/1` de TysirAI (`src/tysirai/packs/retina/recipes/flair-idrid-dr-v1.yaml`): se congelaron los pesos del codificador y se entrenaron 413 filas del split de entrenamiento oficial de `tysirai/IDRiD-Cls@v1`, con regularizacion C = 0,01 seleccionada mediante quadratic kappa sobre un 10 % de las filas (41 muestras, kappa 0,9258 en esa particion), semilla 0, `max_iter` 1000 y `batch_size` 32. El hardware empleado fue una GPU NVIDIA L4 (CUDA 13.0, PyTorch 2.14.1+cu130, Python 3.12.16). No se documento commit asociado al ajuste que contenga su codigo, y el codificador se leyo desde una copia local.

## Capacidades

- Clasificacion de imagenes de fondo de ojo en 5 grados de retinopatia diabetica (0 a 4), con salida de logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta (`cls:label`).
- Extraccion de caracteristicas de retina mediante el codificador FLAIR v1, reutilizable para otras tareas de vision retiniana.
- Interfaz tipada y reproducible: entrada `images` (tipo `image`) y salidas `Tensor(B, C)`, `Tensor(B, C)` y `Tensor(B) int64`.
- Inferencia por lotes (`batch_size` 32 documentado en el ajuste; el formato de salida `Tensor(B, C)` refleja el eje de lote).
- Integracion con el ecosistema TysirAI (`tysirai.load("hf://tysirai/FLAIR-IDRiD-DR@v2")`).
- No soporta texto, tool calling, agentes, multilingue, codigo, matematicas ni multimodalidad texto-imagen mas alla de la vision retiniana.

## Casos de uso

- **Investigacion en gradacion de retinopatia diabetica**: evaluar pipelines de clasificacion sobre IDRiD y otros datasets publicos de fondo de ojo, usando el modelo como linea base reproducible con metrics estandarizados (quadratic kappa, macro F1, balanced accuracy).
- **Prototipado de herramientas de cribado asistido (no diagnostico)**: exponer una API interna que reciba imagenes de fondo de ojo para experimentacion clinica exploratoria, siempre con supervision humana y sin uso diagnostico.
- **Comparacion de metodos de adaptacion de dominios**: al ser una sonda lineal sobre un codificador congelado, sirve como referencia para medir cuanto gana una solucion de fine-tuning completo frente a una sonda ligera.
- **Aprendizaje por transferencia**: el codificador FLAIR v1 puede reutilizarse en tareas adyacentes (edema macular, RD multi-etiqueta, segmentation) y la cabeza lineal sirve como plantilla para nuevas cabezas.
- **Validacion de recetas y pipelines**: la receta `probe/1` declarativa (JSON) permite reproducir el ajuste y servir como ejemplo pedagogico de pipelines de ML con especificacion de validacion y seleccion de hiperparametros.
- **Automatizacion de informes de grado**: generacion de salidas estructuradas (etiqueta 0-4 + probabilidades) para estudios epidemiologicos o auditorias de datasets.
- **Verificacion de fidelidad de reconstrucciones**: el conjunto `fidelity` con tolerancias `atol` 0,01 para logits y 0,001 para probabilidades permite comprobar la equivalencia numerica frente a una implementacion de referencia.

## Benchmarks y rendimiento

Resultados publicados del modelo en el split de test oficial de IDRiD (protocolo `retina/idrid-dr@v1`):

| Metrica | Valor |
|---|---|
| Quadratic kappa | 0,774 (IC 95 %: 0,650-0,867) |
| Accuracy | 0,660 |
| Balanced accuracy | 0,526 |
| Macro F1 | 0,531 |

No se han publicado en la informacion disponible resultados de benchmarks como MMLU, HumanEval o GSM8K (no aplicables a un clasificador de imagenes retiniana). Tampoco se proporcionan comparativas numericas con otros modelos en el mismo split.

## Requisitos de hardware

- **VRAM estimada**: no disponible. El tamano del repositorio es 0,1 GB, pero el codificador FLAIR se descarga aparte en la primera carga y no se ha verificado el numero de parametros.
- **GPU recomendadas**: una NVIDIA L4 fue usada por el autor para el ajuste (41 imagenes de validacion en el mismo dispositivo). Para inferencia cabe previsiblemente en GPU de consumo (RTX 30/40 con >= 8 GB), aunque no se documenta consumo medido.
- **Uso en CPU**: plausible para inferencia puntual por tamano de modelo, sin cifras publicadas.
- **Opciones de despliegue**: paquete `tysirai` (requiere release posterior a v0.1.6 para la version v2; las versiones anteriores cargan v1). No se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni TGI, dado que no es un modelo de lenguaje.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en IDRiD DR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/FLAIR-IDRiD-DR v2 | no disponible | no aplica (vision) | Quadratic kappa 0,774; accuracy 0,660 | Apache-2.0 | Hugging Face (tysirai) |
| jusiro2/FLAIR (v1 original) | no disponible | no aplica (vision) | No disponible en la informacion | Apache-2.0 | Hugging Face (jusiro2) |
| tysirai/FLAIR v1 | no disponible | no aplica (vision) | No disponible | Apache-2.0 | Hugging Face (tysirai) |

No se dispone en la informacion proporcionada de otros modelos comparables en el mismo protocolo (`retina/idrid-dr@v1`); no se ofrecen cifras alternativas para evitar extrapolaciones.

## Limitaciones y advertencias

- **Uso exclusivamente de investigacion**: la model card indica explicitamente "Research use only; not for diagnosis". No es un dispositivo medico ni debe usarse en decisiones clinicas.
- **Rendimiento modesto en clases minoritarias**: balanced accuracy 0,526 y macro F1 0,531, con na accuracy de 0,660, indican desequilibrio de clases y dificultad para reconocer grados severos o intermedios.
- **Intervalos de confianza amplios**: el quadratic kappa (0,650-0,867) se evalua sobre el split de test de IDRiD, de tamano limitado; la variabilidad estadistica es alta.
- **Riesgo de sobreajuste de seleccion de C**: la eleccion de C se hizo sobre 41 muestras (10 % del train), lo cual introduce varianza en la seleccion de hiperparametros.
- **Falta de validacion formal**: el split oficial no tiene particion de validacion; el autor uso un 10 % del train como holdout, sin agrupamiento por paciente (`holdout_group: null`), lo que puede filtrar imagenes del mismo paciente entre train y validacion.
- **Dependencia de la version del paquete**: v2 no puede cargarse con releases de TysirAI anteriores a v0.1.6; hay que usar v1 en ese caso.
- **Procedencia de los pesos**: el codificador se carga desde el repositorio original de FLAIR; los resultados dependen de esa fuente y de su disponibilidad.
- **Sesgos conocidos**: no se documentan analisis de sesgo por edad, etnia o calidad de imagen; al usar datos publicos de IDRiD, puede heredar sesgos de poblacion (predominantemente india) y de condiciones de adquisicion.
- **Idiomas y texto**: no aplica; el modelo no procesa texto ni produce explicaciones, solo etiquetas y probabilidades.
- **Dependencia del formato**: la interfaz exige imagenes del tipo y preprocesamiento esperados por la receta; entradas fuera de distribucion (retinografias con diferente equipo, resolucion o colorimetria) pueden degradar las metricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/FLAIR-IDRiD-DR
- Repositorio original de FLAIR (codigo): https://github.com/jusiro/FLAIR
- Pesos originales de FLAIR: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
- Receta de ajuste (`flair-idrid-dr-v1.yaml`): https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/flair-idrid-dr-v1.yaml
- Paper de FLAIR: Silva-Rodriguez et al., *A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision*, Medical Image Analysis 99, 103357, 2025 (no se proporciona DOI/URL directo en la informacion disponible)
