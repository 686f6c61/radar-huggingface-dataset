# tysirai/RadImageNet-ResNet50-Figshare

## Resumen

RadImageNet-ResNet50-Figshare v2 es un clasificador de imagenes medicas de tipo multiclase publicado por TysirAI en Hugging Face. Se trata de un encoder ResNet50 preentrenado en RadImageNet (23.567.299 parametros) al que se ha congelado y sobre el que se ha ajustado una cabeza lineal de regresion logistica para clasificar tres tipos de tumor cerebral: meningioma, glioma y tumor pituitario.

El modelo sigue un enfoque clasico de transferencia de aprendizaje: el encoder aporta caracteristicas visuales radiologicas preentrenadas y la cabeza lineal (derivada de scikit-learn) realiza la clasificacion final. El modelo se sirve a traves de la libreria tysirai con una interfaz de imagen a tensor (`cls:logits`, `cls:probs`, `cls:label`), lo que facilita su integracion en pipelines de clasificacion.

Su relevancia es acotada y de investigacion: se publica con licencia MIT y esta destinado exclusivamente a uso en investigacion, no para diagnostico clinico. El propio autor documenta un ejemplo de inferencia con resultado incorrecto (clasifica un meningioma como tumor pituitario con 0,969 de probabilidad), lo que subraya las limitaciones del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (encoder congelado) + cabeza lineal de regresion logistica (scikit-learn) |
| Parametros totales | 23.567.299 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repositorio) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | MIT (codigo y pesos) |
| Formato de pesos | safetensors; entrada/salida en tensores PyTorch |

## Arquitectura y entrenamiento

El modelo parte del encoder `tysirai/RadImageNet-ResNet50@v1`, una ResNet50 preentrenada sobre el dataset RadImageNet segun el trabajo de Mei et al. (2022). Sobre ese encoder congelado se ajusta una cabeza de clasificacion consistente en una regresion logistica sobre caracteristicas estandarizadas extraidas del vector `enc:features`; la estandarizacion queda integrada en la propia cabeza.

El ajuste se realizo mediante la receta `probe/1` de TysirAI sobre el dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`, empleando las particiones fold2, fold3, fold4 y fold5 (2.522 filas en total). La regularizacion C se selecciono entre {1e-05, 0.0001, 0.001, 0.01, 0.1, 1, 10} mediante balanced accuracy sobre un 10 % de retencion agrupada por paciente (269 filas, balanced accuracy 0,8655), fijando finalmente C = 0,01. El ajuste se ejecuto en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130, Python 3.12.16, semilla 0, batch size 32 y max_iter 1000. No se aplico RLHF ni tecnicas de alineacion, pues no procede en un clasificador de vision.

## Capacidades

- Clasificacion multiclase de imagenes radiologicas cerebrales en tres categorias: meningioma, glioma y tumor pituitario.
- Extraccion de caracteristicas visuales mediante el encoder ResNet50 (`enc:features`).
- Salida de logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`).
- No soporta tool calling, function calling ni agentes.
- No es un modelo multimodal: no procesa texto, audio ni otro tipo de entrada que no sea imagen.
- Sin capacidades multilingues ni modo de razonamiento textual (etiquetas think no aplicables).
- Admite inferencia en CPU segun el ejemplo de la model card (tysirai 0.1.8).

## Casos de uso

- Investigacion academica en clasificacion de tumores cerebrales: el modelo puede actuar como linea base reproducible para comparar con otras arquitecturas o tecnicas de aumento de datos, usando la metrica balanced accuracy del protocolo brain/figshare@v1.
- Prototipado rapido de pipelines de triage radiologico: dado que la cabeza lineal se ajusta sobre un encoder congelado, permite validar hipotesis de separabilidad de clases antes de invertir en un entrenamiento completo.
- Benchmarking de datasets de neuroimagen: el modelo sirve para evaluar si un nuevo conjunto de imagenes comparte distribucion con Figshare-Brain-Tumor-Cls; una caida de balanced accuracy indicaria desviacion.
- Docencia en aprendizaje por transferencia: su naturaleza de linear probe sobre ResNet50 lo convierte en un caso didactico claro para explicar el ajuste de cabezas lineales, la eleccion de C y la validacion agrupada por paciente.
- Generacion de etiquetas preliminares para curacion de datos: en un pipeline interno de investigacion, las probabilidades del modelo pueden priorizar casos ambiguos para revision manual.
- Validacion de infraestructura de inferencia: con 23,5 M de parametros y pesos safetensors ligeros, sirve para probar despliegues de servidores de modelos en entornos medicos sin recursos elevados.
- No debe emplearse en diagnostico clinico ni en decisiones terapeuticas, conforme a la propia declaracion del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks externos en la informacion disponible. Los unicos datos de evaluacion proceden de la model card del autor, correspondientes al fold 1 del protocolo brain/figshare@v1:

