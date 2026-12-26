# tysirai/ViT-L-IN21k-RFMiD-Risk

## Resumen

ViT-L-IN21k-RFMiD-Risk es un clasificador multimodal de imagenes medicas de retina publicado por TysirAI el 23 de diciembre de 2026. Se trata de un modelo alojado (hosted) que reutiliza el encoder ViT-Large de Google (`timm/vit_large_patch16_224.augreg_in21k_ft_in1k`) congelado y le anade una regresion logistica de scikit-learn como cabeza de clasificacion para predecir riesgo de enfermedad (normal o anormal) sobre el conjunto RFMiD.

El modelo no entrena el encoder: el grafo carga los pesos originales de timm desde su propio repositorio (verificando su SHA-256) y solo aporta la cabeza lineal, por lo que el tamano del repositorio es practicamente nulo (0,0 GB) y el modelo completo depende de la disponibilidad del checkpoint externo.

Su relevancia practica reside en que demuestra un protocolo reproducible de transferencia con encoder congelado y sonda lineal, con resultados declarados por el autor de AUROC 0,970 y precision balanceada 0,904 sobre el split de test de RFMiD. Esta pensado exclusivamente para investigacion, no para uso clinico ni diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16, resolucion 224) con cabeza de regresion logistica |
| Parametros totales | no disponible (el repo solo contiene la cabeza lineal; el encoder externo ViT-L se carga desde timm) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento con terminos de acceso de ImageNet y CC-BY-4.0 (RFMiD) |
| Formato de pesos | safetensors (cabeza lineal); el encoder se carga externamente desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de transferencia clasica: encoder ViT-Large con patch 16 y resolucion 224, preentrenado en ImageNet-21k y ajustado en ImageNet-1k (checkpoint `vit_large_patch16_224.augreg_in21k_ft_in1k` de Google Research / timm, commit `0930ab33`), que se mantiene congelado durante todo el proceso. Sobre las caracteristicas extraidas se entrena un clasificador de regresion logistica de scikit-learn con estandarizacion de caracteristicas integrada en la cabeza, regularizacion C = 0,01, ajustado sobre las 1.920 imagenes del split oficial de entrenamiento de RFMiD y con la C seleccionada por AUROC sobre el split oficial de validacion.

No hay entrenamiento end-to-end ni fine-tuning de capas del transformer, ni RLHF/DPO. El protocolo se documenta como `probe/1` en `src/tysirai/packs/retina/recipes/vitl-in21k-rfmid-risk-v1.yaml`. El grafo de inferencia verifica el SHA-256 del checkpoint externo al cargarlo, de modo que el modelo publicado en Hugging Face solo almacena la cabeza lineal y la definicion del grafo.

## Capacidades

- Clasificacion multiclase de imagenes de fondo de ojo en el conjunto RFMiD (prediccion de riesgo de enfermedad, normal frente a anormal).
- Salidas estructuradas: `cls:logits` (Tensor B x C), `cls:probs` (opcional) y `cls:label` (opcional, int64).
- Extraccion de caracteristicas de imagen mediante el encoder ViT-L subyacente (no expuesta como salida directa en la interfaz del modelo).
- Ejecucion por lotes (`Tensor(B, C)`), con soporte de inferencia en CPU o GPU.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No es un modelo de vision-lenguaje: no procesa prompts textuales ni produce descripciones.

## Casos de uso

- Triaje preliminar de retinografias en investigacion: el modelo clasifica imagenes de fondo de ojo en normal/anormal con AUROC declarado de 0,970, lo que permite priorizar revisiones en estudios retrospectivos de gran volumen.
- Validacion de protocolos de transferencia congelada: sirve como referencia reproducible para comparar sondas lineales sobre特徴 de ViT-Large en tareas de retina.
- Deteccion de retinopatias en conjuntos heterogeneos: al entrenarse sobre RFMiD, que cubre multiples patologias oculares, es adecuado para cribados exploratorios sobre cohortes mixtas.
- Benchmarking de clasificadores medicos: se puede usar como baseline en competiciones o evaluaciones internas sobre datasets de retina con etiquetado similar a RFMiD.
- Auditoria de sesgos y calibracion: al exponer logits y probabilidades, permite analizar curvas ROC, umbrales de decision y comportamiento en clases desbalanceadas.
- Prototipado rapido de pipelines de imagen medica: la interfaz `tysirai.load(...)` con entradas/salidas tipadas simplifica integrar el modelo en notebooks y scripts de investigacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | RFMiD test (tysirai/RFMiD-Cls v1) | Promedio retina/rfmid-risk@v1 (2026.1) |
|---|---|---|
| AUROC | 96,98 | 96,98 |
| Accuracy | 92,19 | 92,19 |
| Balanced accuracy | 90,40 | 90,40 |
| F1 macro | 88,69 | 88,69 |

La model card indica ademas un intervalo de confianza del 95 % para AUROC de 0,958 a 0,981. No se han publicado resultados de benchmarks frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo publicado no incluye pesos del encoder; al ejecutarse, la carga de ViT-Large (del orden de cientos de millones de parametros, no confirmado en la informacion) dominaria el consumo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU de consumo: no disponible; no se puede confirmar si cabe en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: libreria propia `tysirai` (carga via `tysirai.load("hf://tysirai/ViT-L-IN21k-RFMiD-Risk@v1")`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de fidelidad: el autor declara tolerancias de fidelidad `atol` de 0,01 para `cls:logits` y 0,001 para `cls:probs`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-RFMiD-Risk | ViT-L + sonda lineal (RFMiD) | no disponible (encoder externo ViT-L) | imagen 224x224 | Apache-2.0 | Hugging Face (hosted, requiere checkpoint externo de timm) |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | ViT-L base (ImageNet) | no disponible | imagen 224x224 | Apache-2.0 | Hugging Face |
| Otros clasificadores de retina sobre RFMiD | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han localizado en la informacion proporcionada otros modelos comparables especificos para la tarea `retina/rfmid-risk`.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en decisiones clinicas.
- El modelo no incluye los pesos del encoder: depende de la disponibilidad y de la integridad del checkpoint `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit `0930ab33`, verificado por SHA-256.
- La cabeza es una regresion logistica sobre caracteristicas congeladas; su capacidad expresiva es limitada y puede no capturar patrones finos que un fine-tuning completo si detectaria.
- El entrenamiento de la cabeza se realizo sobre solo 1.920 imagenes del split oficial de RFMiD, lo que limita la robustez frente a dominios, equipos o poblaciones distintas.
- Riesgo de sesgo por los datos de preentrenamiento (ImageNet) y por la composicion de RFMiD; no se documentan analisis de sesgo por demografia o etnia.
- Riesgo de alucinacion: no aplica en el sentido generativo (modelo discriminativo), pero si existe riesgo de clasificaciones erroneas con probabilidades mal calibradas en clases raras.
- No se declaran idiomas ni capacidades textuales; no es apto para tareas de lenguaje.
- Resultados de benchmarks marcados como no verificados (`verified: false`) y declarados por el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-RFMiD-Risk
- Dataset de resultados: https://huggingface.co/datasets/tysirai/Retina-RFMiD-Risk-Leaderboard-results/tree/2026.1
- Repositorio del dataset de clasificacion: https://huggingface.co/datasets/tysirai/RFMiD-Cls
- Checkpoint del encoder: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Codigo original de ViT: https://github.com/google-research/vision_transformer
- Paper de referencia: Steiner et al., How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers, TMLR 2022
