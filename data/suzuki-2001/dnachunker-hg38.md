# suzuki-2001/dnachunker-hg38

## Resumen

DNAChunker hg38 es un modelo de lenguaje enmascarado (masked language modeling) especializado en secuencias de ADN, publicado por el usuario suzuki-2001 en Hugging Face. Se trata de una implementacion independiente de DNAChunker v4 (paper arXiv:2601.03019v4) entrenada sobre el genoma de referencia humano hg38, concretamente sobre el split de entrenamiento de Basenji2.

El modelo emplea bloques BiMamba (Mamba bidireccional) con dos etapas de chunking dinamico, una innovacion que permite procesar secuencias largas de nucleotidos manteniendo las posiciones enmascaradas separadas en ambas etapas. Con 171,6 millones de parametros y una ventana de contexto de 8.192 pares de bases, esta disenado para predecir la base enmascarada en una posicion dada de la secuencia.

Su relevancia radica en que aplica arquitecturas de espacio de estados (SSM) al analisis genomico, una alternativa a los transformers clasicos en bioinformatica que escala de forma mas eficiente en secuencias largas de ADN, un dominio donde los modelos basados en atencion cuadratica tienen costes prohibitivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiMamba (SSM bidireccional) con dos etapas de chunking dinamico |
| Parametros totales | 171.588.320 (171,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 bp (pares de bases) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio ADN, alfabeto ACGTN) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa los bloques BiMamba del repositorio oficial de DNAChunker (revision 7efdb895f77c3c3ad70e86954dd50b05ff119039), una arquitectura de espacio de estados bidireccional adaptada a secuencias genomicas. La innovacion principal es el chunking dinamico en dos etapas: la secuencia se divide dinamicamente en fragmentos y las posiciones enmascaradas permanecen separadas en ambas etapas, lo que evita que la informacion de las posiciones a predecir contamine el contexto.

Esta implementacion anade gates residuales por canal y aplica una inversion de cada secuencia hasta su ultimo token valido. El entrenamiento se realizo durante 30.000 pasos sobre el split de entrenamiento de Basenji2 del genoma hg38, cubriendo un total de 31.460 millones de bases de entrenamiento. El checkpoint publicado contiene los pesos finales. No se especifica en la informacion disponible si hubo fases de RLHF, DPO u otro ajuste posterior.

## Capacidades

- Prediccion de base enmascarada (masked language modeling) sobre secuencias de ADN con alfabeto ACGTN, donde el token 5 representa la mascara.
- Modelado de contexto genomico de hasta 8.192 pares de bases, adecuado para regiones regulatorias y elementos funcionales de longitud media.
- Procesamiento bidireccional de secuencias mediante BiMamba, capturando dependencias en ambas direcciones.
- Inferencia en precision bfloat16 sobre CUDA con PyTorch 2.2.0.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de NLP.

## Casos de uso

- Prediccion de variantes y bases faltantes: dado un fragmento genomico con una posicion enmascarada, el modelo devuelve la distribucion de probabilidad sobre A, C, G y T, util para priorizar variantes candidatas en estudios de asociacion.
- Anotacion de regiones regulatorias: la probabilidad de la base observada frente a la predicha sirve como puntuacion de conservacion o de importancia funcional en enhancers y promotores.
- Filtrado de variantes en pipelines genomicos: integrar el modelo en un pipeline de calling para puntuar variantes raras y descartar artefactos de secuenciacion con baja verosimilitud bajo el modelo.
- Modelado de secuencias largas en bioinformatica: su contexto de 8.192 bp permite analizar ventanas mas largas que la mayoria de modelos genomicos basados en transformers pequenos, reduciendo la perdida de contexto en elementos distales.
- Investigacion en arquitecturas SSM para ADN: el checkpoint sirve como referencia reproducible para comparar BiMamba con transformers en tareas de masked language modeling genomico.
- Extraccion de representaciones para transferencia: las activaciones internas del modelo pueden usarse como features para tareas downstream como clasificacion de elementos genomicos o prediccion de expresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,7 GB en el repositorio; en bfloat16 los 171,6M de parametros requieren aproximadamente 0,35 GB de pesos, mas overhead de activaciones para secuencias de 8.192 bp. Una GPU con 8-16 GB de VRAM es suficiente para inferencia.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 12.1, desde RTX 3060/4090 hasta A100/H100. El modelo cabe holgadamente en GPUs de consumo.
- Cabe en consumer GPU: si, en practicamente cualquier GPU NVIDIA moderna con al menos 8 GB de VRAM.
- Opciones de despliegue: inferencia directa con PyTorch 2.2.0 y CUDA 12.1 segun el ejemplo de la model card; requiere clonar el repositorio upstream de DNAChunker en la revision indicada. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DNAChunker hg38 (este) | 171,6M | 8.192 bp | BiMamba + chunking dinamico | no disponible | Hugging Face |
| DNAChunker v4 (original) | no disponible | no disponible | BiMamba + chunking dinamico | no disponible | Paper arXiv:2601.03019v4 y repo GitHub |
| Nucleotide Transformer | no disponible | no disponible | Transformer | no disponible | no disponible en la informacion |

La comparativa se limita a la referencia al paper original de DNAChunker v4 y su repositorio, ya que no se dispone de datos de otros modelos genomicos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre el genoma humano hg38 (split Basenji2), por lo que su generalizacion a otros organismos o genomas no esta validada.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- El modelo es una implementacion independiente y no oficial del paper DNAChunker v4; puede haber diferencias de comportamiento frente al modelo de los autores.
- Requiere dependencias especificas (Python 3.10, CUDA 12.1, PyTorch 2.2.0) y clonar el repositorio upstream en una revision concreta, lo que anade fragilidad al despliegue.
- Riesgo de alucinacion en el sentido de predicciones de bases con alta confianza pero incorrectas en regiones genomicas atipicas o poco representadas en el entrenamiento.
- El contexto maximo de 8.192 bp limita el analisis de elementos regulatorios distales o estructuras genomicas de mayor escala.
- No hay benchmarks publicados que permitan validar su rendimiento frente a alternativas.
- El modelo no procesa texto natural ni otros idiomas; su dominio es estrictamente el alfabeto de ADN ACGTN.

## Enlaces

- Hugging Face: https://huggingface.co/suzuki-2001/dnachunker-hg38
- Paper DNAChunker v4: https://arxiv.org/abs/2601.03019v4
- Repositorio DNAChunker (revision usada): https://github.com/ychuest/DNAChunker/tree/7efdb895f77c3c3ad70e86954dd50b05ff119039
