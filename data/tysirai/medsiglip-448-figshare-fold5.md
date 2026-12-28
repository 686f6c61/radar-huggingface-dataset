# tysirai/MedSigLIP-448-Figshare-fold5

## Resumen

MedSigLIP-448-Figshare-fold5 es un clasificador multiclase de imagenes medicas de resonancia magnetica cerebral publicado por tysirai, que combina el codificador de vision-lenguaje MedSigLIP-448 de Google (congelado) con una cabeza lineal de regresion logistica entrenada sobre el conjunto Figshare Brain Tumor. El modelo clasifica cada imagen en tres tipos de tumor: meningioma, glioma y tumor pituitario.

Tecnicamente no es un modelo nuevo desde cero, sino un "probe" o sonda de evaluacion: el repo no aloja los pesos del codificador, sino que el grafo los carga en tiempo de ejecucion desde `google/medsiglip-448` en un commit fijado (con verificacion SHA-256) y solo almacena la cabeza lineal. Forma parte de una validacion cruzada de cinco particiones; esta version corresponde a la particion 5, entrenada con las particiones 1 a 4 (2421 imagenes) y evaluada sobre la 5.

Su relevancia es doble: por un lado demuestra el rendimiento de MedSigLIP como extractor de caracteristicas congelado en una tarea medica concreta (balanced accuracy de 0,940 en la particion de test), y por otro sirve como ejemplo reproducible de evaluacion rigurosa (intervalos de confianza por bootstrap de cortes, seleccion de hiperparametros C=0,01 por balanced accuracy sobre un 10 % de pacientes de las particiones de entrenamiento, semilla 0). Es de uso exclusivamente investigador, no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MedSigLIP-448 (codificador vision-lenguaje congelado) + cabeza lineal de regresion logistica sobre caracteristicas estandarizadas |
| Parametros totales | No disponible (el repo no contiene los pesos del codificador; la head es un modelo de scikit-learn) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada de 448 px segun el nombre) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Pesos: Health AI Developer Foundations Terms of Use; codigo: Apache-2.0 (transformers); datos de entrenamiento: no publicados, CC-BY-4.0 en Figshare |
| Formato de pesos | safetensors (head/grafo); pesos del codificador cargados externamente desde google/medsiglip-448 en commit 9cea28a1a1195f665105faa6e8544c112fd960a4 |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas: un codificador MedSigLIP-448 preentrenado por Google como backbone de vision (sin fine-tuning, congelado) y una cabeza de clasificacion lineal (regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion plegada dentro de la cabeza). El hiperparametro de regularizacion C = 0,01 se selecciono por balanced accuracy sobre 256 filas correspondientes al 10 % de los pacientes de las particiones 1 a 4 (semilla 0), y despues se reentreno sobre las 2421 filas de las cuatro particiones.

Los datos de entrenamiento del codificador corresponden a MedSigLIP (pares imagen-texto medicos y naturales de-identificados, segun la model card original). Los datos de la sonda son `tysirai/Figshare-Brain-Tumor-Cls@v1`, con etiquetas multiclase de tipo de tumor cerebral. La receta de la sonda esta en `src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml`. El modelo forma parte del protocolo `brain/figshare-fold5@v1`, una validacion cruzada de cinco particiones en la que cada sonda se entrena sin la particion sobre la que se evalua.

## Capacidades

- Clasificacion multiclase de imagenes medicas de RM cerebral en tres categorias: meningioma, glioma y tumor pituitario.
- Salidas `cls:logits` (Tensor B x C), `cls:probs` (opcional) y `cls:label` (opcional, int64).
- Entrada exclusivamente de imagen (`images`); no procesa texto.
- Uso como extractor de caracteristicas congelado para tareas de clasificacion medica por transferencia (probing).
- Reproducibilidad verificada: el grafo carga los pesos del codificador en un commit fijado y comprueba su SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No soporta capacidades auditivas, de video ni de dialogo.

## Casos de uso

