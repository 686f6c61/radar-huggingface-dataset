# tysirai/BiomedCLIP-Figshare

## Resumen

tysirai/BiomedCLIP-Figshare es un modelo de clasificacion multiclase de imagenes medicas derivado de BiomedCLIP (Zhang et al., arXiv:2303.00915), un modelo multimodal biomedico preentrenado sobre 15 millones de pares imagen-texto cientificos (PMC-15M). Lo publica TysirAI bajo la etiqueta `rebuild`, lo que significa que el encoder original se mantiene congelado y sobre el se anade una cabeza clasificadora lineal propia: regresion logistica sobre caracteristicas estandarizadas, entrenada con scikit-learn.

La tarea concreta es la clasificacion de tumores cerebrales en tres clases (meningioma, glioma y tumor pituitario) a partir de imagenes, entrenada sobre el dataset derivado `tysirai/Figshare-Brain-Tumor-Cls@v1`. En la particion de validacion (fold 1) reporta una balanced accuracy de 0,929 (IC 95 % 0,905-0,950, agregado por paciente), accuracy de 0,930 y macro F1 de 0,920.

Es relevante porque demuestra un patron de reutilizacion de encoders biomedicos fundacionales para tareas de clasificacion especificas con un coste computacional minimo (solo ajusta una cabeza lineal) y con trazabilidad explicita de linaje y licencias. La version v2 elimina la copia redundante de pesos del encoder: en el primer uso descarga el archivo original de Microsoft y regenera un `model.safetensors` identico (mismo SHA-256). El repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiomedCLIP: vision transformer ViT-B/16 como encoder de imagen y PubMedBERT con ventana de 256 tokens como encoder de texto, mas cabeza de regresion logistica lineal anadida |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el brazo textual de BiomedCLIP usa 256 tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada multimodal imagen; el brazo textual es un modelo biomedico en ingles) |
| Licencia | MIT para los pesos; Apache-2.0 para el codigo; datos de entrenamiento: desconocida, con CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (`model.safetensors` + `head.safetensors`), descarga inicial desde el repositorio original de Microsoft (`.bin` de OpenCLIP) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BiomedCLIP: un ViT-B/16 con parches de 16x16 procesa la imagen y un encoder de texto tipo PubMedBERT con 256 tokens procesa la contraparte textual; ambos se alinean mediante aprendizaje contrastivo en el preentrenamiento. En esta `rebuild` el encoder se congela y se anade una cabeza lineal de clasificacion para tres clases. La cabeza es una regresion logistica de scikit-learn sobre caracteristicas estandarizadas (la estandarizacion queda plegada en la propia cabeza), con C = 0,01, elegido por balanced accuracy sobre 269 filas (10 % de los pacientes de los folds 2 a 5, semilla 0), y despues ajustada sobre las 2522 filas de los cuatro folds. La receta de la cabeza es `src/tysirai/packs/brain/recipes/biomedclip-figshare-v1.yaml`.

Los datos de preentrenamiento son PMC-15M (15 millones de pares imagen-texto), y los datos de ajuste de la cabeza provienen de `tysirai/Figshare-Brain-Tumor-Cls@v1`. No se indica el uso de RLHF, DPO ni otros metodos de preferencia, y no hay innovaciones de decodificacion especulativa ni atencion lineal en la informacion disponible. v2 difiere de v1 unicamente en que no incluye copia de los pesos del encoder: la primera carga descarga el archivo original desde Hugging Face y produce el mismo `model.safetensors` (mismo SHA-256); `head.safetensors` contiene solo los tensores que no estan en el archivo original. Requiere una version de TysirAI posterior a v0.1.6 (las anteriores cargan v1). Se incluye un conjunto de fidelidad con tolerancias: `cls:probs` atol 0,0001 y rtol 0; `cls:logits` atol 0,001 y rtol 0; `cls:label` atol 0 y rtol 0.

## Capacidades

- Clasificacion multiclase de imagenes medicas en tres clases: meningioma, glioma y tumor pituitario.
- Salidas numericas explicitas: logits `Tensor(B, C)`, probabilidades `Tensor(B, C)` opcionales y etiqueta `Tensor(B) int64` opcional.
- Inferencia por lotes: el formato `Tensor(B, C)` indica soporte de batch en la entrada `images`.
- Encoder biomedico subyacente (BiomedCLIP) con alineacion imagen-texto procedente del preentrenamiento en PMC-15M; esta rebuild no expone de forma documentada una interfaz texto-imagen.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documentan capacidades de audio ni un modo think.

