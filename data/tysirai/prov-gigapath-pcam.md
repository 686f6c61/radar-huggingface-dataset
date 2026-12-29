# tysirai/Prov-GigaPath-PCam

## Resumen

Prov-GigaPath-PCam es un modelo de clasificación de imagen para patología digital publicado por Tysirai en el Hub de Hugging Face. No es un modelo entrenado desde cero: se trata de una sonda lineal (regresión logística de scikit-learn sobre características estandarizadas, con C = 0,0001) ajustada sobre el codificador congelado Prov-GigaPath y empaquetada como grafo "hosted" dentro de la librería `tysirai`. El objetivo concreto es predecir metástasis en nódulos linfáticos a partir de parches de la tarea PCam (PatchCamelyon), clasificando un parche en 2 clases.

La relevancia práctica es acotada pero clara: demuestra un flujo de trabajo reproducible en el que un modelo de fundamento de patología de gran tamaño se adapta a una tarea concreta con una cabeza de clasificación barata, sin recalibrar el codificador. Según la model card, el repositorio solo contiene la cabeza lineal; el codificador original se descarga en tiempo de ejecución desde `prov-gigapath/prov-gigapath` en un commit fijado (`64f9e26c`) y se verifica su SHA-256, con lo que el repositorio ocupa 0,0 GB.

El modelo declara 93,58 % de accuracy y 98,33 de AUROC en el split de test de PCam, resultados en el entorno del estado del arte publicado para la tarea, pero autodeclarados y no verificados. Se distribuye con licencia Apache-2.0 para código y pesos, y advertencia explícita de uso en investigación, no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo "hosted" de la librería tysirai: codificador Prov-GigaPath congelado (pipeline `image-classification`) más cabeza lineal de regresión logística (scikit-learn) con estandarización absorbida |
| Parametros totales | No disponible (el repo solo aloja la cabeza lineal; los parámetros del codificador Prov-GigaPath no se declaran en la información disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada de parche, dimensiones no especificadas en la información disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificación de imagen, no de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors para la cabeza local; el codificador externo se carga desde `pytorch_model.bin` de `prov-gigapath/prov-gigapath` en el commit `64f9e26c15019f2d4f6d9113c6822f88bb16b01b` |

Otros datos técnicos declarados: tarea `medical/classification/multiclass`, 2 clases en la práctica (tejido metastásico en el centro del parche PCam), salida `Tensor(B, C)` con logits, probabilidades opcionales y etiqueta opcional. Tolerancias de fidelidad declaradas: `cls:logits` atol 0,05, `cls:probs` atol 0,01.

## Arquitectura y entrenamiento

La arquitectura no es un transformer entrenado por el autor para esta tarea, sino una sonda lineal sobre características extraídas por el codificador Prov-GigaPath (Xu et al., *A whole-slide foundation model for digital pathology from real-world data*, Nature 2024). El codificador permanece congelado y se usa para obtener el tensor `enc:features`; sobre esas características se entrena una regresión logística de scikit-learn con estandarización plegada dentro de la cabeza. El proceso de ajuste usa la rejilla C ∈ {1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1, 10}, y el valor final C = 0,0001 se elige por accuracy en el split de validación oficial.

Datos de entrenamiento: 262.144 filas (parches) del split de train de `tysirai/PatchCamelyon-Cls@v1`, con validación sobre 32.768 filas del mismo dataset (accuracy de validación 0,9265). El preentrenamiento del codificador procede de los conjuntos no publicados de `prov-gigapath/prov-gigapath`. Semilla 0. Hardware de entrenamiento declarado: NVIDIA A100-SXM4-40GB, CUDA 12.8, PyTorch 2.10.0+cu128, Python 3.12.16.

Innovaciones técnicas relevantes: no hay innovación algorítmica propia; el interés está en el empaquetado, que fija la versión del codificador por commit, verifica su SHA-256, separa pesos locales de pesos externos y define tolerancias numéricas de fidelidad. No se declara RLHF, DPO ni ajuste de ninguna otra capa distinta de la cabeza.

## Capacidades

- Clasificación binaria de parches histopatológicos en el dominio PCam: metástasis frente a no metástasis en nódulos linfáticos.
- Salida estructurada por lotes: `cls:logits` (Tensor(B, C)), `cls:probs` (opcional) y `cls:label` (opcional, int64).
- Extracción de características del codificador Prov-GigaPath en el dominio de patología digital (para análisis posteriores o encadenamiento con cabezas propias).
- Ejecución como grafo cargado mediante `tysirai.load("hf://tysirai/Prov-GigaPath-PCam@v1")`.
- Reproducibilidad numérica acotada por tolerancias declaradas (atol 0,05 en logits; atol 0,01 en probabilidades).
- No soporta: tool calling, uso como agente, razonamiento multi-paso, capacidad multilingüe, visión general, audio ni modo de pensamiento. La entrada es únicamente imagen.

## Casos de uso

- Investigación en clasificación de parches PCam: comparar cabezas ligeras sobre características de Prov-GigaPath con el protocolo `histo/pcam@v1`, usando el modelo como línea base reproducible.
- Validación de pipelines de extracción de características: comprobar que el grafo produce logits y probabilidades dentro de las tolerancias declaradas antes de desplegar variantes propias.
- Búsqueda de regiones sospechosas en diapositivas completas: aplicar el clasificador parche a parche sobre una diapositiva pre-segmentada para ordenar parches por probabilidad y revisar manualmente los primeros.
- Modelo de referencia en prototipos de patología digital: sustituir una cabeza ajustada ad hoc por una reproducida con semilla fija y partición de datos fija.
- Filtrado de conjuntos de datos de patología: descartar parches con alta probabilidad de tejido metastásico al construir corpus etiquetados para otros experimentos.
- Evaluación de hardware y de motores de inferencia: medir latencia y coste reales de la cadena codificador congelado más cabeza lineal en A100, H100 o GPUs de consumo, sin tener que reentrenar nada.
- Demostración docente de adaptación PEFT-like por sonda lineal: mostrar cómo un modelo de fundamento de patología se especializa en una tarea concreta con muy pocos pesos entrenables y sin modificar el codificador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), tarea `medical/classification/multiclass`, dataset `tysirai/PatchCamelyon-Cls`, split `test`, revisión `v1`, y agregado `histo/pcam@v1 average` (revisión `2026.2`). Ambos conjuntos de resultados coinciden en los valores.

