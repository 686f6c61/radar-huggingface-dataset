# tysirai/MedSigLIP-448-Figshare-fold4

## Resumen

MedSigLIP-448-Figshare-fold4 es un clasificador multiclase de imagenes medicas publicado por tysirai en Hugging Face el 27 de diciembre de 2026. No es un modelo entrenado desde cero: es una sonda lineal (regresion logistica multiclase) ajustada sobre las caracteristicas congeladas del codificador MedSigLIP-448 de Google, que se carga desde el repositorio `google/medsiglip-448` fijado a un commit concreto. La tarea concreta es clasificar imagenes de resonancia magnetica cerebral en tres clases de tumor: meningioma, glioma y tumor hipofisario.

El modelo forma parte de una validacion cruzada de cinco particiones sobre el conjunto de datos `tysirai/Figshare-Brain-Tumor-Cls@v1`. Esta version corresponde a la particion 4 (fold4) y, por tanto, se entreno con las particiones fold1, fold2, fold3 y fold5, excluyendo la particion de evaluacion. Su publicacion es relevante como ejemplo reproducible de adaptacion ligera de un codificador multimodal medico mediante probing supervisado, pero debe tratarse como material de investigacion y no como un sistema diagnostico.

El repositorio ocupa 0,0 GB porque solo contiene la cabeza lineal; los pesos del codificador no se copian, se resuelven en tiempo de carga y se verifican por SHA-256. La informacion disponible no documenta arquitectura del codificador, numero de parametros ni longitudes de contexto textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision-lenguaje MedSigLIP-448 congelado (de google/medsiglip-448) + cabeza de regresion logistica multiclase con estandarizacion de caracteristicas integrada |
| Parametros totales | No disponible (el repo solo almacena la cabeza lineal; el alcance del recuento de parametros no esta verificado) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible (la interfaz recibe imagenes; no se documenta ventana de texto) |
| Tipos de cuantizacion | No disponible (el formato de referencia es safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | Codigo: Apache-2.0 (transformers). Pesos: Health AI Developer Foundations terms of use. Datos de entrenamiento: no publicados para MedSigLIP; CC-BY-4.0 para Figshare |
| Formato de pesos | safetensors (cabeza lineal); los pesos del codificador se cargan externamente desde google/medsiglip-448, commit 9cea28a1a1195f665105faa6e8544c112fd960a4 |

## Arquitectura y entrenamiento

El modelo es una sonda lineal sobre un codificador congelado. Las imagenes se procesan con `tysirai/MedSigLIP-448@v1`, que reproduce el codificador `google/medsiglip-448` de Google; de la salida se toma la caracteristica `enc:features` y sobre ella actua una regresion logistica de scikit-learn con estandarizacion previa, integrada en la cabeza. La regularizacion se selecciono entre los valores 1e-05, 0,0001, 0,001, 0,01, 0,1, 1 y 10, eligiendo C = 0,1 mediante balanced accuracy sobre un 10 % de las filas de entrenamiento agrupadas por paciente (244 filas, balanced accuracy 0,9735, semilla 0). Posteriormente la cabeza se ajusto sobre las 2.436 filas de las cuatro particiones de entrenamiento.

Los datos de entrenamiento proceden de `tysirai/Figshare-Brain-Tumor-Cls@v1`, particiones fold1, fold2, fold3 y fold5. El entrenamiento se realizo en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. La receta empleada es `probe/1` (`src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml`), versionada en el repositorio tysirai; la model card advierte de que el ajuste no registro un commit que contenga su codigo. No consta RLHF, DPO ni ajuste del codificador: el codificador permanece congelado.

## Capacidades

- Clasificacion multiclase de imagenes medicas en tres clases de tumor cerebral: meningioma, glioma y tumor hipofisario.
- Produccion de logits, probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`) a partir de un lote de imagenes RGB con tensor de forma (B, 3, H, W).
- Uso como sonda de investigacion para evaluar la calidad de las representaciones de MedSigLIP-448 en datos de Figshare.
- Inferencia en lote (entrada B imagenes) mediante la API `tysirai.load("hf://tysirai/MedSigLIP-448-Figshare-fold4@v1")`.
- Verificacion de integridad de pesos del codificador por SHA-256 al cargar.
- Sin capacidades documentadas de generacion de texto, tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento.

## Casos de uso

- Evaluacion de particion cruzada en investigacion: sirve para validar la particion 4 de un protocolo de validacion cruzada de cinco particiones; debe emplearse exclusivamente sobre las filas de esa particion, ya que fue entrenado con las demas.
- Linea base en estudios de clasificacion de tumores cerebrales: permite comparar el rendimiento de una sonda lineal sobre representaciones de MedSigLIP-448 con arquitecturas de ajuste completo o con otras tecnicas de transferencia.
- Analisis de representaciones de encoders medico-multimodales: al fijar el codificador y variar solo la cabeza, permite aislar en que medida las caracteristicas preentrenadas separan las tres clases.
- Prototipado de pipelines de triaje en investigacion: puede integrarse en cadenas de preprocesado de imagenes de RM cerebral para generar etiquetas candidatas que despues se revisan manualmente por especialistas.
- Reproduccion de resultados: la receta `probe/1`, la semilla 0 y el commit fijado del codificador permiten reproducir la numerica de balanced accuracy y macro F1 publicada en cada particion.
- Validacion de infraestructura de despliegue de modelos medicos: sirve de caso de prueba ligero para probar rutas de carga con pesos externos verificados por SHA-256 en entornos de investigacion.
- Ensenanza y formacion tecnica: ejemplo didactico de probing lineal sobre un encoder multimodal con licencia personalizada y protocolo de validacion agrupado por paciente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por la model card es la evaluacion en la particion fold4 del protocolo `brain/figshare-fold4@v1`, con encabezados de balanced accuracy 0,946 (intervalo del 95 %: 0,924 a 0,966, remuestreando cortes; la propia model card advierte de que un tablero que remuestree pacientes dara un intervalo mas amplio), accuracy 0,959 y macro F1 0,950. No hay datos comparativos con otros modelos.

| Metrica | Valor en fold4 | Observaciones |
|---|---|---|
| Balanced accuracy | 0,946 (IC 95 %: 0,924-0,966) | Remuestreo por cortes; el intervalo es mas estrecho que si se remuestrean pacientes |
| Accuracy | 0,959 | No disponible intervalo de confianza |
| Macro F1 | 0,950 | No disponible intervalo de confianza |

## Requisitos de hardware

- VRAM estimada: no disponible directamente. El codificador no esta incluido en el repositorio y la model card no publica el tamano de sus pesos; la cabeza lineal es de tamano despreciable. El consumo real dependera del codificador `google/medsiglip-448` congelado (tamano no disponible en la informacion proporcionada).
- GPU recomendadas: la model card indica que el entrenamiento se ejecuto en una GPU NVIDIA L4, con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No se documentan recomendaciones de GPU para inferencia.
- Uso en GPU consumer: no disponible.
- Opciones de despliegue: la via documentada es la libreria `tysirai`, cargando la sonda desde Hugging Face y el codificador desde `google/medsiglip-448`; la salida del codificador alimenta la cabeza de scikit-learn. No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparable en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MedSigLIP-448-Figshare-fold4 | No disponible | No disponible | Balanced accuracy 0,946 en fold4 | Codigo Apache-2.0; pesos con Health AI Developer Foundations terms of use | Hugging Face |
| google/medsiglip-448 | No disponible | No disponible | No disponible | Health AI Developer Foundations terms of use | Hugging Face, commit 9cea28a1a1195f665105faa6e8544c112fd960a4 |
| tysirai/MedSigLIP-448-Figshare (fold1) | No disponible | No disponible | No disponible | Health AI Developer Foundations terms of use | Hugging Face; no puntuar en fold4 porque se entreno con ella |
| tysirai/MedSigLIP-448 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Uso restringido a investigacion; la model card indica "Research use only; not for diagnosis". No debe usarse como dispositivo medico ni para decisiones clinicas.
- Licencia de pesos Health AI Developer Foundations terms of use: el uso comercial requiere revisar los terminos con detalle; no es una licencia permisiva estandar.
- El modelo solo puede puntuarse en la particion fold4 del protocolo `brain/figshare-fold4@v1`. Se entreno con fold1, fold2, fold3 y fold5, por lo que evaluarlo en esas particiones invalida el resultado.
- El intervalo de confianza publicado se calcula remuestreando cortes, no pacientes; la propia model card indica que un intervalo remuestreando pacientes sera mas amplio.
- La condicion de fold4 se corresponde con una validacion cruzada de cinco particiones; el fold1 esta grabado como `tysirai/MedSigLIP-448-Figshare` y no debe mezclarse con esta version.
- El conjunto de datos de entrenamiento original de MedSigLIP no esta publicado; la model card solo indica que se usaron pares de imagen-texto medicos desidentificados y pares de imagen-texto naturales.
- No se documenta la composicion por paciente, origen geografico o modalidad especifica de las imagenes Figshare; la generalizacion fuera de esa fuente es incierta.
- La informacion no documenta sesgos conocidos, riesgo de alucinacion ni limites de contexto o idioma aplicables; al ser un clasificador de imagenes no genera texto que pueda alucinar, pero puede confundir clases en cortes atipicos.
- El ajuste no registro un commit que contenga su codigo, lo que reduce la trazabilidad de la receta; la fidelidad numerica esta verificada con tolerancias atol de 0,0001 en `cls:probs`, 0,001 en `cls:logits` y 0 en `cls:label`.
- La cabeza es una regresion logistica sobre caracteristicas estandarizadas; no se documenta calibracion de probabilidades.
- Los pesos del encoder no se alojan en el repositorio; la disponibilidad del modelo depende de que `google/medsiglip-448` siga publico en el commit fijado.

## Enlaces

- [Model card en Hugging Face](https://huggingface.co/tysirai/MedSigLIP-448-Figshare-fold4)
- [Codificador original google/medsiglip-448](https://huggingface.co/google/medsiglip-448)
- [Paper Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201](https://arxiv.org/abs/2507.05201)
- [Receta de entrenamiento en GitHub](https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml)
- [Ejemplo de entrada brain/meningioma.jpg](https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg)
- [Notas de los datos de ejemplo y sus licencias](https://github.com/tysirai/examples/blob/samples-v1/samples/README.md)
- [Conjunto de datos tysirai/Figshare-Brain-Tumor-Cls@v1](https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls)
