# tysirai/DINOv2-ViT-L-Figshare-fold4

## Resumen

DINOv2-ViT-L-Figshare-fold4 es una sonda lineal (linear probe) entrenada por TysirAI sobre el backbone congelado DINOv2 ViT-L/14 para clasificar imagenes de resonancia magnetica cerebral en tres clases de tumor: meningioma, glioma y tumor hipofisario. No es un modelo entrenado desde cero: reutiliza las representaciones visuales de DINOv2, preentrenado de forma auto-supervisada sobre LVD-142M, y anade una cabeza logistico de scikit-learn ajustada sobre caracteristicas estandarizadas.

El modelo forma parte de una validacion cruzada de cinco particiones sobre el conjunto Figshare Brain Tumor; esta ficha corresponde a la particion fold4, entrenada con las particiones fold1, fold2, fold3 y fold5 (2.436 filas). En fold4 reporta balanced accuracy de 0,922, accuracy de 0,925 y macro F1 de 0,912. Su relevancia es metodologica: muestra como un backbone visual generalista con una sonda lineal muy ligera obtiene resultados competitivos en clasificacion medica por imagen con pocos recursos de entrenamiento.

El paquete distribuido en Hugging Face contiene unicamente la cabeza lineal y la definicion del grafo; los pesos del encoder no se copian y se cargan en tiempo de ejecucion desde el repositorio `timm/vit_large_patch14_dinov2.lvd142m` en un commit fijado, con verificacion de SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (DINOv2) congelado como encoder de caracteristicas + sonda lineal de regresion logistica multiclase (scikit-learn) |
| Parametros totales | No disponible (el recuento del repo no esta verificado y los pesos del encoder no se alojan en este repositorio) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin interfaz de texto) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no publicos, licencia CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors; el encoder externo se carga desde `timm/vit_large_patch14_dinov2.lvd142m` |
| Tarea | Clasificacion de imagen multiclase (medical/classification/multiclass), 3 clases |
| Entrada / salida | Entrada `images` (imagen RGB); salidas `cls:logits` (Tensor B,C), `cls:probs` (opcional) y `cls:label` (int64, opcional) |
| Libreria | `tysirai` (libreria propia del autor) |
| Tamano del repositorio | 0,0 GB (solo contiene la cabeza lineal y el grafo) |

## Arquitectura y entrenamiento

La arquitectura combina un Vision Transformer grande con parches de 14x14 (ViT-L/14 de DINOv2, preentrenado sin supervisión sobre LVD-142M) como extractor congelado de caracteristicas, y una regresion logistica multiclase (scikit-learn) sobre las caracteristicas estandarizadas. La estandarizacion se integro en la propia cabeza. El hiperparametro de regularizacion C se selecciono de la rejilla {1e-05, 0,0001, 0,001, 0,01, 0,1, 1, 10} evaluando balanced accuracy sobre un 10 % de las filas de entrenamiento agrupadas por paciente (244 filas, balanced accuracy 0,8932); se eligio C = 0,1. Despues se ajusto sobre las 2.436 filas de las cuatro particiones.

El entrenamiento se realizo con semilla 0, `max_iter` de 1000, tamano de lote de 32 y una GPU NVIDIA L4 (CUDA 13.0, PyTorch 2.14.1+cu130, Python 3.12.16). La receta es `probe/1` y esta versionada en `src/tysirai/packs/brain/recipes/dinov2-vitl-figshare-v1.yaml`. No hubo ajuste fino del encoder ni entrenamiento con RLHF/DPO; el coste computacional del ajuste es minimo comparado con el preentrenamiento del backbone.

## Capacidades

- Clasificacion de imagenes medicas en tres clases: meningioma, glioma y tumor hipofisario.
- Extraccion de caracteristicas visuales mediante el encoder DINOv2 ViT-L/14 congelado.
- Salida de logits sin normalizar, probabilidades opcionales y etiqueta predicha opcional.
- Procesamiento por lotes: las salidas `cls:logits` y `cls:probs` tienen forma (B, C).
- Integracion como modelo alojado en el ecosistema TysirAI mediante `tysirai.load("hf://...")`.
- Verificacion de integridad de los pesos externos del encoder mediante SHA-256 y commit fijado.
- Sin capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni vision-lenguaje.
- Sin capacidades multilingues ni de ventana de contexto textual.

## Casos de uso

- Investigacion en clasificacion de tumores cerebrales: el modelo sirve como referencia reproducible (semilla 0, hiperparametros y particiones documentadas) para comparar metodologias de clasificacion medicas con backbones auto-supervisados.
- Prototipado rapido de pipelines de clasificacion medica: al ser una sonda lineal sobre un encoder congelado, permite obtener una linea base con coste de entrenamiento minimo antes de invertir en ajuste fino completo.
- Validacion metodologica de particiones: al existir una variante por fold (fold1 a fold5), se puede reproducir la validacion cruzada y analizar variabilidad entre particiones.
- Evaluacion de representaciones visuales: las caracteristicas `enc:features` del encoder permiten auditar si DINOv2 separa correctamente las clases en un dominio medico concreto.
- Docencia y formacion: caso didactico de transferencia de aprendizaje (backbone congelado + sonda lineal) con receta, hiperparametros y datos de validacion publicados.
- Demos de inferencia sobre imagenes individuales: el ejemplo de la model card carga una imagen de meningioma y devuelve logits y probabilidad, util como plantilla de integracion en aplicaciones de demostracion.
- Auditoria de reproducibilidad en entornos de IA abierta: el grafo fija el commit exacto del encoder externo y verifica su hash, facilitando la trazabilidad de experimentos.

