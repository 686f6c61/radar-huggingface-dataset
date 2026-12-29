# tysirai/FLAIR-RFMiD-Risk

## Resumen

tysirai/FLAIR-RFMiD-Risk v2 es un modelo de clasificacion multiclase de imagenes de fondo de ojo para evaluar el riesgo de enfermedad (normal o anormal) en el conjunto de datos RFMiD. Lo publica TysirAI como un "rebuild" reproducible: reutiliza el codificador congelado FLAIR (Foundation Language-Image Model of the Retina) de jusiro2 y le anade una cabeza lineal de regresion logistica ajustada sobre caracteristicas estandarizadas.

Tecnicamente no es un modelo entrenado de cero, sino una sonda lineal (linear probe) sobre un encoder de vision-lenguaje para retina. El ajuste se hizo con 1.920 imagenes del split de entrenamiento oficial de RFMiD, con regularizacion C = 1e-05 seleccionada por AUROC en el split de validacion (640 imagenes, AUROC 0.9654). El modelo se distribuye bajo licencia Apache-2.0 y esta orientado exclusivamente a investigacion.

Su relevancia actual es de tipo metodologico: muestra un flujo reproducible de reentrenamiento y evaluacion de un encoder medico publico con una interfaz estandarizada en la libreria `tysirai`. Debe interpretarse con cautela porque el codificador FLAIR fue preentrenado con imagenes de RFMiD, incluido el split de test, por lo que las metricas reportadas estan contaminadas por solapamiento de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FLAIR (vision-lenguaje para retina) congelado mas cabeza lineal de regresion logistica (scikit-learn) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de imagen; no hay datos de idioma) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento varios, RFMiD bajo CC-BY-4.0 |
| Formato de pesos | safetensors (`model.safetensors` del encoder original y `head.safetensors` con los tensores de la cabeza) |
| Entrada | `images` (tipo `image`) |
| Salidas | `cls:logits` Tensor(B, C), `cls:probs` Tensor(B, C) opcional, `cls:label` Tensor(B) int64 opcional |
| Tamano del repositorio | 0,1 GB |
| Libreria | `tysirai` (requiere una release posterior a v0.1.6) |

## Arquitectura y entrenamiento

El modelo combina dos componentes. El primero es el codificador FLAIR v1 (`tysirai/FLAIR@v1`), un modelo de fundacion de vision-lenguaje para retina descrito en Silva-Rodriguez et al., "A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision" (Medical Image Analysis 99, 103357, 2025). El segundo es una cabeza de clasificacion binaria implementada como regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion integrada en los pesos de la cabeza. Durante el ajuste el codificador permanece congelado y se extraen las caracteristicas `enc:features`.

El ajuste se realizo con la receta `probe/1` (`flair-rfmid-risk-v1.yaml`) sobre 1.920 imagenes del split de entrenamiento oficial de RFMiD. Se exploraron valores de regularizacion C en {1e-05, 0.0001, 0.001, 0.01, 0.1, 1, 10} y se selecciono el mejor por AUROC en validacion (640 filas, AUROC 0.9654); el valor elegido fue C = 1e-05. Semilla 0, `batch_size` 32, `max_iter` 1000, `holdout` 0.1, entrenamiento en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16.

En la version v2 desaparece la copia duplicada de pesos: la primera carga descarga el archivo original de Hugging Face y regenera el mismo `model.safetensors` (mismo SHA-256), mientras que `head.safetensors` contiene solo los tensores que no estan en el archivo original. Existe ademas un conjunto de fidelidad con tolerancias declaradas: `cls:logits` con atol 0.01 y rtol 0, y `cls:probs` con atol 0.001 y rtol 0.

## Capacidades

- Clasificacion multiclase (en la practica, dos clases: normal o anormal) de imagenes de fondo de ojo para el riesgo de enfermedad de RFMiD.
- Extraccion de caracteristicas de retina mediante el codificador FLAIR congelado.
- Salida de logits, probabilidades opcionales y etiqueta predicha en formato tensor.
- Procesamiento por lotes por imagen (`Tensor(B, C)`).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, capacidades de agentes, audio, vision general fuera de retina ni modo de pensamiento.

## Casos de uso

