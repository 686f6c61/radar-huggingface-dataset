# tysirai/MedSigLIP-448-Figshare-fold5

## Resumen
MedSigLIP-448-Figshare-fold5 es una sonda lineal de clasificacion multiclase de imagenes medicas publicada por TysirAI bajo el identificador tysirai/MedSigLIP-448-Figshare-fold5. No es un modelo entrenado de extremo a extremo: reutiliza el codificador MedSigLIP-448 de Google (google/medsiglip-448) congelado y le anade una cabeza de regresion logistica de scikit-learn que distingue tres tipos de tumor cerebral (meningioma, glioma y tumor pituitario) sobre datos de Figshare.

El modelo resuelve una tarea concreta de clasificacion de imagenes medicas por lotes a partir de una entrada de imagen y devuelve logits, probabilidades y etiqueta por muestra. Su relevancia es metodologica: forma parte de una validacion cruzada de cinco pliegues, de modo que cada pliegue se entreno sin los datos que luego se usan para evaluarlo, y se publica con la receta reproducible (probe/1) y con fidelidad numerica declarada frente a las salidas de referencia.

El repositorio no almacena los pesos del codificador: la carpeta solo contiene la cabeza lineal y el grafo carga los pesos desde google/medsiglip-448 en un commit fijado (9cea28a1a1195f665105faa6e8544c112fd960a4) con comprobacion SHA-256. Esta es la quinta sonda de la validacion cruzada y el autor advierte explicitamente de que no debe puntuarse en otros pliegues porque se entreno con ellos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagenes MedSigLIP-448 congelado mas cabeza de regresion logistica lineal (probe/1) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el repo pesa 0.0 GB porque los pesos del codificador no se alojan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificacion de imagenes, sin contexto de texto) |
| Tipos de cuantizacion | No disponible (safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | Health AI Developer Foundations terms of use (pesos); codigo Apache-2.0; datos de entrenamiento no publicados y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (cabeza lineal en el repositorio; codificador cargado externamente) |

## Arquitectura y entrenamiento
El componente central es MedSigLIP-448, un codificador de vision-lenguaje de la familia SigLIP con resolucion de entrada de 448 pixeles, desarrollado por Google y distribuido bajo los Health AI Developer Foundations terms of use. Sobre sus caracteristicas congeladas (slot de salida enc:features) se ajusta una regresion logistica de scikit-learn con estandarizacion de caracteristicas integrada en la cabeza, utilizando C = 0.01. Ese hiperparametro se eligio entre 1e-05, 0.0001, 0.001, 0.01, 0.1, 1 y 10 maximizando balanced accuracy sobre 256 filas (grupos completos, 10 por ciento de los pacientes) de los pliegues fold1 a fold4 con semilla 0, y despues se reentreno sobre las 2.421 filas completas de los cuatro pliegues.

El entrenamiento se ejecuto en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No hay RLHF, DPO ni ajuste del codificador: el proceso es un linear probe clasico. Los datos de entrenamiento son tysirai/Figshare-Brain-Tumor-Cls@v1 (pliegues 1 a 4), de Figshare, mientras que los datos de preentrenamiento del codificador son pares imagen-texto medicos desidentificados y pares imagen-texto de imagenes naturales. Como dato relevante de trazabilidad, la receta empleada (src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml) se publica junto al modelo, aunque el ajuste concreto no registro un commit que contenga su codigo.

## Capacidades
- Clasificacion multiclase de imagenes medicas: devuelve logits (cls:logits, Tensor(B, C)), probabilidades opcionales (cls:probs) y etiqueta opcional (cls:label) por muestra.
- Discriminacion de tres clases de tumor cerebral: meningioma, glioma y tumor pituitario.
- Entrada en lote (dimension B), lo que permite procesar con eficiencia lotes de imagenes RGB.
- Inferencia deterministica con tolerancias de fidelidad declaradas: atol 0.0001 y rtol 0 en cls:probs; atol 0.001 en cls:logits; atol 0 en cls:label.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas ni, en general, modos thinking.
- No se documenta capacidad multilingue ni vision mas alla de la clasificacion de imagen.

## Casos de uso
- Apoyo a la investigacion radiologica: procesar lotes de imagenes de resonancia cerebral y obtener probabilidades por tipo de tumor para analisis retrospectivos o estudios de prevalencia, aprovechando que la entrada admite lotes (Tensor(B, C)).
- Validacion de pipelines de imagen medica en investigacion: usar la sonda como componente de referencia con fidelidad numerica declarada (atol 0.0001 en probabilidades) para comprobar que un pipeline reproduce salidas esperadas.
- Experimentos de validacion cruzada: aprovechar que es el pliegue 5 de una serie de cinco, evaluando solo sobre el pliegue reservado conforme al protocolo brain/figshare-fold5@v1.
- Prototipado de modelos de clasificacion medica: comparar una sonda lineal sobre caracteristicas de MedSigLIP-448 con otras cabezas o codificadores de investigacion.
- Auditoria de metodologia y reproducibilidad: la receta se publica con el repositorio, por lo que puede reejecutarse con el mismo conjunto de datos y el mismo C para verificar resultados.
- Docencia y formacion en machine learning medico: ilustra el patron de codificador congelado mas cabeza lineal y el uso de balanced accuracy y macro F1 en datos desbalanceados.
- Filtrado previo en conjuntos de imagenes no diagnosticadas: por ejemplo, separar lotes de investigacion con sospecha de glioma de otros controles para revisión humana (siempre fuera de cualquier uso diagnostico).

## Benchmarks y rendimiento
| Metrica | Valor | Conjunto |
|---|---|---|
| Balanced accuracy | 0.940 (IC 95 %: 0.920 a 0.959, remuestreando cortes) | Fold 5, protocolo brain/figshare-fold5@v1 |
| Accuracy | 0.949 | Fold 5 |
| Macro F1 | 0.942 | Fold 5 |
| Balanced accuracy (validacion de C) | 0.9910 | 256 filas de 10 % de pacientes de fold1 a fold4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo no es un modelo de lenguaje y solo se reportan metricas de clasificacion de la tarea.

## Requisitos de hardware
- VRAM estimada: no publicada. El codificador MedSigLIP-448 a resolucion 448 es el componente dominante; la cabeza lineal es despreciable. No se documenta el tamano exacto de pesos, por lo que no se puede dar una cifra de VRAM firme.
- Hardware de entrenamiento documentado: NVIDIA L4 (GPU de 24 GB) con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16; este dato corresponde al ajuste de la sonda, no a la inferencia.
- GPU recomendadas: no disponibles en la documentacion. Por ser una carga de vision a 448 px, GPUs de la clase L4 o superiores son plausibles, pero no es un dato publicado.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; al tratarse de un codificador de vision de 448 px, el uso en tarjetas de consumo es verosimil, pero el autor no lo cuantifica.
- Opciones de despliegue: el paquete tysirai con la llamada tysirai.load("hf://tysirai/MedSigLIP-448-Figshare-fold5@v1"); tambien seria posible reconstruir la cabeza con scikit-learn y el codificador con el codigo de transformers (licencia Apache-2.0), dado que el codificador se carga desde google/medsiglip-448.
- Latencia y throughput: no disponibles. Como referencia, el ajuste se hizo sobre 2.421 filas en una L4, pero no se informa de tiempo de inferencia.

## Comparativa con modelos similares
| Modelo | Tipo | Tarea | Licencia | Parametros | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/MedSigLIP-448-Figshare-fold5 | Codificador congelado mas cabeza lineal | Clasificacion de tumores cerebrales (3 clases) | Health AI Developer Foundations terms of use | No disponible | No aplica | Hugging Face, repo de 0.0 GB (pesos del codificador externos) |
| tysirai/MedSigLIP-448-Figshare (fold 1) | Codificador congelado mas cabeza lineal | Clasificacion de tumores cerebrales (3 clases) | Health AI Developer Foundations terms of use | No disponible | No aplica | Hugging Face |
| google/medsiglip-448 | Codificador vision-lenguaje | Alineamiento imagen-texto (base, sin cabeza) | Health AI Developer Foundations terms of use | No disponible | No aplica | Hugging Face, commit 9cea28a1a1195f665105faa6e8544c112fd960a4 |

No se han encontrado otras alternativas comparables cuantitativamente en la informacion disponible; solo se documentan los tres modelos del mismo linaje.

## Limitaciones y advertencias
- Uso exclusivamente de investigacion: el autor indica "Research use only; not for diagnosis". La salida del ejemplo se califica expresamente como software de ejemplo y no como diagnostico.
- Riesgo de fuga de datos si se evalua incorrectamente: la sonda del pliegue 5 se entreno con fold1, fold2, fold3 y fold4, asi que no debe puntuarse en otro pliegue que no sea fold5.
- Intervalos de confianza optimistas: el cable de 0.920 a 0.959 remuestrea cortes individuales; un tablero que remuestree pacientes completos obtendra un intervalo mas ancho.
- Datos de entrenamiento no publicados en cuanto a composicion de pares imagen-texto del preentrenamiento del codificador; el conjunto de tarea es tysirai/Figshare-Brain-Tumor-Cls@v1 (CC-BY-4.0).
- Licencia de pesos restrictiva: Health AI Developer Foundations terms of use, con obligaciones adicionales frente a una licencia permisiva tipo MIT o Apache-2.0; el codigo del pipeline si es Apache-2.0.
- Trazabilidad del ajuste incompleta: la receta se publica, pero el ajuste concreto no registro un commit que contenga su codigo.
- Sin soporte multilingue ni de texto; al ser una sonda lineal sobtencaracteristicas congeladas, su capacidad para imagenes fuera de la distribucion de Figshare no esta evaluada.
- Riesgo de alucinacion en el sentido generativo no aplica, pero si el riesgo de falsos positivos y negativos en clasificaciones de una tarea clinica sensible; cualquier resultado debe pasar por validacion humana y encuadrarse de forma etica y regulatoria.
- La carpeta del modelo no contiene los pesos del codificador: sin acceso a google/medsiglip-448 en el commit fijado, el modelo no puede ejecutarse; la verificacion SHA-256 es requisito de integridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/MedSigLIP-448-Figshare-fold5
- Codificador original: https://huggingface.co/google/medsiglip-448
- Paper citado: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201 (https://arxiv.org/abs/2507.05201)
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- Licencia de imagen de ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