## Benchmarks y rendimiento

Resultados reportados por el autor en la particion fold4 (protocolo `brain/figshare-fold4@v1`), sin comparativas con modelos externos:

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,922 (intervalo de confianza del 95 %: 0,898 a 0,944) |
| Accuracy | 0,925 |
| Macro F1 | 0,912 |
| Balanced accuracy en seleccion de C (10 % de entrenamiento) | 0,8932 |

Nota del autor: el intervalo se obtuvo remuestreando cortes (slices); una evaluacion que remuestree pacientes completos dara un intervalo mas amplio. No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) porque no aplican a un clasificador de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Requiere cargar el encoder ViT-L/14 de DINOv2 (alojado externamente) mas la cabeza lineal; el coste dominante es el del encoder, que no se especifica en la ficha.
- GPU recomendadas: el autor uso una NVIDIA L4 para el ajuste de la sonda; para inferencia el encoder ViT-L/14 de DINOv2 es habitual en GPU con al menos 16 GB, pero no hay datos verificados en la informacion disponible.
- Cabeza lineal: trivial en memoria, puede ejecutarse en CPU una vez extraidas las caracteristicas.
- Opciones de despliegue: la ruta documentada es la libreria `tysirai` con `tysirai.load("hf://tysirai/DINOv2-ViT-L-Figshare-fold4@v1")`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: no disponibles.
- Hardware de entrenamiento: GPU NVIDIA L4, CUDA 13.0, PyTorch 2.14.1+cu130, Python 3.12.16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DINOv2-ViT-L-Figshare-fold4 | No disponible (sonda lineal sobre ViT-L/14 externo) | No aplica (vision) | Clasificacion de tumor cerebral, 3 clases | Balanced acc. 0,922 en fold4 | Apache-2.0 (pesos y codigo); datos CC-BY-4.0 no publicos | Hugging Face, libreria tysirai |
| DINOv2-ViT-L-Figshare (fold1) | Misma configuracion | No aplica | Misma tarea, otra particion | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| `timm/vit_large_patch14_dinov2.lvd142m` | ViT-L/14 estandar | No aplica | Encoder generalista de caracteristicas visuales | No disponible | Apache-2.0 | Hugging Face / timm |

No se han identificado en la informacion proporcionada otros modelos comparables especificos para esta tarea; la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Solo uso en investigacion: el propio autor indica que no es apto para diagnostico. El ejemplo de la model card es software de demostracion y su salida no constituye un diagnostico.
- Riesgo de sobreajuste de la particion: la sonda se entreno con fold1, fold2, fold3 y fold5; no debe evaluarse sobre esas particiones. Solo fold4 es una estimacion fuera de muestra para este modelo.
- Intervalo de confianza optimista si se remuestrean cortes en lugar de pacientes completos: el propio autor advierte que el intervalo sera mas amplio al agrupar por paciente.
- Datos de entrenamiento no publicos en parte: licencia CC-BY-4.0 (Figshare), pero los datos se describen como "not public"; posibles restricciones de redistribucion o uso clinico.
- Dependencia de pesos externos: el encoder no se aloja en el repositorio del modelo y se carga desde `timm/vit_large_patch14_dinov2.lvd142m` en un commit fijado, con verificacion SHA-256; cualquier cambio en ese acceso rompe la reproduccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada. En modelos medicos, la composicion del conjunto Figshare puede introducir sesgos por origen de las imagenes, pero no hay datos verificados.
- Limitaciones de idioma: no aplica; sin embargo, no hay soporte de texto ni de instrucciones.
- Restricciones de licencia: Apache-2.0 permite uso comercial de codigo y pesos, pero el uso clinico queda excluido por las advertencias del autor y las condiciones del conjunto de datos.
- No apto para produccion clinica: sin validacion regulatoria, sin trazabilidad de datos completos y con evaluacion limitada a una particion.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-Figshare-fold4
- Paper DINOv2: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024 (referencia citada en la model card)
- Codigo original DINOv2: https://github.com/facebookresearch/dinov2
- Pesos originales del encoder: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Repositorio TysirAI: https://github.com/tysirai/tysiryai (receta `src/tysirai/packs/brain/recipes/dinov2-vitl-figshare-v1.yaml`)
- Ejemplos de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo (meningioma): https://raw.githubusercontent.com/tysirai/examples/samples-v1/samples/brain/meningioma.jpg
