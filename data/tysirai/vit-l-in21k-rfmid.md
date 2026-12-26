# tysirai/ViT-L-IN21k-RFMiD

## Resumen

ViT-L-IN21k-RFMiD es un modelo de clasificacion de imagenes medicas multilabel publicado por TysirAI el 23 de diciembre de 2026. Parte del backbone ViT-Large preentrenado en ImageNet-21k y ajustado en ImageNet-1k (`vit_large_patch16_224.augreg_in21k_ft_in1k`, de Steiner et al., TMLR 2022) y se ha entrenado posteriormente sobre el conjunto RFMiD (Retinal Fundus Multi-disease Image Dataset) para detectar simultaneamente multiples patologias en imagenes de fondo de ojo.

El modelo se distribuye como un modelo "hosted" dentro del ecosistema `tysirai`: se carga mediante la libreria homonima y expone una interfaz de tipo imagen a tensor de logits/probabilidades con K clases, K segun las patologias del dataset RFMiD. La relevancia principal es su aplicacion en cribado oftalmologico automatizado, donde el modelo obtiene un AUROC medio de 88,01 en el split de test, con valores especialmente altos en miopia (99,65), hipertension arterial (99,46), retinopatia proliferativa (98,98) y hemorragia (97,65).

La ficha se publica con licencia Apache-2.0 para codigo y pesos, y los datos de entrenamiento provienen de ImageNet (terminos de acceso) y RFMiD (CC-BY-4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16, patch 16, resolucion 224) |
| Parametros totales | no disponible (recuento sin verificar; no se infiere del tamano del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 224x224 segun backbone) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos); datos: ImageNet terms of access y CC-BY-4.0 (RFMiD) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en un Vision Transformer de tipo ViT-Large con parches de 16x16 a 224x224, inicializado desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`. Ese backbone procede del trabajo de Steiner et al. ("How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022) y fue preentrenado en ImageNet-21k y ajustado en ImageNet-1k. Sobre esa base se realizo un ajuste especifico para clasificacion multilabel sobre RFMiD.

La cabeza de salida emite logits por clase (`multilabel:logits`, Tensor de forma B x K) y, opcionalmente, probabilidades (`multilabel:probs`). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset RFMiD utilizado (`tysirai/RFMiD-Cls`), la resolucion final de trabajo ni si se empleo regularizacion adicional o tecnicas especificas como decodificacion especulativa (no aplicable) o atencion lineal. El modelo no incorpora etapas de RLHF ni DPO, al no ser un modelo generativo de lenguaje.

## Capacidades

- Clasificacion de imagenes medicas en formato multilabel: una imagen puede recibir varias etiquetas de patologia simultaneamente.
- Deteccion de patologias oculares del dataset RFMiD, incluyendo DR (retinopatia diabetica), ARMD (degeneracion macular asociada a la edad), MH (agujero macular), DN (drusas), MYA (miopia), BRVO, TSLN, ERM, LS, MS, CSR, ODC, CRVO, TV, AH (hipertension arterial), ODP, ODE, ST, AION, PT, RT, RS, CRS, EDN, RPEC, MHL, RP y la clase "other".
- Interfaz programatica: entrada `images` (imagen) y salidas `multilabel:logits` y `multilabel:probs`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues al no ser un modelo de lenguaje.
- No dispone de modo de pensamiento (thinking mode), vision generalista ni audio.

## Casos de uso

- Cribado automatizado de fondo de ojo en atencion primaria: el modelo puede procesar imagenes de retina y devolver probabilidades por patologia, permitiendo priorizar pacientes con riesgo alto de retinopatia diabetica (AUROC 95,34) o hipertension arterial (99,46) antes de la revision oftalmologica.
- Segunda opinion en diagnostico oftalmologico: se emplearia como sistema de apoyo que marca posibles hallazgos (miopia, drusas, hemorragias) para que el oftalmologo los confirme, reduciendo falsos negativos en revisiones masivas.
- Analisis de cohortes retrospectivas: integrado en pipelines de procesado por lotes, el modelo permite etiquetar grandes volumenes de imagenes de retina y generar variables derivadas para estudios epidemiologicos.
- Investigacion en degeneracion macular y miopia: sus AUROC altos en ARMD (94,48) y MYA (99,65) permiten usarlo como extractor de etiquetas en estudios sobre evolucion de estas patologias.
- Soporte a programas de telemedicina: desplegado como servicio que recibe imagenes capturadas con retinografos portatiles y devuelve un vector de probabilidades para triaje remoto.
- Validacion de modelos y benchmarking interno: por su publicacion en el leaderboard `Retina-RFMiD` de TysirAI, puede servir como baseline reproducible frente a otros ViT o CNN en tareas RFMiD.
- Filtrado previo en pipelines de investigacion clinica: al devolver probabilidades por clase, permite umbralizar y seleccionar subconjuntos de imagenes de interes antes de un etiquetado manual costoso.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el dataset `tysirai/RFMiD-Cls` (split test, revision v1) y la media del leaderboard `TysirAI retina-rfmid board 2026.1` (run `bc6272511729651a`). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

| Metrica | Valor |
|---|---|
| auroc_mean | 88,01 |
| auroc_dr | 95,34 |
| auroc_armd | 94,48 |
| auroc_mh | 97,65 |
| auroc_dn | 81,17 |
| auroc_mya | 99,65 |
| auroc_brvo | 95,55 |
| auroc_tsln | 95,57 |
| auroc_erm | 74,71 |
| auroc_ls | 94,49 |
| auroc_ms | 86,62 |
| auroc_csr | 91,72 |
| auroc_odc | 83,07 |
| auroc_crvo | 94,38 |
| auroc_tv | 69,59 |
| auroc_ah | 99,46 |
| auroc_odp | 82,31 |
| auroc_ode | 90,94 |
| auroc_st | 59,56 |
| auroc_aion | 88,29 |
| auroc_pt | 76,10 |
| auroc_rt | 90,71 |
| auroc_rs | 96,92 |
| auroc_crs | 89,09 |
| auroc_edn | 97,21 |
| auroc_rpec | 85,50 |
| auroc_mhl | 90,95 |
| auroc_rp | 98,98 |
| auroc_other | 64,26 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El recuento de parametros del repo esta sin verificar y el tamano del repo aparece como 0.0 GB, por lo que no se infiere VRAM a partir de esos datos. Un ViT-Large/16 a 224x224 suele requerir del orden de 1-4 GB en FP16/FP32 para inferencia por muestra, pero se trata de una estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al ser un ViT-Large, cabe esperar compatibilidad con GPU consumer (RTX 30/40) y profesionales (A100, H100) en funcion de cuantizacion y tamano de batch, sin datos confirmados.
- Opciones de despliegue: el modelo se publica como "hosted" dentro de la libreria `tysirai` y se carga con `tysirai.load("hf://tysirai/ViT-L-IN21k-RFMiD@v1")`. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AUROC medio (RFMiD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-RFMiD | no disponible | imagen 224x224 (backbone ViT-L/16) | 88,01 | Apache-2.0 | Hugging Face (hosted via tysirai) |
| vit_large_patch16_224.augreg_in21k_ft_in1k (timm) | ViT-L (no verificado) | imagen 224x224 | no aplica (no entrenado en RFMiD) | Apache-2.0 | Hugging Face |
| Otros modelos RFMiD del leaderboard TysirAI | no disponible | no disponible | no disponible en la informacion | no disponible | no disponible |

No se dispone de datos comparativos con modelos como EfficientNet-B3/B4 o Swin ajustados a RFMiD en la informacion proporcionada; se indica "no disponible".

## Limitaciones y advertencias

- Los resultados de AUROC declarados en el model-index tienen `verified: false`; no han sido contrastados de forma independiente.
- El rendimiento es notablemente bajo en ciertas patologias: ST (AUROC 59,56), TV (69,59), other (64,26), ERM (74,71) y PT (76,10), lo que indica riesgo alto de clasificacion erronea en esas clases.
- No es un modelo generativo ni de lenguaje: no soporta instrucciones, tool calling, agentes ni razonamiento multi-paso. Cualquier uso fuera de clasificacion de imagen es indebido.
- Sesgos conocidos: no disponible informacion sobre la demografia de RFMiD, sesgos por origen etnico, sexo o edad, ni sobre el dominio de captura (retinografos concretos). El dataset RFMiD es limitado, lo que puede inducir sobreajuste y mala generalizacion fuera del dominio de entrenamiento.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero existe riesgo de falsos positivos/negativos en el cribado; no debe usarse como diagnostico definitivo sin validacion medica.
- Restricciones de licencia: pesos y codigo bajo Apache-2.0 (permite uso comercial), pero los datos de entrenamiento tienen condiciones especificas (ImageNet terms of access y RFMiD CC-BY-4.0), por lo que hay que revisar obligaciones de atribucion si se redistribuye el modelo o los datos derivados.
- Modelo en fase temprana: creado el 23 de diciembre de 2026 con 73 descargas y 0 likes, sin validacion de terceros ni documentacion detallada de entrenamiento.
- "Hosted": su ejecucion depende de la plataforma `tysirai`, con lo que el despliegue on-premise puede no estar soportado directamente.
- Requiere imagenes de fondo de ojo; no se ha documentado su comportamiento con otras modalidades oftalmologicas u otras tecnicas de imagen medica.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-RFMiD
- Dataset de evaluacion: https://huggingface.co/datasets/tysirai/RFMiD-Cls (referencia en model-index como `tysirai/RFMiD-Cls`, split test, revision v1)
- Leaderboard de referencia: https://huggingface.co/datasets/tysirai/Retina-RFMiD-Leaderboard-results/tree/2026.1
- Paper del backbone: Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022
- Codigo original: https://github.com/google-research/vision_transformer
- Pesos base (timm): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a4
