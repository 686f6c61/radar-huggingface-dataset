# xiang3340/Metric6D-Omni

## Resumen

Metric6D-Omni es un repositorio de checkpoints de estimacion de pose 6D para robotica, publicado por el usuario xiang3340 bajo licencia Apache 2.0 y desarrollado en el repositorio `gaoxiang12/metric6d_dev`. El repositorio agrupa cinco checkpoints de inferencia autocontenidos de tres familias distintas: Metric6D-Base, Metric6D-Omni-Base y Metric6D-Omni-H+, todos ellos con backbone ViT (DINOv3 ViT-B/16 o ViT-H/16+) orientados a estimar la pose 6D de objetos a partir de imagenes RGB o RGB-D.

La propuesta tecnica se apoya en dos configuraciones de tamano: una variante ligera de 171 M de parametros a 256 px, pensada para tiempo real, y una variante de 1 181 M de parametros a 320 px, orientada a precision maxima y a escenarios con oclusion, transparencia y reflexiones especulares. El modelo esta disenado para tareas de manipulacion robotica (VLAs, agarre, tracking de objeto dual-anchor) y evaluacion en los conjuntos de referencia BOP, ClearPose, TRansPose y RH20T.

Es relevante porque publica pesos de inferencia verificados con hashes SHA-256, sin estados de optimizador, y porque la variante Metric6D-Base se anuncia como entrenada unicamente con datos sinteticos sin fugas, compatible con la rama open source de Metric6D. No se dispone de informacion sobre idiomas, arquitectura interna detallada ni datos de entrenamiento mas alla de lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv3) con cabeza de estimacion de pose 6D; variantes ViT-B/16 a 256 px y ViT-H/16+ a 320 px |
| Parametros totales | 1 181 M (Metric6D-Omni-H+ / HPlus-Soup); 171 M (Metric6D-Omni-Base / Base-BOP2k); 169 M (Metric6D-Base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), formatos `metric6d-omni-inference-v1` y `metric6d-inference-v1`; BF16 y FP32 |

## Arquitectura y entrenamiento

El repositorio distribuye checkpoints de inferencia independientes basados en backbones ViT de la familia DINOv3: ViT-H/16+ a resolucion de 320 px para las variantes Omni-H+ (1 181 M de parametros, BF16, 2,20 GB) y ViT-B/16 a 256 px para las variantes Omni-Base (171 M, BF16, 326 MB) y Metric6D-Base (169 M, FP32, 647 MB). Los checkpoints contienen pesos EMA sin estados de optimizador y declaran haberse verificado frente a los checkpoints completos de entrenamiento; los archivos tienen hash SHA-256 publicado en la model card.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (lo cual, en un modelo de vision y pose 6D, no seria el esquema habitual). Si se explicita que Metric6D-Base se entrena con datos 100 % sinteticos y sin fugas, y que las variantes Omni incorporan evaluacion en conjuntos reales y de robotica como RH20T, AgiBot, GigaHands, PACE y VLA-Pilot, asi como escenarios de transparencia y superficies especulares (ClosePose, TRansPose). Tampoco se describen innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Estimacion de pose 6D de objetos a partir de imagenes RGB y RGB-D.
- Operacion en modo multi-vista puro RGB (se reporta el resultado para V=3 en ClearPose y TRansPose).
- Evaluacion con metricas de precisión metricas metricas de BOP (AP, AP-mm) y con metricas de tracking (AUC50, LostAUROC).
- Escenarios de dominio abierto con transparencia y superficies especulares (variante HPlus-Soup).
- Seguimiento de objetos con anclajes duales (Dual-Anchor Tracking) y modo few-shot con modelo libre (Axis 4 Model-Free Few-Shot).
- Integracion en pipelines de robotica y vision artificial en dispositivos de produccion, con variantes rapidas (~37–60 FPS en ciertos escenarios compilados).
- No se documentan capacidades de texto, lenguaje natural, tool calling, agentes, audio ni vision generativa.

