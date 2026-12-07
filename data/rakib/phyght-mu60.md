# Rakib/PhyGHT-mu60

## Resumen

PhyGHT-mu60 es un checkpoint de un modelo basado en graph neural networks y atención tipo transformer, disenado para la mitigacion de pileup en fisica de altas energias. Lo desarrolla un equipo academico encabezado por Mohammed Rakib (junto a Vaughan, Patel, Rizatdinova, Khanov y Sen) y se publica como parte del proyecto PhyGHT, con paper asociado en arXiv (2602.20475) y repositorio en GitHub. El modelo resuelve un problema concreto: predecir, a partir de la informacion cinematica de jets y trazas, las fracciones de energia y masa de los constituyentes de un jet, una tarea de regresion tabular sobre eventos simulados de colisiones de altas energias.

A diferencia de los LLM, no es un modelo de lenguaje ni procesa texto: es un modelo pequeno (954.243 parametros segun safetensors) que opera sobre grafos de particulas. La relevancia actual radica en su aplicacion a la fisica experimental, donde la mitigacion de pileup (superposicion de colisiones) es un cuello de botella para la reconstruccion precisa de jets en detectores como ATLAS o CMS.

El checkpoint corresponde al entrenamiento completo de 200 epocas sobre 8.000 eventos, con seleccion en la epoca 192 por perdida hibrida de validacion. No hay datos de licencia, idiomas ni formato conversacional porque el modelo no es de ese tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural network con atencion tipo transformer (3 capas, 4 cabezas, dimension 128) |
| Parametros totales | 954.243 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre grafos de eventos; no hay contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

PhyGHT combina un esquema de graph neural network con capas de atencion tipo transformer. Segun la model card, el modelo tiene dimension 128, cuatro cabezas de atencion, tres capas transformer, ocho vecinos por nodo y dropout de 0,1. El entrenamiento usa AdamW con learning rate 0,0003, weight decay 0,01 y gradient clipping de 1,0, con batch efectivo de 16. La funcion de perdida es hibrida: MSE sobre energia mas MSE sobre masa mas 0,1 veces BCE sobre la etiqueta de traza (senal auxiliar `truth_label == -1`). Se entreno durante 200 epocas sobre 8.000 eventos del dataset Rakib/PhyGHT-TopQuark, con seleccion del checkpoint en la epoca 192 usando solo la perdida hibrida de validacion. No se menciona RLHF, DPO ni decodificacion especulativa; es un modelo supervisado de regresion.

La entrada consiste en un evento con `jets` (filas float64 de seis columnas: pT, eta, phi, mass, Efrac, Mfrac), `trks` (filas float64 de ocho columnas: pT, eta, phi, mass, d0, z0, track_id, truth_label) y `jet_trk_IDs` (listas de identificadores por jet). El modelo usa solo las primeras seis columnas de traza y las primeras cuatro de jet, en float32, sin normalizacion ni truncamiento. La columna 6 de traza identifica constituyentes; las etiquetas de verdad y los objetivos de regresion se excluyen de las features. En inferencia, las filas de jet pueden contener solo cuatro columnas de features y las de traza siete, incluida la columna de ID.

## Capacidades

- Regresion tabular sobre grafos de particulas: predice fracciones de energia y masa por jet.
- Procesamiento de eventos con estructura variable (numero de jets y trazas por evento no fijo).
- Uso de informacion relacional entre jets y trazas mediante atencion y vecinos (ocho vecinos por nodo).
- Senal auxiliar de clasificacion de trazas (BCE sobre etiqueta de traza) integrada en el entrenamiento.
- Inferencia en CPU o GPU (CUDA) mediante PyTorch y torch-geometric.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No tiene modo de pensamiento, vision ni audio.

## Casos de uso