| Conjunto | Balanced accuracy | Accuracy | Macro F1 |
|---|---|---|---|
| Fold 1 (protocolo brain/figshare@v1) | 0,896 (IC 95 % 0,869-0,922, reescribiendo cortes) | 0,897 | 0,884 |

Nota: el intervalo de confianza se calcula reescribiendo cortes individuales; el autor advierte que un reescribido por paciente completo producira un intervalo mas ancho. No se proporcionan resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 0,1-0,5 GB con los pesos safetensors del repositorio (0,1 GB de tamano total) para batch pequeno; no se dispone de cifras oficiales de VRAM pico.
- GPU recomendadas: NVIDIA L4 (utilizada por el autor en el ajuste); por el tamano del modelo, cualquier GPU con 2 GB o mas es probablemente suficiente.
- Cabe en GPUs de consumo: si, dada la reducida huella del modelo (ResNet50 + cabeza lineal); se desaconsejan cifras exactas sin mediciones oficiales.
- Opciones de despliegue: la libreria tysirai (ejemplo oficial en CPU con tysirai 0.1.8); el encoder, al estar en formato PyTorch/safetensors, es potencialmente convertible a otros runners, aunque no hay documentacion oficial al respecto.
- Latencia y throughput: no disponibles; el autor solo documenta una ejecucion de ejemplo en CPU sin mediciones de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/RadImageNet-ResNet50-Figshare v2 | 23.567.299 | Clasificacion de tumores cerebrales (3 clases) | MIT | Hugging Face (tysirai) |
| Encoder base tysirai/RadImageNet-ResNet50@v1 | no disponible | Extraccion de caracteristicas radiologicas | no disponible | Hugging Face (tysirai) |
| ResNet50 original (RadImageNet, Mei et al.) | ~25,5 M (ResNet50 estandar) | Pretrenamiento radiologico, sin cabeza de clasificacion | no disponible en la informacion | GitHub BMEII-AI/RadImageNet |

No se dispone de datos de rendimiento de los modelos comparables dentro de la informacion proporcionada, por lo que la comparativa se limita a parametros, dominio y licencia.

## Limitaciones y advertencias

- Uso en investigacion exclusivamente: el autor declara explicitamente "research use only; not for diagnosis".
- Evidencia directa de fallo: en el ejemplo oficial de la model card, una imagen de meningioma se clasifica como tumor pituitario con probabilidad 0,9693; el autor lo reconoce como salida incorrecta.
- Sin segmentacion por paciente en la evaluacion publicada del fold 1: el intervalo de confianza se calculo reescribiendo cortes, no pacientes, por lo que el rendimiento real en cohortes independientes puede ser inferior.
- Dataset de entrenamiento restringido: RadImageNet requiere solicitud de acceso y sus terminos no se detallan en el repositorio; Figshare Brain Tumor Cls tiene licencia CC-BY-4.0. La trazabilidad completa de datos no es homogenea.
- Ajuste de la cabeza lineal sobre caracteristicas congeladas: no hay fine-tuning del encoder, lo que limita la adaptacion a dominios muy distintos al de entrenamiento (otras modalidades, otros equipos, otros protocolos).
- Solo tres clases diagnosticas: no cubre la mayoria de patologias neuro radiologicas ni grados tumorales.
- No apto para uso comercial sin revision adicional de la licencia de los datos de entrenamiento, aunque los pesos se publican como MIT.
- La receta de ajuste no registro un commit que contenga el codigo exacto, segun la propia model card, lo que afecta a la reproducibilidad estricta.
- Sesgos: no se han documentado analisis de sesgo por sexo, edad, etnia o tipo de escaner; la ausencia de estos analisis supone un riesgo en aplicaciones clinicas.

## Enlaces

- [Hugging Face: tysirai/RadImageNet-ResNet50-Figshare](https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare)
- [Paper RadImageNet (Mei et al., 2022)](https://doi.org/10.1148/ryai.210315)
- [Codigo original RadImageNet](https://github.com/BMEII-AI/RadImageNet)
- [Ejemplos tysirai](https://github.com/tysirai/examples/blob/samples-v1/samples/README.md)
- [Receta de ajuste](https://github.com/tysirai/tysirai/blob/d19ee87af2abf8545f414125070fe5cd4b8cfd78/src/tysirai/packs/brain/recipes/radimagenet-resnet50-figshare-v1.yaml)
- [Imagen de ejemplo: meningioma.jpg](https://raw.githubusercontent.com/tysirai/examples/samples-v1/samples/brain/meningioma.jpg)
