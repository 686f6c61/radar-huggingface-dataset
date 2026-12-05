# pranjalsaini/kidney-disease-custom-cnn

## Resumen

El modelo `kidney-disease-custom-cnn`, publicado por el usuario pranjalsaini en Hugging Face, es un clasificador binario de imagenes de tomografia computarizada (CT) para la deteccion de calculos renales. Distingue entre dos clases: "Stone" (presencia de calculo) y "Non-Stone" (ausencia). Se trata de una red neuronal convolucional (CNN) personalizada, entrenada desde cero con PyTorch, que recibe imagenes RGB de 224 x 224 x 3 y devuelve una de las dos clases.

El modelo forma parte del proyecto de investigacion Kidney-Disease-Classification-Research, disponible en GitHub, y se distribuye con licencia MIT. El repositorio ocupa aproximadamente 0,2 GB y contiene los pesos en formato `.pth` (state_dict de PyTorch) junto con un fichero de metricas de evaluacion en JSON.

Es relevante advertir desde el principio que, segun la propia model card, el modelo fallo durante el entrenamiento: predice una unica clase para todas las entradas, con una precision del 0,0 %. Por tanto, no es apto para inferencia ni para uso clinico. Su interes es fundamentalmente documental o como punto de partida para experimentos de clasificacion de imagenes medicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN personalizada (entrenada desde cero) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch state_dict) |

## Arquitectura y entrenamiento

La arquitectura es una CNN personalizada implementada en PyTorch y entrenada desde cero, sin partir de pesos preentrenados (a pesar de que la etiqueta del repositorio menciona "transfer-learning"). La entrada es una imagen RGB de 224 x 224 x 3 y la salida es una capa de dos clases (`Non-Stone` = 0, `Stone` = 1). La model card no detalla el numero de capas, canales ni el numero total de parametros.

La configuracion de entrenamiento declarada incluye: tamano de imagen 224 x 224 x 3, batch size de 16, 20 epocas, tasa de aprendizaje de 0,001, dropout de 0,5, aumento de datos activado, parada temprana con paciencia de 5, optimizador Adam (por defecto en PyTorch) y funcion de perdida CrossEntropyLoss. El conjunto de datos utilizado es `kidney_stone_classification_480`, con 240 imagenes de la clase Non-Stone y 240 de la clase Stone (480 en total). No se menciona el uso de RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Clasificacion binaria de imagenes CT: distingue entre presencia y ausencia de calculo renal.
- Procesamiento de imagenes RGB de 224 x 224 x 3.
- Inferencia mediante PyTorch (carga de state_dict y paso forward).
- Integracion con una API de inferencia FastAPI a traves del proyecto `app.py`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (es un modelo de vision; la etiqueta de idioma es "en").
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.
- En la practica, segun la model card, el modelo predice siempre la misma clase, por lo que su capacidad funcional real es nula.

## Casos de uso

- Documentacion de fallos en pipelines de vision medica: el modelo sirve como ejemplo de entrenamiento fallido (prediccion de clase unica) para ilustrar la importancia de validar metricas por clase antes de desplegar.
- Reproduccion de experimentos academicos: permite reproducir la configuracion de entrenamiento (batch 16, 20 epocas, Adam, dropout 0,5) sobre el dataset de 480 imagenes para estudiar por que colapsa el aprendizaje.
- Punto de partida para reentrenamiento: dado que los pesos y el codigo de carga estan disponibles, se puede reutilizar la arquitectura como base para un nuevo entrenamiento con mas datos o con pesos preentrenados.
- Pruebas de integracion de API de inferencia: el proyecto incluye `app.py` con FastAPI, util para probar el flujo de carga de pesos `.pth` y transformaciones de imagen en un servicio HTTP.
- Docencia sobre preprocesado de imagenes medicas: el pipeline de transformaciones (resize a 224 x 224, ToTensor y normalizacion con medias y desviaciones de ImageNet) es reutilizable como ejemplo didactico.
- Evaluacion de robustez y generalizacion: la model card advierte que el modelo se entreno con un unico dataset de 480 imagenes, lo que lo convierte en un caso de estudio sobre sesgo de dominio en imagenes de escaneres y hospitales distintos.
- No se recomienda su uso en atencion clinica, triaje ni diagnostico asistido, dado que no supera el 0 % de precision.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de vision.

| Metrica | Valor |
|---|---|
| Accuracy | 0,0 |
| Loss | 0,9111955463886261 |
| Precision | 0,0 |
| Recall | 0,0 |
| F1-score | 0,0 |

Matriz de confusion (conjunto de validacion):

| | Predicho Non-Stone | Predicho Stone |
|---|---|---|
| **Real Non-Stone** | 0 | 0 |
| **Real Stone** | 96 | 0 |

El modelo predice la clase Non-Stone para todas las entradas, incluidos los 96 casos reales de Stone, lo que confirma el colapso del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al ser una CNN pequena con entrada de 224 x 224, es probable que quepa en GPUs de consumo, pero el numero de parametros no se declara.
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA para PyTorch seria suficiente en principio.
- Cabe en GPU de consumo: probablemente si (RTX 3060, RTX 4090, etc.), aunque no se especifica.
- Opciones de despliegue: PyTorch nativo, servicio FastAPI incluido en el proyecto (`app.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kidney-disease-custom-cnn | no disponible | no aplica | Accuracy 0,0 | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo fallo durante el entrenamiento: predice una unica clase para todas las entradas (accuracy 0,0 %). No debe usarse para inferencia.
- Entrenado con un unico dataset de 480 imagenes CT; no se espera que generalice a otros hospitales o escaneres.
- Clasificacion binaria unicamente (Stone vs Non-Stone); no identifica tipo de calculo ni gravedad.
- No es un dispositivo medico y no esta destinado al diagnostico clinico.
- Riesgo alto de alucinacion en el sentido de predicciones sin valor predictivo (colapso de clase).
- La etiqueta del repositorio menciona "transfer-learning", pero la model card indica entrenamiento desde cero; existe inconsistencia en la documentacion.
- El codigo de ejemplo de uso carga una arquitectura VGG16 con `torch.hub`, lo que puede no coincidir con la arquitectura real del state_dict y provocar errores de carga.
- Licencia MIT: permite uso comercial, pero dado el rendimiento nulo, no tiene aplicacion practica en produccion.
- No se declaran sesgos especificos, aunque el desequilibrio de dominio (un solo dataset) es un sesgo evidente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranjalsaini/kidney-disease-custom-cnn
- Proyecto de investigacion en GitHub: https://github.com/avan-codes/Kidney-Disease-Classification-Research
- Dataset referenciado: `kidney_stone_classification_480` (no se proporciona URL directa)
- Pesos del modelo: https://huggingface.co/pranjalsaini/kidney-disease-custom-cnn/resolve/main/model.pth
