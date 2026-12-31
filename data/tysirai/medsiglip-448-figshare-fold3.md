# tysirai/MedSigLIP-448-Figshare-fold3

## Resumen

MedSigLIP-448-Figshare-fold3 es un clasificador multiclase de imagenes medicas (tumores cerebrales: meningioma, glioma y tumor pituitario) publicado por TysirAI sobre el encoder MedSigLIP-448 de Google. No es un modelo entrenado de cero: se trata de una sonda lineal (regresion logistica sobre caracteristicas congeladas del encoder) ajustada sobre el dataset Figshare-Brain-Tumor-Cls y empaquetada como modelo "hosted" del framework tysirai.

El modelo resuelve la tarea `medical/classification/multiclass` con una interfaz de entrada de imagen y salidas `cls:logits`, `cls:probs` y `cls:label`. La arquitectura del backbone es un encoder vision-lenguaje SigLIP de Google, la variante MedSigLIP-448 entrenada con pares imagen-texto medicos y naturales; la longitud de contexto y los parametros totales no se declaran en la información disponible.

Su relevancia es metodológica: forma parte de una validación cruzada de cinco particiones (fold 1 a fold 5) del dataset Figshare de tumores cerebrales, lo que permite evaluar el rendimiento de MedSigLIP como extractor de caracteristicas en clasificación médica con un protocolo reproducible. En la partición fold 3 alcanza una balanced accuracy de 0,940. Es un modelo de investigación, no de uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder MedSigLIP-448 (SigLIP, vision-lenguaje) congelado + cabeza lineal de regresion logistica (scikit-learn) |
| Parametros totales | No disponible (el recuento de parametros del repo es sin verificar; las dimensiones de los pesos no se publican) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, sin contexto textual declarado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Pesos: Health AI Developer Foundations terms of use; codigo: Apache-2.0 (transformers); datos de entrenamiento: CC-BY-4.0 (Figshare) y no publicados para el pretrain |
| Formato de pesos | safetensors (la carpeta solo contiene la cabeza lineal; el encoder se carga desde google/medsiglip-448 en el commit 9cea28a1a1195f665105faa6e8544c112fd960a4 con verificacion SHA-256) |

## Arquitectura y entrenamiento

El backbone es MedSigLIP-448, el encoder vision-lenguaje de Google publicado en el informe tecnico MedGemma Technical Report (arXiv:2507.05201, 2025), cuyo pretrain combina pares imagen-texto medicos desidentificados y pares imagen-texto naturales. En esta ficha el encoder permanece congelado: TysirAI no copia sus pesos, sino que los carga desde su repositorio original en un commit fijado y comprueba su SHA-256.

Sobre las caracteristicas `enc:features` se ajusta una cabeza de regresion logistica con estandarizacion inline y C = 0,1 (seleccionado entre 1e-05, 1e-04, 1e-03, 1e-02, 0,1, 1 y 10). El hiperparametro se eligio por balanced accuracy sobre el 10 % de las filas (249 filas, agrupadas por paciente, semilla 0), obteniendo 0,9729. La cabeza final se entrenó con 2.492 filas de las particiones fold1, fold2, fold4 y fold5 del dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`. El hardware de entrenamiento fue una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. La receta completa es `src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml`. No se ha publicado el numero de tokens de entrenamiento del pretrain.

## Capacidades

- Clasificacion multiclase de imagenes medicas en tres clases de tumor cerebral: meningioma, glioma y tumor pituitario.
- Inferencia por lotes con salidas tensoriales (B, C) de logits y probabilidades, y etiqueta predicha (Int64).
- Extraccion de caracteristicas de imagen (`enc:features`) mediante el encoder MedSigLIP-448 congelado.
- Interfaz "hosted" del framework tysirai con carga por `hf://tysirai/MedSigLIP-448-Figshare-fold3@v1`.
- Verificacion de integridad de los pesos externos mediante SHA-256 en el commit fijado.
- No incluye tool calling, agentes, modo de razonamiento (etiquetas think), audio ni vision generativa: es exclusivamente discriminativo.
- Capacidades multilingues: no aplican ni estan disponibles.

## Casos de uso

