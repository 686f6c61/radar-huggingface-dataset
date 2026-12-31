# tysirai/RAD-DINO-Figshare-fold5

## Resumen

RAD-DINO-Figshare-fold5 es un modelo de clasificación multiclase de imagenes medicas desarrollado por TysirAI (usuario `tysirai` en Hugging Face) que identifica el tipo de tumor cerebral en resonancias magneticas (meningioma, glioma y tumor pituitario). No es un modelo entrenado desde cero: es un *rebuild* que combina el codificador RAD-DINO de Microsoft (congelado) con una cabeza lineal de regresion logistica entrenada sobre el dataset Figshare-Brain-Tumor-Cls.

El modelo resuelve una tarea concreta de clasificacion de imagenes medicas dentro del ecosistema TysirAI, una libreria propia que empaqueta clasificadores medicos con interfaz estandarizada (`images` como entrada, `cls:logits`, `cls:probs` y `cls:label` como salidas). Su relevancia radica en que introduce una receta reproducible de *linear probing* sobre un codificador medico preentrenado publicado en Nature Machine Intelligence (Perez-Garcia et al., 2025), con cuantificacion del rendimiento en un fold de validacion cruzada y semillas y hiperparametros documentados.

El repositorio no contiene los pesos del codificador; la primera carga descarga `microsoft/rad-dino` en un commit fijado, verifica su SHA-256 y construye `model.safetensors`, mientras que `head.safetensors` almacena la cabeza lineal. Requiere la libreria TysirAI v0.1.7 o superior. La ficha se refiere a un modelo de investigacion, no apto para diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen RAD-DINO (transformer, vision) congelado + cabeza lineal de regresion logistica (scikit-learn) |
| Parametros totales | no disponible (no se detalla el tamano del codificador RAD-DINO ni de la cabeza lineal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en tres clases) |
| Licencia | MIT (pesos); Apache-2.0 (codigo); datos de entrenamiento mixtos, CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (`model.safetensors` con el codificador, `head.safetensors` con la cabeza) |

## Arquitectura y entrenamiento

La arquitectura es un *linear probe*: el codificador RAD-DINO (procedente de `microsoft/rad-dino`) se mantiene congelado y se extraen las caracteristicas etiquetadas como `enc:features`. Sobre esas caracteristicas se entrena una regresion logistica multiclase implementada con scikit-learn, con estandarizacion de caracteristicas plegada dentro de la cabeza. El codificador original es un modelo vision transformer de dominio medico entrenado por Microsoft sobre datos de radiologia y resonancia.

El codificador se preentreno sobre MIMIC-CXR, CheXpert, NIH-ChestXray14 (via `tysirai/NIH-ChestXray14-Cls`), PadChest y BRAX. La cabeza se entreno sobre `tysirai/Figshare-Brain-Tumor-Cls@v1`, usando los folds fold1, fold2, fold3 y fold4 (2.421 filas en total) para el ajuste, y reservando el fold5 como conjunto de test. El hiperparametro de regularizacion C se selecciono entre `[1e-05, 0.0001, 0.001, 0.01, 0.1, 1.0, 10.0]` por balanced accuracy sobre un 10% de las filas del train agrupadas por paciente (256 filas, balanced accuracy 0.8910); el valor elegido fue C = 0.001, y la cabeza final se ajusto con todas las 2.421 filas. Semilla 0, hardware NVIDIA L4, CUDA 13.0, PyTorch 2.14.1+cu130, Python 3.12.16. La receta exacta es `src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml` del repositorio TysirAI,unque el autor avisa de que el ajuste no registro un commit que contuviera su codigo.

## Capacidades

- Clasificacion multiclase de imagenes de resonancia magnetica cerebral en tres categorias: meningioma, glioma y tumor pituitario.
- Generacion de *logits*, probabilidades y etiqueta predicha estandarizadas (`cls:logits`, `cls:probs`, `cls:label`).
- Inferencia por lotes sobre tensores `(B, 3, H, W)`.
- Verificacion de integridad de pesos (SHA-256) en la carga inicial.
- Comprobacion de fidelidad numerica frente a un conjunto `fidelity` con tolerancias definidas (`atol` 0.0001 para probabilidades, 0.001 para logits, exacto para etiquetas).
- No soporta generacion de texto, tool calling, agentes, vision multimodal, ni razonamiento multi-turno; es un clasificador puro.

## Casos de uso

