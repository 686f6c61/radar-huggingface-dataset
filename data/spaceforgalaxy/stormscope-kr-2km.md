# spaceforgalaxy/stormscope-kr-2km

## Resumen

StormScope-KR 2 km es un modelo de nowcasting meteorológico desarrollado por el usuario spaceforgalaxy (repositorio GitHub jinkooY/stormscope-kr) como un ajuste fino del modelo NVIDIA StormScope GOES-MRMS, concretamente de los expertos `3km_10min_flash`. El modelo predice a 0-2 horas, con pasos de 10 minutos, imágenes de satélite GK2A AMI y reflectividad de radar de la KMA sobre una rejilla Lambert conformal de 2 km (368 × 384 celdas, centrada en 35,9 °N 127,8 °E) para la península de Corea.

El modelo resuelve el problema de la predicción inmediata de precipitación y nubosidad convectiva en una región donde el modelo base (entrenado sobre datos de Estados Unidos, GOES y MRMS) no rinde adecuadamente sin adaptación. Para ello se aplicó un ajuste fino con LoRA en dos etapas sobre 538 episodios de datos coreanos de 2021-2025, incluyendo episodios convectivos, nieve invernal de Yeongdong, frentes estratiformes y negativos duros secos.

Es relevante porque demuestra que es posible adaptar modelos de nowcasting de código abierto a dominios regionales con recursos modestos (un solo acelerador AMD MI300X) y porque publica checkpoints, pipeline de entrenamiento y evaluación. Se distribuye como paquete `flash-mdlus-v1` cargable con earth2studio y se etiqueta explícitamente como vista previa de investigación, no como pronóstico oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la del modelo base NVIDIA StormScope; atención de vecindad tipo NATTEN, sustituida por SDPA exacta en el ajuste) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de series temporales espaciales; horizonte de 0-2 h en 12 pasos de 10 min) |
| Tipos de cuantizacion | No disponible (checkpoints en formato `.mdlus`; inferencia con `amp=True` en bf16) |
| Idiomas soportados | en, ko (según etiquetas de la model card) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | `.mdlus` (paquete earth2studio `flash-mdlus-v1`), más ficheros `.npy` de normalización y campos estáticos |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/stormscope-goes-mrms`, versión `3km_10min_flash`, con tres expertos por componente (satélite y radar). La arquitectura subyacente no se detalla en la información disponible más allá de que emplea atención de vecindad NATTEN, que durante el ajuste se reemplazó por una atención de vecindad SDPA exacta para compatibilidad con ROCm. El ajuste se realizó con LoRA en dos etapas: la etapa A aplica coincidencia de flujo-velocidad por intervalos sobre cada experto Flash y la etapa B realiza un rollout multi-paso desenrollado optimizando afCRPS. Los checkpoints publicados corresponden a la etapa B.

Los datos de entrenamiento son 538 episodios de 2021-2025 con imágenes GK2A AMI, composites de radar KMA y rayos: 204 convectivos, 154 de nieve invernal de Yeongdong, 118 frontales/estratiformes y 62 negativos duros secos. El split es a nivel de episodio: 372 de entrenamiento, 90 de validación y 76 de test. Se introdujo una normalización de coordenadas específica para Corea (`kr_v1`) y campos estáticos coreanos (topografía y mapa de proximidad de radares). El entrenamiento se ejecutó en una AMD Instinct MI300X con ROCm y bf16. El modelo satelital usa un mapeo de canales GK2A a GOES-ABI (abi01c←VI004, abi02c←VI006, abi03c←VI008, abi07c←SW038, abi08c←WV063, abi09c←WV069, abi10c←WV073, abi13c←IR105).

## Capacidades

- Predicción de imágenes de satélite GK2A AMI en 8 canales (visible, vapor de agua e infrarrojo) a 0-2 h con pasos de 10 minutos.
- Predicción de reflectividad de radar KMA (composites CMX/HSR) y actividad de rayos en la misma rejilla y horizonte.
- Rollout acoplado de 12 pasos: la salida del modelo satelital alimenta al de radar en cada paso.
- Soporte de ejecución en earth2studio mediante `StormScopeGOES.load_model` y `StormScopeMRMS.load_model` con `model_name="3km_10min_flash"`.
- Compatibilidad con ROCm mediante `stormscope_kr.model.rocm_compat.configure_natten_backend("sdpa")`.
- Capacidad de ejecución en VRAM reducida (`--low-vram`, dos fases) para GPUs de consumo.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje; es un modelo numérico de predicción.

## Casos de uso

- Nowcasting de convección en la península de Corea: el modelo genera predicciones de reflectividad radar y satélite cada 10 minutos hasta 2 horas, útil para alertas tempranas de tormentas en una rejilla de 2 km que resuelve estructuras convectivas.
- Predicción de nieve invernal en la región de Yeongdong: el ajuste incluye 154 episodios específicos de nieve, lo que permite anticipar bandas de precipitación nival en esa zona costera montañosa.
- Monitorización de nubosidad por satélite: la predicción de temperatura de brillo en canales IR y WV permite anticipar la evolución de la cubierta nubosa para operaciones aeroportuarias o agrícolas.
- Investigación en adaptación de dominio de modelos meteorológicos: el pipeline publicado (LoRA en dos etapas, normalización de coordenadas regional, sustitución de atención) sirve como referencia para adaptar StormScope a otras regiones.
- Evaluación comparativa de modelos de nowcasting: el paquete incluye scripts de inferencia y evaluación que permiten reproducir las métricas RMSE y CSI frente al modelo original y a la persistencia.
- Despliegue en estaciones locales con GPU de consumo: con ~3,1 GiB de VRAM pico y ~1,3 min por pronóstico en una RTX 3060 de 6 GB, es viable en equipos modestos para investigación o prototipos operativos.
- Integración en earth2studio: al ser un paquete `flash-mdlus-v1`, se puede encadenar con otros modelos y utilidades del ecosistema earth2studio para experimentos multimodelo.

## Benchmarks y rendimiento

Satélite, casos en vivo del 2 de diciembre de 2026 (22 casos), RMSE de temperatura de brillo, 1 miembro:

| Canal | Plazo | Este modelo | Original EE. UU. | Persistencia |
|---|---|---|---|---|
| IR 10,5 µm | +30 min | 4,12 K | 4,55 K | 6,21 K |
| IR 10,5 µm | +60 min | 5,82 K | 6,61 K | 7,36 K |
| IR 10,5 µm | +120 min | 7,63 K | 9,61 K | 8,82 K |
| SW 3,8 µm | +120 min | 6,79 K | 8,66 K | 8,95 K |
| WV 6,9 µm | +120 min | 1,87 K | 2,05 K | 2,48 K |

Split de test retenido (76 casos), IR 10,5 µm RMSE: 4,21 / 6,35 / 9,09 K a +30 / +60 / +120 min (original EE. UU. zero-shot: 20,3 / 21,5 / ~21,5 K).

Radar, mismo día en vivo (16 casos puntuables), CSI a 20 dBZ y +60 min:

| Configuración | CSI20 +60 min |
|---|---|
| Este paquete (mapa de proximidad de entrenamiento) | 0,337 |
| Este paquete (mapa público de 26 sitios) | 0,338 |
| Original EE. UU. GOES-MRMS | 0,262 |

Split de test retenido: CSI20 +60 min 0,540; ratio de retención de eco en estación fría 1,19 (+60 min) y 1,34 (+120 min).

## Requisitos de hardware

- VRAM estimada: ~3,1 GiB de VRAM reservada pico en una RTX 3060 de 6 GB con `--low-vram` (ejecución en dos fases, 1 miembro, 12 pasos).
- GPU recomendadas: AMD Instinct MI300X (usada en entrenamiento con ROCm); para inferencia, GPUs de consumo como RTX 3060 6 GB son suficientes en modo de VRAM reducida. No se especifican requisitos para A100/H100.
- Cabe en GPU de consumo: sí, confirmado en RTX 3060 6 GB.
- Opciones de despliegue: earth2studio (carga mediante `Package` y `load_model`), con soporte ROCm mediante `configure_natten_backend("sdpa")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ~1,3 min por pronóstico de 12 pasos en RTX 3060 6 GB en modo de VRAM reducida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StormScope-KR 2 km | No disponible | 0-2 h, pasos de 10 min | IR 10,5 µm +60 min: 5,82 K; CSI20 +60 min: 0,337 | NVIDIA Open Model License | Hugging Face (spaceforgalaxy/stormscope-kr-2km) |
| NVIDIA StormScope GOES-MRMS (base) | No disponible | 0-2 h, pasos de 10 min | IR 10,5 µm +60 min: 6,61 K; CSI20 +60 min: 0,262 | NVIDIA Open Model License | Hugging Face (nvidia/stormscope-goes-mrms) |
| Persistencia (baseline) | No aplica | 0-2 h | IR 10,5 µm +60 min: 7,36 K | No aplica | No aplica |

