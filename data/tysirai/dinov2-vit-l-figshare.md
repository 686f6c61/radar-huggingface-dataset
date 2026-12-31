# tysirai/DINOv2-ViT-L-Figshare

## Resumen

DINOv2-ViT-L-Figshare es un modelo de clasificación de imágenes médicas publicado por TysirAI bajo el identificador `tysirai/DINOv2-ViT-L-Figshare`. No es un modelo entrenado de extremo a extremo: se trata de una sonda lineal (regresión logística multiclase) montada sobre un codificador DINOv2 ViT-L congelado (`timm/vit_large_patch14_dinov2.lvd142m`), ajustada para clasificar imágenes de resonancia magnética cerebral en tres categorías de tumor: meningioma, glioma y tumor pituitario.

El modelo se distribuye como un grafo de inferencia de la librería `tysirai` que carga los pesos del codificador desde su repositorio original en `timm` (con verificación SHA-256) y mantiene localmente solo la cabeza lineal. La tarea declarada es `medical/classification/multiclass`, con licencia Apache-2.0 para código y pesos, y datos de entrenamiento derivados del conjunto Figshare Brain Tumor bajo CC-BY-4.0.

Su relevancia es acotada pero clara: ofrece una línea base reproducible y ligera para clasificación de tumores cerebrales sobre características visuales auto-supervisadas de DINOv2, con métricas publicadas (balanced accuracy 0.891 en el fold 1) y un protocolo de validación documentado. Está marcado explícitamente como uso de investigación, no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-L/14 (DINOv2) congelado + cabeza de regresión logística multiclase (scikit-learn) |
| Parametros totales | No disponible (el codificador ViT-L de DINOv2 se carga desde `timm`; el tamaño del repo local es 0.0 GB porque solo contiene la cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificación de imágenes; no hay idiomas) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: no público, CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (cabeza local); el codificador se carga desde `timm/vit_large_patch14_dinov2.lvd142m` en commit fijado |

## Arquitectura y entrenamiento

El modelo combina un codificador DINOv2 ViT-L/14 preentrenado de forma auto-supervisada sobre LVD-142M (imágenes naturales) con una cabeza lineal de clasificación. El codificador se mantiene congelado y se extraen las características `enc:features`, sobre las que se ajusta una regresión logística multiclase de scikit-learn con estandarización de características plegada en la cabeza. La regularización se seleccionó entre C ∈ {1e-05, 0.0001, 0.001, 0.01, 0.1, 1, 10}, eligiendo C = 1 mediante balanced accuracy sobre un 10% de las filas de entrenamiento agrupadas por paciente (269 filas, balanced accuracy 0.9164), con semilla 0.

El ajuste final se realizó sobre 2.522 filas de los folds 2 a 5 del conjunto `tysirai/Figshare-Brain-Tumor-Cls@v1`, con `max_iter=1000`, `batch_size=32`, en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. La receta empleada es `probe/1` (`dinov2-vitl-figshare-v1.yaml`). No hubo RLHF, DPO ni ajuste fino del codificador; la innovación técnica es precisamente la simplicidad del enfoque: reutilizar características visuales robustas de DINOv2 y una sonda lineal para una tarea médica concreta.

## Capacidades