- Mitigacion de pileup en analisis de fisica de altas energias: el modelo predice las fracciones de energia y masa de los constituyentes de un jet a partir de las trazas asociadas, lo que permite corregir el efecto de colisiones superpuestas en eventos simulados. Es adecuado porque su entrenamiento esta especificamente orientado a esta tarea y alcanza R2 de 0,944 en energia en test.
- Reconstruccion de jets en pipelines de simulacion: se integraria como paso de correccion tras la generacion de eventos, usando `predict_event` sobre cada evento para obtener predicciones por jet y recalibrar las magnitudes.
- Etiquetado y enriquecimiento de datasets de fisica: dado un evento con jets y trazas, el modelo produce predicciones que pueden usarse como features adicionales para clasificadores posteriores (por ejemplo, identificacion de quarks top).
- Validacion de tecnicas de GNN en fisica: sirve como referencia reproducible (checkpoint, config, metrics.json y provenance incluidos) para comparar arquitecturas de graph neural networks en tareas de regresion sobre eventos.
- Prototipado en entornos academicos con recursos limitados: al tener menos de un millon de parametros, se puede ejecutar en una sola GPU consumer o incluso en CPU para pruebas de concepto.
- Estudio de perdidas hibridas: el modelo documenta una perdida que combina MSE de energia, MSE de masa y BCE de traza, util como caso de estudio para disenar funciones de perdida multiobjetivo en regresion con senal auxiliar.

## Benchmarks y rendimiento

Resultados reportados en la model card (validation y test), medidos tras entrenamiento y seleccion:

| Split | Objetivo | R2 | MAE | RMSE | MSE |
|---|---|---:|---:|---:|---:|
| validation | energy_fraction | 0,93763456 | 0,02846976 | 0,04437589 | 0,00196922 |
| validation | mass_fraction | 0,86227840 | 0,02567715 | 0,03930365 | 0,00154478 |
| test | energy_fraction | 0,94451230 | 0,02774572 | 0,04326318 | 0,00187170 |
| test | mass_fraction | 0,86913643 | 0,02548577 | 0,03961160 | 0,00156908 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible; el autor indica explicitamente que estas medidas no son resultados de paper ni una reclamacion de reproduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 954.243 parametros, los pesos ocupan menos de 4 MB en fp32. El cuello de botella es la memoria del grafo por evento, no los pesos.
- GPU recomendadas: cualquier GPU con CUDA compatible con PyTorch 2.6.0+cu124; una RTX 4090, A100 o H100 son sobredimensionadas para este modelo. Tambien funciona en CPU.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU; el runtime verificado es Python 3.10.18 con PyTorch 2.6.0+cu124.
- Opciones de despliegue: PyTorch + torch-geometric (torch-cluster y torch-scatter), con las funciones `load_model` y `predict_event` del modulo `portable_io` incluido en el repo. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (GNN para mitigacion de pileup en fisica de particulas) con parametros, contexto o rendimiento verificables. No se inventan datos.

## Limitaciones y advertencias

- Entrenado sobre solo 8.000 eventos simulados; la generalizacion a otros detectores, rangos de energia o condiciones de pileup distintas no esta validada.
- Los resultados reportados son del autor y no han sido reproducidos de forma independiente; la propia model card advierte que no son resultados de paper.
- No es un modelo de lenguaje: no admite prompts, tool calling, agentes ni conversacion; usarlo fuera de su tarea de regresion producira resultados sin sentido.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con los autores antes de cualquier despliegue productivo.
- Dependencia de versiones concretas de PyTorch, torch-geometric, torch-cluster y torch-scatter; incompatibilidades de version pueden romper la carga del modelo.
- El preprocesamiento es estricto (columnas concretas, sin normalizacion, IDs de traza como identificadores y no posiciones); un formato de entrada incorrecto degrada o invalida las predicciones.
- Riesgo de sobreajuste a la simulacion de origen (Zenodo 18746388) y al dataset Rakib/PhyGHT-TopQuark; no hay evaluacion en datos reales de detector.
- No se documentan sesgos en el sentido sociolinguistico, pero si sesgos de dominio: el modelo solo es valido para la fisica y el rango de eventos con los que fue entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/Rakib/PhyGHT-mu60
- Paper: https://arxiv.org/abs/2602.20475
- Codigo: https://github.com/rAIson-Lab/PhyGHT (commit ce3a02873bbe8b6382f7ba878d3866ff2aecb203)
- Datos de simulacion originales: https://doi.org/10.5281/zenodo.18746388
- Dataset redistribuido: https://huggingface.co/datasets/Rakib/PhyGHT-TopQuark
