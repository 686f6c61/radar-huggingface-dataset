# Noor-Khan/noor-fashion-vision-v1.0

## Resumen

Noor Fashion Vision v1.0 es un clasificador de imagenes de ropa desarrollado por Noorullah Zamindar (usuario Noor-Khan) como parte de su portafolio de modelos pequenos. Se trata de una CNN residual de 870.122 parametros entrenada desde cero (inicializacion aleatoria, sin pesos preentrenados ni fine-tuning) sobre el dataset Fashion-MNIST de Zalando Research. El modelo clasifica imagenes en escala de grises de 28x28 pixeles en 10 categorias de prendas y accesorios.

Su relevancia es acotada y de caracter educativo: no compite con modelos de vision de proposito general, sino que sirve como referencia reproducible de un pipeline completo de clasificacion de imagenes con arquitectura residual, aumento de datos y evaluacion rigurosa sobre un conjunto de test reservado. El checkpoint alcanza un 94,69 % de accuracy en el test oficial de 10.000 imagenes, con un macro-F1 de 0,9467.

El modelo esta pensado como pieza de portafolio y aprendizaje, no como componente de produccion. Su licencia MIT y su reducido tamano lo hacen trivial de desplegar en cualquier CPU moderna, pero su dominio de aplicacion esta estrictamente limitado a imagenes Fashion-MNIST canonicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (stem conv 32, 2 bloques residuales de 32, conv stride-2 a 64, 2 bloques residuales de 64, conv stride-2 a 128, 2 bloques residuales de 128, global average pooling, dropout 0.2, capa lineal de 10 salidas; BatchNorm y SiLU) |
| Parametros totales | 870.122 (872.362 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada fija de 28x28x1) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma del Hub; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La red sigue un diseno residual clasico para imagenes de baja resolucion: una convolucion inicial de 32 canales procesa la entrada de 28x28 en escala de grises, seguida de dos bloques residuales de 32 canales. A continuacion, una convolucion con stride 2 reduce la resolucion espacial y duplica los canales a 64, con dos bloques residuales adicionales; el mismo patron se repite para llegar a 128 canales. La salida pasa por global average pooling, dropout de 0,2 y una capa lineal de 10 clases. BatchNorm y activacion SiLU se emplean en toda la red.

El entrenamiento se realizo con AdamW, scheduler OneCycle con pico de learning rate de 0,002, tamano de batch 128, weight decay de 0,0005, label smoothing de 0,05, gradient clipping de 1,0 y semilla 42. El aumento de datos incluyo recorte aleatorio con padding de 4, volteo horizontal y rotacion de hasta 10 grados. La normalizacion uso media 0,2860 y desviacion estandar 0,3530, calculadas solo sobre el conjunto de entrenamiento. Se entreno en una Tesla T4 durante 834 segundos (unos 14 minutos) y se conservo el checkpoint con mejor accuracy de validacion (epoca 26 de 30). El conjunto de test oficial se evaluo una unica vez al final.

## Capacidades

- Clasificacion de imagenes en escala de grises de 28x28 pixeles en 10 clases: T-shirt/top, Trouser, Pullover, Dress, Coat, Sandal, Shirt, Sneaker, Bag y Ankle boot.
- Salida de probabilidades por clase mediante la capa lineal final (10 logits).
- Inferencia determinista en modo evaluacion (dropout desactivado).
- Entrenamiento desde cero sin dependencia de pesos preentrenados.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision general.
- No soporta tool calling, function calling ni uso como agente.
- No tiene capacidades multilingues: no procesa texto.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Clasificacion de prendas en datasets Fashion-MNIST: el modelo puede usarse como linea base reproducible para comparar arquitecturas o hiperparametros sobre este benchmark, gracias a su accuracy de 94,69 % en test y a su entrenamiento documentado.
- Docencia y formacion en deep learning: sirve como ejemplo completo de pipeline (aumento de datos, normalizacion, scheduler OneCycle, evaluacion con test reservado) para cursos de vision por computador.
- Prototipado de sistemas de etiquetado de imagenes de moda en miniatura: en un entorno controlado con imagenes de 28x28 en gris, el modelo puede etiquetar prendas con una latencia muy baja en CPU.
- Validacion de infraestructura de inferencia: por su tamano reducido (menos de 1 millon de parametros), es util para probar pipelines de despliegue (TorchServe, ONNX Runtime, FastAPI) antes de escalar a modelos mayores.
- Experimentos de cuantizacion y compresion: el modelo es un candidato sencillo para medir el impacto de tecnicas de cuantizacion o poda en accuracy sobre un dataset conocido.
- Benchmark de hardware: permite medir throughput y latencia de inferencia en distintos dispositivos (CPU, GPU, edge) con una carga de trabajo de vision pequena y bien definida.