- Triaje preliminar en investigacion oftalmologica: el modelo ordena imagenes de fondo de ojo segun probabilidad de riesgo y permite priorizar casos en estudios retrospectivos, siempre que las metricas se revaliden en un conjunto sin solapamiento con el preentrenamiento.
- Experimentacion reproducible en pipelines de investigacion: la receta `probe/1` y las tolerancias de fidelidad permiten verificar que una reproduccion entrega los mismos logits y probabilidades.
- Evaluacion de encoders medicos: sirve como punto de comparacion de sondas lineales sobre FLAIR frente a otros encoders de retina (por ejemplo, imagenes de fondo de ojo con cabezas nuevas).
- Prototipado de clasificadores con interfaz estandarizada: integrable en scripts Python con `tysirai.load("hf://tysirai/FLAIR-RFMiD-Risk@v2")` y salida uniforme para clasificacion.
- Auditoria de contaminacion de datos: el propio modelo documenta el solapamiento entre RFMiD y el preentrenamiento de FLAIR, lo que lo convierte en caso de estudio para analizar metricas infladas.
- Base para investigacion sobre probes: permite reproducir barridos de C y estudiar la sensibilidad del AUROC con regularizacion muy alta (C = 1e-05) sobre caracteristicas estandarizadas.

## Benchmarks y rendimiento

Metricas declaradas en el split de test de RFMiD con el protocolo `retina/rfmid-risk@v1`:

| Metrica | Valor |
|---|---|
| AUROC | 0.980 (intervalo del 95 %: 0.971 a 0.988) |
| Accuracy | 0.792 |
| Balanced accuracy | 0.504 |
| Macro F1 | 0.449 |
| AUROC en validacion (seleccion de C) | 0.9654 |

Advertencia declarada por el autor: el codificador FLAIR fue preentrenado con imagenes de RFMiD, incluido el split de test, por lo que estos resultados no corresponden a un modelo que nunca haya visto esas imagenes. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (tamano del repo 0,1 GB; no se especifica el numero de parametros).
- GPU recomendadas: el ajuste se realizo en una NVIDIA L4 con CUDA 13.0; no hay datos de inferencia para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; solo se constata un repositorio de 0,1 GB, insuficiente para estimar con rigor.
- Opciones de despliegue: libreria `tysirai` (release posterior a v0.1.6); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Que hace | Parametros | Licencia | Disponibilidad | Comparativa |
|---|---|---|---|---|---|
| tysirai/FLAIR-RFMiD-Risk v2 | Sonda lineal sobre FLAIR para riesgo RFMiD | no disponible | Apache-2.0 | Hugging Face (355 descargas) | Modelo de referencia de esta ficha; AUROC 0.980 bajo contaminacion conocida |
| jusiro2/FLAIR | Encoder de fundacion de retina | no disponible | Apache-2.0 | Hugging Face | Mismo codificador subyacente; sin cabeza para RFMiD |
| Otros clasificadores locales de RFMiD | Clasificacion binaria normal/anormal | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados para comparar cifras de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Contaminacion de datos: FLAIR fue preentrenado con imagenes de RFMiD, incluido el split de test, de modo que el AUROC 0.980 no es extrapolable a datos nuevos.
- Balanced accuracy 0.504 y macro F1 0.449 indican un rendimiento pobre en la clase minoritaria pese a un AUROC alto; comportamiento tipico de umbral mal calibrado con regularizacion extrema.
- Uso exclusivamente para investigacion; no apto para diagnostico clinico ni para toma de decisiones medicas.
- No hay informacion disponible sobre sesgos poblacionales, de etnia ni de caracteristicas de imagen en los datos usados.
- No hay datos de idiomas, cuantizacion ni despliegue en entornos de produccion.
- La receta registrada no referencia un commit con el codigo del ajuste, lo que limita la reproducibilidad exacta.
- Requiere una version de `tysirai` posterior a v0.1.6; en v2 la primera carga descarga el archivo original del encoder desde Hugging Face (dependencia de red y de la disponibilidad del repositorio de origen).
- La cabeza es una regresion logistica de scikit-learn con caracteristicas estandarizadas; no se documenta calibracion de probabilidades.

## Enlaces

- Modelo: https://huggingface.co/tysirai/FLAIR-RFMiD-Risk
- Codigo original de FLAIR: https://github.com/jusiro/FLAIR
- Pesos originales de FLAIR: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/flair-rfmid-risk-v1.yaml
- Paper de FLAIR: Silva-Rodriguez et al., A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision, Medical Image Analysis 99, 103357, 2025 (no se proporciona URL directa).