| Metrica | Valor |
|---|---|
| Accuracy | 93,58 |
| AUROC | 98,33 |
| Balanced accuracy | 93,57 |
| F1 macro | 93,56 |

La model card cita además accuracy 0,936 con intervalo del 95 % de 0,933 a 0,938, AUROC 0,983 y balanced accuracy 0,936. Accuracy de validación durante el ajuste: 0,9265 sobre 32.768 filas. Fuente declarada: TysirAI histo-pcam board 2026.2, ejecución `69b7adc00a1d6219`. No hay resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del codificador Prov-GigaPath no se declara en la información proporcionada y el recuento de parámetros del repo está sin verificar, por lo que no es posible derivar huella de memoria. El único dato firme es que el entrenamiento se ejecutó en una NVIDIA A100-SXM4-40GB.
- GPU recomendadas: NVIDIA A100-SXM4-40GB (confirmada por el entorno de entrenamiento). H100, RTX 4090 o GPUs de consumo no están contrastadas en la información disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la única ruta documentada es la librería `tysirai` con `tysirai.load("hf://tysirai/Prov-GigaPath-PCam@v1")`. vLLM, llama.cpp, Ollama y TGI no aplican o no están documentados para este modelo.
- Restricción de acceso: el codificador externo está en un repositorio restringido (*gated*); hay que aceptar sus términos en el Hub y configurar un token de Hugging Face para que la carga funcione.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables ni resultados de terceros en la información disponible. Con carácter orientativo y sin datos de rendimiento en la información suministrada:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Prov-GigaPath-PCam | Sonda lineal sobre Prov-GigaPath congelado | No disponible | No aplica | Apache-2.0 | Hub, acceso al codificador restringido |
| prov-gigapath/prov-gigapath | Codificador de patología (modelo de fundamento) | No disponible | No aplica | Apache-2.0 | Hub, repositorio restringido (según la model card) |
| Otros clasificadores sobre PCam | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso en investigación únicamente: la model card indica explícitamente "research use only; not for diagnosis". No debe emplearse para decisiones clínicas.
- Métricas autodeclaradas y marcadas como no verificadas; el autor no declara validación independiente más allá del board propio.
- Dependencia de pesos externos: el repo contiene solo la cabeza lineal. La inferencia falla si no se aceptan los términos del repositorio restringido `prov-gigapath/prov-gigapath` y no se configuran credenciales del Hub.
- El ajuste se hizo sobre un único dataset (PCam) y un único dominio (nódulos linfáticos); no hay evidencia de generalización a otros tejidos, tinciones o escáneres.
- No hay información sobre sesgos, subgrupos demográficos ni equidad del clasificador.
- Al ser una sonda lineal sobre un codificador congelado, la capacidad de la cabeza es muy reducida: la calidad depende por completo del codificador proveedor.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en parches atípicos: no se documentan análisis de calibración, umbrales recomendados ni curvas de error.
- No se declaran limitaciones de tamaño de entrada ni preprocesado esperado más allá del ejemplo de `torchvision.transforms.functional.pil_to_tensor` sobre imagen RGB.
- El recuento de parámetros figura expresamente "sin verificar" y no debe usarse para inferir VRAM ni tamaño de pesos.
- Inconsistencia de acceso: se declara licencia Apache-2.0 para los pesos del codificador y a la vez el repositorio del codificador está restringido; conviene revisar los términos completos antes de cualquier uso en producción.
- El ejemplo de la model card usa una imagen de muestra de un repositorio de GitHub y aclara que es un ejemplo de software: la salida no constituye un diagnóstico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Prov-GigaPath-PCam
- Dataset de resultados del board: https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2
- Dataset de entrenamiento (referenciado): `tysirai/PatchCamelyon-Cls@v1`
- Repositorio del codificador original: https://github.com/prov-gigapath/prov-gigapath
- Pesos originales del codificador: https://huggingface.co/prov-gigapath/prov-gigapath/resolve/64f9e26c15019f2d4f6d9113c6822f88bb16b01b/pytorch_model.bin
- Paper: Xu et al., A whole-slide foundation model for digital pathology from real-world data, Nature 2024
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/f18ccbf9986c298b134c1101a23945bb045215d2/src/tysirai/packs/histo/recipes/gigapath-pcam-v1.yaml
- Ejemplo de uso (imagen de muestra y nota de licencia): https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