- Clasificación de imágenes de resonancia magnética cerebral en tres clases: meningioma, glioma y tumor pituitario.
- Salida de logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`).
- Extracción de características visuales mediante el codificador DINOv2 ViT-L subyacente.
- Procesamiento por lotes (`Tensor(B, C)`), con entrada de imagen RGB.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión general más allá de la clasificación entrenada.

## Casos de uso

- Línea base de investigación en clasificación de tumores cerebrales: sirve como referencia reproducible para comparar nuevos modelos o estrategias de aumento de datos sobre el conjunto Figshare Brain Tumor, gracias a su protocolo de folds y métricas documentadas.
- Prototipado rápido de pipelines de clasificación médica: al cargar el codificador desde `timm` y mantener solo una cabeza ligera, permite montar un clasificador funcional en minutos con la API `tysirai.load("hf://tysirai/DINOv2-ViT-L-Figshare@v2")`.
- Evaluación de características auto-supervisadas: útil para medir cuánta información discriminativa aportan las representaciones de DINOv2 ViT-L en imágenes médicas sin necesidad de ajuste fino.
- Extracción de características para modelos posteriores: las características `enc:features` del codificador congelado pueden alimentar otros clasificadores o técnicas de clustering sobre el mismo dominio.
- Docencia y formación en visión por computador médica: ejemplo didáctico de sonda lineal sobre un backbone congelado, con receta y configuración completamente documentadas.
- Verificación de reproducibilidad y fidelidad numérica: el modelo incluye un conjunto de fidelidad con tolerancias (`atol`/`rtol`) para comprobar que la inferencia reproduce los resultados esperados en despliegues propios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Balanced accuracy (fold 1) | 0.891 (intervalo 95%: 0.862–0.918, remuestreando cortes; el intervalo por paciente sería más ancho) |
| Accuracy (fold 1) | 0.895 |
| Macro F1 (fold 1) | 0.881 |
| Balanced accuracy en selección de C (269 filas, 10% agrupado por paciente) | 0.9164 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el codificador ViT-L de DINOv2 se carga desde `timm` y la cabeza lineal es despreciable en memoria.
- GPU recomendadas: el ajuste se realizó en una NVIDIA L4; para inferencia, cualquier GPU con memoria suficiente para ViT-L/14 a resolución de entrada de DINOv2 (no se especifica la resolución exacta).
- Cabe en GPU de consumo: no disponible; depende del codificador ViT-L y de la resolución de entrada, datos no confirmados en la ficha.
- Opciones de despliegue: librería `tysirai` (API `tysirai.load`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/DINOv2-ViT-L-Figshare | Sonda lineal sobre DINOv2 ViT-L | No disponible (cabeza lineal + ViT-L externo) | No aplica | Balanced accuracy 0.891 (fold 1) | Apache-2.0 (código y pesos); datos CC-BY-4.0 | Hugging Face (`tysirai`) |
| timm/vit_large_patch14_dinov2.lvd142m | Codificador DINOv2 ViT-L base | No disponible en la información | No aplica | No disponible | Apache-2.0 | Hugging Face (`timm`) |
| Otras sondas lineales sobre DINOv2 para clasificación médica | Sonda lineal | No disponible | No aplica | No disponible | Variable | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la propia model card indica "Research use only; not for diagnosis". No debe emplearse en decisiones clínicas.
- Sesgos conocidos: no documentados; el conjunto Figshare Brain Tumor puede no representar la distribución de poblaciones, equipos o protocolos de imagen reales.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución o con artefactos.
- Limitaciones de contexto o idioma: no aplica; es un clasificador de imágenes sin capacidades lingüísticas.
- Restricciones de licencia: código y pesos bajo Apache-2.0, pero los datos de entrenamiento no son públicos y están bajo CC-BY-4.0 (Figshare), lo que puede condicionar la redistribución o el uso derivado.
- Caveat de producción: el codificador no se aloja en el repositorio del modelo; se carga desde `timm` en un commit fijado con verificación SHA-256, por lo que la disponibilidad del repositorio externo es una dependencia crítica.
- El intervalo de confianza de la métrica se calcula remuestreando cortes, no pacientes; el propio autor advierte que un intervalo por paciente sería más ancho.
- La versión v2 solo corrige una nota sobre el intervalo de la métrica; el modelo es idéntico a v1.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-Figshare
- Codificador original en timm: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Paper DINOv2 (Oquab et al., TMLR 2024): https://arxiv.org/abs/2304.07193
- Código original DINOv2: https://github.com/facebookresearch/dinov2
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/b1effe72e024a8211349f61881dcacf72b76d93d/src/tysirai/packs/brain/recipes/dinov2-vitl-figshare-v1.yaml
- Ejemplo de uso (imagen de muestra): https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- README de muestras y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
