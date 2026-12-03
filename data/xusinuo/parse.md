# xusinuo/PARSE

## Resumen

PARSE es un modelo de extraccion de caracteristicas disenado para conectar imagenes de histopatologia con perfiles moleculares. Lo desarrolla el autor xusinuo, vinculado al repositorio MAGIC-AI4Med, y resuelve un problema concreto: predecir la expresion genica y proteinas a partir de parches de imagenes H&E (hematoxilina-eosina) mediante aprendizaje de representaciones a partir de datos de transcriptomica espacial. El modelo recibe parches de imagen de 224x224 y devuelve embeddings de 768 dimensiones junto con predicciones de expresion de genes marcadores.

Con 310.830.081 parametros, PARSE se posiciona como una herramienta especializada de feature extraction para patologia computacional, no como un modelo generativo de proposito general. Su relevancia actual radica en la creciente demanda de modelos que integren morfologia tisular con datos moleculares sin necesidad de secuenciacion costosa, permitiendo tareas como deconvolucion de tipos celulares y prediccion de expresion a nivel de portaobjetos completo.

El repositorio incluye el codificador de imagen, la cabeza de prediccion de expresion, embeddings cacheados para 15.032 genes y una cabeza de prediccion de proteinas afinada por separado. La licencia es MIT y los idiomas declarados se limitan al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para vision con cabezas de prediccion (codificador de imagen + proyeccion visual + adaptador + cabeza de expresion) |
| Parametros totales | 310.830.081 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (.pt) |

## Arquitectura y entrenamiento

PARSE se compone de un codificador de imagen (image encoder), una proyeccion visual, un adaptador y una cabeza de prediccion de expresion. El modelo aprende representaciones moleculares de imagenes de histopatologia a partir de datos de transcriptomica espacial (spatial transcriptomics). Las imagenes de entrada se redimensionan y recortan al centro a 224x224 y se normalizan con estadisticas de ImageNet. Los features de imagen se devuelven sin normalizacion L2 final.

El repositorio incluye embeddings cacheados para 15.032 genes, lo que permite seleccionar genes concretos mediante sus embeddings precomputados; la interfaz no expone codificacion de texto arbitraria de genes. La prediccion de proteinas utiliza una cabeza propia afinada por separado, con su propia escala de objetivos y preprocesamiento basado en tensores. La deconvolucion de tipos celulares optimiza proporciones de tipos celulares contra prototipos de clase fuera del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF/DPO.

## Capacidades

- Extraccion de features de imagenes H&E: devuelve embeddings de 768 dimensiones por parche.
- Prediccion de expresion genica: predice expresion de genes marcadores seleccionables mediante embeddings cacheados de 15.032 genes.
- Prediccion de proteinas: cabeza afinada especificamente para prediccion de proteinas.
- Deconvolucion de tipos celulares: estimacion de proporciones de tipos celulares a partir de prototipos de clase.
- Prediccion de expresion a nivel de portaobjetos completo (whole-slide expression prediction) mediante teselado externo.
- Procesamiento de parches individuales en formatos PNG y JPEG.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo de lenguaje generativo.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Prediccion de expresion genica en investigacion oncologica: dado un parche H&E de tejido tumoral, el modelo predice la expresion de genes marcadores (por ejemplo COL1A2, IGHA1, FABP4), lo que permite caracterizar molecularmente muestras sin secuenciacion adicional.
- Deconvolucion de tipos celulares en tejido: utilizando los prototipos de clase y la optimizacion de proporciones, se estima la composicion celular de un tejido a partir de imagenes, util para estudios de microambiente tumoral.
- Prediccion de proteinas a partir de morfologia: la cabeza de proteinas afinada permite inferir niveles proteicos en parches histologicos, apoyando la validacion de biomarcadores.
- Analisis de portaobjetos completo (whole-slide): combinando PARSE con teselado mediante Trident, se pueden procesar WSI completos y agregar predicciones de expresion por region, util en pipelines de patologia digital.
- Investigacion en transcriptomica espacial: el modelo aprende representaciones que conectan morfologia y perfiles moleculares, sirviendo como base para estudios que integren imagenes y datos de expresion espacial.
- Seleccion de genes de interes en paneles personalizados: mediante la carga de embeddings de genes concretos, el investigador puede consultar la expresion predicha de un panel reducido adaptado a su hipotesis (por ejemplo ESR1, ERBB2, MKI67).
- Reproduccion de experimentos con datos de demostracion: el repositorio incluye 128 parches ST, 128 parches de proteinas y un ejemplo completo de deconvolucion de rinon con 2.747 parches, facilitando la validacion del modelo antes de aplicarlo a datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 310,8 millones de parametros, el modelo en precision FP32 ocupa aproximadamente 1,24 GB en memoria de pesos, mas el overhead de activaciones y preprocesamiento.
- GPU recomendadas: el ejemplo oficial usa CUDA si esta disponible, con fallback a CPU; no se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: carga mediante `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; tambien se puede ejecutar en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (feature extraction para patologia computacional con transcriptomica espacial).

## Limitaciones y advertencias

- Las predicciones de expresion estan en la escala de objetivos procesados, no en counts de secuenciacion crudos; no deben interpretarse directamente como expresion absoluta.
- Los features de imagen se devuelven sin normalizacion L2 final, lo que puede afectar a comparaciones de similitud si no se normalizan aguas abajo.
- La interfaz de genes solo selecciona embeddings cacheados; no se expone codificacion de texto arbitraria de genes en esta release.
- La deconvolucion de tipos celulares requiere optimizacion externa contra prototipos de clase; no es una salida directa del modelo.
- El modelo solo declara soporte de ingles en sus metadatos, aunque al ser un modelo de vision su dependencia idiomatica es limitada.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluacion de robustez en dominios distintos al de entrenamiento.
- La licencia MIT permite uso comercial, pero el modelo esta orientado a investigacion; no se documentan garantias de validez clinica.
- El repositorio incluye datos de demostracion de un conjunto concreto (Breast/P29 ST) y un ejemplo de rinon; la generalizacion a otros tejidos no esta documentada en la informacion disponible.
- Para portaobjetos completos se requiere teselado externo (Trident) y datos TCGA preparados por el usuario; no se incluyen imagenes TCGA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xusinuo/PARSE
- Repositorio GitHub: https://github.com/MAGIC-AI4Med/PARSE
- Notebooks de ejemplo: https://github.com/MAGIC-AI4Med/PARSE/tree/main/notebooks
- Datos de ejemplo: https://huggingface.co/xusinuo/PARSE/tree/main/demo_data
- README de datos de ejemplo: https://huggingface.co/xusinuo/PARSE/blob/main/example_data/README.md
- README de demo_data: https://huggingface.co/xusinuo/PARSE/blob/main/demo_data/README.md
- Licencia MIT: https://huggingface.co/xusinuo/PARSE/blob/main/LICENSE
- Script de ejemplo: https://huggingface.co/xusinuo/PARSE/blob/main/example.py
- Trident (teselado de WSI): https://github.com/mahmoodlab/TRIDENT