- Validacion de pipelines de clasificacion de tumores cerebrales en investigacion: sirve como particion de test independiente en una validacion cruzada de cinco pliegues, ya que esta sonda se entrenó sin la fold 3.
- Prototipado rapido de clasificadores sobre un encoder medico congelado: permite comprobar el valor de MedSigLIP-448 como extractor de caracteristicas antes de invertir en fine-tuning completo.
- Benchmarking de modelos de imagen medica en tareas multiclase: comparar la balanced accuracy de 0,940 frente a otros backbones sobre exactamente la misma particion.
- Auditoria de metodologia de validacion: el modelo documenta seleccion de hiperparametros, agrupacion por paciente y semilla, lo que facilita estudiar riesgos de fuga de datos.
- Base de comparacion en articulos academicos sobre clasificacion de tumores cerebrales: la receta reproducible y los datos publicos permiten replicar el resultado.
- Docencia y formacion en vision artificial medica: ejemplo didactico de sonda lineal sobre encoder de gran tamano con cabecera scikit-learn en lugar de un decoder neuronal.
- Nota: el propio autor advierte que es uso de investigacion y no un diagnostico; no debe emplearse en un flujo asistencial real sin validacion clinica independiente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Balanced accuracy (fold 3) | 0,940 (intervalo de confianza del 95 %: 0,919-0,958, remuestreando slices; el autor indica que un remuestreo por pacientes daria un intervalo mas ancho) |
| Accuracy (fold 3) | 0,939 |
| Macro F1 (fold 3) | 0,934 |
| Balanced accuracy (validacion interna, 249 filas) | 0,9729 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se han encontrado datos comparativos con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano real del encoder MedSigLIP-448 no se declara en la ficha; el autor indica explicitamente que no debe inferirse del recuento de parametros del repo.
- GPU recomendadas: el entrenamiento de la cabeza se realizo en una NVIDIA L4; para el backbone conviene una GPU con al menos la capacidad de una L4 o una A100/H100 si se necesita mayor throughput durante extraccion de caracteristicas.
- Cabeza lineal: el modelo almacena solo la cabeza de regresion logistica, que ocupa pocos kilobytes; el consumo real proviene del encoder externo.
- Despliegue: la ruta soportada es el framework tysirai (`tysirai.load("hf://tysirai/MedSigLIP-448-Figshare-fold3@v1")`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo autoregresivo.
- Latencia y throughput: no disponibles.
- Cuantizacion: no disponible; el encoder se carga a precision completa desde google/medsiglip-448.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MedSigLIP-448-Figshare-fold3 | Sonda lineal sobre MedSigLIP-448 | No disponible | Balanced accuracy 0,940 en fold 3 | Health AI Developer Foundations terms of use + Apache-2.0 (codigo) | Hugging Face (185 descargas) |
| tysirai/MedSigLIP-448-Figshare (fold 1) | Sonda lineal equivalente, otra particion | No disponible | No disponible | Igual que fold 3 | Hugging Face |
| google/medsiglip-448 | Encoder vision-lenguaje base | No disponible | No publicado para esta tarea concreta | Health AI Developer Foundations terms of use | Hugging Face |
| Otros clasificadores de tumores cerebrales sobre Figshare | No disponible en la informacion | No disponible | No disponible | Varian segun autor | No disponible |

La unica comparativa documentada en la informacion disponible es con la version fold 1 del mismo autor; el resto de alternativas no dispone de datos publicados en el material consultado.

## Limitaciones y advertencias

- Uso de investigacion exclusivamente: la propia ficha del autor advierte "research use only; not for diagnosis". No apto para aplicaciones clinicas sin validacion regulatoria.
- Particion especifica: este modelo se entrenó sin la fold 3 y con las folds 1, 2, 4 y 5. No debe evaluarse en una fold distinta, porque estaria contaminado por datos de entrenamiento.
- Riesgo de sobreajuste al dominio: el encoder esta congelado y la cabeza es lineal; cualquier cambio en la modalidad de imagen, resolucion o distribucion puede degradar el rendimiento.
- Intervalo de confianza optimista: el intervalo de 0,919-0,958 se obtiene remuestreando slices, no pacientes; el autor advierte que un remuestreo por pacientes daria un intervalo mas ancho.
- Datos de pretrain no publicados: la composicion exacta del corpus de entrenamiento de MedSigLIP no esta disponible, lo que limita el analisis de sesgos.
- Sesgos no evaluados: no se han publicado estudios de sesgo por grupo demografico, hospital o tipo de equipo de imagen.
- Licencia restrictiva en pesos: Health AI Developer Foundations terms of use impone condiciones de uso comercial que deben revisarse antes de cualquier despliegue empresarial.
- Dependencia externa: los pesos del encoder no se alojan en el repositorio; la inferencia requiere acceso al commit fijado de google/medsiglip-448, lo que introduce un punto de fallo externo.
- Tamano del modelo no verificado: el recuento de parametros del repo es sin verificar, por lo que no debe usarse para dimensionar hardware.
- Las salidas `cls:probs` y `cls:label` son opcionales en la interfaz; los consumidores deben gestionar su ausencia.
- Fidelidad numerica acotada: tolerancias declaradas de atol 0,001 para logits, 0,0001 para probabilidades y 0 exactas para etiquetas en el conjunto `fidelity`.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/MedSigLIP-448-Figshare-fold3
- Encoder original: https://huggingface.co/google/medsiglip-448
- Paper: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201 (2025): https://arxiv.org/abs/2507.05201
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml
- Ejemplos y muestras: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- Dataset: tysirai/Figshare-Brain-Tumor-Cls@v1
- Commit del encoder: 9cea28a1a1195f665105faa6e8544c112fd960a4
