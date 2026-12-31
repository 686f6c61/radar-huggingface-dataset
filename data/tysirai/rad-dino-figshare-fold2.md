# tysirai/RAD-DINO-Figshare-fold2

## Resumen

RAD-DINO-Figshare-fold2 es un clasificador multiclase de imagenes medicas publicado por TysirAI en diciembre de 2026. No es un modelo entrenado desde cero, sino una sonda lineal (linear probe) sobre el encoder RAD-DINO de Microsoft, congelado, al que se le ha anadido una cabeza logistica que distingue tres tipos de tumor cerebral: meningioma, glioma y tumor pituitario. La receta completa corresponde al paquete `brain` de TysirAI y a la particion `fold2` de una validacion cruzada de cinco pliegues sobre el dataset Figshare-Brain-Tumor-Cls.

El modelo reutiliza el backbone RAD-DINO, un encoder de imagenes medicas preentrenado en grandes volumenes de radiografias (MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest, BRAX) segun el trabajo de Perez-Garcia et al. publicado en Nature Machine Intelligence en 2025. La cabeza es una regresion logistica de scikit-learn con estandarizacion integrada y regularizacion C = 0.01, ajustada sobre 2.385 filas procedentes de los pliegues 1, 3, 4 y 5.

Su relevancia practica es la de un ejemplo reproducible de clasificacion medica multimodal de bajo coste: solo requiere inferencia de un encoder de vision congelado y un clasificador lineal, lo que permite desplegarlo en GPU modestas (el propio autor lo entreno en una NVIDIA L4) y auditar el pipeline completo. El repositorio no contiene los pesos del encoder, que se descargan en el primer uso desde Hugging Face con verificacion SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder RAD-DINO congelado (ViT) + cabeza de regresion logistica lineal sobre caracteristicas estandarizadas |
| Parametros totales | No disponible (el repositorio solo almacena `head.safetensors`; el backbone se descarga de `microsoft/rad-dino`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificacion de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (etiquetas de clase en ingles: meningioma, glioma, pituitary tumor) |
| Licencia | MIT para los pesos del repositorio; Apache-2.0 para el codigo; datos de entrenamiento con licencias mixtas (CC-BY-4.0 de Figshare) |
| Formato de pesos | safetensors (`head.safetensors` local; `model.safetensors` reconstruido al primer uso) |

## Arquitectura y entrenamiento

El modelo es una sonda lineal de dos componentes. Por un lado, el encoder `tysirai/RAD-DINO@v2`, que reutiliza sin modificaciones los pesos de `microsoft/rad-dino` fijados a un commit concreto (`110cbc18d5133582e320b43d53bf5c44e410c936`) y validados por SHA-256. RAD-DINO es un transformer de vision entrenado con supervision de imagen medica escalable (no dependiente de texto) sobre MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest y BRAX, segun la linea de trabajo de Perez-Garcia et al. (Nature Machine Intelligence, 2025). Por otro, una cabeza de regresion logistica de scikit-learn con `max_iter = 1000` y estandarizacion de caracteristicas plegada dentro de la cabeza.

El entrenamiento se ejecuto mediante la receta `probe/1` documentada en `src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml`. Se usaron 2.385 filas de los pliegues `fold1`, `fold3`, `fold4` y `fold5` de `tysirai/Figshare-Brain-Tumor-Cls@v1`. El hiperparametro C se selecciono entre `1e-05, 0.0001, 0.001, 0.01, 0.1, 1.0, 10.0` con un holdout del 10 % agrupado por paciente (247 filas, balanced accuracy 0.9352), fijando C = 0.01. La semilla fue 0 y el hardware una NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No se aplico entrenamiento del encoder ni ajuste fino: las caracteristicas `enc:features` se extraen con el backbone congelado.

## Capacidades

- Clasificacion multiclase de imagenes medicas de resonancia magnetica cerebral en tres categorias: meningioma, glioma y tumor pituitario.
- Extraccion de caracteristicas de imagen mediante el encoder RAD-DINO subyacente (slot `enc:features`).
- Salidas de inferencia: `cls:logits` (tensor B x C), `cls:probs` (probabilidades, opcional) y `cls:label` (indice de clase, opcional).
- Interfaz declarativa por slots: entrada `images` de tipo imagen y salida tipada con tolerancias de fidelidad (atol 0.0001 en probabilidades, atol 0.001 en logits).
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente discriminativo.
- Sin capacidades multilingues relevantes (las etiquetas de clase estan en ingles).
- Integracion con el framework `tysirai` a partir de la version 0.1.7, con carga desde `hf://tysirai/RAD-DINO-Figshare-fold2@v1`.

## Casos de uso

- Triaje preliminar de estudios de RM cerebral en investigacion: el modelo asigna una de tres clases tumorales con balanced accuracy de 0,876 en el pliegue de test, lo que permite priorizar casos en un flujo de revision por radiologos sin sustituir el diagnostico.
- Generacion de etiquetas debiles para curar datasets: al ser un clasificador ligero y de licencia permisiva, puede aplicarse sobre estudios no etiquetados para preetiquetar y acelerar la anotacion manual posterior.
- Benchmark de encoders medicos: la sonda lineal de C = 0,01 y 2.385 filas sirve como referencia reproducible para comparar encoders de imagen medica (RAD-DINO frente a otros backbones) bajo un protocolo de validacion cruzada de cinco pliegues.
- Componente de un pipeline de clasificacion multimodal en produccion interna: al mantener el encoder congelado y descargarlo de forma verificada, se reduce la superficie de mantenimiento y se simplifica la auditoria de pesos.
- Docencia y formacion en IA medica: el repositorio expone la receta JSON completa, el protocolo de seleccion de hiperparametros y las tolerancias de fidelidad, lo que facilita reproducir un flujo completo de sonda lineal sobre un backbone de vision.
- Pruebas de integracion en el framework TysirAI: el modelo actua como caso de prueba de la version 0.1.7 o superior, verificando la carga desde Hugging Face, la reconstruccion de `model.safetensors` y la fidelidad de las salidas.
- Analisis de deriva (data drift) en modelos medicos: al ser barato de ejecutar, puede correr periodicamente sobre lotes de imagenes de control para detectar cambios en la distribucion de las categorias predichas.

## Benchmarks y rendimiento

| Metrica | Valor (fold 2) | Notas |
|---|---|---|
| Balanced accuracy | 0,876 | Intervalo del 95 %: 0,848 a 0,902 (bootstrap sobre cortes; con remuestreo por paciente el intervalo seria mayor) |
| Accuracy | 0,894 | Sobre el pliegue `fold2`, no usado en entrenamiento |
| Macro F1 | 0,879 | Tres clases |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No hay comparativas publicadas frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el entrenamiento se realizo en una NVIDIA L4, lo que sugiere que la inferencia cabe en GPU de 16-24 GB con el backbone RAD-DINO congelado.
- GPU recomendadas: NVIDIA L4 (hardware usado en el entrenamiento), A10G, RTX 4090 o superiores. No se especifican requisitos minimos.
- Cabe en GPU de consumo: probablemente si en tarjetas con 16 GB o mas, aunque no esta confirmado en la documentacion. En CPU la inferencia seria lenta y no se documenta.
- Opciones de despliegue: framework `tysirai` (>= 0.1.7) con carga desde `hf://tysirai/RAD-DINO-Figshare-fold2@v1`. No se documentan exportaciones a GGUF, ONNX, TensorRT, vLLM ni Ollama.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 0,0 GB; `model.safetensors` (pesos del encoder) se descarga en el primer uso desde `microsoft/rad-dino` y se valida por SHA-256.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAD-DINO-Figshare-fold2 | Linear probe sobre RAD-DINO | 3 (meningioma, glioma, pituitary tumor) | Figshare-Brain-Tumor-Cls (2.385 filas de 4 pliegues) | MIT (pesos), Apache-2.0 (codigo) | Hugging Face (`tysirai/RAD-DINO-Figshare-fold2`) |
| RAD-DINO (microsoft) | Encoder de vision medica | No aplica (embedding) | MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest, BRAX | No indicada en la documentacion consultada | Hugging Face (`microsoft/rad-dino`) |
| RAD-DINO-Figshare (fold1) | Linear probe sobre RAD-DINO | 3 | Mismos datos, pliegue `fold1` como test | MIT (pesos), Apache-2.0 (codigo) | Hugging Face (`tysirai/RAD-DINO-Figshare`) |

No se dispone de comparativas publicadas frente a otros clasificadores de tumores cerebrales (ResNet, EfficientNet, ViT medicos) en la informacion disponible.

## Limitaciones y advertencias

- Uso exclusivamente en investigacion: la model card indica explicitamente "Research use only; not for diagnosis". El propio ejemplo de software aclara que la salida no es un diagnostico.
- No reutilizar sobre otros pliegues: el modelo se entreno con `fold1`, `fold3`, `fold4` y `fold5`; evaluarlo sobre esos pliegues seria fuga de datos. Solo `fold2` es valido como test.
- Intervalo de confianza optimista: el 95 % (0,848-0,902) se calculo remuestreando cortes (slices), no pacientes; con remuestreo por paciente el intervalo seria mas ancho.
- Sesgos no evaluados: no se documentan analisis de equidad por sexo, edad, etnia ni por centro de origen de las imagenes.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en las tres clases tumorales, sin matriz de confusion publicada.
- Dependencia de red en la primera carga: los pesos del encoder se descargan al primer uso desde `microsoft/rad-dino`; sin acceso a Hugging Face el modelo no carga.
- Dependencia de version: requiere `tysirai` >= 0.1.7; versiones anteriores no son compatibles.
- Dominio limitado: el modelo se ajusto solo con imagenes de RM cerebral del dataset Figshare; no se ha validado en otras modalidades (TC, rayos X) ni en otras patologias.
- Idiomas: la model card no documenta idiomas soportados; las etiquetas de clase estan en ingles.
- El codigo del ajuste no registro un commit que contenga su implementacion, segun la propia model card, lo que limita la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/RAD-DINO-Figshare-fold2
- Encoder base RAD-DINO: https://huggingface.co/microsoft/rad-dino
- Pesos del encoder en un commit fijado: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Paper de RAD-DINO: Perez-Garcia et al., "Exploring scalable medical image encoders beyond text supervision", Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml
- Ejemplo de uso e imagen de muestra: https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- Notas del ejemplo y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Repositorio del proyecto TysirAI: https://github.com/tysirai/tysirai
