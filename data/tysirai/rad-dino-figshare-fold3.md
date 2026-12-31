# tysirai/RAD-DINO-Figshare-fold3

## Resumen

RAD-DINO-Figshare-fold3 es un clasificador de imagenes medicas de tres clases (meningioma, glioma y tumor pituitario) publicado por TysirAI bajo el identificador `tysirai/RAD-DINO-Figshare-fold3`. No es un modelo entrenado de extremo a extremo, sino un probe lineal (regresion logistica de scikit-learn) ajustado sobre las representaciones congeladas del encoder RAD-DINO de Microsoft, originalmente descrito en Perez-Garcia et al. (Nature Machine Intelligence, 2025). El repositorio exponen un pipeline de clasificacion de imagenes multiclase con salidas `cls:logits`, `cls:probs` y `cls:label`.

El modelo forma parte de una validacion cruzada de cinco folds sobre el conjunto de datos Figshare Brain Tumor (2.492 filas en los cuatro folds de entrenamiento). Este checkpoint corresponde al fold 3, entrenado con los folds 1, 2, 4 y 5 y evaluado sobre el fold 3, donde alcanza una balanced accuracy de 0,853 (intervalo del 95 %: 0,823 a 0,883), una accuracy de 0,860 y un macro F1 de 0,850. Es relevante como ejemplo reproducible de como adaptar un encoder medico preentrenado de gran escala a una tarea concreta de clasificacion con muy poco coste computacional y sin reentrenar el backbone.

El repositorio no contiene los pesos del encoder: en la primera carga se descargan desde `microsoft/rad-dino` en un commit fijado, se verifica su SHA-256 y se combinan con `head.safetensors`, que contiene unicamente la cabeza lineal. Esta pensado para uso exclusivamente de investigacion, no para diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT (RAD-DINO de Microsoft, congelado) + cabeza lineal de regresion logistica multiclase (scikit-learn) |
| Parametros totales | No disponible (los parametros del encoder RAD-DINO no se detallan en la informacion proporcionada; la cabeza es una regresion logistica de 3 clases) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; la resolucion de imagen no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificacion de imagenes; idiomas no disponibles) |
| Licencia | MIT para los pesos; Apache-2.0 para el codigo; datos de entrenamiento con licencias mixtas (CC-BY-4.0 para Figshare) |
| Formato de pesos | `head.safetensors` (cabeza lineal); el encoder se descarga en `model.safetensors` desde `microsoft/rad-dino` |

## Arquitectura y entrenamiento

La arquitectura es un clasificador de dos etapas. La primera es el encoder RAD-DINO de Microsoft, un ViT preentrenado con supervision no textual sobre grandes volumenes de radiografias de torax y otros datos medicos (MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest y BRAX), que se mantiene completamente congelado durante el ajuste. La segunda etapa extrae la caracteristica `enc:features` y la pasa por una regresion logistica estandarizada de 3 clases, con la estandarizacion absorbida dentro de la cabeza.

El ajuste se realiza con la receta `probe/1` del repositorio `tysirai/tysirai`, sobre el conjunto `tysirai/Figshare-Brain-Tumor-Cls@v1` (folds 1, 2, 4 y 5; 2.492 filas). El hiperparametro de regularizacion C se selecciona entre `1e-05, 0.0001, 0.001, 0.01, 0.1, 1, 10` maximizando balanced accuracy sobre un 10 % de las filas de entrenamiento agrupadas por paciente (249 filas), con semilla 0; el valor elegido es C = 0,1, con balanced accuracy de 0,9204 en esa muestra de seleccion. El ajuste final se hace con `max_iter = 1000`. El entrenamiento se ejecuto en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No se emplea RLHF, DPO ni tecnicas de ajuste fino del encoder.

## Capacidades

- Clasificacion de imagenes medicas en tres clases: meningioma, glioma y tumor pituitario.
- Extraccion de caracteristicas visuales de dominio medico mediante el encoder RAD-DINO congelado.
- Devuelve logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`) por imagen.
- Procesamiento por lotes (`Tensor(B, C)`) segun la interfaz declarada.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.
- Integracion con la libreria `tysirai` (version 0.1.7 o superior) para carga desde `hf://`.

## Casos de uso

