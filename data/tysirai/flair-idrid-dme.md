# tysirai/FLAIR-IDRiD-DME

## Resumen

FLAIR-IDRiD-DME es un modelo de clasificacion multiclase de imagenes de fondo de ojo para evaluar el riesgo de edema macular diabetico (DME) segun la escala de grados 0 a 2 del dataset IDRiD. Lo publica el usuario tysirai como modelo alojado dentro de su ecosistema TysirAI, y reutiliza como encoder el modelo fundacional FLAIR (Silva-Rodriguez et al., Medical Image Analysis, 2025), un modelo lenguaje-imagen especializado en retina que codifica conocimiento experto mediante supervision textual.

El modelo combina el encoder FLAIR congelado con una cabeza lineal de regresion logistica (scikit-learn) entrenada sobre las 413 imagenes del split oficial de entrenamiento de IDRiD. Con 24,6 millones de parametros totales y un peso en disco de aproximadamente 0,1 GB, esta pensado para investigacion en oftalmologia y clasificacion automatica de retinografia, no para diagnostico clinico.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de adaptacion ligera (linear probing) de un modelo fundacional medico a una tarea concreta, con metricas publicadas sobre el split de test oficial de IDRiD y licencia Apache-2.0 tanto en codigo como en pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FLAIR (modelo fundacional lenguaje-imagen de retina) congelado + cabeza lineal de regresion logistica multiclase |
| Parametros totales | 24.611.267 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: varios datasets publicos del paper FLAIR y CC-BY-4.0 para IDRiD |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de adaptacion por linear probing: se parte del encoder FLAIR preentrenado (sin modificaciones) y se le anade una cabeza de clasificacion consistente en una regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion plegada dentro de la cabeza. El hiperparametro de regularizacion es C = 0.1, seleccionado mediante quadratic kappa sobre 41 imagenes del split de entrenamiento (semilla 0), dado que el split oficial de IDRiD no incluye particion de validacion. El encoder permanece congelado durante todo el ajuste.

El entrenamiento de la cabeza se realizo sobre las 413 imagenes del split oficial de entrenamiento de IDRiD. El encoder FLAIR original se preentreno con los datasets publicos de fondo de ojo del paper FLAIR, y en el linaje del modelo se citan tambien los conjuntos tysirai/RFMiD-Cls@v1 (pretrain) y tysirai/IDRiD-Cls@v1 (pretrain y train). La receta de ajuste esta documentada en el repositorio del autor (probe/1, fichero flair-idrid-dme-v1.yaml).

## Capacidades

- Clasificacion multiclase de imagenes de fondo de ojo en tres grados de riesgo de edema macular diabetico (0 a 2).
- Salida con logits (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta predicha opcional (`cls:label`).
- Procesamiento por lotes: la interfaz acepta tensores de entrada de forma (B, ...) y devuelve salidas con dimension de lote B.
- Integracion con el runtime TysirAI mediante `tysirai.load("hf://tysirai/FLAIR-IDRiD-DME@v1")`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de imagen puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Cribado asistido de retinopatia diabetica en investigacion: el modelo clasifica retinografias en grados de riesgo de DME y puede integrarse en pipelines de analisis poblacional para priorizar revisiones oftalmologicas, siempre como herramienta de investigacion y no de diagnostico.
- Validacion de pipelines de IA medica: sirve como referencia reproducible para comparar tecnicas de linear probing frente a fine-tuning completo sobre el mismo encoder FLAIR.
- Estudio de modelos fundacionales en retina: permite evaluar cuanto conocimiento transferible contiene el encoder FLAIR sin reentrenarlo, ya que la cabeza es una regresion logistica simple y auditable.
- Prototipado rapido de clasificadores oftalmologicos: con 0,1 GB de peso y una cabeza lineal, el coste de despliegue es minimo y se puede ejecutar en entornos con recursos limitados para pruebas de concepto.
- Analisis retrospectivo de cohortes IDRiD: el modelo puede aplicarse a las imagenes del split de test oficial para reproducir las metricas publicadas (quadratic kappa 0.753) en tareas de verificacion metodologica.
- Educacion y formacion en oftalmologia computacional: como ejemplo documentado de adaptacion de un modelo fundacional medico con receta y semillas fijadas, es util en cursos y talleres de IA aplicada a imagen medica.
- Benchmark interno de infraestructura de inferencia: por su tamano reducido y su interfaz por lotes, sirve para medir latencia y throughput de despliegues TysirAI sin la variabilidad de modelos grandes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test oficial de IDRiD (protocolo retina/idrid-dme@v1):

| Metrica | Valor |
|---|---|
| Quadratic kappa | 0.753 (intervalo del 95 %: 0.614 a 0.864) |
| Accuracy | 0.825 |
| Balanced accuracy | 0.662 |
| Macro F1 | 0.682 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en precision completa (24,6 M de parametros, repositorio de 0,1 GB); el consumo real dependera del tamano de lote y de la resolucion de las imagenes.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada con soporte de PyTorch puede ejecutar el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: runtime TysirAI (`tysirai.load`); al estar basado en un encoder FLAIR con cabeza de scikit-learn, el despliegue fuera de TysirAI requeriria exportar el encoder y la cabeza por separado. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLAIR-IDRiD-DME (este modelo) | 24,6 M | no aplica (vision) | Quadratic kappa 0.753 en IDRiD test | Apache-2.0 | Hugging Face (TysirAI) |
| FLAIR (encoder original, jusiro2/FLAIR) | no disponible | no aplica (vision) | Resultados del paper FLAIR (no detallados aqui) | Apache-2.0 | Hugging Face |
| Otros clasificadores de DME sobre IDRiD | no disponible | no aplica (vision) | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse para decisiones clinicas.
- Entrenado con solo 413 imagenes (split oficial de entrenamiento de IDRiD) y sin split de validacion oficial; el hiperparametro C se selecciono sobre 41 imagenes, lo que introduce riesgo de sobreajuste y de varianza alta en las metricas.
- El intervalo de confianza del quadratic kappa es amplio (0.614 a 0.864), lo que refleja la incertidumbre del tamano de test.
- Balanced accuracy de 0.662 y macro F1 de 0.682 indican rendimiento desigual entre clases; las clases minoritarias pueden tener recall bajo.
- Sesgos potenciales derivados de los datasets de fondo de ojo del paper FLAIR y de IDRiD: poblaciones, equipos de captura y protocolos de etiquetado concretos que pueden no generalizar a otras cohortes.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas confiadas: al ser un clasificador, no genera texto, pero puede asignar probabilidades altas a clases incorrectas en imagenes fuera de distribucion.
- No hay informacion sobre idiomas ni sobre cuantizacion; no aplica para texto.
- La dependencia del runtime TysirAI y de la cabeza de scikit-learn limita la portabilidad fuera de ese ecosistema.
- Las licencias de los datos de entrenamiento son mixtas (varios datasets publicos del paper FLAIR y CC-BY-4.0 para IDRiD), lo que puede condicionar usos derivados aunque los pesos sean Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/FLAIR-IDRiD-DME
- Paper FLAIR: Silva-Rodriguez et al., "A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision", Medical Image Analysis 99, 103357, 2025
- Codigo original FLAIR: https://github.com/jusiro/FLAIR
- Pesos originales FLAIR: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
