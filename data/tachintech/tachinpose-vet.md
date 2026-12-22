# Tachintech/TachinPose-VET

## Resumen

TachinPose-VET es un modelo de reconstruccion de poses 3D de manos desarrollado por TachinTech, disenado para funcionar con video estereo egocentrico calibrado. A diferencia de los modelos de estimacion de pose de manos convencionales, combina caracteristicas visuales con observaciones electromagneticas de las yemas de los dedos, esqueletos de guante y senales tactiles, lo que lo hace especialmente adecuado para escenarios de robotica y teleoperacion donde se dispone de guantes sensoriales.

El modelo se distribuye como pesos safetensors (3,7 GB en el repositorio) y requiere componentes adicionales descargados por separado: el encoder LingBot-Touch-Small y los assets SOMA-X de NVIDIA, incluyendo MHR. Incluye tambien un detector de guantes RT-DETRv2 R18 exportado como TorchScript. La licencia es Apache-2.0 para las contribuciones de TachinTech, mientras que los materiales derivados de NVIDIA mantienen su licencia OpenMDW 1.1.

Es relevante ahora porque aborda un problema especifico y poco cubierto: la reconstruccion precisa de manos en primera persona con fusion multimodal de sensores, un requisito creciente en robotica de manipulacion, captura de movimiento y entrenamiento de politicas de imitacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal de reconstruccion de pose de manos; combina encoder visual LingBot-Touch-Small con fusion de sensores; incluye detector RT-DETRv2 R18) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache-2.0 (contribuciones TachinTech); OpenMDW 1.1 para materiales NVIDIA; licencia RT-DETR para el detector |
| Formato de pesos | safetensors (modelo principal); TorchScript (detector de guantes) |

## Arquitectura y entrenamiento

La model card indica que el modelo reconstruye poses 3D de manos a partir de video estereo egocentrico calibrado. La arquitectura completa fusiona caracteristicas visuales con observaciones electromagneticas de las yemas de los dedos, esqueletos de guante y senales tactiles. Existe una opcion "vision-only" que omite el condicionamiento por sensores. El modelo se basa en NVIDIA EgoHand, modificado por TachinTech mediante entrenamiento multimodal.

Los pesos publicados en `model.safetensors` corresponden al final de la epoca 10 y no incluyen el encoder LingBot congelado, que debe descargarse por separado en una revision especifica. El detector de guantes es un RT-DETRv2 R18 entrenado y exportado por TachinTech. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El detector fue entrenado sobre guantes sensoriales; la precision con manos desnudas no ha sido establecida segun la propia model card.

## Capacidades

- Reconstruccion de poses 3D de manos a partir de video estereo egocentrico calibrado.
- Fusion multimodal: integra caracteristicas visuales con observaciones electromagneticas de yemas, esqueletos de guante y senales tactiles.
- Modo vision-only que omite el condicionamiento por sensores, para escenarios sin guantes sensoriales.
- Deteccion de guantes mediante RT-DETRv2 R18 exportado como TorchScript.
- Integracion con assets SOMA-X de NVIDIA, incluyendo el modelo de mano MHR.
- No se mencionan capacidades de generacion de texto, codigo, razonamiento, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Teleoperacion robotica: el modelo reconstruye la pose 3D de la mano del operador a partir de video estereo egocentrico y senales de guante, proporcionando una representacion precisa para mapear movimientos humanos a efectores roboticos en tiempo real.
- Entrenamiento de politicas de imitacion: al capturar poses de mano con precision mediante fusion de sensores, el modelo genera datos de demostracion etiquetados para entrenar politicas de manipulacion en robotica.
- Captura de movimiento en primera persona: grabaciones estereo egocentricas con guantes sensoriales permiten reconstruir movimientos de mano detallados para animacion, ergonomia o analisis biomecanico.
- Analisis de interaccion tactil: la fusion de senales tactiles con la reconstruccion de pose permite estudiar el contacto mano-objeto en tareas de manipulacion, util en investigacion de agarre y destreza.
- Evaluacion de destreza manual en entornos controlados: el modelo puede emplearse para medir precision y rango de movimiento en estudios de rehabilitacion o formacion con guantes sensoriales.
- Pipeline de vision por computador para robotica: el detector RT-DETRv2 R18 y el modelo de reconstruccion pueden integrarse en un sistema de percepcion que detecta guantes y estima poses en secuencias de video calibradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 3,7 GB, lo que da una referencia del espacio en disco, pero no de la VRAM necesaria en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante el repositorio de GitHub de TachinTech (`infer.py`), con dependencias PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TachinPose-VET | Reconstruccion 3D de manos multimodal (vision + sensores) | No disponible | No disponible | Apache-2.0 / OpenMDW 1.1 | Hugging Face (Tachintech/TachinPose-VET) |
| NVIDIA EgoHand | Reconstruccion de manos egocentrica (base del modelo) | No disponible | No disponible | OpenMDW 1.1 | No disponible en la informacion proporcionada |
| Alternativas de estimacion de pose de manos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El detector fue entrenado sobre guantes sensoriales; la precision con manos desnudas no ha sido establecida.
- El modo vision-only omite el condicionamiento por sensores, por lo que su precision sera presumiblemente inferior al modo con fusion completa.
- Requiere video estereo egocentrico calibrado; no funciona con video monocular ni con camaras sin calibracion.
- Los pesos publicados corresponden a la epoca 10 y excluyen el encoder LingBot congelado, que debe descargarse por separado en una revision fijada; las versiones actuales de LingBot difieren del encoder utilizado.
- La licencia es mixta: Apache-2.0 para las contribuciones de TachinTech, OpenMDW 1.1 para materiales NVIDIA y licencia RT-DETR para el detector. Es necesario revisar cada termino antes de uso comercial.
- No se han publicado benchmarks ni metricas de rendimiento en la informacion disponible.
- El modelo esta etiquetado solo para ingles, aunque su naturaleza es de vision por computador y no de procesamiento de lenguaje.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de modelos de lenguaje, pero no se dispone de informacion sobre sesgos en la reconstruccion de poses.

## Enlaces

- Hugging Face: https://huggingface.co/Tachintech/TachinPose-VET
- Repositorio de inferencia: https://github.com/TachinTech/TachinPose-VET
- Encoder LingBot-Touch-Small: https://huggingface.co/robbyant/lingbot-touch-small/tree/38cca106c5a989a7bb973d20b2d65027b4b2a2b4
- Assets SOMA-X (NVIDIA): https://huggingface.co/nvidia/SOMA-X/tree/v0.3.3
- RT-DETRv2: https://github.com/lyuwenyu/RT-DETR
