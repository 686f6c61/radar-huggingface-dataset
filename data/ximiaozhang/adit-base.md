# XimiaoZhang/ADiT-Base

## Resumen

ADiT-Base es un backbone transformer ligero disenado especificamente para deteccion visual de anomalias (visual anomaly detection, VAD). Lo desarrolla XimiaoZhang y forma parte de la familia ADiT (Anomaly-Distilled Lightweight Transformers), que incluye las variantes Small, Base y Large. El modelo resuelve el problema de extraer caracteristicas de imagen utiles para detectores de anomalias basados tanto en recuperacion (retrieval) como en reconstruccion, sin la sobrecarga computacional de los backbones tipo ViT de gran tamano habituales en este campo.

Con solo 5,49 millones de parametros y 192 canales de caracteristica, ADiT-Base se posiciona como una alternativa eficiente a los extractores de caracteristicas preentrenados de gran escala (DINOv2, ViT-L, etc.) que dominan el estado del arte en deteccion de anomalias. Produce simultaneamente un token global de imagen (192 dimensiones) y tokens densos por parche (1024 tokens de 192 dimensiones para entradas de 512x512 con parches de 16x16).

La relevancia actual del modelo radica en su eficiencia: permite desplegar pipelines de inspeccion visual industrial en hardware modesto manteniendo resultados competitivos en MVTec-AD (I-AUC de 99,2 en deteccion multi-clase basada en recuperacion). Esta publicado bajo licencia Apache-2.0 con pesos en safetensors y codigo asociado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer ligero (ADiT, destilacion de anomalias) |
| Parametros totales | 5.499.088 (5,49 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada 512x512, 1024 parches) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | en (etiqueta de idioma de la model card; el modelo procesa imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, model_with_heads.safetensors) |
| Canales de caracteristica | 192 |
| Tamano de parche | 16 |
| Resolucion de entrada de ejemplo | 512x512 (1024 parches) |
| Salidas | x_norm_clstoken [1, 192], x_norm_patchtokens [1, 1024, 192] |

## Arquitectura y entrenamiento

ADiT-Base es un vision transformer ligero cuyo entrenamiento emplea una estrategia de "destilacion de anomalias" (anomaly distillation), descrita en el paper "Anomaly-Distilled Lightweight Transformers for Visual Anomaly Detection" (arXiv:2508.12931). El modelo actua como backbone extractor de caracteristicas: genera un token global de clase (CLS) y un conjunto de tokens densos por parche, pensados para alimentar detectores de anomalias basados en recuperacion de referencias normales o en modulos de reconstruccion. La arquitectura usa parches de 16x16 y 192 canales de caracteristica, lo que explica su reducido numero de parametros.

El repositorio de Hugging Face incluye dos ficheros de pesos: `model.safetensors` (solo backbone, para extraccion de caracteristicas) y `model_with_heads.safetensors` (backbone mas cabezas de proyeccion, para continuar el entrenamiento). La conversion preserva nombres, formas, dtypes y valores de los tensores, y se documenta con hashes SHA-256 en `weights_manifest.json`. Los ficheros contienen unicamente pesos del modelo, no estado de optimizador ni de scheduler. El entrenamiento completo requiere pesos de profesor (teacher weights) segun el README del proyecto en GitHub. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO (tecnicas no habituales en vision).

## Capacidades

- Extraccion de caracteristicas de imagen: token global de 192 dimensiones y tokens densos por parche (1024 x 192) para imagenes de 512x512.
- Deteccion visual de anomalias: sirve como backbone tanto para metodos basados en recuperacion (retrieval) como en reconstruccion.
- Deteccion multi-clase: los resultados reportados corresponden a un ajuste multi-clase (varias categorias de objeto con un unico modelo).
- Extraccion de caracteristicas sin cabezas de proyeccion ni pesos de profesor.
- Fine-tuning personalizado: dispone de pesos con cabezas y script de restauracion de checkpoint para reentrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente visual).
- No tiene capacidades multilingues, de generacion de texto, codigo ni matematicas.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Inspeccion visual industrial en linea de produccion: el modelo extrae caracteristicas densas por parche que un detector basado en recuperacion compara con referencias normales, permitiendo localizar defectos en piezas fabricadas con un coste computacional muy bajo (5,49 M de parametros).
- Control de calidad en fabricacion electronica: con deteccion multi-clase, un unico backbone puede cubrir varias categorias de componente (PCB, chips, conectores), reduciendo el numero de modelos desplegados.
- Deteccion de anomalias en imagenes medicas o microscopicas: los tokens por parche permiten generar mapas de anomalia a resolucion de parche (16x16 px sobre entrada de 512x512), util para localizar regiones sospechosas.
- Despliegue en dispositivos de borde (edge): su tamano reducido permite ejecutar la extraccion de caracteristicas en GPUs de consumo o incluso CPU, habilitando inspeccion en camaras o PLC con capacidad de computo limitada.
- Preentrenamiento base para investigacion en VAD: al ser un backbone ligero con pesos publicados y codigo de entrenamiento, sirve como punto de partida para experimentar con nuevas cabezas de deteccion o funciones de perdida.
- Prototipado rapido de pipelines de inspeccion: el script `extract_features.py` y la integracion con `torchvision` permiten montar un extractor funcional en pocas lineas para validar un caso de uso antes de invertir en modelos mayores.
- Aumento de datasets de anomalias: las caracteristicas extraidas pueden usarse para clustering, recuperacion de casos similares o preetiquetado en flujos de anotacion.

