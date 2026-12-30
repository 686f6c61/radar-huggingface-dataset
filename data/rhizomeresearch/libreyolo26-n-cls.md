# RhizomeResearch/libreyolo26-n-cls

## Resumen

`RhizomeResearch/libreyolo26-n-cls` es una conversión a JAX/Equinox del modelo de clasificación de imágenes `LibreYOLO26n-cls`, publicado por LibreYOLO y redistribuido por RhizomeResearch dentro de su biblioteca Meristax. Se trata de un modelo de visión por computador de pequeño tamaño (2,88 millones de parámetros, 11,6 MB de pesos) que combina un backbone HGNetv2 con una cabeza de clasificación específica de tarea, entrenado sobre ImageNet.

El modelo no es una release oficial de los autores originales, sino una conversión independiente que traduce los pesos de PyTorch a safetensors con el layout de parámetros de Meristax, verificando la equivalencia numérica frente a la implementación de referencia (error absoluto máximo de 1,81e-05). Su relevancia radica en que permite ejecutar la familia LibreYOLO26 en el ecosistema JAX, algo poco habitual en modelos YOLO, que suelen distribuirse únicamente en formato PyTorch o exportados a ONNX/TensorRT.

La ficha describe un modelo de clasificación de imágenes de propósito general, no un modelo de lenguaje: no hay generación de texto, tool calling ni capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetv2 backbone + cabeza de clasificación (familia LibreYOLO26) |
| Parametros totales | 2.885.264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 3 × 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en float32; el cargador de Meristax acepta `dtype=` para cambiar la precisión al cargar) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26; no es la licencia de Meristax) |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

LibreYOLO26 empareja un backbone HGNetv2 con cabezas específicas por tarea. En el caso de las tareas densas (detección, segmentación de instancias, pose, detección orientada DOTA), el modelo usa un cuello CSP-PAFPN y NMS por clase; la variante `-cls` aquí presentada es la cabeza de clasificación de ImageNet. La familia completa incluye además variantes COCO, DOTA y preentrenamiento en Objects365, según la model card.

La conversión a Meristax preserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables del modelo original. El `config.json` incluye un registro de validación con replay en doble precisión de la cabeza cruda y las diferencias en float32 frente a la deriva de fusión de PyTorch. Los pesos provienen del checkpoint `LibreYOLO26n-cls.pt` (revisión `be9a46ce9147f6852c5e9ccb1d745babcc631205`, SHA-256 `b8f0e817321e6a21cc9d246ce4efc71a5a13778daf3720e132a5bc6bc4c23958`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF/DPO (poco habitual en modelos de visión).

## Capacidades

- Clasificación de imágenes RGB de 224 × 224 píxeles con normalización de ImageNet.
- Extracción de características visuales mediante el backbone HGNetv2.
- Inferencia en JAX/Equinox con `jax.vmap` para procesar lotes (el modelo acepta un ejemplo sin batch por defecto).
- Carga de pesos con verificación de digest SHA-256 de cada fichero descargado.
- Cambio de precisión y dispositivo al cargar mediante los argumentos `dtype=` y `device=`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni modo de razonamiento (thinking).

## Casos de uso

- Clasificación de imágenes en pipelines de JAX: el modelo se integra directamente en código JAX/Equinox sin necesidad de puentes PyTorch, lo que simplifica despliegues en entornos ya basados en JAX.
- Etiquetado automático de datasets de visión: con 2,88 M de parámetros y 11,6 MB de pesos, puede ejecutarse en CPU para preetiquetar grandes volúmenes de imágenes antes de un entrenamiento supervisado.
- Filtrado rápido de contenido en servidores: la entrada fija de 224 × 224 y el tamaño reducido permiten clasificar flujos de imágenes en tiempo real con baja latencia.
- Prototipado de investigación en visión: sirve como baseline ligero para comparar técnicas de aumento de datos, destilación o ajuste fino sobre ImageNet.
- Clasificación en dispositivos con recursos limitados: el tamaño del checkpoint (11,6 MB) lo hace apto para Raspberry Pi o dispositivos embebidos con JAX compilado.
- Componente de un sistema multimodal mayor: puede actuar como codificador visual en arquitecturas Meristax que combinen visión y otros módulos, aprovechando que la biblioteca es multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de validación de la conversión: error absoluto máximo de 1,81e-05 y error absoluto medio de 4,13e-06 frente a la implementación upstream en PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (2,88 M de parámetros ≈ 11,6 MB de pesos más activaciones de una imagen de 3 × 224 × 224).
- GPU recomendadas: cualquier GPU con soporte JAX (A100, H100, RTX 4090, RTX 3090, T4). El modelo es lo bastante pequeño para que la GPU no sea un cuello de botella.
- Cabe en cualquier GPU consumer, incluidas GTX 1060 o superiores, y también en CPU.
- Opciones de despliegue: biblioteca Meristax (`meristax.from_pretrained` o `libreyolo26_n_cls(pretrained=True)`), con soporte de `jax.vmap` para lotes. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (son formatos orientados a LLM o no aplicables).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RhizomeResearch/libreyolo26-n-cls | 2,88 M | Imagen 3 × 224 × 224 | Apache 2.0 | Hugging Face (conversión JAX/Equinox) |
| LibreYOLO/LibreYOLO26n-cls | no disponible | Imagen 3 × 224 × 224 | Apache 2.0 | Hugging Face (upstream, PyTorch) |
| Otras variantes LibreYOLO26 (detección, segmentación, pose, DOTA) | no disponible | Imagen variable | Apache 2.0 | Hugging Face / GitHub de LibreYOLO |

La comparativa se limita a la propia familia LibreYOLO26 porque la información disponible no incluye datos de modelos de clasificación alternativos (ResNet, EfficientNet, MobileNet) que permitan una comparación numérica rigurosa. La diferencia principal entre esta ficha y el upstream es el formato: JAX/Equinox con safetensors frente a PyTorch.

## Limitaciones y advertencias

- Es una conversión independiente, no una release oficial de LibreYOLO; los autores originales no respaldan ni han revisado esta versión.
- La licencia Apache 2.0 se hereda de LibreYOLO26 y puede cambiar upstream; conviene verificar el fichero LICENSE enlazado antes de uso comercial.
- No se dispone de métricas de precisión (top-1, top-5) sobre ImageNet en la información proporcionada, por lo que no se puede evaluar su rendimiento absoluto frente a otros clasificadores.
- Modelo de visión sin componente lingüístico: no admite prompts, instrucciones ni generación de texto.
- Entrada fija de 224 × 224 píxeles con normalización de ImageNet; imágenes de otras resoluciones o dominios requieren preprocesado específico.
- Riesgo de sesgo heredado del dataset de entrenamiento (ImageNet) y de las clases cubiertas por el upstream; no se documenta el desglose de clases.
- El modelo acepta un ejemplo sin batch por defecto; para lotes hay que usar `jax.vmap` explícitamente.
- No se documentan requisitos de versión de JAX/Equinox ni compatibilidad con versiones concretas de Meristax.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-n-cls
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26n-cls
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Apache 2.0 de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
