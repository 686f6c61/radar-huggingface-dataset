# nguyenldavid/medevi-louise-1.0

## Resumen

Medevi-Louise-1.0 es un clasificador de texto biomedico disenado especificamente para el cribado (screening) de titulos y resumenes en revisiones sistematicas. Lo desarrolla el autor independiente nguyenldavid dentro de la familia Medevi 1.0, y su proposito es automatizar la fase de title-abstract screening, que en una revision Cochrane tipica implica filtrar miles de citas para retener las potencialmente relevantes. El modelo se distribuye como ONNX INT8 dinamico de 117 MB y funciona exclusivamente en CPU, sin PyTorch ni GPU.

Tecnicamente es un conjunto de fusion Soft-OR de dos encoders destilados: BioLinkBERT-12L con contexto de 512 tokens (103,5 MB) y ELECTRA-12L con contexto de 256 tokens (13,4 MB). El autor lo presenta como el modelo "flagship" de su linea CPU, orientado a despliegue en portatiles y entornos sin acelerador. Su relevancia radica en que prioriza una sensibilidad alta (hasta el 99,8% en su conjunto de evaluacion) frente a la especificidad, un compromiso habitual en cribado de evidencia donde el coste de descartar un estudio relevante es alto.

El modelo esta pensado para investigadores y equipos que necesitan prefiltrar grandes volumenes de citas antes de la revision humana. No es un modelo generativo ni un LLM: es un clasificador binario de inclusion/exclusion con umbrales ajustables y calibracion isotonica de probabilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusion Soft-OR de dos encoders transformer (BioLinkBERT-12L@512 + ELECTRA-12L@256), exportados a ONNX |
| Parametros totales | no disponible (pesos INT8: 103,5 MB BioLinkBERT + 13,4 MB ELECTRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (rama BioLinkBERT) y 256 tokens (rama ELECTRA) |
| Tipos de cuantizacion | INT8 dinamica (ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo combina dos encoders tipo transformer mediante una fusion Soft-OR: cada rama produce una puntuacion de inclusion y la fusion toma el maximo suavizado, de modo que basta con que una rama detecte evidencia de relevancia para elevar la puntuacion. La rama principal es BioLinkBERT-12L (variante de BERT preentrenada con conocimiento biomedico y enlaces documentales), con ventana de 512 tokens; la secundaria es ELECTRA-12L con ventana de 256 tokens, mas ligera y rapida.

Segun la model card, ambos componentes son versiones destiladas (se citan como "distilled") de los modelos base michiyasunaga/BioLinkBERT-base y google/electra-small-discriminator. La salida incluye una calibracion isotonica ajustada sobre validacion, que segun el autor reduce el ECE de 0,4575 a 0,0189 (factor 24,2x), y un ajuste opcional de prevalencia previa tipo Bayes. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF/DPO (no aplicable a un clasificador de este tipo). El autor menciona un conjunto de evaluacion propio, Medevi-Screen-100, con 100 revisiones y 3.208 citas.

## Capacidades

- Clasificacion binaria de inclusion/exclusion de titulos y resumenes biomedicos para revisiones sistematicas.
- Cribado con sensibilidad objetivo ajustable (0,50 a 0,999) o especificidad objetivo (0,05 a 0,95).
- Re-umbralizacion sin re-inferencia: permite recalcular decisiones a partir de las puntuaciones crudas.
- Probabilidades calibradas de inclusion (`calibrated_prob`) separadas de la puntuacion cruda (`raw_score`), con ajuste opcional de prevalencia previa.
- Presets de umbral bloqueados (`val_lcb_tau95`, `val_lcb_tau98`, `val_lcb_tau99`, `val_lcb_tau995`, `val_tauJ`).
- Ejecucion completamente offline en CPU, sin dependencia de PyTorch ni GPU.
- Procesamiento por lotes de citas (rendimiento declarado de 10.000 citas en 7,3 minutos con 16 hilos de CPU).
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es exclusivamente un clasificador.

## Casos de uso

- Prefiltrado en revisiones sistematicas Cochrane: el modelo criba lotes de miles de citas a sensibilidad alta (por ejemplo, 0,99) para reducir el volumen que llega a la revision por pares humana, manteniendo una tasa de falsos negativos muy baja.
- Cribado rapido en revisiones exploratorias: con umbrales de sensibilidad mas laxos (0,95) y mayor especificidad, se acelera la fase inicial de seleccion en revisiones con plazos ajustados.
- Despliegue en portatiles sin GPU: investigadores en campo o con equipos modestos pueden ejecutar el cribado completo en local gracias a su formato ONNX INT8 y su tamano de 117 MB.
- Integracion en pipelines de evidencia viva (living reviews): la re-umbralizacion sin re-inferencia permite reajustar decisiones cuando cambian los criterios de inclusion sin recalcular puntuaciones.
- Triaje de alertas bibliograficas: clasificar automaticamente articulos nuevos de PubMed u otras fuentes frente a un protocolo de revision concreto para priorizar la lectura.
- Auditoria y reproducibilidad metodologica: las probabilidades calibradas y los presets de umbral facilitan documentar y reproducir el criterio de cribado en publicaciones.
- Filtrado previo a modelos generativos: usar el clasificador como primera etapa barata en CPU para descartar citas irrelevantes antes de pasar las candidatas a un LLM de razonamiento, reduciendo coste de API.

## Benchmarks y rendimiento

Resultados declarados por el autor en Medevi-Screen-100 (100 revisiones no vistas, 9 disenos clinicos, 3.208 citas), comparados con LLMs de razonamiento y modelos base sin ajustar:

| Sistema | Coste API / 10k | Sens (%) | Spec (%) | Youden J (%) | Revisiones <99% |
|---|---|---|---|---|---|
| GPT-6-Luna (xhigh) | 5,28 $ | 76,6 | 79,5 | 56,2 | 61/100 |
| Kimi K3.1 Pro (NIM) | 0 $ | 80,8 | 79,4 | 60,2 | 51/100 |
| GPT-6.2-Sol (xhigh) | 79,58 $ | 82,4 | 78,4 | 60,8 | 50/100 |
| GPT-6.2-Astra (xhigh) | 227,44 $ | 83,7 | 77,2 | 60,8 | 46/100 |
| pplx-decider-flash-v1.3 (4,5B) | 0 $ | 84,0 | 70,1 | 54,1 | 49/100 |
| pplx-decider-v1.3 (26,1B) | 0 $ | 84,8 | 75,2 | 60,0 | 42/100 |
| Medevi-Rideau-1.0 (14 MB CPU) | 0 $ | 83,7 / 99,0 | 64,4 / 19,4 | 48,1 | 53/4 |
| Medevi-Louise-1.0 (117 MB CPU) | 0 $ | 99,8 (corte 99%) | 22,5 | 57,0 | 2/100 |

El dato de sensibilidad 99,8% y especificidad 22,5% corresponde al punto de operacion de corte al 99% de sensibilidad; el valor J de 57,0% es la metrica de Youden en su punto de operacion. Estos resultados son los declarados por el autor y no han sido verificados de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia exclusivamente en CPU.
- Memoria RAM: no especificada en la informacion disponible; el modelo completo ocupa 116,9 MB en disco.
- CPU: rendimiento declarado de 7,3 minutos por 10.000 citas con 16 hilos; 21,0 minutos con 4 hilos (portatil).
- GPU: no necesaria ni soportada de forma nativa (formato ONNX CPU).
- Despliegue: onnxruntime, tokenizers, numpy y huggingface_hub; sin PyTorch.
- Latencia y throughput: aproximadamente 1,37 citas/segundo con 4 hilos y 22,8 citas/segundo con 16 hilos, segun los tiempos declarados.

## Comparativa con modelos similares

| Modelo | Tier | Huella | Velocidad (10k citas) | J (%) | Licencia |
|---|---|---|---|---|---|
| Medevi-Rideau-1.0 | CPU Edge | 14 MB INT8 ONNX | 1,1 min (16t) | 48,1 | Apache 2.0 (segun familia) |
| Medevi-Louise-1.0 | CPU Flagship | 117 MB INT8 ONNX | 7,3 min (16t) | 57,0 | Apache 2.0 |
| Medevi-Robson-1.0 | Single-GPU | 4,5B BF16 (465 MB adaptador) | 12,5 min (1x L40S) | 60,0 | no disponible |
| Medevi-Logan-1.0 | Flagship GPU | 26,1B BF16 (1,66 GB adaptador) | 50,2 min (2x L40S) | 61,5 | no disponible |
| pplx-decider-v1.3 (26,1B) | LLM sin ajustar | 26,1B | no disponible | 60,0 | no disponible |

Dentro de la familia Medevi, Louise ofrece un equilibrio entre el modelo edge (Rideau, mas rapido pero peor J) y los modelos GPU (Robson y Logan, mejor J pero con requisitos de acelerador). Frente a LLMs generativos como los de la tabla de benchmarks, su ventaja principal es el coste cero y la ejecucion en CPU, a cambio de una especificidad menor en el punto de alta sensibilidad.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha evaluado en otros idiomas.
- Es un clasificador binario, no un modelo generativo: no redacta justificaciones ni explica sus decisiones.
- La especificidad en el punto de maxima sensibilidad es baja (22,5%), por lo que genera muchos falsos positivos que deben revisarse manualmente.
- Los benchmarks proceden del autor y de su conjunto Medevi-Screen-100; no hay validacion independiente disponible.
- Riesgo de sesgo derivado de los datos de entrenamiento biomedicos, no documentado en la informacion disponible.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo esta disenado para cribado asistido y no sustituye la revision humana; su uso en decisiones clinicas o regulatorias exigiria validacion adicional.
- El rendimiento depende del hardware CPU y del numero de hilos; los tiempos declarados pueden no reproducirse en equipos distintos.
- No se detalla la composicion del dataset de entrenamiento ni posibles sesgos por especialidad o tipo de estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nguyenldavid/medevi-louise-1.0
- Medevi-Rideau-1.0: https://huggingface.co/nguyenldavid/medevi-rideau-1.0
- Medevi-Robson-1.0: https://huggingface.co/nguyenldavid/medevi-robson-1.0
- Medevi-Logan-1.0: https://huggingface.co/nguyenldavid/medevi-logan-1.0
- Modelo base BioLinkBERT: https://huggingface.co/michiyasunaga/BioLinkBERT-base
- Modelo base ELECTRA small discriminator: https://huggingface.co/google/electra-small-discriminator
