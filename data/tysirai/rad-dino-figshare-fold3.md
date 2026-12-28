# tysirai/RAD-DINO-Figshare-fold3

## Resumen

RAD-DINO-Figshare-fold3 es un modelo de clasificación multiclase de imagenes medicas publicado por TysirAI bajo el identificador `tysirai/RAD-DINO-Figshare-fold3`. Se construye sobre el encoder RAD-DINO de Microsoft (Perez-Garcia et al., Nature Machine Intelligence, 2025) y anade una cabeza lineal de regresion logistica para clasificar tumores cerebrales en tres clases: meningioma, glioma y tumor pituitario.

El modelo forma parte de una validacion cruzada de cinco particiones (folds) sobre el conjunto Figshare Brain Tumor; esta version corresponde al fold 3, entrenado con los folds 1, 2, 4 y 5 (2492 filas) y evaluado sobre el fold 3 retenido. El encoder permanece congelado durante el ajuste de la cabeza.

Su relevancia es metodologica y reproduce un flujo de trabajo de "probe" reproducible: permite evaluar la calidad de las representaciones de un encoder radiologico fundacional en una tarea medica concreta sin reentrenar el encoder, con metricas publicadas y un protocolo de validacion definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder RAD-DINO (vision transformer) congelado + cabeza lineal de regresion logistica (scikit-learn) |
| Parametros totales | No disponible (los pesos del encoder no se incluyen en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible (clasificacion de imagenes) |
| Licencia | MIT (pesos); código Apache-2.0; datos de entrenamiento: mixta, CC-BY-4.0 (Figshare) |
| Formato de pesos | `head.safetensors` en el repo; el encoder `model.safetensors` se descarga desde `microsoft/rad-dino` en un commit fijado |

## Arquitectura y entrenamiento

El modelo combina un encoder RAD-DINO, un modelo de vision preentrenado sobre grandes volumentes de imagen radiologica (MIMIC-CXR, CheXpert, NIH-ChestXray14-Cls, PadChest y BRAX), con una cabeza de clasificacion lineal. La cabeza es una regresion logistica sobre caracteristicas estandarizadas, con regularizacion C = 0,1, seleccionada por balanced accuracy sobre 249 filas (10 % de los pacientes de los folds 1, 2, 4 y 5, semilla 0) y reajustada finalmente sobre las 2492 filas de los cuatro folds. El encoder no se modifica.

El entrenamiento de la cabeza se realizo segun la receta `probe/1` (`src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml`) sobre el conjunto `tysirai/Figshare-Brain-Tumor-Cls@v1`. Las capacidades del encoder se heredan de RAD-DINO, pero los únicos pesos entrenados en este repositorio son los de la cabeza lineal. No se reportan datos sobre RLHF, DPO ni entrenamiento adicional del encoder.

## Capacidades

- Clasificacion de imagenes medicas en tres clases: meningioma, glioma y tumor pituitario.
- Salida de logits, probabilidades (opcional) y etiqueta entera (opcional) por imagen.
- Inferencia por lotes sobre una interfaz de imagen (`images`) mediante la libreria `tysirai` (v0.1.7 o superior).
- Reutilizacion de las representaciones del encoder RAD-DINO para probe lineal.
- No dispone de generacion de texto, razonamiento simbolico, tool calling, agentes ni capacidades multilingues: es un clasificador de vision.
- No dispone de modo "thinking", vision adicional ni audio.

## Casos de uso

- Clasificacion de tumores cerebrales en investigacion: uso directo sobre imagenes de resonancia para obtener probabilidades por clase, util en estudios de comparacion de encoders fundacionales.
- Evaluacion de representaciones (probing): sirve como linea base para medir cuánto conocimiento radiologico transporta RAD-DINO en una tarea concreta con datos etiquetados.
- Validacion reproducible de protocolos de aprendizaje: la receta y el split definidos permiten replicar el experimento en otros conjuntos con etiquetas.
- Seleccion de casos para revision humana: las probabilidades del modelo permiten priorizar estudios con baja confianza para revision por un especialista (solo en entorno de investigacion).
- Construccion de pipelines de extraccion de caracteristicas: el encoder congelado se puede reutilizar para generar embeddings en otras tareas de imagen medica.
- Formacion y benchmarking interno: comparar RAD-DINO frente a otros encoders (por ejemplo, modelos de vision generales) usando el mismo protocolo de fold y cabeza lineal.

## Benchmarks y rendimiento

Evaluacion en el fold 3 retenido (protocolo `brain/figshare-fold3@v1`), con intervalo del 95 % obtenido remuestreando cortes (el autor indica que un board que remuestree pacientes completos tendria un intervalo mas ancho):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,853 (IC 95 %: 0,823-0,883) |
| Accuracy | 0,860 |
| Macro F1 | 0,850 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada (depende del tamano del encoder RAD-DINO y del tamano de lote; el repositorio almacena solo la cabeza lineal).
- GPU recomendadas: no indicadas. El uso tipico del encoder RAD-DINO en inferencia requiere GPU con memoria suficiente para el modelo de vision y el lote de imagenes; no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible; depende de la configuracion de inferencia del encoder descargado de `microsoft/rad-dino`.
- Opciones de despliegue: libreria `tysirai` (v0.1.7 o superior) mediante `tysirai.load("hf://tysirai/RAD-DINO-Figshare-fold3@v1")`. No se documentan opciones via vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RAD-DINO-Figshare-fold3 | Clasificacion de tumores cerebrales (3 clases) | Encoder RAD-DINO + cabeza lineal (no se publican) | No aplica | MIT (pesos) / Apache-2.0 (codigo) | Hugging Face (`tysirai/RAD-DINO-Figshare-fold3`) |
| tysirai/RAD-DINO-Figshare (fold 1) | Igual, distinto fold | Igual | No aplica | MIT / Apache-2.0 | Hugging Face |
| microsoft/rad-dino | Encoder radiologico fundacional (sin cabeza de clasificacion) | No disponible en la informacion | No aplica | No indicada en la informacion | Hugging Face |
| Encoders de vision generales (no se especifican) | Clasificacion generica | No disponible | No aplica | No disponible | No disponible |

No se dispone de resultados numericos de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: el autor indica explicitamente "Research use only; not for diagnosis". No debe emplearse en diagnostico clinico ni en decisiones medicas.
- Solo valida para el fold 3 del protocolo: no debe evaluarse sobre los folds 1, 2, 4 o 5, que se usaron en el entrenamiento.
- El encoder no esta incluido en el repositorio: la primera carga descarga `model.safetensors` desde `microsoft/rad-dino` en un commit fijado y verifica su SHA-256, por lo que depende de la disponibilidad de ese repositorio.
- Requiere TysirAI v0.1.7 o superior.
- Es un clasificador lineal de tres clases; no modela incertidumbre calibrada ni explicaciones.
- Riesgos de sesgo: no disponibles en la informacion.
- Riesgo de alucinacion: no aplica (no es un modelo generativo de texto), aunque puede producir clasificaciones erroneas con alta confianza.
- Restricciones de licencia: los pesos son MIT; el codigo es Apache-2.0; los datos de entrenamiento son de licencia mixta con componentes CC-BY-4.0, por lo que el uso debe revisar las condiciones de esos datos.
- No se documentan metricas fuera del fold 3 ni evaluaciones en conjuntos externos.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/RAD-DINO-Figshare-fold3
- REPO/RAD-DINO original: https://huggingface.co/microsoft/rad-dino
- Pesos del encoder: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Paper: Perez-Garcia et al., "Exploring scalable medical image encoders beyond text supervision", Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
