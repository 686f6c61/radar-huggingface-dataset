# tysirai/MedSigLIP-448-Figshare-fold4

## Resumen

MedSigLIP-448-Figshare-fold4 es un clasificador multiclase de imagenes medicas publicado por tysirai en Hugging Face. No es un modelo entrenado desde cero: reutiliza el codificador MedSigLIP-448 de Google (procedente del informe tecnico MedGemma, arXiv:2507.05201) congelado, y anade una cabeza lineal de regresion logistica para clasificar tipos de tumor cerebral (meningioma, glioma y tumor pituitario) sobre datos de Figshare.

La relevancia practica del artefacto esta en su naturaleza reproducible y trazable: el repositorio solo aloja la cabeza lineal, mientras que los pesos del codificador se cargan desde `google/medsiglip-448` en un commit fijado con verificacion SHA-256 (grafo de pesos externos). Ademas, se documenta el protocolo de validacion cruzada en cinco particiones, el metodo de seleccion de hiperparametros y las metricas exactas obtenidas.

Este repositorio concreto corresponde al pliegue 4 (*fold 4*) de dicha validacion cruzada y debe evaluarse unicamente sobre ese pliegue, ya que durante el entrenamiento vio los datos de los otros cuatro. La licencia de los pesos es la de *Health AI Developer Foundations terms of use*, con uso restringido a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de vision-lenguaje MedSigLIP-448 (congelado) mas cabeza lineal de regresion logistica multiclase |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 448) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Pesos: Health AI Developer Foundations terms of use; codigo: Apache-2.0 (transformers); datos de entrenamiento: CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (cabecera lineal en el repo; codificador cargado desde google/medsiglip-448 en commit 9cea28a1a1195f665105faa6e8544c112fd960a4) |

## Arquitectura y entrenamiento

El modelo combina un codificador MedSigLIP-448 (arquitectura SigLIP con resolucion de imagen de 448 pixeles, procedente de Google) que permanece congelado, con una cabeza de clasificacion supervisada. La cabeza es una regresion logistica de scikit-learn aplicada sobre caracteristicas estandarizadas, con la estandarizacion incorporada dentro de la propia cabeza y el hiperparametro C = 0,1, elegido por exactitud balanceada sobre 244 filas (10 % de los pacientes de los pliegues 1, 2, 3 y 5, semilla 0). El ajuste final se realizo sobre todas las 2436 filas de esos cuatro pliegues. El modelo expone logits, probabilidades y etiqueta predicha (`cls:logits`, `cls:probs`, `cls:label`).

Los datos de entrenamiento de la cabeza proceden de `tysirai/Figshare-Brain-Tumor-Cls@v1` (pliegues 1, 2, 3 y 5), mientras que el preentrenamiento del codificador utilizo los pares imagen-texto medicos desidentificados y pares imagen-texto naturales descritos en la documentacion de MedSigLIP. El protocolo se enmarca en una validacion cruzada de cinco sondas (*probes*), cada una entrenada sin el pliegue sobre el que se evalua; este repositorio es la sonda del pliegue 4. La infraestructura de ejecucion (libreria `tysirai`) presenta una interfaz declarativa con entradas y salidas tipadas.

## Capacidades

- Clasificacion multiclase de imagenes medicas en tres categorias de tumor cerebral: meningioma, glioma y tumor pituitario.
- Generacion de logits, probabilidades por clase y etiqueta predicha (salidas opcionales `cls:probs` y `cls:label`).
- Extraccion de caracteristicas visuales medianes el codificador MedSigLIP-448, reutilizable como *backbone* congelado.
- Inferencia por lotes: las salidas tienen forma `Tensor(B, C)` para logits y `Tensor(B)` para etiquetas, indicando soporte de batching.
- Verificacion de integridad de pesos externos mediante SHA-256 y fijacion de commit.
- No consta soporte de tool calling, agentes, razonamiento multi-paso, ni capacidades de audio o texto generativo.

## Casos de uso

