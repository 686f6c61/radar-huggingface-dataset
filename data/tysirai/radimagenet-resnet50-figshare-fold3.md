# tysirai/RadImageNet-ResNet50-Figshare-fold3

## Resumen

tysirai/RadImageNet-ResNet50-Figshare-fold3 es un modelo de clasificacion multiclase de imagenes medicas publicado por TysirAi. Se construye como un "rebuild" reproducible sobre un encoder ResNet50 preentrenado con RadImageNet (Mei et al., 2022), congelado, al que se anade una cabeza lineal de regresion logistica (scikit-learn) para clasificar tres tipos de tumor cerebral: meningioma, glioma y tumor pituitario.

El modelo resuelve una tarea concreta de la verificacion fold 3 del protocolo brain/figshare-fold3@v1: la cabeza se entreno con las particiones fold1, fold2, fold4 y fold5 del dataset Figshare-Brain-Tumor-Cls y se evalua en la particion no vista (fold3). Es relevante por su caracter de artefacto reproducible y auditable: el pipeline de carga verifica el SHA-256 de los pesos del encoder descargado desde otro repositorio, y la model card documenta la receta de ajuste (C=0.1, estandarizacion absorbida en la cabeza, seleccion por balanced accuracy sobre 249 filas).

No es un modelo generativo ni un modelo de fundacion generalista: es un clasificador supervisado de imagenes, orientado a investigacion y no a uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet50 (encoder congelado) + cabeza lineal de regresion logistica (scikit-learn) sobre caracteristicas estandarizadas |
| Parametros totales | no disponible (no se indica en la ficha; el backbone es ResNet50) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen, sin texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin capacidades de lenguaje) |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: RadImageNet (bajo solicitud, condiciones no detalladas) y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (model.safetensors para el encoder, descargado en el primer uso; head.safetensors para la cabeza) |

## Arquitectura y entrenamiento

El backbone es una ResNet50 preentrenada con RadImageNet, conjunto de imagenes radiologicas abierto creado en el trabajo de Mei et al. (Radiology: Artificial Intelligence, 2022). Los pesos originales provienen del lanzamiento de PyTorch del repositorio BMEII-AI/RadImageNet (RadImageNet_pytorch/ResNet50.pt) y se sirven a traves de tysirai/RadImageNet-ResNet50@v1 a un commit fijado, con verificacion de SHA-256 en la carga. El encoder utilizado en este modelo no se ha modificado respecto de esa version.

Sobre las caracteristicas extraidas se entrena una cabeza lineal con regresion logistica de scikit-learn, con los parametros de estandarizacion absorbidos en la propia cabeza. La hiperparametra C=0.1 se eligio maximizando balanced accuracy sobre una validacion de 249 filas (10% de los pacientes de fold1, fold2, fold4 y fold5, semilla 0), y la cabeza final se ajusto con las 2492 filas disponibles de esas cuatro particiones. El fold3 se reservo integramente para evaluacion, de modo que este artefacto no debe puntuarse en ninguna otra particion. No se emplea RLHF, DPO ni aprendizaje por refuerzo: es un ajuste supervisado clasico con el encoder congelado.

## Capacidades

- Clasificacion multiclase de imagenes de resonancia magnetica cerebral en tres categorias: meningioma, glioma y tumor pituitario.
- Salida estructurada por lote: `cls:logits` (Tensor B x C), `cls:probs` (opcional) y `cls:label` (entero int64, opcional).
- Inferencia por lotes sobre imagenes (`images` como entrada).
- Integracion en Python mediante `tysirai.load("hf://tysirai/RadImageNet-ResNet50-Figshare-fold3@v1")`.
- Sin capacidades de texto, razonamiento, codigo, tool calling, agentes, vision generativa, audio ni multilingueismo: la ficha no declara ninguna.

## Casos de uso