- Triaje de investigacion en neurooncologia: clasificar resonancias craneales de un conjunto de estudio en las tres categorias tumorales para priorizar la revision por un radiologo, aprovechando la balanced accuracy de 0,853 en el fold de evaluacion.
- Validacion de pipelines de clasificacion medica: usar el modelo como referencia reproducible en pruebas de integracion de sistemas de imagen medica, ya que la cabeza y el encoder tienen verificacion SHA-256 y umbrales de fidelidad declarados.
- Benchmarking de encoders medicos: comparar las representaciones de RAD-DINO frente a otros encoders (por ejemplo, DINOv2 o BiomedCLIP) entrenando probes lineales equivalentes sobre el mismo conjunto Figshare.
- Docencia y formacion en aprendizaje por transferencia: ilustrar el paradigma de linear probing con un encoder congelado, con una receta y unos hiperparametros completamente documentados y reproducibles.
- Filtrado previo en estudios retrospectivos: descartar imagenes sin tumor o categorizarlas de forma preliminar en grandes cohortes de investigacion antes de un analisis manual costoso.
- Control de calidad de conjuntos de datos: detectar posibles etiquetas erroneas en el conjunto Figshare comparando la prediccion del probe con la etiqueta original en el fold 3.
- Prototipado rapido en entornos con recursos limitados: al congelar el encoder, el ajuste de la cabeza es una regresion logistica que se entrena en una GPU L4 en minutos, lo que permite iterar sobre nuevas clases o subconjuntos con coste minimo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Balanced accuracy | 0,853 (IC 95 %: 0,823–0,883) | Fold 3 (protocolo `brain/figshare-fold3@v1`) |
| Accuracy | 0,860 | Fold 3 |
| Macro F1 | 0,850 | Fold 3 |
| Balanced accuracy en seleccion de C | 0,9204 | 249 filas del 10 % de los folds de entrenamiento |

El intervalo de confianza del 0,853 se obtiene remuestreando cortes (slices); la propia model card advierte de que un comite que remuestree pacientes completos obtendra un intervalo mas ancho. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento del probe se realizo en una NVIDIA L4, lo que sugiere que la inferencia del encoder RAD-DINO cabe en GPU de gama profesional con holgura.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento), A100, H100 o RTX 4090 para cargas por lotes; el encoder ViT de RAD-DINO es manejable en GPUs de consumo de gama alta.
- Cabe en GPU de consumo: previsiblemente si en RTX 3090, RTX 4090 o similares con al menos 24 GB de VRAM, aunque el dato exacto de VRAM no esta publicado.
- Opciones de despliegue: libreria `tysirai` (v0.1.7 o superior) mediante `tysirai.load("hf://tysirai/RAD-DINO-Figshare-fold3@v1")`; tambien es posible cargar el encoder RAD-DINO desde `microsoft/rad-dino` y aplicar la cabeza `head.safetensors` con PyTorch y scikit-learn. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/RAD-DINO-Figshare-fold3 | Probe lineal sobre RAD-DINO | 3 (meningioma, glioma, pituitario) | No disponible | Balanced accuracy 0,853 (fold 3) | MIT (pesos), Apache-2.0 (codigo) | Hugging Face |
| tysirai/RAD-DINO-Figshare | Probe lineal sobre RAD-DINO (fold 1) | 3 | No disponible | No disponible en la informacion proporcionada | MIT | Hugging Face |
| microsoft/rad-dino | Encoder ViT medico | Sin cabeza de clasificacion | No disponible | No disponible en la informacion proporcionada | No especificada en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tipo de modelo, numero de clases y licencia.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en decision clinica.
- Riesgo de sobreajuste al fold: este checkpoint se entreno con los folds 1, 2, 4 y 5 y solo debe evaluarse en el fold 3; puntuarlo en otro fold produce resultados invalidos porque fue entrenado con esos datos.
- El intervalo de confianza de la balanced accuracy (0,823–0,883) se calcula remuestreando cortes, no pacientes; en una validacion por paciente el intervalo seria mas ancho y la metrica probablemente menor.
- Sesgos conocidos: no se documentan sesgos especificos, pero los datos de preentrenamiento (MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest, BRAX) proceden de poblaciones y equipos concretos, lo que puede limitar la generalizacion a otras distribuciones.
- Limitaciones de contexto o idioma: no aplica idioma; no se especifica la resolucion de imagen soportada ni el preprocesado esperado.
- Restricciones de licencia: los pesos son MIT y el codigo Apache-2.0, pero los datos de entrenamiento tienen licencias mixtas (CC-BY-4.0 para Figshare), lo que puede condicionar el uso comercial derivado de los datos.
- Dependencia externa: el repositorio no contiene los pesos del encoder; la primera carga descarga `model.safetensors` desde `microsoft/rad-dino` en un commit fijado y verifica su SHA-256, por lo que se requiere conectividad y confianza en ese origen.
- Requiere TysirAI v0.1.7 o superior; versiones anteriores no son compatibles.
- Los umbrales de fidelidad declarados (`cls:probs` atol 0,0001; `cls:logits` atol 0,001; `cls:label` atol 0) implican que pequenas diferencias numericas entre implementaciones pueden alterar la etiqueta predicha en casos limite.
- La receta de ajuste no registro un commit que contenga su codigo, lo que reduce la reproducibilidad exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/RAD-DINO-Figshare-fold3
- Encoder original RAD-DINO: https://huggingface.co/microsoft/rad-dino
- Pesos del encoder (commit fijado): https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Paper: Perez-Garcia et al., Exploring scalable medical image encoders beyond text supervision, Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml
- Ejemplo de uso: https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- Licencias del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
