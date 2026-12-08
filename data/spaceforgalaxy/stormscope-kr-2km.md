# spaceforgalaxy/stormscope-kr-2km

## Resumen

StormScope-KR 2 km es un modelo de nowcasting meteorológico desarrollado por el usuario spaceforgalaxy (repositorio GitHub jinkooY/stormscope-kr) como un ajuste fino del modelo base nvidia/stormscope-goes-mrms de NVIDIA. Genera pronósticos de precipitación y nubosidad a 0-2 horas de horizonte, con pasos de 10 minutos, sobre la península de Corea en una rejilla Lambert conformal de 2 km de resolución (368 × 384 celdas, centrada en 35,9 °N 127,8 °E). El modelo predice de forma acoplada imágenes del satélite geoestacionario GK2A AMI (mapeadas al layout de canales GOES-ABI) y reflectividad de radar de la agencia meteorológica coreana KMA.

Técnicamente se distribuye como un paquete earth2studio de tipo flash-mdlus-v1 con seis checkpoints (tres expertos para el modelo satelital y tres para el de radar), heredando la arquitectura del StormScope original de NVIDIA. El ajuste se realizó mediante LoRA en dos etapas sobre 538 episodios coreanos de 2021-2025, e incorpora una normalización de coordenadas específica (kr_v1) y campos estáticos como topografía y proximidad a radares.

Su relevancia radica en que adapta un modelo de nowcasting entrenado sobre datos estadounidenses (GOES y MRMS) a una región con infraestructura de observación distinta, demostrando mejoras sustanciales frente al modelo original en cero-shot: reducciones de RMSE de hasta un 60 % en el test retenido y un CSI a 20 dBZ de 0,540 frente a 0,262 del original. Se trata, no obstante, de una previsualización de investigación con validación en vivo limitada a un único día de invierno.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la del base nvidia/stormscope-goes-mrms; atención de vecindad con backend NATTEN/SDPA) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplicable (modelo de nowcasting; horizonte de 12 pasos de 10 min = 2 h) |
| Tipos de cuantización | No disponible (checkpoints en formato mdlus; inferencia con amp=True en bf16) |
| Idiomas soportados | No aplicable (modelo meteorológico, no lingüístico) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | `.mdlus` (paquete earth2studio), más `registry.json`, `*_means.npy`, `*_stds.npy`, `topo.npy` |

## Arquitectura y entrenamiento

El modelo parte de los expertos `3km_10min_flash` del paquete nvidia/stormscope-goes-mrms (earth2studio 0.20.0). Se ajustó mediante LoRA en dos etapas: una Stage A de matching de velocidad de flujo por intervalo para cada experto Flash, y una Stage B de rollout multi-paso desenrollado con función de pérdida afCRPS. Los checkpoints publicados corresponden a la Stage B. La inferencia sustituye la atención de vecindad NATTEN por una atención de vecindad exacta vía SDPA, lo que permite ejecución en ROCm (AMD) además de CUDA.

Los datos de entrenamiento consisten en 538 episodios de 2021-2025 con imágenes GK2A AMI, composites de radar KMA y rayos, clasificados en 204 convectivos, 154 de nieve invernal Yeongdong, 118 frontales/estratiformes y 62 negativos duros secos. El split es a nivel de episodio: 372 entrenamiento, 90 validación y 76 test. El entrenamiento se ejecutó en una AMD Instinct MI300X con bf16. Se introduce una normalización de coordenadas coreana (`kr_v1`: latitud central 36,0, escala 15,0, longitud central 127,5, escala 36,0) y campos estáticos coreanos (topografía y mapa de proximidad a radares construido con 30 sitios, aunque el código público usa 26).

## Capacidades

- Nowcasting acoplado de nubosidad satelital (canales IR 10,5 µm, SW 3,8 µm, WV 6,9 µm y otros del layout ABI) y reflectividad de radar a 0-2 h en pasos de 10 min.
- Pronóstico determinista con un miembro de ensamblado; rollout acoplado GOES → MRMS en cada paso.
- Predicción de precipitación convectiva, nieve invernal, sistemas frontales y estratiformes.
- Entrada de campos estáticos (topografía, proximidad a radar) y normalización de coordenadas configurable.
- Compatibilidad con earth2studio mediante `StormScopeGOES.load_model` y `StormScopeMRMS.load_model`.
- Ejecución en GPU de consumo con modo `--low-vram` de dos fases.
- Soporte de ROCm mediante `configure_natten_backend("sdpa")`.
- No soporta tool calling, agentes ni capacidades lingüísticas: es un modelo numérico meteorológico.

## Casos de uso

- Nowcasting operativo de precipitación en la península de Corea: generación de campos de reflectividad a 10-120 min para alimentar sistemas de alerta temprana de lluvia intensa, aprovechando la rejilla de 2 km y el CSI20 de 0,540 en test.
- Predicción de nieve en la región de Yeongdong: el modelo incluye 154 episodios de nieve invernal en entrenamiento, lo que lo hace adecuado para anticipar acumulación en zonas montañosas costeras.
- Monitorización de nubosidad para aeropuertos: los pronósticos de temperatura de brillo en IR 10,5 µm y WV 6,9 µm permiten anticipar techos nubosos y visibilidad a corto plazo.
- Investigación en adaptación de modelos meteorológicos: sirve como caso de estudio de fine-tuning LoRA con normalización de coordenadas y campos estáticos regionales sobre un modelo base estadounidense.
- Validación y comparación de fuentes de observación: el mapeo GK2A → GOES-ABI permite estudiar la transferibilidad entre constelaciones geoestacionarias.
- Integración en pipelines earth2studio: el paquete es cargable directamente en flujos de inferencia existentes, facilitando prototipos de pronóstico a 2 h con hardware modesto (3,1 GiB de VRAM en RTX 3060).
- Docencia y experimentación con nowcasting por satélite: el bajo coste de inferencia (1,3 min por pronóstico de 12 pasos en una GPU de 6 GB) permite ejecuciones repetidas en entornos académicos.

