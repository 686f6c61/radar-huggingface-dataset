# tysirai/RAD-DINO-Figshare-fold2

## Resumen

RAD-DINO-Figshare-fold2 es un clasificador multiclase de imagenes medicas publicado por tysirai bajo el identificador `tysirai/RAD-DINO-Figshare-fold2`. No es un modelo entrenado desde cero, sino un "rebuild": reutiliza el encoder RAD-DINO de Microsoft tal cual (sin cambios de pesos) y le acopla una cabeza lineal de regresion logistica entrenada por el autor para clasificar tipos de tumor cerebral (meningioma, glioma y tumor pituitario) a partir de imagenes del dataset Figshare-Brain-Tumor-Cls.

El encoder de respaldo, RAD-DINO, se presenta en el articulo de Perez-Garcia et al. (Nature Machine Intelligence, 2025) sobre codificadores de imagenes medicas escalables sin supervision por texto, y se ha preentrenado con datos toracicos (MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest, BRAX). La pieza entrenada especifica de esta ficha es una sonda lineal (probe) congelando el encoder, ajustada sobre un split concreto de validacion cruzada (fold 2).

La relevancia de esta publicacion es limitada: se trata de un experimento de replicabilidad con cero descargas y cero likes en el momento de la consulta, orientado a investigacion y no a diagnostico clinico. Aporta, no obstante, una referencia reproducible de un protocolo de sonda lineal con encoder congelado sobre un dominio distinto (resonancia cerebral) al de preentrenamiento (radiografia toracica), y declara explicitamente la restriccion de uso y las metricas por fold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder RAD-DINO (transformer de vision) congelado + cabeza lineal de regresion logistica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion de imagen; sin ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de vision; sin interfaz de texto) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento CC-BY-4.0 (Figshare) y mixtos |
| Formato de pesos | safetensors (`head.safetensors` en el repo; encoder `model.safetensors` descargado desde `microsoft/rad-dino`) |

## Arquitectura y entrenamiento

El modelo combina dos piezas. Por un lado, el encoder de vision RAD-DINO de Microsoft, cargado desde `microsoft/rad-dino` en un commit fijado (`110cbc18...`), con verificacion de SHA-256 en la primera carga; sus pesos no se alojan en este repositorio. Por otro lado, una cabeza de clasificacion lineal implementada como regresion logistica de scikit-learn sobre caracteristicas estandarizadas, donde la estandarizacion se ha plegado dentro de la propia cabeza. La cabeza se serializa en `head.safetensors` y produce tres salidas: `cls:logits` (Tensor(B, C)), `cls:probs` (opcional) y `cls:label` (opcional, int64).