## Benchmarks y rendimiento

| Conjunto | Accuracy | Loss |
|---|---|---|
| Validacion (6.000 imagenes estratificadas del train) | 0,9480 | 0,1822 |
| Test oficial (10.000 imagenes, evaluado una vez) | 0,9469 | 0,1862 |

Macro-F1 en test: 0,9467. Mejor epoca: 26 de 30.

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| T-shirt/top | 0,8985 | 0,9030 | 0,9007 |
| Trouser | 0,9950 | 0,9900 | 0,9925 |
| Pullover | 0,9177 | 0,9260 | 0,9219 |
| Dress | 0,9519 | 0,9500 | 0,9510 |
| Coat | 0,9189 | 0,9410 | 0,9298 |
| Sandal | 0,9920 | 0,9890 | 0,9905 |
| Shirt | 0,8592 | 0,8240 | 0,8412 |
| Sneaker | 0,9683 | 0,9780 | 0,9731 |
| Bag | 0,9871 | 0,9970 | 0,9920 |
| Ankle boot | 0,9778 | 0,9710 | 0,9744 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 10 MB en FP32 (870.122 parametros, aproximadamente 3,5 MB de pesos mas activaciones minimas para un batch pequeno).
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; una Tesla T4 fue suficiente para entrenar en 834 segundos. Para inferencia, una CPU es suficiente.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o integradas, y tambien en CPU sin aceleracion.
- Opciones de despliegue: PyTorch nativo, exportacion a ONNX Runtime, TorchScript o conversion a otros formatos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia inferior al milisegundo por imagen en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. Como referencia contextual, el propio dataset Fashion-MNIST publica resultados de lineas base (regresion logistica, MLP, SVM) y de redes convolucionales, pero no se dispone de fichas de modelos comparables en el Hub con las que establecer una tabla rigurosa.

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noor Fashion Vision v1.0 | 870.122 | 28x28x1 | 94,69 % accuracy en test Fashion-MNIST | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio estrictamente limitado: solo reconoce imagenes de 28x28 en escala de grises con prendas centradas al estilo Fashion-MNIST. No generaliza a fotos en color, fondos complejos, personas vestidas ni imagenes de camara reales.
- Frontera de confusion conocida: la distincion entre Shirt, T-shirt/top, Pullover y Coat es el punto debil (F1 de 0,8412 para Shirt), como ocurre en la mayoria de modelos sobre este dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo asignara siempre una de las 10 clases aunque la imagen no pertenezca al dominio, produciendo etiquetas erroneas con alta confianza.
- Sesgos: hereda los sesgos y limitaciones de Fashion-MNIST (prendas de moda occidental, imagenes de baja resolucion, sin diversidad de contextos).
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; el dataset Fashion-MNIST tambien es MIT (Zalando Research).
- Caveat para produccion: el autor lo describe explicitamente como modelo de portafolio y aprendizaje, no como producto. No debe desplegarse en un sistema real de clasificacion de ropa sin reentrenamiento sobre datos del dominio objetivo.
- No se documentan tecnicas de calibracion de probabilidades ni evaluacion de robustez frente a ruido o transformaciones adversas.

## Enlaces

- Hugging Face: https://huggingface.co/Noor-Khan/noor-fashion-vision-v1.0
- Dataset Fashion-MNIST (Zalando Research): https://github.com/zalandoresearch/fashion-mnist
- Dataset en Hugging Face: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
- Resultados de busqueda web: sin enlaces relevantes al modelo (los resultados encontrados corresponden a una cantante homonima y no guardan relacion con el modelo)
