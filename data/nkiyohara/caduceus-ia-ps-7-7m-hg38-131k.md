# nkiyohara/caduceus-ia-ps-7.7m-hg38-131k

## Resumen

Caduceus-IA-PS 7.7M · HG38 131K es un checkpoint de preentrenamiento de 7,7 millones de parametros para modelado de lenguaje enmascarado (fill-mask) sobre ADN, desarrollado por Naoki Kiyohara y colaboradores (con mencion a Isambard-AI como recurso de computo). El modelo combina la arquitectura Caduceus (basada en S4D, un modelo de espacio de estados estructurado) con una innovacion denominada Interdomain Attention (IA), presentada en el articulo "Interdomain Attention: Beyond Token-Level Key-Value Memory" (arXiv:2605.24330, ICLR 2027).

Su proposito es predecir bases de ADN enmascaradas en secuencias genomicas humanas de referencia (GRCh38/HG38), con una longitud de entrenamiento de 131.072 bases y una probabilidad de enmascarado del 15%. Incorpora el mecanismo de comparticion de parametros reverse-complement (RCPS) de Caduceus, que hace que las predicciones sean equivariantes ante la inversion de la secuencia y la complementacion de bases, una propiedad relevante en genomica.

Es relevante porque propone una alternativa a las arquitecturas transformer clasicas para secuencias genomicas largas, usando SSM (S4D) con atencion interdominio, y porque publica un checkpoint preentrenado de acceso abierto bajo licencia Apache-2.0 con codigo de referencia y articulo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caduceus con Interdomain Attention (IA) sobre SSM S4D; 16 capas, 16 cabezas, 8 modos S4D por cabeza, ancho 256 por hebra (representacion concatenada de ancho 512) |
| Parametros totales | 7.731.216 (7,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con secuencias de 131.072 bases; el autor indica que la longitud de contexto de entrenamiento no es un limite de inferencia verificado |
| Tipos de cuantizacion | no disponible (checkpoint en pytorch/safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de dominio genomico, no de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | pytorch / safetensors |

## Arquitectura y entrenamiento

El modelo usa una arquitectura Caduceus, es decir, un modelo de espacio de estados (SSM) de tipo S4D con 16 capas y 16 cabezas, con 8 modos S4D por cabeza y ancho 256 por hebra, lo que da una representacion oculta concatenada de ancho 512. Sobre esta base se anade Interdomain Attention (IA) en modo bidireccional completo ("Full IA"), segun el articulo arXiv:2605.24330. El mecanismo RCPS (reverse-complement parameter sharing) de Caduceus garantiza que las predicciones sean equivariantes ante la inversion de la secuencia y la complementacion de bases.

El entrenamiento se realizo sobre secuencias de 131.072 bases de GRCh38 (HG38) usando los splits de Caduceus y los intervalos de Basenji/Enformer, con una probabilidad de enmascarado del 15% para la tarea de fill-mask. El checkpoint exportado corresponde al paso 50.000. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables en un modelo de fill-mask genomico). El tokenizador integrado acepta 12 IDs de entrada y el modelo devuelve 16 logits crudos por posicion; un helper descarta cuatro slots de padding antes de aplicar softmax y devuelve una fila por mascara.

## Capacidades

- Prediccion de bases de ADN enmascaradas (fill-mask) de forma bidireccional sobre secuencias genomicas.
- Modelado de secuencias largas de hasta 131.072 bases en entrenamiento, gracias a la naturaleza SSM (S4D) de la arquitectura.
- Equivariancia reverse-complement: las predicciones se mantienen consistentes al invertir la secuencia y complementar las bases (RCPS).
- Tokenizador de ADN integrado con vocabulario de 12 IDs de entrada y 16 logits de salida por posicion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues de lenguaje natural (es un modelo de dominio genomico).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Anotacion de variantes en ADN: dado un contexto genomico con una base enmascarada, el modelo devuelve la distribucion de probabilidad sobre A, C, G y T, util para priorizar variantes candidatas en estudios de asociacion.
- Imputacion de bases faltantes en ensamblajes genomicos: con ventanas de hasta 131.072 bases, se pueden rellenar huecos (gaps) en secuencias de referencia o de muestras.
- Evaluacion de secuencias regulatorias: al modelar contextos largos, el modelo captura dependencias de largo alcance utiles para analizar regiones no codificantes.
- Filtrado de variantes en pipelines bioinformaticos: la perplexidad enmascarada por posicion puede usarse como puntuacion de rareza para descartar variantes probables de ser benignas.
- Investigacion en arquitecturas SSM para genomica: el checkpoint sirve como base para comparar Interdomain Attention frente a transformers en tareas de modelado de ADN.
- Extraccion de representaciones para tareas downstream: aunque la model card advierte que no hay un enlace inmutable a resultados de VEP, las representaciones internas pueden usarse como features en clasificadores supervisados.
- Fine-tuning para tareas especificas de genomica (promotores, enhancers, splicing) partiendo de un modelo preentrenado en HG38 con contexto largo.

## Benchmarks y rendimiento

La model card solo publica metricas de validacion en HG38 para el checkpoint exportado (paso 50.000), obtenidas con 100 iteraciones de validacion:

| Conjunto | Paso | NLL | Perplexidad enmascarada |
|---|---:|---:|---:|
| Validacion HG38 (checkpoint final exportado) | 50.000 | 0,861416 | 2,367 |

No se han publicado resultados de benchmarks comparativos (por ejemplo, contra Caduceus, Enformer o DNABERT) en la informacion disponible. La model card indica explicitamente que no atribuye ningun resultado downstream de VEP a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 7,7 M de parametros, los pesos en fp32 ocupan aproximadamente 31 MB; en fp16/bf16, unos 15,5 MB. La VRAM real dependera del tamaño de la secuencia de entrada (hasta 131.072 bases en entrenamiento) y de los estados intermedios del SSM.
- GPU recomendadas: cualquier GPU moderna es suficiente por capacidad de pesos; para secuencias largas conviene una GPU con al menos 16-24 GB (RTX 4090, A100, H100) para evitar problemas de memoria en contextos de 131K.
- Cabe en GPU consumer: si, en cualquier GPU consumer con suficiente memoria para la longitud de secuencia utilizada; para ventanas cortas basta incluso CPU.
- Opciones de despliegue: el autor proporciona el paquete de referencia `interdomain_attention` (`python -m pip install .`) con `CaduceusIAForMaskedLM` y `DNATokenizer`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card solo menciona una comprobacion de paridad en CPU sobre 64 posiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caduceus-IA-PS 7.7M (este) | 7,7 M | 131.072 bases (entrenamiento) | SSM S4D + Interdomain Attention | Apache-2.0 | Hugging Face (nkiyohara) |
| Caduceus (Schiff et al.) | no disponible en la informacion | no disponible | SSM S4D con RCPS | Apache-2.0 | GitHub kuleshov-group/caduceus |
| Enformer | no disponible en la informacion | no disponible | Transformer | no disponible | no disponible |
| DNABERT | no disponible en la informacion | no disponible | Transformer | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la model card (Caduceus, Enformer, Basenji); no se dispone de datos de parametros, contexto ni rendimiento de esos modelos en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento unicamente: no se ha validado en tareas downstream como prediccion de efectos de variantes (VEP); la model card indica que no hay un enlace inmutable a esos pesos para resultados historicos de VEP.
- Las probabilidades de bases enmascaradas no establecen por si solas efectos funcionales ni significancia clinica.
- La longitud de contexto de entrenamiento (131.072 bases) no es un limite de inferencia verificado.
- La comprobacion de paridad en CPU solo cubrio 64 posiciones, por lo que el comportamiento en secuencias muy largas no esta validado exhaustivamente.
- Sesgos conocidos: no se documentan; al entrenarse sobre GRCh38 (genoma humano de referencia), el modelo puede no generalizar bien a otras especies o a variantes estructurales no representadas.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje natural, pero las predicciones de bases pueden ser incorrectas en regiones con baja cobertura o alta variabilidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; deben respetarse los creditos de Caduceus (Schiff et al., Apache-2.0) y del Genome Reference Consortium para GRCh38.
- El modelo depende del paquete de referencia `interdomain_attention` para la tokenizacion y el helper de prediccion; no hay soporte documentado en librerias estandar como transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkiyohara/caduceus-ia-ps-7.7m-hg38-131k
- Articulo (arXiv): https://arxiv.org/abs/2605.24330
- Codigo de referencia (Interdomain Attention): https://github.com/nkiyohara/interdomain-attention
- Caduceus (implementacion original): https://github.com/kuleshov-group/caduceus/tree/0060a6d8079b6a040fc55d505e15972a327b70a6
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