## Casos de uso

- Manipulacion robotica en tiempo real: usar `Metric6D-Omni-Base-BOP2k.pt` (171 M, BF16, 326 MB) para ejecutar estimacion de pose 6D a velocidad cercana a tiempo real en el bucle de control de un brazo robotico, aprovechando su tamano reducido y su compatibilidad con tarjetas de consumo.
- Localizacion de piezas industriales en lineas de montaje: emplear `Metric6D-Base.pt` para entornos BOP-Industrial, donde el entrenamiento puramente sintetico evita necesidad de anotacion real y el modelo reporta 93,21 AP / 87,16 AP-mm con una velocidad 3,6 veces superior a la variante H+.
- Agarre de objetos transparentes o brillantes: aplicar `Metric6D-Omni-HPlus-Soup.pt` en tareas de bin picking con botellas, cristal o piezas metalicas, donde los datos de entrenamiento sintetico suelen degradarse y la variante Soup reporta resultados superiores en ClearPose y TRansPose.
- Seguimiento de objeto en brazos roboticos de alta precision: usar `Metric6D-Omni-Base.pt` en su modo Dual-Anchor Tracking, adecuado para tareas de ensamblaje donde se requiere mantener la pose estimada a 45–60 FPS tras perdidas de visibilidad.
- Integracion en sistemas VLA (Vision-Language-Action) de manipulacion generalista: utilizar la variante HPlus para suministrar estimaciones de pose 6D a un agente de lenguaje visual, con evaluacion reportada en RH20T, AgiBot, GigaHands, PACE y VLA-Pilot.
- Verificacion de calidad de piezas en inspeccion industrial con camaras multi-vista: usar el modo multi-vista puro RGB (V=3) para reducir ambiguedad de posicion en piezas simetricas, con `Metric6D-Omni-HPlus-Soup.pt` y `Metric6D-Omni-Base.pt`.

## Benchmarks y rendimiento

Los datos estan extraidos de la model card del autor.

| Modelo | Conjunto o metrica | Resultado |
|---|---|---|
| Metric6D-Omni-HPlus-v3 | BOP 13-set | 53,26 / 91,28 (IND-3 95,52 / 99,72; ITODD-MV 95,3 / 99,4) |
| Metric6D-Omni-HPlus-v3 | RH20T / AgiBot / GigaHands / PACE / VLA-Pilot | AUROC 0,908 – 1,000 |
| Metric6D-Omni-HPlus-Soup | RoboPose-Eval Gated RGB-D | 95,32 / 74,40 (ClearPose 90,74 / 60,31; TRansPose 96,43 / 83,36) |
| Metric6D-Omni-HPlus-Soup | Multi-View Pure RGB (V=3) | 96,97 / 84,03 (ClearPose z=1,64 mm) |
| Metric6D-Omni-Base | qdepth | 88,69 / 52,94 |
| Metric6D-Omni-Base | Gated RGB-D | 74,36 AP-mm |
| Metric6D-Omni-Base | Axis 4 Model-Free Few-Shot (M=4+QD) | 73,69 / 28,02 |
| Metric6D-Omni-Base | Axis 5 Dual-Anchor Tracking | 45,2 FPS (compilado) / 60,5 FPS (CAD) |
| Metric6D-Omni-Base-BOP2k | BOP 13-set | 48,71 / 90,10 |
| Metric6D-Omni-Base-BOP2k | Axis 5 Dual-Anchor | AUC50 72,02; LostAUROC 0,9665; 37,0 FPS |
| Metric6D-Base | BOP-Industrial E2E | 93,21 AP / 87,16 AP-mm (3,6x mas rapido que H+) |

