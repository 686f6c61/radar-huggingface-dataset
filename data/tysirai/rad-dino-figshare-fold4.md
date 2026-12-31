# tysirai/RAD-DINO-Figshare-fold4

## Resumen

RAD-DINO-Figshare-fold4 es un clasificador multiclase de imagenes medicas publicado por el usuario tysirai en Hugging Face, orientado a la clasificacion de tumores cerebrales en tres clases (meningioma, glioma y tumor pituitario). No es un modelo entrenado desde cero: se trata de una sonda lineal (regresion logistica) ajustada sobre caracteristicas extraidas por el encoder RAD-DINO de Microsoft, que se mantiene congelado. El modelo forma parte de una validacion cruzada de cinco folds y esta pensado para evaluarse exclusivamente en el fold 4.

El valor practico de esta ficha radica en que ejemplifica un patron muy extendido en IA medica open source: reutilizar un encoder de imagenes radiologicas preentrenado a gran escala (RAD-DINO, publicado en Nature Machine Intelligence en 2025) y adaptarlo a una tarea concreta con muy poco coste computacional mediante un probe lineal. El repositorio no contiene los pesos del encoder, que se descargan de forma verificada desde el repositorio original de Microsoft en la primera carga.

El modelo reporta una balanced accuracy de 0,890 (intervalo del 95 %: 0,860-0,918), una accuracy de 0,919 y un macro F1 de 0,899 sobre el fold 4, con 2.436 filas de entrenamiento procedentes de los folds 1, 2, 3 y 5. Su licencia es MIT para los pesos, Apache-2.0 para el codigo y mixta para los datos de entrenamiento (CC-BY-4.0 para Figshare). Es de uso exclusivamente investigador y no esta destinado a diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de imagenes RAD-DINO (congelado) + cabeza lineal de regresion logistica multiclase (3 clases) |
| Parametros totales | No disponible (los pesos del encoder no residen en el repositorio; la cabeza lineal es de dimension reducida, sin cifra publicada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de clasificacion de imagenes, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | MIT (pesos), Apache-2.0 (codigo), mixta para datos de entrenamiento (CC-BY-4.0 para Figshare) |
| Formato de pesos | safetensors (`head.safetensors` en el repositorio; `model.safetensors` generado en la primera carga a partir del encoder RAD-DINO) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de vision RAD-DINO congelado (extraido del repositorio `microsoft/rad-dino`, commit fijado `110cbc18d5133582e320b43d53bf5c44e410c936`, con verificacion SHA-256 en la primera carga) y una cabeza lineal de regresion logistica multiclase implementada con scikit-learn sobre caracteristicas estandarizadas. La estandarizacion se integra dentro de la cabeza. La salida del modelo son logits, probabilidades y etiqueta predicha para tres clases: meningioma, glioma y tumor pituitario.

El entrenamiento sigue la receta `probe/1` definida en el repositorio de TysirAI (`src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml`). Se usaron 2.436 filas procedentes de los splits fold1, fold2, fold3 y fold5 del dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`. La regularizacion C se selecciono entre {1e-05, 0.0001, 0.001, 0.01, 0.1, 1, 10} evaluando balanced accuracy sobre un 10 % de las filas de entrenamiento agrupadas por paciente (244 filas, balanced accuracy 0.9270), con semilla 0, resultando C = 0.001. El ajuste final se hizo sobre todas las 2.436 filas de los cuatro folds. El hardware de entrenamiento fue una NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No se documenta RLHF, DPO ni tecnicas de ajuste por preferencias: al ser un probe lineal sobre caracteristicas congeladas, el procedimiento es puramente supervisado y deterministico dado el seed.

El encoder RAD-DINO subyacente fue preentrenado por Microsoft sobre un corpus radiologico que incluye MIMIC-CXR, CheXpert, NIH ChestXray14 (via `tysirai/NIH-ChestXray14-Cls`), PadChest y BRAX. La publicacion asociada es Perez-Garcia et al., "Exploring scalable medical image encoders beyond text supervision", Nature Machine Intelligence, 2025.

## Capacidades

- Clasificacion de imagenes medicas en tres clases de tumor cerebral: meningioma, glioma y tumor pituitario.
- Extraccion de caracteristicas de imagen mediante el encoder RAD-DINO (accesible como salida intermedia `enc:features` en la receta de entrenamiento).
- Salida estructurada con logits (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, opcional).
- Inferencia por lotes: la interfaz admite tensores `(B, 3, H, W)` de imagen RGB.
- Verificacion de integridad de pesos: descarga del encoder con SHA-256 comprobado en la primera carga.
- Conjunto de fidelidad definido con tolerancias explicitas: `cls:probs` atol 0.0001 / rtol 0; `cls:logits` atol 0.001 / rtol 0; `cls:label` atol 0 / rtol 0.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision generalista ni procesamiento de audio o lenguaje natural.

## Casos de uso

- Investigacion en clasificacion de tumores cerebrales: el modelo sirve como linea base reproducible para comparar tecnicas de clasificacion en el dataset Figshare Brain Tumor, con metricas reportadas sobre un fold concreto (fold 4) y tolerancias de fidelidad documentadas.
- Prototipado rapido de pipelines de imagen medica: al ser un probe lineal sobre un encoder congelado, se puede integrar en notebooks o scripts de investigacion para validar la calidad de las caracteristicas de RAD-DINO en tareas de clasificacion tumoral sin reentrenar el encoder.
- Evaluacion de encoders medicos preentrenados: el modelo permite medir de forma aislada la utilidad de RAD-DINO como extractor de caracteristicas en imagenes de resonancia magnetica cerebral, comparando con otros encoders o con probes alternativos.
- Educacion y docencia en IA medica: sirve como ejemplo didactico de ajuste por sonda lineal sobre un encoder congelado, mostrando la receta completa (seleccion de C, agrupacion por paciente, validacion cruzada) y los resultados obtenidos.
- Auditoria de reproducibilidad: el repositorio documenta version exacta del encoder (commit fijado y SHA-256), receta YAML, hiperparametros y hardware, lo que permite reproducir el ajuste y verificar la fidelidad de la inferencia.
- Benchmarking interno de conjuntos de datos: al estar ligado a un split concreto (fold 4), puede usarse como referencia en comparaciones controladas de tecnicas de clasificacion sobre el mismo conjunto de datos, siempre respetando la advertencia de no evaluar en folds distintos del de test.

## Benchmarks y rendimiento

El unico resultado publicado en la informacion disponible es el del fold 4:

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,890 (intervalo del 95 %: 0,860 - 0,918, remuestreando por cortes; un tablero que remuestrea por paciente daria un intervalo mas ancho) |
| Accuracy | 0,919 |
| Macro F1 | 0,899 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El encoder RAD-DINO debe cargarse en memoria junto con la cabeza lineal; el ajuste se realizo en una NVIDIA L4.
- GPU recomendadas: NVIDIA L4 (hardware documentado en el entrenamiento); no se detallan otras GPU recomendadas.
- Cabe en GPU de consumo: no hay datos explicitos en la model card. Al requerir la carga del encoder RAD-DINO (modelo de vision de tamano medio), no se garantiza su viabilidad en GPU integradas o de gama baja sin datos adicionales.
- Opciones de despliegue: la unica interfaz documentada es la libreria `tysirai` (version 0.1.7 o superior), que descarga el encoder desde Hugging Face en la primera carga y genera `model.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable al tratarse de un modelo de vision.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Requisito de red: la primera carga requiere conexion a internet para descargar los pesos del encoder desde `microsoft/rad-dino` en un commit fijado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/RAD-DINO-Figshare-fold4 | Probe lineal sobre RAD-DINO (3 clases) | No disponible (encoder + cabeza lineal) | No aplica | Balanced accuracy 0,890; accuracy 0,919; macro F1 0,899 (fold 4) | MIT (pesos), Apache-2.0 (codigo) | Hugging Face (repo oficial) |
| microsoft/rad-dino | Encoder de vision radiologica | No disponible en la informacion | No aplica | No disponible | No disponible en la informacion | Hugging Face |
| tysirai/RAD-DINO-Figshare (fold 1) | Probe lineal sobre RAD-DINO (3 clases) | No disponible | No aplica | No disponible | MIT (pesos), Apache-2.0 (codigo) | Hugging Face |

La comparativa solo puede establecerse frente a los modelos citados por el propio autor. No se dispone de informacion sobre otros clasificadores de tumores cerebrales con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en contextos clinicos ni como apoyo diagnostico real.
- Evaluacion restringida a un fold: el modelo fue entrenado sobre los folds 1, 2, 3 y 5, por lo que su evaluacion solo es valida en el fold 4. No debe puntuarse en otros folds porque se entrenó con ellos.
- Intervalo de confianza optimista: el intervalo reportado (0,860-0,918) se obtiene remuestreando cortes individuales; un tablero que remuestree por paciente producira un intervalo mas ancho, por lo que la incertidumbre real sobre nuevos pacientes es mayor.
- La licencia de los datos de entrenamiento es mixta: los pesos del modelo se liberan bajo MIT, pero los datos Figshare estan bajo CC-BY-4.0 y el resto de fuentes (MIMIC-CXR, CheXpert, NIH ChestXray14, PadChest, BRAX) tienen condiciones propias. El uso comercial de los pesos puede quedar limitado por las licencias de los datos subyacentes.
- Dependencia de un repositorio externo: los pesos del encoder no se incluyen en el repositorio y se descargan en la primera carga desde Hugging Face en un commit fijado; si ese commit desaparece o se modifica, el modelo no puede cargarse.
- Requiere TysirAI v0.1.7 o superior, lo que limita la portabilidad a otros frameworks (PyTorch puro, ONNX, etc.) sin trabajo adicional.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero, al entrenarse sobre datasets radiologicos heterogeneos, el modelo hereda los sesgos de dichos conjuntos (distribuciones por edad, sexo, equipamiento o geografia) que no se analizan en la model card.
- Riesgo de alucinacion: no aplica como tal al ser un clasificador sin generacion de texto; sin embargo, la clasificacion erronea sobre casos fuera de la distribucion de entrenamiento es posible y no se cuantifica.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- No se documenta el numero de parametros del encoder ni la VRAM necesaria, lo que dificulta planificar despliegues.
- La model card advierte de que el ejemplo de codigo incluido es software, no un diagnostico.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/RAD-DINO-Figshare-fold4
- Encoder original RAD-DINO (microsoft): https://huggingface.co/microsoft/rad-dino
- Pesos del encoder en commit fijado: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Paper de RAD-DINO: Perez-Garcia et al., "Exploring scalable medical image encoders beyond text supervision", Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Repositorio de TysirAI: https://github.com/tysirai/tysirai
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml
- Ejemplos de uso: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo (meningioma): https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