- Investigacion en clasificacion de tumores cerebrales: evaluar el poder discriminativo de representaciones MedSigLIP congeladas sobre RM cerebral, sirviendo de linea base reproducible para futuros fine-tunings.
- Validacion metodologica de pipelines de ML medico: el esquema de particiones por paciente y bootstrap por cortes sirve como plantilla para evitar fugas de datos en proyectos hospitalarios.
- Seleccion y comparacion de backbones de vision-lenguaje: usar la sonda como benchmark rapido (en minutos, entrenando solo una regresion logistica) para decidir entre MedSigLIP y otros modelos antes de invertir en fine-tuning completo.
- Prototipado de sistemas de triaje asistido en investigacion: clasificar estudios de RM y priorizar revisiones en entornos de investigacion, siempre con revision humana y sin uso clinico.
- Generacion de datasets con etiquetas auxiliares: pre-etiquetar imagenes para acelerar la anotacion experta, midiendo la concordancia con radiotologos.
- Educacion y demostracion tecnica: ejemplo end-to-end de modelo medico publicado con interfaz tipada, verificacion de integridad de pesos y metricas con intervalos de confianza.
- Auditoria de sesgos y rendimiento por subgrupos: el protocolo de cortes y pacientes permite estimar variabilidad del modelo entre pacientes y adquisiciones en estudios academicos.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre la particion 5 (balanced accuracy con intervalo al 95 % por remuestreo de cortes; el autor advierte que un remuestreo por pacientes produce un intervalo mas ancho):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,940 (IC 95 %: 0,920 a 0,959) |
| Accuracy | 0,949 |
| Macro F1 | 0,942 |
| Datos de test | Particion 5 del protocolo brain/figshare-fold5@v1 |
| Datos de entrenamiento de la sonda | 2421 filas (particiones 1 a 4) |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo no declara tamano de los pesos del codificador; depende del backbone MedSigLIP-448 cargado externamente).
- GPU recomendadas: no disponible; el autor no especifica requisitos.
- Cabeza lineal: es una regresion logistica de scikit-learn; su inferencia es trivial en CPU.
- Encoder: al cargar `google/medsiglip-448` en tiempo de ejecucion, los requisitos reales son los del backbone (no publicados en esta ficha).
- Opciones de despliegue: paquete `tysirai` (`tysirai.load("hf://tysirai/MedSigLIP-448-Figshare-fold5@v1")`); soporte en vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.
- Cuantizacion: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedSigLIP-448-Figshare-fold5 (este) | Encoder congelado + head lineal | 3 (meningioma, glioma, pituitario) | Imagen 448 px | Pesos: Health AI Developer Foundations ToU | Hugging Face, via tysirai |
| MedSigLIP-448 (google) | Backbone vision-lenguaje | Sin head de clasificacion | Imagen 448 px | Health AI Developer Foundations ToU | Hugging Face |
| Sondas fold1 a fold4 del mismo protocolo | Igual que este, entrenadas con otras particiones | 3 | Imagen 448 px | Igual | Hugging Face (tysirai/MedSigLIP-448-Figshare = fold 1) |

No hay en la informacion disponible otros clasificadores comparables con cifras publicadas.

## Limitaciones y advertencias

- Uso exclusivamente investigador; el autor indica explicitamente "Research use only; not for diagnosis".
- No evaluar esta sonda sobre otra particion distinta de fold5: se entreno con fold1 a fold4, por lo que puntuar sobre ellas filtra datos de entrenamiento.
- Los intervalos de confianza por cortes son mas estrechos que los que se obtendrian remuestreando pacientes; el autor lo advierte.
- Riesgo de alucinacion: no aplica en sentido generativo (no genera texto), pero si puede producir clasificaciones erroneas con alta confianza; no se dan calibraciones ni curvas de fiabilidad.
- Sesgos: no disponibles; los datos probienen de Figshare y no se documentan distribuciones demograficas ni por tipo de escaner.
- Restriccion de licencia: los pesos del codificador estan sujetos a los Health AI Developer Foundations Terms of Use, que pueden limitar uso comercial; el codigo de transformers es Apache-2.0.
- La head sigue la licencia de pesos del repo (ToU) segun la model card.
- El repo no aloja los pesos del encoder; cualquier fallo de red o cambio en el commit fijado impide cargar el modelo.
- El nombre "448" indica resolucion de entrada de 448 px; imagenes a otra resolucion requeriran redimensionado y pueden alterar el rendimiento.
- No hay informacion sobre idiomas ni capacidades multimodales en esta sonda concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MedSigLIP-448-Figshare-fold5
- Backbone original: https://huggingface.co/google/medsiglip-448
- Commit fijado del backbone: https://huggingface.co/google/medsiglip-448/commit/9cea28a1a1195f665105faa6e8544c112fd960a4
- Paper: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201 (2025): https://arxiv.org/abs/2507.05201
- Dataset de la sonda: tysirai/Figshare-Brain-Tumor-Cls@v1 (referenciado en la model card; no se incluye URL directa)
- Otras sondas del protocolo: tysirai/MedSigLIP-448-Figshare (fold 1)
- Receta de entrenamiento: src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml (no se incluye URL directa)