El entrenamiento de la cabeza se describe en la model card como la receta `probe/1` (`src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml`) con el encoder completamente congelado. La entrada de entrenamiento es el dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`; la seleccion de hiperparametro (`C = 0.01`) se realizo por balanced accuracy sobre 247 filas tomadas del 10% de los pacientes de los folds 1, 3, 4 y 5 con semilla 0, y el ajuste final se hizo sobre las 2385 filas de esos cuatro folds. El fold 2 se reserva exclusivamente para evaluacion, al ser esta la sonda correspondiente a ese fold dentro de una validacion cruzada de cinco particiones. No se menciona uso de RLHF, DPO ni datos de texto; los datasets de preentrenamiento del encoder son MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest y BRAX. El autor advierte de que no se debe evaluar sobre otros folds, pues la cabeza se entreno con ellos.

## Capacidades

- Clasificacion multiclase de imagenes medicas en tres categorias de tumor cerebral: meningioma, glioma y tumor pituitario.
- Produccion de logits y probabilidades por clase (`cls:logits`, `cls:probs`) y etiqueta predicha (`cls:label`).
- Inferencia por lotes (`Tensor(B, C)`) a traves de la API `tysirai.load("hf://tysirai/RAD-DINO-Figshare-fold2@v1")`.
- Extraccion de caracteristicas basada en el encoder RAD-DINO, aunque su exposicion en la interfaz de esta ficha se limita a la cabeza de clasificacion.
- No soporta generacion de texto, tool calling, function calling, agentes ni razonamiento de multiples pasos.
- No se declaran capacidades multilingues ni de audio.

## Casos de uso

- Clasificacion experimental de cortes de resonancia cerebral en proyectos de investigacion: la sonda asigna meningioma, glioma o tumor pituitario con una balanced accuracy declarada de 0.876 en fold 2, suficiente para tareas de exploracion y comparacion de pipelines, no para uso asistencial.
- Validacion de encoders de imagen medica: sirve como referencia para comparar el rendimiento de RAD-DINO frente a otros backbones (por ejemplo, DINOv2 o MedImage-pretrained) cuando se congelan y se les anade una cabeza lineal sobre el mismo split.
- Reproducibilidad de protocolos de validacion cruzada: al publicar cada fold por separado (`tysirai/RAD-DINO-Figshare` es el fold 1), permite verificar de forma independiente el pipeline de evaluacion y comprobar la trazabilidad de los splits.
- Pruebas de interfaz de inferencia multilote: el contrato de entrada y salida (`images` como entrada, `cls:logits`, `cls:probs` y `cls:label` como salidas) con tolerancias de fidelidad declaradas (atol 1e-4 para probabilidades, 1e-3 para logits, 0 para etiqueta) facilita integrar el modelo en suites de tests de regresion.
- Ensenanza de tecnicas de sonda lineal: la receta documenta estandarizacion plegada, seleccion de `C` por balanced accuracy y respeto de la separacion de folds, util como ejemplo metodologico en cursos de aprendizaje automatico aplicado a imagen medica.
- Desarrollo de metadata y etiquetado de datasets: la salida de probabilidades puede usarse para priorizar revisiones manuales en conjuntos de cortes de RM cerebral, siempre con supervision experta posterior.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden a la evaluacion sobre el fold 2 con el protocolo `brain/figshare-fold2@v1`:

| Metrica | Valor | Intervalo 95% |
|---|---|---|
| Balanced accuracy | 0.876 | 0.848-0.902 |
| Accuracy | 0.894 | no disponible |
| Macro F1 | 0.879 | no disponible |

El intervalo de confianza se obtiene remuestreando cortes; el autor advierte de que un tablero de evaluacion que remuestree pacientes completos producira un intervalo mas ancho. No se han publicado comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, pues no se declaran numero de parametros del encoder ni de la cabeza.
- GPU recomendadas: no disponible. El unico requisito de entorno declarado es TysirAI v0.1.7 o posterior.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/RAD-DINO-Figshare-fold2@v1")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen con pesos safetensors.
- Latencia y throughput: no disponibles.
- Nota de despliegue: la primera carga descarga los pesos del encoder desde `microsoft/rad-dino` en un commit fijado, por lo que el entorno necesita acceso a red y verificara el SHA-256 del archivo `model.safetensors`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RAD-DINO-Figshare-fold2 | Clasificador de imagen medica | no disponible | no aplica | MIT (pesos) | Publicado en Hugging Face, 0 descargas |
| tysirai/RAD-DINO-Figshare (fold 1) | Sonda lineal del mismo protocolo | no disponible | no aplica | MIT | Compania de la misma validacion cruzada |
| microsoft/rad-dino | Encoder viT medicalizado | no disponible | no aplica | no disponible en la informacion | Publicado en Hugging Face; pesos consumidos por este modelo |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivo en investigacion; el autor indica explicitamente que no es apto para diagnostico.
- No debe evaluarse sobre folds 1, 3, 4 o 5: la cabeza se entreno con ellos y las metricas serian artificialmente optimistas. Solo el fold 2 es una medida limpia.
- El intervalo de confianza declarado (0.848-0.902) puede ser mas estrecho que el real si la evaluacion agrupa cortes en lugar de pacientes.
- Dominio restringido a tres clases de tumor cerebral; no cubre otras patologias, ni imagenes fuera de distribucion (otras modalidades, artefactos, pediatria).
- El encoder se preentreno principalmente con radiografia toracica y se congela, lo que limita la adaptacion a resonancia cerebral.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea confiada en clases poco frecuentes o imagenes de baja calidad.
- Sesgos del dataset Figshare (origen, resolucion, posible desbalance de clases) se propagan directamente al clasificador, ya que solo la cabeza es entrenable.
- La licencia MIT sobre los pesos convive con restricciones de los datos de entrenamiento (CC-BY-4.0 para Figshare y condiciones propias de MIMIC-CXR, CheXpert, PadChest y BRAX); conviene revisar el marco de uso de esos conjuntos antes de cualquier despliegue.
- Requiere TysirAI v0.1.7 o superior y descarga en red de los pesos del encoder en la primera carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/RAD-DINO-Figshare-fold2
- Encoder original RAD-DINO: https://huggingface.co/microsoft/rad-dino
- Pesos del encoder referenciados en la model card: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Articulo: Perez-Garcia et al., Exploring scalable medical image encoders beyond text supervision, Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