- Clasificacion de resonancias magneticas cerebrales en investigacion: el modelo asigna una de las tres categorias tumorales a cada corte de imagen, con exactitud balanceada documentada de 0,946 en el pliegue de evaluacion.
- Evaluacion reproducible de metodologias de *probing* lineal: el repositorio documenta hiperparametros, semillas y particiones, lo que permite replicar o comparar cabezas ligeras sobre caracteristicas de MedSigLIP.
- Estudio de transferencia congelada en imagen medica: al mantener fijo el codificador y entrenar solo una regresion logistica, sirve para medir la calidad representacional de MedSigLIP sin coste de ajuste fino.
- Conjunto de validacion para pipelines de clasificacion: el reparto por pliegues y la separacion por pacientes permiten detectar fuga de datos (*data leakage*) en prototipos de aprendizaje automatico clinico.
- Referencia de linea base en competiciones o proyectos academicos sobre el conjunto Figshare Brain Tumor, usando la metrica y el intervalo reportados.
- Integracion en cuadernos de investigacion mediante la API `tysirai.load("hf://tysirai/MedSigLIP-448-Figshare-fold4@v1")` para obtener predicciones por lote de imagenes.
- Auditoria de pesos externos: el mecanismo de commit fijado y comprobacion SHA-256 facilita entornos regulados donde se requiere trazabilidad de artefactos.

## Benchmarks y rendimiento

| Metrica (fold 4) | Valor |
|---|---|
| Exactitud balanceada | 0,946 (IC 95 %: 0,924-0,966, remuestreando por cortes) |
| Exactitud (*accuracy*) | 0,959 |
| Macro F1 | 0,950 |

Advertencia del autor: el intervalo se calcula remuestreando los cortes; un tablero de evaluacion que remuestree pacientes completos obtendra un intervalo mas amplio. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del codificador no figura en la informacion proporcionada y la ficha advierte de que no se infiera del recuento de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la ruta documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/MedSigLIP-448-Figshare-fold4@v1")`); el codificador se resuelve desde `google/medsiglip-448`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el codificador no se aloja en este repositorio; requiere acceso a los pesos externos en el commit indicado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MedSigLIP-448-Figshare-fold4 | Cabeza lineal sobre MedSigLIP-448 congelado | no disponible | Imagen a 448 px | Health AI Developer Foundations terms of use | Hosted en Hugging Face |
| google/medsiglip-448 | Codificador vision-lenguaje base | no disponible | Imagen a 448 px | Health AI Developer Foundations terms of use | Hugging Face |
| tysirai/MedSigLIP-448-Figshare (fold 1) | Cabeza lineal sobre el mismo codificador, pliegue 1 | no disponible | Imagen a 448 px | Health AI Developer Foundations terms of use | Hosted en Hugging Face |

No se dispone de datos comparativos de rendimiento entre las tres variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la propia ficha indica "Research use only; not for diagnosis". No apto para diagnostico clinico.
- Evaluacion restringida: este modelo fue entrenado con los pliegues 1, 2, 3 y 5, por lo que no debe puntuarse sobre esos pliegues ni compararse sin tener en cuenta el reparto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero existe riesgo de falsos positivos y falsos negativos en la clasificacion; no es un sistema de decision clinica.
- Sesgos: no disponibles en la informacion proporcionada; proviene de un conjunto de datos publico de Figshare y de un codificador preentrenado con datos medicos y naturales, cuyas caracteristicas demograficas no se detallan.
- Idiomas: no disponibles (el modelo opera sobre imagenes; no hay evaluacion multilingue).
- Restricciones de licencia: los pesos estan sujetos a los *Health AI Developer Foundations terms of use*, no a Apache-2.0; el uso comercial puede estar restringido y requiere revisar los terminos. El codigo de transformers es Apache-2.0 y los datos de Figshare son CC-BY-4.0.
- Dependencia externa: la carga requiere descargar pesos de `google/medsiglip-448` en un commit concreto; cambios de disponibilidad en ese repositorio afectarian a la ejecucion.
- Preprocesado implicito: la cabeza incorpora la estandarizacion de caracteristicas, por lo que alterar el orden o la normalizacion de las salidas del codificador invalida las predicciones.
- Sin datos sobre cuantizacion, latencia ni requisitos de hardware, no es posible planificar despliegues en produccion sin mediciones propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/MedSigLIP-448-Figshare-fold4
- Codificador original: https://huggingface.co/google/medsiglip-448
- Commit fijado del codificador: https://huggingface.co/google/medsiglip-448/tree/9cea28a1a1195f665105faa6e8544c112fd960a4
- Informe tecnico MedGemma (arXiv:2507.05201): https://arxiv.org/abs/2507.05201
- Conjunto de datos base: https://huggingface.co/tysirai/Figshare-Brain-Tumor-Cls
- Variante del pliegue 1: https://huggingface.co/tysirai/MedSigLIP-448-Figshare