No se dispone de información sobre otros modelos de nowcasting comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Vista previa de investigación: no es un pronóstico oficial y no debe usarse como única fuente para decisiones operativas o de seguridad.
- La validación en vivo cubre un solo día de invierno (2 de diciembre de 2026); no hay validación en vivo para convección estival, aunque el split de test incluye episodios convectivos de verano.
- Es obligatorio aplicar la normalización de coordenadas `kr_v1` en ambos modelos y sustituir las rejillas de CONUS por la rejilla coreana; de lo contrario las salidas son incorrectas de forma silenciosa.
- El mapa de proximidad de radar usado en entrenamiento tiene 30 sitios, mientras que el código público usa 26 sitios de la API de KMA; la diferencia en CSI es pequeña (0,337 frente a 0,338) pero debe tenerse en cuenta.
- El modelo satelital de la etapa A puntuó mejor en validación pero no se conservó en esta ejecución; solo se publican los checkpoints de la etapa B.
- Sesgos conocidos: no se documentan sesgos específicos más allá de la limitación de muestra estacional.
- Riesgo de alucinación: no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de generar estructuras de precipitación plausibles pero incorrectas en regímenes no representados en el entrenamiento.
- Restricciones de licencia: NVIDIA Open Model License; debe revisarse para uso comercial.
- En AMD ROCm es necesario configurar el backend de atención SDPA antes de la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spaceforgalaxy/stormscope-kr-2km
- Modelo base: https://huggingface.co/nvidia/stormscope-goes-mrms
- Repositorio GitHub (código, pipeline y evaluación): https://github.com/jinkooY/stormscope-kr
- earth2studio: https://github.com/NVIDIA/earth2studio
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
