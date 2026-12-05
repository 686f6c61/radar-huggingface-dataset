# omalled/transparent-earth-weights

## Resumen

Transparent Earth es un modelo de aprendizaje profundo desarrollado por omalled (con código asociado al repositorio de Los Alamos National Laboratory, lanl/transparent-earth) que predice propiedades del subsuelo a partir de mediciones procedentes de múltiples modalidades geocientíficas usadas como contexto. El modelo principal, identificado como v06, cubre 210 modalidades distintas, lo que lo convierte en una propuesta multimodal de amplio espectro para problemas de geociencia y teledetección.

El repositorio publicado contiene exclusivamente los pesos entrenados (checkpoints en formato PyTorch, fichero `best.pt` por ejecución) junto con los ficheros de configuración (`config.yaml`) empleados en cada entrenamiento. No se distribuye código de inferencia ni tokenizador; el uso previsto es descargar estos pesos y copiarlos en un checkout del repositorio de código del proyecto para ejecutar los scripts de evaluación e inferencia descritos en el artículo asociado.

La relevancia del modelo radica en su enfoque multimodal para datos geocientíficos: en lugar de entrenar un modelo por sensor o variable, emplea un único modelo que integra observaciones heterogéneas como contexto para predecir propiedades del subsuelo. El repositorio incluye además checkpoints de ablación, modelos de una sola modalidad y modelos de un solo objetivo con contexto multimodal, lo que facilita la reproducibilidad de los experimentos del artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal en PyTorch; detalles en el artículo y el código del proyecto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el modelo usa contexto multimodal, no una ventana de tokens declarada) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en punto flotante PyTorch, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible (modelo orientado a datos geocientíficos, no a texto multilingüe) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`, state dict) con `config.yaml` por ejecución |
| Modalidades cubiertas | 210 modalidades geocientíficas (modelo principal v06) |
| Tamano del repositorio | 0,4 GB |
| Dataset de entrenamiento | omalled/transparent-earth-data |
| Verificacion de integridad | fichero `SHA256SUMS` incluido |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo PyTorch que procesa mediciones de multiples modalidades geocientificas como contexto para predecir propiedades del subsuelo. El modelo principal v06 cubre 210 modalidades y se entreno en una configuracion de 4 nodos (`bigbase5/v06_4node`). El repositorio incluye variantes que permiten analizar el diseno: un modelo entrenado con contexto global (`v06_global_context`), una ablacion sin texto de modalidad (`v10_4node_v06_ablation_no_modality_text`), cuatro modelos de una sola modalidad (`single_modality/v01/`) y cuatro modelos de un solo objetivo con contexto multimodal (`multimodal_single_target/bigbase5_v06/`).

El entrenamiento se realizo sobre el dataset `omalled/transparent-earth-data` y los checkpoints se seleccionaron por validacion (fichero `best.pt`). El proyecto incluye cinco particiones de validacion cruzada FORCE (`v06_4node` para el fold 1 y `v06_force_cv_fold{02,03,04,05}_2node` para el resto), lo que indica una evaluacion sobre el benchmark FORCE de interpretacion de pozos. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo de regresion geocientifica).

## Capacidades

- Prediccion de propiedades del subsuelo a partir de mediciones geocientificas multimodales como contexto.
- Integracion de 210 modalidades distintas en un unico modelo (version v06).
- Modelado con contexto global, segun la variante `v06_global_context`.
- Evaluacion mediante validacion cruzada FORCE en cinco particiones.
- Variantes de una sola modalidad y de un solo objetivo para analisis de contribucion.
- Ablacion de texto de modalidad para estudiar el efecto de las etiquetas descriptivas.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes; el modelo esta especializado en geociencia.

## Casos de uso

- Interpretacion de registros de pozos: el modelo puede predecir propiedades del subsuelo a partir de mediciones de pozo, apoyandose en las cinco particiones FORCE para estimar su comportamiento en escenarios no vistos.
- Integracion multisensor en exploracion: al cubrir 210 modalidades, permite combinar datos sismicos, de pozo, de teledeteccion u otras fuentes en una sola pasada de inferencia en lugar de entrenar un modelo por sensor.
- Modelado de recursos geologicos: la prediccion de propiedades del subsuelo es directamente aplicable a la caracterizacion de reservorios y acuiferos.
- Investigacion en geociencia computacional: los checkpoints de ablacion y de una sola modalidad permiten reproducir los experimentos del articulo y estudiar que modalidades aportan mas informacion.
- Transferencia a nuevas regiones: la variante con contexto global (`v06_global_context`) esta pensada para escenarios donde el contexto espacial amplio es relevante.
- Evaluacion comparativa de arquitecturas multimodales: los modelos de un solo objetivo con contexto multimodal (`multimodal_single_target/bigbase5_v06`) sirven como linea base para medir la ganancia de la prediccion conjunta.
- Reproducibilidad de resultados publicados: copiando los pesos al checkout de `lanl/transparent-earth` y siguiendo los pasos de preparacion del dataset, se pueden regenerar las cifras del articulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los checkpoints se evaluan mediante validacion cruzada FORCE (cinco particiones) y que el calculo de coste de entrenamiento requiere los eventos y checkpoints originales, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,4 GB, por lo que los pesos caben con holgura en cualquier GPU consumer, aunque el consumo real depende de las 210 modalidades de entrada y del tamano de lote.
- GPU recomendadas: no disponible. El entrenamiento se realizo en configuraciones de 2 y 4 nodos, lo que sugiere el uso de GPUs de datacenter (A100/H100 o similares), pero no se especifica el modelo exacto.
- Cabe en GPU consumer: probablemente si para inferencia, dado el tamano del repositorio, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: los pesos estan pensados para cargarse con PyTorch dentro del proyecto `lanl/transparent-earth`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a este caso).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (prediccion multimodal de propiedades del subsuelo) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es necesario contactar con el autor o revisar el repositorio de codigo antes de usarlo en produccion.
- Pesos sin codigo de inferencia: el repositorio solo contiene checkpoints y configuraciones; es obligatorio usar el proyecto `lanl/transparent-earth` y el dataset `omalled/transparent-earth-data` para poder ejecutar el modelo.
- Requiere verificacion de integridad: la model card indica ejecutar `sha256sum -c SHA256SUMS` antes de copiar las ejecuciones.
- Especializado en geociencia: no es un modelo de lenguaje general; no debe esperarse generacion de texto, codigo ni razonamiento conversacional.
- Cobertura de modalidades dependiente del entrenamiento: el modelo principal cubre 210 modalidades, pero su comportamiento con modalidades ausentes o con distribuciones distintas a las del dataset de entrenamiento no esta documentado.
- Riesgo de extrapolacion: como modelo de regresion sobre datos geocientificos, las predicciones fuera del dominio de entrenamiento pueden ser poco fiables; no se documentan intervalos de incertidumbre.
- Sesgos: no se documentan sesgos conocidos, pero la cobertura geografica y temporal del dataset de entrenamiento puede sesgar las predicciones hacia las regiones representadas.
- Reproducibilidad parcial: el calculo de coste de entrenamiento en `paper_scripts/other_numbers` requiere los eventos de entrenamiento y checkpoints de reanudacion originales, que no se incluyen.

## Enlaces

- Repositorio de pesos en Hugging Face: https://huggingface.co/omalled/transparent-earth-weights
- Dataset de entrenamiento: https://huggingface.co/datasets/omalled/transparent-earth-data
- Codigo del proyecto: https://github.com/lanl/transparent-earth
