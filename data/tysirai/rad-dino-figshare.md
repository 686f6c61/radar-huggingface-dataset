# tysirai/RAD-DINO-Figshare

## Resumen

RAD-DINO-Figshare es un modelo de clasificacion multiclase de imagenes medicas publicado por TysirAI, orientado a la deteccion de tumores cerebrales en tres categorias: meningioma, glioma y tumor pituitario. No es un modelo entrenado desde cero: es un "rebuild" que reutiliza el codificador visual RAD-DINO de Microsoft (Perez-Garcia et al., Nature Machine Intelligence, 2025), lo congela y le anade una cabeza lineal de clasificacion ajustada sobre el dataset Figshare-Brain-Tumor-Cls.

El pipeline consiste en un codificador de imagenes medicas preentrenado con datos de radiologia (MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest y BRAX) y una regresion logistica de scikit-learn sobre caracteristicas estandarizadas. El modelo se distribuye bajo licencia MIT para los pesos y Apache-2.0 para el codigo, con la advertencia explicita de uso exclusivamente en investigacion y no para diagnostico clinico.

Su relevancia actual radica en que demuestra un patron de reutilizacion eficiente de encoders medicos de gran escala: en lugar de reentrenar, se prueba con una cabeza lineal sencilla y se reporta un rendimiento validado por paciente (balanced accuracy de 0,900 en el fold 1). El repositorio ocupa 0,3 GB y se carga mediante la libreria propia `tysirai`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual RAD-DINO congelado mas cabeza de regresion logistica lineal |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision; sin datos de idioma) |
| Licencia | MIT (pesos), Apache-2.0 (codigo), datos de entrenamiento mixtos con CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (`model.safetensors` y `head.safetensors`) |

## Arquitectura y entrenamiento

El modelo combina dos componentes. El primero es el codificador RAD-DINO de Microsoft, una red transformer de vision entrenada con supervision de imagenes medicas (sin texto) sobre MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest y BRAX. Este codificador se mantiene congelado y sus pesos no se modifican; en la version v2 los pesos se descargan del repositorio original de Hugging Face, con el mismo SHA-256 que la copia de la v1.

El segundo componente es una cabeza de clasificacion: una regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion integrada en la cabeza. El hiperparametro C = 0,01 se selecciono por balanced accuracy sobre 269 filas (10 % de los pacientes de los folds 2 a 5, semilla 0), y despues se ajusto sobre 2.522 filas de los cuatro folds. El entrenamiento de la cabeza se hizo sobre el dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`, que aporta las etiquetas de tipo de tumor. La receta esta documentada en `src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml`. No se reporta RLHF, DPO ni ajuste fino del codificador.

## Capacidades

- Clasificacion multiclase de imagenes medicas de cerebro en tres clases: meningioma, glioma y tumor pituitario.
- Inferencia por lotes: la salida `cls:logits` tiene forma `Tensor(B, C)` y admite un batch de imagenes de entrada.
- Salidas opcionales de probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`, int64).
- Carga de pesos desde el repositorio original de Hugging Face, con fidelidad verificada sobre un conjunto de prueba (tolerancias de atol/rtol documentadas).
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues ni procesamiento de audio.
- Capacidad de vision limitada a imagenes medicas del dominio de entrenamiento; no se documenta soporte generalista de vision.

## Casos de uso

- Investigacion en clasificacion de tumores cerebrales: el modelo sirve como linea base reproducible para comparar nuevos enfoques sobre el dataset Figshare, con metricas validadas por paciente.
- Filtrado y triaje de estudios en proyectos de investigacion clinica: clasificar imagenes cerebrales en las tres categorias para priorizar revision por especialistas en un contexto no diagnostico.
- Evaluacion de encoders medicos preentrenados: usar la cabeza lineal como sonda para medir la calidad de las representaciones de RAD-DINO en tareas de patologia concreta.
- Pipelines de analisis retrospectivo: procesar lotes de imagenes con la interfaz `images` y obtener logits y etiquetas para analisis estadistico agregado.
- Desarrollo de prototipos en la libreria `tysirai`: integracion directa con `tysirai.load("hf://tysirai/RAD-DINO-Figshare@v2")` para pruebas de concepto de clasificacion medica.
- Docencia y formacion: ejemplo de transferencia de aprendizaje congelando un encoder y anadiendo una cabeza simple, con metricas y receta publicadas.
- Auditoria de reproducibilidad: el modelo permite reproducir el fold 1 con balanced accuracy 0,900 y verificar la fidelidad numerica de las salidas frente a la version de referencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el fold 1 del protocolo `brain/figshare@v1`:

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,900 (intervalo del 95 %: 0,874 a 0,925, por paciente) |
| Accuracy | 0,897 |
| Macro F1 | 0,884 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser aplicables a un modelo de clasificacion de imagenes medicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB y el codificador se descarga del repositorio original de Microsoft, por lo que el consumo real depende del tamano de ese codificador, no verificado.
- GPU recomendadas: no disponible; al tratarse de un encoder de vision congelado y una cabeza logistica, cabe esperar que funcione en GPU de consumo, pero no hay datos confirmados.
- Encaje en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: libreria `tysirai` (requiere una version posterior a v0.1.6 para cargar la v2); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RAD-DINO-Figshare v2 | Clasificacion de tumores cerebrales (encoder congelado + cabeza lineal) | No aplica | MIT (pesos) / Apache-2.0 (codigo) | Hugging Face (tysirai) |
| RAD-DINO (Microsoft) | Encoder visual medico preentrenado | No aplica | No disponible en la informacion | Hugging Face (microsoft) |
| Modelos de clasificacion de tumores cerebrales sobre Figshare | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. El referente directo es RAD-DINO de Microsoft, del que este modelo reutiliza los pesos congelados y al que anade una cabeza lineal especifica para el dataset Figshare.

## Limitaciones y advertencias

- Uso exclusivamente en investigacion; no debe emplearse para diagnostico clinico ni como apoyo a decisiones medicas.
- El codificador esta congelado y la cabeza es una regresion logistica lineal: la capacidad de adaptacion a dominios distintos de Figshare es limitada.
- Riesgo de sesgo y de mala generalizacion fuera de la distribucion de imagenes de entrenamiento (Figshare-Brain-Tumor-Cls) y de los datasets de preentrenamiento.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: las metricas publicadas corresponden a un unico fold, con intervalo de confianza del 95 % entre 0,874 y 0,925 en balanced accuracy.
- Dependencia de la version de la libreria `tysirai`: la v2 requiere una release posterior a v0.1.6; versiones anteriores cargan la v1.
- La carga inicial descarga los pesos del codificador desde el repositorio original de Hugging Face, por lo que depende de su disponibilidad.
- Los datos de entrenamiento tienen licencias mixtas (CC-BY-4.0 de Figshare), lo que puede condicionar la redistribucion de derivados.
- No hay informacion sobre cuantizacion, latencia ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/RAD-DINO-Figshare
- Paper: Perez-Garcia et al., Exploring scalable medical image encoders beyond text supervision, Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Codigo original: https://huggingface.co/microsoft/rad-dino
- Pesos originales: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Dataset de entrenamiento de la cabeza: tysirai/Figshare-Brain-Tumor-Cls@v1
- Datasets de preentrenamiento citados: MIMIC-CXR, CheXpert, tysirai/NIH-ChestXray14-Cls, PadChest, BRAX
