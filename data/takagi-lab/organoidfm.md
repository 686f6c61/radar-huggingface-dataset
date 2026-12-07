# takagi-lab/OrganoidFM

## Resumen

OrganoidFM (OrgFM) es una familia de pesos publicada por takagi-lab (Yu Takagi) que acompaña al artículo *Adapting Vision Transformers to Organoid Imaging*, presentado en NeurIPS 2026. El trabajo aborda un problema concreto: los modelos de visión de propósito general (DINOv2, DINOv3, MAE, CLIP, CellPose-SAM) no están especializados en imágenes de organoides, un dominio de microscopía con características morfológicas y de textura muy distintas a las fotografías naturales con las que se preentrenan estos backbones.

La propuesta central es el *continual pre-training* de adaptadores bottleneck muy pequeños (92.208 parámetros para los adaptadores de 24 capas) sobre un backbone ViT-B congelado, usando aprendizaje autosupervisado SimCLR sobre 144.339 imágenes de organoides. El resultado es OrgFM-d2 (sobre DINOv2) y OrgFM-d3 (sobre DINOv3), junto con variantes de comparación (LoRA, fine-tuning completo, adaptadores sobre MAE, CLIP y CellPose-SAM).

Es relevante porque demuestra que se puede especializar un ViT-B en un dominio científico con un coste de parámetros mínimo (0,4 MB de adaptadores) manteniendo el backbone intacto, lo que facilita el despliegue y la reproducibilidad. El repositorio incluye además los pesos completos de las variantes comparadas en el paper, lo que lo convierte en un recurso útil para investigación en visión aplicada a biología.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B) congelado con adaptadores bottleneck; variantes sobre DINOv2, DINOv3, MAE, CLIP y CellPose-SAM |
| Parametros totales | Backbone ViT-B (aprox. 86M) + adaptadores de 92.208 parámetros (variantes OrgFM); variantes full-FT con 346 MB de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 518x518 con normalización ImageNet) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Mixta: MIT para los pesos entrenados por los autores, más la licencia de cada modelo base (Apache-2.0 para DINOv2, DINOv3 License para DINOv3, CC BY-NC 4.0 para MAE, MIT para CLIP) |
| Formato de pesos | `.pth` (PyTorch); adaptadores de 0,4 MB o pesos completos de hasta 346 MB |

## Arquitectura y entrenamiento

La arquitectura se basa en un ViT-B congelado al que se le insertan 24 adaptadores bottleneck (92.208 parámetros en total) en las capas del transformer. El entrenamiento consiste en *continual pre-training* autosupervisado con SimCLR sobre un pool de 144.339 imágenes de organoides, con resolución de parche 128 y entrenamiento de 25 épocas. Los hiperparámetros varían por variante: OrgFM-d2 usa learning rate 1e-4 y batch size 128; OrgFM-d3 usa learning rate 2e-4 y batch size 512.

Las variantes comparadas en el paper incluyen LoRA de rango 2 sobre qkv (pesos fusionados, 346 MB), fine-tuning completo de DINOv2 (346 MB), adaptadores sobre MAE ViT-B/16 (344 MB con backbone incluido), adaptadores sobre CLIP de OpenAI (0,4 MB) y adaptadores sobre CellPose-SAM (48 adaptadores, 245.856 parámetros, 1,1 MB). La innovación técnica destacable es la eficiencia paramétrica: se especializa el modelo en el dominio de organoides sin tocar el backbone, lo que reduce el coste de almacenamiento y permite reutilizar los checkpoints base de DINOv2/DINOv3 descargados de `torch.hub` y Meta.

## Capacidades

- Extracción de características visuales de imágenes de organoides mediante `extract_features(images)` con entrada `[B, 3, 518, 518]` y normalización ImageNet.
- Adaptación de dominio autosupervisada sin etiquetas (SimCLR) sobre imágenes de microscopía.
- Compatibilidad con múltiples backbones base: DINOv2, DINOv3, MAE, CLIP y CellPose-SAM.
- Variantes de segmentación/instancia vía CellPose-SAM con adaptadores.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo thinking, visión generativa, audio ni razonamiento multi-paso.

## Casos de uso