## Benchmarks y rendimiento

**Satélite** (casos en vivo del 2026-12-02, 22 casos, RMSE de temperatura de brillo, 1 miembro):

| Canal | Plazo | Este modelo | Original EE. UU. | Persistencia |
|---|---|---|---|---|
| IR 10,5 µm | +30 min | 4,12 K | 4,55 K | 6,21 K |
| IR 10,5 µm | +60 min | 5,82 K | 6,61 K | 7,36 K |
| IR 10,5 µm | +120 min | 7,63 K | 9,61 K | 8,82 K |
| SW 3,8 µm | +120 min | 6,79 K | 8,66 K | 8,95 K |
| WV 6,9 µm | +120 min | 1,87 K | 2,05 K | 2,48 K |

Test retenido (76 casos): IR 10,5 µm RMSE 4,21 / 6,35 / 9,09 K a +30 / +60 / +120 min; el original en cero-shot obtiene 20,3 / 21,5 / ~21,5 K.

**Radar** (mismo día en vivo, 16 casos puntuables, CSI a 20 dBZ, +60 min):

| Configuración | CSI20 +60 min |
|---|---|
| Este paquete (mapa de proximidad de entrenamiento) | 0,337 |
| Este paquete (mapa público de 26 sitios) | 0,338 |
| Original GOES-MRMS (cero-shot) | 0,262 |

Test retenido: CSI20 +60 min 0,540; ratio de retención de eco en estación fría 1,19 (+60 min) y 1,34 (+120 min).

## Requisitos de hardware

- VRAM estimada: ~3,1 GiB de pico reservado en ejecución de dos fases (`--low-vram`) con 1 miembro y 12 pasos.
- GPU de referencia del autor: RTX 3060 de 6 GB (portátil), con latencia de ~1,3 min por pronóstico completo.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para el modo de bajo consumo; A100, H100 o MI300X para ejecuciones con más miembros o sin restricción de memoria.
- Cabe en GPU de consumo: sí, validado en RTX 3060 de 6 GB.
- Opciones de despliegue: earth2studio (carga vía `Package` y `load_model`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo). Compatible con CUDA y ROCm (con `configure_natten_backend("sdpa")`).
- Throughput: no disponible más allá del dato de 1,3 min por pronóstico de 12 pasos en RTX 3060.

## Comparativa con modelos similares

| Modelo | Resolución / rejilla | Horizonte | Datos de entrenamiento | Licencia | CSI20 +60 min (radar) |
|---|---|---|---|---|---|
| StormScope-KR 2 km | 2 km, 368 × 384, Corea | 0-2 h, pasos de 10 min | 538 episodios coreanos 2021-2025 | NVIDIA Open Model License | 0,337-0,338 |
| nvidia/stormscope-goes-mrms (original) | 3 km, CONUS | 0-2 h, pasos de 10 min | Datos GOES/MRMS EE. UU. | NVIDIA Open Model License | 0,262 (cero-shot en Corea) |
| Persistencia (baseline) | — | — | — | — | No disponible (solo RMSE satelital) |

No se dispone de datos de otros modelos de nowcasting coreanos comparables en la información proporcionada.

## Limitaciones y advertencias

- La validación en vivo se limita a un único día de invierno (2026-12-02); no hay validación en vivo para convección estival, Changma ni tifones.
- El radar sobreestima el área de eco a +120 min (sesgo de frecuencia 1,34 en test).
- El modelo satelital presenta un sesgo cálido a plazos largos (+1,9 K en IR 10,5 µm a +120 min en casos en vivo).
- Es una previsualización de investigación, no un pronóstico oficial; no debe usarse para decisiones operativas sin validación adicional.
- Requiere configurar la normalización `kr_v1` en ambos modelos y sustituir los buffers de rejilla CONUS por la rejilla coreana; de lo contrario los resultados son incorrectos de forma silenciosa.
- El mapa de proximidad a radar de entrenamiento usa 30 sitios, mientras que el código público construye 26; la diferencia en CSI es pequeña (≤0,006 por caso) pero debe tenerse en cuenta.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; debe revisarse el enlace oficial antes de cualquier despliegue productivo.
- El checkpoint satelital publicado corresponde a Stage B, aunque Stage A puntuó mejor en validación y no se conservó en esta ejecución.
- No se documentan sesgos demográficos ni lingüísticos por tratarse de un modelo físico; los sesgos relevantes son los meteorológicos indicados (sobreestimación de área de eco, sesgo cálido satelital).

## Enlaces

- Hugging Face: https://huggingface.co/spaceforgalaxy/stormscope-kr-2km
- Repositorio GitHub (código, pipeline y evaluación): https://github.com/jinkooY/stormscope-kr
- Modelo base: https://huggingface.co/nvidia/stormscope-goes-mrms
- earth2studio: https://github.com/NVIDIA/earth2studio
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