No se han publicado resultados de benchmarks MMLU, HumanEval o GSM8K porque no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,2 GB para los checkpoints HPlus BF16 (1 181 M parametros) y menos de 0,5 GB para los checkpoints Base BF16 (171 M). No hay cuantizaciones publicadas, por lo que los pesos se manejan en BF16 o FP32.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM para Base; se recomienda entorno CUDA con BF16 para HPlus, con posibilidad de ejecucion en GPU de consumo (RTX 3090/4090) y en GPUs de datacenter (A100/H100/L40S).
- Es viable ejecutar variantes Base en GPUs de consumo como RTX 3060, RTX 4060 o incluso iGPU si se reduce resolucion, aunque no se aportan cifras medidas.
- Despliegue: se sugiere integracion en PyTorch; no hay soporte oficial de llama.cpp, Ollama, TGI o vLLM declarado en la model card, dado que no es un modelo de lenguaje.
- Latencia y throughput: la variante Base reporta 37,0 FPS en Dual-Anchor (AUC50 72,02) y 45,2 FPS en compilado (60,5 FPS con CAD), y Metric6D-Base se declara 3,6x mas rapido que H+; no se ofrecen cifras de latencia absoluta para HPlus.
- Descarga: aproximadamente 6,1 GB totales para el repositorio, distribuidos en 5 checkpoints. Se proporciona integracion con `huggingface_hub.hf_hub_download` y verificacion con `sha256sum`.

## Comparativa con modelos similares

No se dispone de comparativas directas con otros modelos publicados en la informacion proporcionada; las metricas se presentan unicamente contra los propios checkpoints.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Metric6D-Omni-HPlus-v3 | 1 181 M | no disponible | BOP 13-set 53,26 / 91,28 | Apache 2.0 | HF (`.pt`, BF16) |
| Metric6D-Omni-Base | 171 M | no disponible | BOP 13-set no aplicable; Gated RGB-D 74,36 AP-mm | Apache 2.0 | HF (`.pt`, BF16) |
| Metric6D-Base | 169 M | no disponible | BOP-Industrial 93,21 AP / 87,16 AP-mm | Apache 2.0 | HF (`.pt`, FP32) |
| Metric6D-Omni-Base-BOP2k | 171 M | no disponible | BOP 13-set 48,71 / 90,10 | Apache 2.0 | HF (`.pt`, BF16) |
| Metric6D-Omni-HPlus-Soup | 1 181 M | no disponible | RoboPose-Eval 95,32 / 74,40 | Apache 2.0 | HF (`.pt`, BF16) |

## Limitaciones y advertencias

- Sesgos conocidos: se evalua principalmente en dominios BOP, ClearPose, TRansPose y conjuntos roboticos; no se documentan sesgos especificos, pero la generalizacion fuera de esos dominios no esta cuantificada.
- Riesgo de alucinacion: en un modelo de pose 6D, la prediccion erronea equivale a estimaciones de pose incorrectas; no se reportan tasas de fracaso ni intervalos de confianza.
- Limitaciones de contexto e idioma: el concepto de longitud de contexto no aplica; el modelo es de vision y no soporta lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las variantes Omni podrian incorporar datos con terminos especificos de sus respectivos datasets (RH20T, GigaHands, PACE, TRansPose, ClearPose), no detallados en la model card.
- Caveats para produccion: los checkpoints se publican como pesos de inferencia; no se documenta recomendacion de compilacion, cuantizacion INT8/FP8 ni resultados de robustez en camaras reales. No se incluyen scripts de inferencia, entrenamiento ni calibracion en el repositorio; se remite al repositorio `gaoxiang12/metric6d_dev` como fuente de desarrollo.
- No se garantiza soporte a camaras RGB-D concretas ni a modelos de calibracion especificos; cualquier integracion debe asumir preprocesado propio.
- El autor es un usuario individual (`xiang3340`) y el repositorio no esta afiliado oficialmente a Google DeepMind ni a DINOv3; los resultados no han sido replicados de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiang3340/Metric6D-Omni
- Repositorio de desarrollo citado: `gaoxiang12/metric6d_dev` (no se proporciona URL completa en la informacion)
- Paper: no disponible
- Blog o demo: no disponible
- Otros repositorios: no disponible