## Casos de uso

- Triaje asistido de resonancias cerebrales en investigacion: clasificar una imagen en meningioma, glioma o tumor pituitario con probabilidades por clase (0,929 de balanced accuracy en el fold de validacion), util como senal de soporte para estudios retrospectivos.
- Filtrado y anotacion semi-automatica de bases de datos radiologicas: procesar imagenes por lotes (`Tensor(B, C)`) para asignar una etiqueta preliminar y derivar a revision humana las muestras con baja confianza.
- Control de calidad de datasets: aplicar el modelo a un conjunto etiquetado de referencia y usar las discrepancias para detectar errores de anotacion.
- Investigacion sobre transferencia de encoders biomedicos: congelar el encoder BiomedCLIP y ajustar cabezas lineales baratas con scikit-learn, replicando la receta C = 0,01 para comparar el coste de reentrenamientos frente a entrenamiento completo.
- Demos docentes sobre flujos multimodales imagen-texto: ilustrar el uso de un encoder contrastivo biomedico con una cabeza de clasificacion, usando la interfaz `tysirai.load("hf://tysirai/BiomedCLIP-Figshare@v2")`.
- Validacion de pipelines de despliegue reproducibles: comprobar cargas con `model.safetensors` y `head.safetensors`, verificar el SHA-256 y ejecutar el conjunto de fidelidad con las tolerancias documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la evaluacion interna de la cabeza sobre el fold 1 del protocolo `brain/figshare@v1`:

| Metrica | Valor | Intervalo / notas |
|---|---|---|
| Balanced accuracy | 0,929 | IC 95 % 0,905 a 0,950, agregado por paciente |
| Accuracy | 0,930 | no disponible |
| Macro F1 | 0,920 | no disponible |

Seleccion de C = 0,01 por balanced accuracy sobre 269 filas (10 % de pacientes de folds 2 a 5, semilla 0); ajuste final sobre 2522 filas.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 0,3 GB y el encoder es ViT-B/16 (BiomedCLIP); no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros del repo.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria `tysirai` (requiere una version posterior a v0.1.6 para v2); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-Figshare v2 | no disponible (encoder ViT-B/16 + PubMedBERT 256 + cabeza lineal) | no disponible | balanced accuracy 0,929 en fold 1 (tarea cerebro, 3 clases) | MIT (pesos), Apache-2.0 (codigo) | Hugging Face |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | no disponible | 256 tokens de texto | modelo base multimodal, sin cabeza de clasificacion de tumores | no disponible en esta fuente | Hugging Face (repositorio original referenciado) |
| BiomedCLIP v1 (tysirai) | no disponible | no disponible | identico a v2; v2 solo difiere en no incluir copia de los pesos | MIT | Hugging Face |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivo en investigacion; no apto para diagnostico, segun la propia model card.
- Sesgos conocidos: no se documentan. La evaluacion se limita al dataset Figshare de tumores cerebrales y al fold 1, sin estimaciones externas.
- Riesgo de alucinacion: no aplica de forma directa a una tarea de clasificacion, pero la cabeza lineal puede asignar con alta confianza clases incorrectas en imagenes fuera de distribucion.
- La cabeza se ajusto sobre 2522 filas y los resultados provienen de un unico fold de validacion; la generalizacion a otros equipos, poblaciones o modalidades de imagen no esta evaluada.
- Limitaciones de idioma: no disponible; el brazo textual es un modelo biomedico en ingles de 256 tokens.
- Restricciones de licencia: pesos MIT y codigo Apache-2.0, pero los datos de entrenamiento tienen estado desconocido y el dataset Figshare es CC-BY-4.0, lo que exige analizar requisitos de atribucion antes de uso comercial.
- Dependencia de una libreria especifica (`tysirai`) y de una version posterior a v0.1.6; las versiones anteriores cargan v1.
- No se documentan cuantizaciones, contextos extendidos ni despliegue con servidores de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-Figshare
- Paper (BiomedCLIP, arXiv:2303.00915): https://arxiv.org/abs/2303.00915
- Codigo original: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Dataset de ajuste: tysirai/Figshare-Brain-Tumor-Cls@v1 (no disponible URL directa en la informacion proporcionada)
- Dataset de preentrenamiento: PMC-15M (no disponible URL directa en la informacion proporcionada)
