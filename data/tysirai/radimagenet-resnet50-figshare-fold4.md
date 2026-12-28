# tysirai/RadImageNet-ResNet50-Figshare-fold4

## Resumen

`tysirai/RadImageNet-ResNet50-Figshare-fold4` es un clasificador de imagenes medicas de tipo "rebuild" publicado por TysirAI. Se trata de una sonda de validacion cruzada: un encoder ResNet50 preentrenado en RadImageNet (radiologia) que permanece congelado y al que se le anade una cabeza lineal de regresion logistica para clasificar tres tipos de tumor cerebral (meningioma, glioma y tumor pituitario) a partir de imagenes del dataset Figshare Brain Tumor.

El modelo forma parte de una familia de cinco sondas (fold1 a fold5), cada una entrenada sin el fold sobre el que se evalua. Esta es la correspondiente a fold 4. Su relevancia es metodologica: sirve para medir la transferencia del encoder RadImageNet a una tarea clinica concreta bajo un protocolo de validacion reproducible (receta `probe/1`, protocolo `brain/figshare-fold4@v1`), y no como modelo de produccion.

Los pesos del encoder no se incluyen en el repositorio (el repo ocupa 0.0 GB): se descargan en la primera carga desde `tysirai/RadImageNet-ResNet50` en un commit fijado y con verificacion SHA-256. Los pesos de la cabeza lineal si estan en `head.safetensors`. Requiere TysirAI v0.1.7 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet50 (encoder congelado) + cabeza lineal de regresion logistica sobre caracteristicas estandarizadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificacion de imagen, sin salida de texto) |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: RadImageNet (a peticion, terminos no especificados en el repo) y CC-BY-4.0 (Figshare) |
| Formato de pesos | `safetensors` (`head.safetensors` en el repo; `model.safetensors` generado tras descargar el encoder) |

## Arquitectura y entrenamiento

El modelo combina un encoder ResNet50 preentrenado en RadImageNet (Mei et al., Radiology: Artificial Intelligence, 2022) con una cabeza lineal ligera. El encoder esta congelado y no se ajusta durante el entrenamiento de la tarea: la cabeza es una regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion absorbida dentro de la cabeza y `C = 0.001`. El hiperparametro `C` se selecciono maximizando balanced accuracy sobre 244 filas (un 10 % de los pacientes de los folds 1, 2, 3 y 5, semilla 0) y despues se reajusto sobre las 2436 filas de esos cuatro folds.

Los datos de entrenamiento son `tysirai/Figshare-Brain-Tumor-Cls@v1` (splits fold1, fold2, fold3 y fold5), con RadImageNet como preentrenamiento del encoder. El modelo se entreno siguiendo la receta `probe/1` (`src/tysirai/packs/brain/recipes/radimagenet-resnet50-figshare-v1.yaml`) y el protocolo `brain/figshare-fold4@v1`. No se menciona uso de RLHF ni DPO, ni datos de composicion o numero de tokens (no aplica en vision). Innovacion tecnica destacable: el esquema de descarga bajo demanda con commit fijado y verificacion SHA-256 del encoder, y la incorporacion de la estandarizacion dentro de la cabeza para mantener la fidelidad numerica.

## Capacidades

- Clasificacion multiclase de imagenes medicas de cerebro en tres categorias: meningioma, glioma y tumor pituitario.
- Inferencia por lotes sobre imagenes (`images` de tipo imagen -> `cls:logits`, `cls:probs` y `cls:label`).
- Salida de logits y probabilidades calibradas como regresion logistica sobre caracteristicas del encoder.
- No soporta generacion de texto, codigo, matematicas, vision abierta (VQA), tool calling ni agentes.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidades multilingues: no aplica (no genera texto).

## Casos de uso