## Benchmarks y rendimiento

Resultados reportados por el proyecto en MVTec-AD con deteccion multi-clase basada en recuperacion (porcentaje). Son resultados del proyecto, no una evaluacion de benchmark independiente realizada para esta ficha.

| Metrica | ADiT-Base |
|---|---|
| I-AUC | 99,2 |
| P-AP | 74,6 |
| PRO | 96,2 |

No se han publicado en la informacion disponible resultados comparativos de ADiT-Base frente a otros backbones (DINOv2, ViT, EfficientAD, etc.) ni desgloses por categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el backbone (5,49 M de parametros, aproximadamente 22 MB de pesos); el consumo real lo domina el tamano del lote y de las activaciones, no los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes se recomienda RTX 3090/4090, A100 o H100 por throughput, no por memoria.
- Cabe holgadamente en GPU de consumo (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por imagen.
- Opciones de despliegue: PyTorch nativo con el codigo del repositorio `cnulab/ADiT`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no aplicables a este backbone).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni especificaciones de modelos comparables de la misma categoria (backbones ligeros para deteccion visual de anomalias) que permitan una comparacion rigurosa. La model card solo referencia las otras variantes de la propia familia:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ADiT-Small | no disponible | parches 16, entrada 512x512 (ejemplo) | Apache-2.0 | Hugging Face |
| ADiT-Base | 5,49 M | parches 16, entrada 512x512 (ejemplo) | Apache-2.0 | Hugging Face |
| ADiT-Large | no disponible | no disponible | Apache-2.0 | Hugging Face |

Comparacion con alternativas externas (DINOv2, EfficientAD, PatchCore): no disponible.

## Limitaciones y advertencias

- Es un extractor de caracteristicas, no un detector completo: para detectar anomalias se necesita ademas un modulo de recuperacion con referencias normales o un modulo de reconstruccion entrenado.
- Los resultados de MVTec-AD son los reportados por el proyecto; no han sido verificados de forma independiente y pueden no generalizar a otros dominios o datasets.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y su etiqueta de idioma "en" no implica capacidades linguisticas.
- `config.json` es metadatos descriptivos, no una integracion con Transformers AutoModel; no se puede cargar con `AutoModel.from_pretrained`.
- Requiere el codigo fuente del proyecto `cnulab/ADiT` y una version compatible de PyTorch y torchvision; la carga estricta del state dict falla si no se usa la clase de modelo correcta.
- El fine-tuning requiere pesos de profesor y preparacion de dataset segun el README de GitHub; los ficheros publicados no incluyen estado de optimizador ni scheduler.
- Riesgo de sesgo y alucinacion en el sentido generativo: no aplica; el riesgo principal es la sensibilidad al dominio (iluminacion, camara, materiales) y la necesidad de referencias normales representativas.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene revisar las dependencias del proyecto (PyTorch, torchvision) y las condiciones de los datasets usados en el entrenamiento, no detalladas en la informacion disponible.
- Sin datos publicados sobre cuantizacion, latencia o throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XimiaoZhang/ADiT-Base
- Variante Small: https://huggingface.co/XimiaoZhang/ADiT-Small
- Variante Large: https://huggingface.co/XimiaoZhang/ADiT-Large
- Paper (arXiv:2508.12931): https://arxiv.org/abs/2508.12931
- Codigo fuente: https://github.com/cnulab/ADiT