- Validacion metodologica de transfer learning medico: servir como punto de referencia reproducible para comparar el rendimiento de un ResNet50 preentrenado en RadImageNet frente a alternativas preentrenadas en ImageNet en clasificacion de tumores cerebrales.
- Educacion e investigacion en clasificacion de imagenes medicas: emplear la cabeza lineal y las probabilidades de salida para ilustrar tecnicas de sondeo (probing) sobre caracteristicas congeladas de una red profunda.
- Audicion de pipelines de IA medica: comprobar la trazabilidad de pesos (SHA-256 y commits fijados) en un flujo de investigacion reproducible.
- Filtrado y priorizacion en conjuntos de datos de investigacion: procesar lotes de imagenes de Figshare-Brain-Tumor-Cls para separar muestras por tipo tumoral antes de una revision manual por un especialista.
- Comparativa de particiones de validacion cruzada: junto con la version de fold 1 (tysirai/RadImageNet-ResNet50-Figshare), permite analizar la variabilidad entre particiones evaluando cada artefacto exclusivamente en su fold reservado.
- Punto de partida para nuevos ajustes: usar el encoder congelado como extractor de caracteristicas y sustituir la cabeza por otra tarea de clasificacion sobre imagenes radiologicas propias.

## Benchmarks y rendimiento

Metricas declaradas por el autor en la particion fold3 (protocolo brain/figshare-fold3@v1):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,889 (intervalo del 95%: 0,863 a 0,914, remuestreando cortes; el autor advierte que un intervalo que remuestree pacientes completos seria mas ancho) |
| Accuracy | 0,893 |
| Macro F1 | 0,885 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. No hay datos de MMLU, HumanEval ni GSM8K, por tratarse de un clasificador de imagenes y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; no se indica el tamano del checkpoint. Para una ResNet50 estandar en fp32 se puede estimar en el orden de 100-200 MB de pesos, pero la ficha no lo confirma.
- GPU recomendadas: no disponible. Al ser un clasificador CNN de tamano moderado, cabria en cualquier GPU consumer, pero el autor no lo especifica.
- Cabeza lineal: regresion logistica de scikit-learn, ejecutable en CPU.
- Opciones de despliegue: la unica via documentada es la libreria TysirAI (version 0.1.7 o superior); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota: la primera carga descarga los pesos del encoder desde https://huggingface.co/tysirai/RadImageNet-ResNet50 a un commit fijado, por lo que se requiere conexion de red y espacio en disco local.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/RadImageNet-ResNet50-Figshare-fold3 | Clasificacion de tumores cerebrales (fold3) | ResNet50 congelada + regresion logistica | MIT | Hugging Face (pesos con descarga diferida) |
| tysirai/RadImageNet-ResNet50-Figshare | Clasificacion de tumores cerebrales (fold1) | Igual, entrenada con otros folds | MIT | Hugging Face |
| ResNet50 preentrenada en RadImageNet (BMEII-AI) | Clasificacion de imagenes radiologicas | ResNet50 | No disponible en la ficha | GitHub / descarga PyTorch |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica explicitamente "research use only; not for diagnosis". No debe usarse en decision clinica.
- No evaluar en otra particion distinta de fold3: la cabeza se entreno con fold1, fold2, fold4 y fold5, por lo que cualquier metrica sobre esas particiones estaria sesgada.
- El intervalos de confianza de las metricas puede estar subestimado si se remuestrean cortes en lugar de pacientes, segun advierte el propio autor.
- Sesgos: no se documentan analisis de sesgo ni composicion demografica de los datos; los datos de RadImageNet no detallan terminos en el repositorio.
- Riesgo de alucinacion: no aplica como tal al ser un clasificador, pero existe riesgo de falsos positivos y falsos negativos en la clasificacion de tumores.
- Restricciones de licencia: pesos y codigo bajo MIT, pero el uso de RadImageNet esta sujeto a solicitud y condiciones no detalladas; Figshare bajo CC-BY-4.0.
- Dependencia de version: requiere TysirAI v0.1.7 o posterior.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia externa de uso o validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare-fold3
- Encoder: https://huggingface.co/tysirai/RadImageNet-ResNet50
- Version de fold 1: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare
- Dataset de ajuste: https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls
- Paper: Mei et al., "RadImageNet: An Open Radiologic Deep Learning Research Dataset for Effective Transfer Learning", Radiology: Artificial Intelligence 4(5): e210315, 2022, https://doi.org/10.1148/ryai.210315
- Codigo original: https://github.com/BMEII-AI/RadImageNet
- Pesos originales: https://github.com/BMEII-AI/RadImageNet (RadImageNet_pytorch/ResNet50.pt)