- Extracción de embeddings para clasificación de organoides: usar `extract_features` sobre imágenes de 518x518 para alimentar un clasificador lineal o kNN que distinga fenotipos o condiciones experimentales.
- Búsqueda por similitud en bases de datos de imágenes de organoides: los embeddings de OrgFM permiten construir índices vectoriales para recuperar imágenes morfológicamente similares en repositorios de microscopía.
- Segmentación de organoides con CellPose-SAM + adaptador: la variante adaptada mejora la delimitación de instancias en imágenes de laboratorio frente al modelo base sin adaptar.
- Control de calidad en pipelines de cribado (screening): detección de imágenes atípicas o artefactos mediante distancias en el espacio de embeddings.
- Preentrenamiento para tareas downstream con pocas etiquetas: al ser adaptadores ligeros sobre un backbone congelado, se puede reutilizar como inicialización en tareas de biología celular con datasets pequeños.
- Reproducción de experimentos del paper: cargar las configuraciones YAML de `configs/backbone/` para replicar los resultados de OrgBench y comparar variantes (LoRA, full-FT, MAE, CLIP).
- Investigación en adaptación de dominio: usar el código y los pesos como baseline para estudiar eficiencia paramétrica en dominios científicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la lista de resultados en el dataset `takagi-lab/orgbench` y al repositorio de código, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un ViT-B con entrada 518x518 se estima un consumo moderado (del orden de pocos GB), aunque no se confirma en la información.
- GPU recomendadas: no disponible. Por el tamaño del backbone (ViT-B) es plausible su ejecución en GPUs consumer, pero no se especifica.
- ¿Cabe en consumer GPU? No confirmado en la información proporcionada.
- Opciones de despliegue: PyTorch con el repositorio oficial (`github.com/yu-takagi/OrganoidFM`), cargando backbones vía `torch.hub` (DINOv2), `open_clip` (CLIP) y el paquete `cellpose` (CellPose-SAM). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros adaptados | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|
| OrgFM-d2 | 92.208 (adaptadores) | DINOv2 ViT-B/14 | MIT + Apache-2.0 | Hugging Face |
| OrgFM-d3 | 92.208 (adaptadores) | DINOv3 ViT-B/16 | MIT + DINOv3 License | Hugging Face |
| DINOv2-LoRA | Pesos fusionados (346 MB) | DINOv2 ViT-B/14 | Apache-2.0 | Hugging Face |
| DINOv2-Full-FT | Pesos completos (346 MB) | DINOv2 ViT-B/14 | Apache-2.0 | Hugging Face |
| MAE + adapter | 92.208 + backbone MAE (344 MB) | MAE ViT-B/16 | CC BY-NC 4.0 | Hugging Face |
| CLIP + adapter | 92.208 (adaptadores) | CLIP ViT-B | MIT | Hugging Face |
| CellPose-SAM + adapter | 245.856 (48 adaptadores) | CellPose-SAM | Ver repositorio Cellpose | Hugging Face |

La comparativa se limita a las variantes incluidas en el propio repositorio; no se dispone de datos de rendimiento comparado con otros modelos de visión especializados en organoides en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto, no soporta generación, tool calling ni agentes.
- Dependencia de checkpoints base externos: DINOv3 y CellPose-SAM deben descargarse por separado antes de cargar los adaptadores.
- Licencia mixta: el uso comercial está condicionado por la licencia del modelo base; en particular, la variante MAE + adapter está bajo CC BY-NC 4.0 (no comercial) y OrgFM-d3 bajo la DINOv3 License.
- Riesgo de sesgo de dominio: entrenado exclusivamente con 144.339 imágenes de organoides de un pool concreto; su generalización a otros tipos de microscopía o preparaciones no está garantizada.
- Riesgo de alucinación no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas fuera de la distribución de entrenamiento.
- Sin datos publicados de benchmarks ni de latencia/throughput en la información disponible, lo que dificulta evaluar su rendimiento en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de validación externa limitado.

## Enlaces

- Hugging Face: https://huggingface.co/takagi-lab/OrganoidFM
- Código: https://github.com/yu-takagi/OrganoidFM
- Dataset OrgBench: https://huggingface.co/datasets/takagi-lab/orgbench
- Paper: *Adapting Vision Transformers to Organoid Imaging*, NeurIPS 2026 (referencia en la model card; enlace directo no disponible)
