# tysirai/ViT-L-IN21k-IDRiD-DR

## Resumen

ViT-L-IN21k-IDRiD-DR es un clasificador de imagenes de retina para la graduacion de retinopatia diabetica (DR) en cinco clases (grados 0 a 4) del conjunto IDRiD. Lo publica tysirai (TysirAI) y se articula como un modelo "hosted": la model card no aloja los pesos del codificador, sino que el grafo de ejecucion carga el `model.safetensors` de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit `0930ab33` verificando su SHA-256, y la carpeta del modelo solo contiene la cabeza lineal.

Se trata, por tanto, de un probe de clasificacion sobre un ViT-Large preentrenado en ImageNet-21k y afinado en ImageNet-1k, con el codificador congelado. La cabeza es una regresion logistica de scikit-learn con C = 0,1 ajustada sobre las 413 imagenes del split oficial de entrenamiento de IDRiD, eligiendo C por quadratic kappa sobre 41 de ellas (seed 0). El resultado declarado en el split de test es quadratic kappa 0,536, exactitud 0,505, exactitud balanceada 0,379 y macro F1 0,380.

Es relevante como ejemplo de reutilizacion reproducible de encoders abiertos para tareas medicas de bajo coste, no como herramienta clinica: la propia model card lo restringe a uso de investigacion y advierte que no sirve para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16, resolucion 224) + cabeza lineal (regresion logistica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el codificador referenciado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: terminos de acceso de ImageNet y CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors (codificador externo en timm; la carpeta del modelo solo contiene la cabeza lineal) |

## Arquitectura y entrenamiento

El componente principal es un ViT-Large con parches de 16x16 a 224x224 de resolucion, inicialmente preentrenado en ImageNet-21k y posteriormente afinado en ImageNet-1k (variante `augreg_in21k_ft_in1k` de timm, correspondiente al trabajo de Steiner et al., TMLR 2022). Sobre ese codificador congelado se anade una cabeza de clasificacion de cinco clases: regresion logistica de scikit-learn con estandarizacion de caracteristicas plegada dentro de la cabeza y parametro de regularizacion C = 0,1.

El ajuste de la cabeza usa las 413 imagenes del split oficial de entrenamiento de IDRiD; como ese split no tiene particion de validacion oficial, la seleccion de C se hizo mediante quadratic kappa sobre 41 imagenes con semilla 0. El entorno de ejecucion es la libreria `tysirai`, con entrada `images` y salidas `cls:logits`, `cls:probs` y `cls:label`. La fidelidad numerica declarada es atol 0,01 para `cls:logits` y atol 0,001 para `cls:probs`, con rtol 0 en ambos casos.

## Capacidades

- Clasificacion multiclase de imagenes de fondo de ojo en cinco grados de retinopatia diabetica (0 a 4).
- Salida de logits crudos (`cls:logits`), probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`), en lotes de tamano B.
- Inferencia sobre imagenes en formato estandar de entrada de la libreria `tysirai` (`images`).
- Uso como probe de evaluacion comparativa dentro del leaderboard de TysirAI (board retina-idrid 2026.1).
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo de vision puramente discriminativo.
- Restringido a uso de investigacion segun la model card.

## Casos de uso

- Investigacion en cribado de retinopatia diabetica: el modelo proporciona una linea base reproducible sobre IDRiD (kappa 0,536 en test) que permite comparar variantes de encoder o de cabeza bajo el mismo protocolo `retina/idrid-dr@v1`.
- Benchmarking de encoders medicos: al congelar el ViT-Large y sustituir solo la cabeza, es util para medir cuanto aporta un backbone frente a otro sin reentrenar millones de parametros.
- Reproducibilidad de pipelines: el grafo fija el commit `0930ab33` y verifica el SHA-256 del safetensors del encoder, lo que facilita auditorias de origen de pesos en proyectos academicos.
- Prototipado de clasificadores de 5 clases en imagenes de fondo de ojo con conjuntos de datos pequenos (413 imagenes de entrenamiento), donde un probe lineal es un punto de partida realista frente al ajuste completo.
- Docencia y formacion en ML medico: sirve para ilustrar la diferencia entre exactitud global (0,505) y exactitud balanceada (0,379) en datasets desbalanceados.
- Evaluacion de metricas ordinales: el calculo de quadratic kappa y su intervalo de confianza (0,383 a 0,663) permite trabajar el tratamiento de problemas de clasificacion con clases ordenadas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) sobre el split de test de `tysirai/IDRiD-Cls@v1` y sobre el promedio del board `retina/idrid-dr@v1` (revision 2026.1, run `e684a9e6fdffbb1b`):

| Metrica | Valor |
|---|---|
| Quadratic kappa | 0,54 (0,536 en la model card, IC 95 %: 0,383 a 0,663) |
| Accuracy | 50,49 % (0,505) |
| Balanced accuracy | 37,9 % (0,379) |
| F1 macro | 38,02 % (0,380) |

Las cifras coinciden entre el resultado del split `test` y el promedio del leaderboard. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio figura como 0.0 GB porque los pesos del codificador no se alojan en esta carpeta; la model card advierte que el recuento de parametros no esta verificado y no debe inferirse de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la model card documenta exclusivamente la libreria `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k-IDRiD-DR@v1")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota operativa: al cargar el grafo se descarga y verifica el safetensors del encoder desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` (commit `0930ab3308b84cb2ae091a4a80703c459412a4c7`), por lo que se necesita acceso a ese repositorio ademas de a esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en IDRiD DR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-IDRiD-DR | no disponible (probe lineal sobre ViT-Large) | imagen 224x224 | kappa 0,54; accuracy 50,49 %; balanced accuracy 37,9 %; F1 macro 38,02 % | Apache-2.0 | Hugging Face (cabeza lineal en carpeta + encoder externo en timm) |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | no disponible en la informacion | imagen 224x224 | no disponible (no afinado en IDRiD) | Apache-2.0 | Hugging Face (timm) |
| Otras alternativas de clasificacion DR sobre IDRiD | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion proporcionada resultados de otros modelos sobre el mismo protocolo `retina/idrid-dr@v1`, por lo que no es posible establecer una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Uso de investigacion unicamente: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en decisiones clinicas.
- Rendimiento limitado: accuracy 50,49 %, balanced accuracy 37,9 % y macro F1 38,02 % en test indican un rendimiento bajo en clases minoritarias; el intervalo de confianza del quadratic kappa (0,383 a 0,663) es amplio.
- Datos de entrenamiento muy reducidos: la cabeza se ajusto con 413 imagenes y la seleccion de hiperparametros con 41, lo que aumenta el riesgo de sobreajuste.
- Riesgo de alucinacion en el sentido de falsos positivos/negativos: no es un modelo generativo, pero sus predicciones erroneas en grados severos pueden inducir conclusiones clinicas incorrectas si se usan sin supervision.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el conjunto IDRiD y el preentrenamiento en ImageNet condicionan la distribucion de dominios.
- Restricciones de licencia: pesos y codigo Apache-2.0, pero los datos de entrenamiento estan sujetos a los terminos de acceso de ImageNet y a CC-BY-4.0 (IDRiD), lo que puede afectar a usos comerciales derivados.
- Dependencia de pesos externos: el modelo no es autocontenido; requiere cargar el safetensors del encoder desde timm en el commit indicado y verificar su SHA-256.
- Idiomas y contexto: no aplica; es un modelo de vision sin capacidad textual.
- Interfaces y salidas pueden variar: la fidelidad numerica declarada (atol 0,01 en logits, 0,001 en probs) debe comprobarse al integrar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-IDRiD-DR
- Encoder externo (timm, commit `0930ab33`): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Pesos del encoder (safetensors): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Resultados del leaderboard (revision 2026.1): https://huggingface.co/datasets/tysirai/Retina-IDRiD-DR-Leaderboard-results/tree/2026.1
- Codigo original de ViT: https://github.com/google-research/vision_transformer
- Paper de referencia: Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022