- Validacion de protocolos de transferencia: sirve como sonda de evaluacion reproducible de la calidad del encoder RadImageNet sobre la tarea de tumor cerebral en el fold 4, comparando balanced accuracy, accuracy y macro F1 bajo un protocolo fijo.
- Investigacion en aprendizaje por transferencia con encoders congelados: permite estudiar el rendimiento de una cabeza lineal ligera frente a un ajuste completo del encoder en un dataset pequeno (2436 filas de entrenamiento en cuatro folds).
- Punto de partida para experimentos de clasificacion de tumores cerebrales: investigadores que quieran reproducir o comparar su propia sonda (por ejemplo, con otros hiperparametros o caracteristicas) frente a una linea base documentada.
- Auditoria de pipelines de datos medicos: al definir el protocolo `brain/figshare-fold4@v1` con semillas y folds explicitos, el modelo ayuda a detectar fugas de datos y a fijar expectativas de rendimiento en validacion cruzada.
- Docencia y formacion en IA medica: ejemplo concreto de congelar un backbone y entrenar solo una cabeza logistica, con cifras de balanced accuracy (0.891) y macro F1 (0.888) verificables.
- Pruebas de integracion del runtime TysirAI: valida el mecanismo de descarga bajo demanda, verificacion SHA-256 y fidelidad numerica con tolerancias fijadas (`cls:probs` atol 0.0001, `cls:logits` atol 0.001, `cls:label` atol 0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta metricas del protocolo `brain/figshare-fold4@v1` en el fold 4:

| Metricas | Fold 4 (protocolo brain/figshare-fold4@v1) |
|---|---|
| Balanced accuracy | 0.891 (IC 95 %: 0.862 a 0.917, remuestreando cortes; un tablero que remuestrea pacientes enteros da un intervalo mas ancho) |
| Accuracy | 0.909 |
| Macro F1 | 0.888 |

No hay datos comparativos con otros modelos publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Un ResNet50 en precision estandar requiere del orden de unos pocos GB, pero no se ha publicado una cifra en la informacion proporcionada.
- GPU recomendadas: no disponible; al ser un ResNet50, cabe en GPUs consumer, pero no se detallan modelos concretos.
- Opciones de despliegue: runtime TysirAI (`tysirai>=0.1.7`) con carga `hf://tysirai/RadImageNet-ResNet50-Figshare-fold4@v1`; el encoder se descarga en la primera carga desde `tysirai/RadImageNet-ResNet50` y se verifica con SHA-256. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Repositorio: 0.0 GB propios (solo `head.safetensors`; el encoder se obtiene externamente).

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `tysirai/RadImageNet-ResNet50-Figshare-fold4` | ResNet50 congelado + regresion logistica | Clasificacion tumor cerebral (3 clases) | Imagen | Balanced acc. 0.891 (fold 4) | MIT | Hugging Face (encoder aparte) |
| `tysirai/RadImageNet-ResNet50-Figshare` | ResNet50 congelado + regresion logistica | Clasificacion tumor cerebral (3 clases) | Imagen | Sonda del fold 1; no puntuar en otro fold | MIT | Hugging Face |
| `tysirai/RadImageNet-ResNet50` | ResNet50 | Encoder preentrenado en radiodiagnostico | Imagen | no disponible | MIT | Hugging Face |

No se dispone de mas alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No usar para diagnostico: el propio autor declara uso unicamente en investigacion ("Research use only; not for diagnosis").
- La sonda esta entrenada sobre los folds 1, 2, 3 y 5; no debe evaluarse en otro fold distinto del 4, porque se habria entrenado con el (fuga de datos).
- El intervalo de confianza de balanced accuracy se calculo remuestreando cortes, no pacientes; un tablero que remuestree pacientes enteros dara un intervalo mas ancho, por lo que la estimacion de incertidumbre es optimista.
- Los pesos del encoder no estan en el repositorio y dependen de una descarga externa con commit fijado; cualquier cambio en el repositorio del encoder o falta de conectividad rompe la carga.
- La licencia de los datos de entrenamiento RadImageNet esta sujeto a a peticion y con terminos no especificados en el repositorio; la de Figshare es CC-BY-4.0. El uso comercial de los pesos derivados puede requerir revision de esas condiciones.
- Capacidades muy acotadas: solo clasificacion de imagenes de cerebro en tres clases; no es un modelo multimodal ni de texto.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido textual, pero las probabilidades son calibracion de una regresion logistica sobre caracteristicas de un encoder, sin garantia de robustez ante distribuciones de imagen distintas.
- Compatibilidad: requiere TysirAI v0.1.7 o superior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare-fold4
- Encoder: https://huggingface.co/tysirai/RadImageNet-ResNet50
- Dataset de la tarea: https://huggingface.co/tysirai/Figshare-Brain-Tumor-Cls
- Paper de RadImageNet: https://doi.org/10.1148/ryai.210315
- Codigo de RadImageNet: https://github.com/BMEII-AI/RadImageNet
- pesos originales: https://github.com/BMEII-AI/RadImageNet (RadImageNet_pytorch/ResNet50.pt)