- Triaje experimental en investigacion de neurooncologia: el modelo produce probabilidades por clase sobre una resonancia, util como primera fase de cribado en estudios retrospectivos sobre Figshare-Brain-Tumor.
- Validacion de pipelines de clasificacion medica: sirve de referencia reproducible (C, semilla, folds, tolerancias) para comparar otras cabezas y codificadores sobre el mismo dataset.
- Prototipado de demostraciones con la libreria TysirAI: el snippet oficial permite cargar el modelo y obtener probabilidades en una sola llamada, util para pruebas de integracion.
- Analisis de sensibilidad de hiperparametros: con la receta publicada se puede reproducir la busqueda de C y comprobar el efecto en balanced accuracy.
- Benchmarking de codificadores medicos congelados: al separar codificador y cabeza, se puede sustituir la cabeza por otra tecnica (SVM, gradient boosting) para comparar prestaciones sobre las mismas caracteristicas `enc:features`.
- Formacion y materiales docentes: el autor advierte explicitamente de que el ejemplo de uso no constituye un diagnostico, por lo que el modelo encaja en cursos y tutoriales de *machine learning* con datos medicos abiertos.

## Benchmarks y rendimiento

Resultados publicados por el autor en el fold5 (protocolo `brain/figshare-fold5@v1`):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0.831 (intervalo 95%: 0.802 a 0.861, remuestreando cortes) |
| Accuracy | 0.841 |
| Macro F1 | 0.826 |

Segun el autor, el intervalo al remuestrear pacientes completos seria mas ancho. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no consta el tamano del codificador RAD-DINO ni de la cabeza lineal).
- GPU recomendadas: el entrenamiento se realizo sobre una NVIDIA L4; no se especifican recomendaciones para inferencia.
- GPU de consumo: compatible con GPU con soporte CUDA; no se confirma que quepa en una consumer GPU concreta.
- Opciones de despliegue: la unica via documentada es la libreria TysirAI v0.1.7 o superior (`tysirai.load("hf://tysirai/RAD-DINO-Figshare-fold5@v1")`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagenes).
- Latencia y throughput: no disponible (no se publican medidas).

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RAD-DINO-Figshare-fold5 | Clasificacion de tumores cerebrales (3 clases) | no disponible | no aplica | MIT | Hugging Face, via TysirAI |
| tysirai/RAD-DINO-Figshare (fold1) | Misma tarea, folds distintos | no disponible | no aplica | MIT (el autor) | Hugging Face |
| microsoft/rad-dino | Codificador medico generalista (features) | no disponible | no aplica | no disponible en esta ficha | Hugging Face |

La comparativa se limita a variantes del mismo linaje (bucles de validacion cruzada y el codificador original), porque no hay en la informacion proporcionada otros modelos de clasificacion de tumores cerebrales comparables en tamano o tarea.

## Limitaciones y advertencias

- Solo para investigacion; el autor senala explicitamente "not for diagnosis".
- No se debe evaluar este modelo sobre los folds fold1 a fold4: fueron usados en su entrenamiento. Solo el fold5 es valido como test.
- Los intervalos de confianza que reporta el autor son mas estrechos de lo que serian remuestreando pacientes completos.
- El ajuste no registro un commit que contuviera su codigo, lo que reduce la reproducibilidad exacta de la receta.
- La cabeza lineal es una regresion logistica estandarizada; no hay informacion sobre sesgos por subpoblacion ni sobre desbalanceo de clases en el dataset Figshare-Brain-Tumor-Cls.
- No se documentan cuantizaciones ni pesos en formatos distintos de safetensors, por lo que el despliegue en entornos no CUDA queda sin soporte confirmado.
- La licencia de los datos de entrenamiento es mixta (CC-BY-4.0 para Figshare, y otras para los datasets de preentrenamiento), lo que puede imponer atribuciones adicionales en uso derivado.
- Riesgo de alucinacion: no aplica (el modelo no genera texto); el riesgo se traslada a falsos positivos/negativos en la clasificacion.
- El modelo depende de la libreria TysirAI v0.1.7 o superior y de un commit fijado de `microsoft/rad-dino`; si cualquiera de las dos cambia, la carga puede fallar.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/RAD-DINO-Figshare-fold5
- Paper del codificador: Perez-Garcia et al., *Exploring scalable medical image encoders beyond text supervision*, Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Codificador original: https://huggingface.co/microsoft/rad-dino
- Pesos originales del codificador: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Receta de entrenamiento (TysirAI): https://github.com/tysirai/tysirAI/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml
- Ejemplo de uso: https://raw.githubusercontent.com/tysirai/examples/samples-v1/samples/brain/meningioma.jpg
- Repositorio de ejemplos: https://github.com/tysirai/examples
