# tysirai/ViT-L-IN21k

## Resumen

ViT-L-IN21k es un modelo de extracción de características visuales publicado por TysirAI dentro de su plataforma de modelos "hosted". Se trata de un Vision Transformer grande (ViT-L/16, parches de 16x16) con 1.024 dimensiones de embedding, derivado del checkpoint AugReg de timm entrenado primero en ImageNet-21k y luego ajustado en ImageNet-1k. En esta versión se elimina la cabeza clasificadora de ImageNet y se expone directamente el token de clase tras la última normalización como vector de características.

El modelo está etiquetado para la tarea `medical/retina/embedding`, pero su propósito real dentro del catálogo de TysirAI es servir como línea base (baseline) para encoders de retina: es un ViT que nunca ha visto imágenes de retina, por lo que permite medir cuánto aporta el preentrenamiento específico de retina de otros encoders comparándolo con este. Es relevante para desarrolladores que necesitan un extractor de features genérico, reproducible y con licencia permisiva para construir pipelines de búsqueda, clustering o clasificación de imágenes médicas por transferencia.

La ficha técnica es breve: el repositorio pesa 0,0 GB porque no copia los pesos, sino que referencia el checkpoint de timm en un commit concreto. La licencia es Apache-2.0 para código y pesos, con la salvedad de que los datos de entrenamiento (ImageNet) quedan sujetos a sus términos de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16, parches 16x16) |
| Parametros totales | no disponible (el checkpoint de referencia ViT-L/16 de timm ronda los 300 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; la model card no indica resolución de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: ImageNet terms of access |
| Formato de pesos | safetensors (referenciado externamente; el repo no los copia) |

Interfaz declarada: entrada `images` de tipo `image`; salida `features` con forma `Tensor(B, F)`, donde F = 1.024.

## Arquitectura y entrenamiento

El modelo es un ViT-L/16 supervisado procedente del ecosistema timm, concretamente el checkpoint `vit_large_patch16_224.augreg_in21k_ft_in1k`. La arquitectura sigue el diseño estándar de Vision Transformer: división de la imagen en parches de 16x16, proyección lineal, codificación posicional y pila de bloques de atención multicabeza. El entrenamiento siguió el esquema AugReg descrito por Steiner et al. (TMLR 2022): preentrenamiento en ImageNet-21k con aumento de datos y regularización agresivas, seguido de ajuste fino en ImageNet-1k. En esta versión se descarta la cabeza de clasificación y se devuelve el token de clase tras la última capa de normalización, con 1.024 dimensiones.

No hay RLHF, DPO ni entrenamiento específico de retina. La model card indica una fidelidad numérica respecto al checkpoint original de timm: sobre 8 imágenes sintéticas de 256x320, las features coinciden con el original (cargando el mismo fichero con `pretrained=True` y la misma transformación) dentro de 0.0e+00, con tolerancias declaradas de atol 0.001 y rtol 0 en el conjunto de fidelidad.

## Capacidades

- Extracción de embeddings de imagen: devuelve un vector de 1.024 dimensiones por imagen (token de clase tras la normalización final).
- Representación genérica de imágenes naturales aprendida sobre ImageNet-21k + ImageNet-1k.
- Uso como encoder congelado para transferencia: clasificación lineal, búsqueda por similitud, clustering o detección de anomalías sobre características precalculadas.
- Línea base de comparación contra encoders preentrenados en retina (su función declarada dentro del catálogo TysirAI).
- No incluye cabeza de clasificación, por lo que no produce etiquetas directamente.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Línea base para evaluar preentrenamiento en retina: extraer features con este ViT y compararlas frente a encoders específicos de retina para cuantificar la ganancia del dominio médico en tareas de clasificación o recuperación.
- Búsqueda de imágenes por similitud: indexar un corpus de imágenes con los embeddings de 1.024 dimensiones y construir un motor de recuperación vectorial (FAISS, Milvus) usando distancia coseno.
- Clasificación por transferencia con pocas etiquetas: entrenar un clasificador lineal o una regresión logística sobre los embeddings extraídos para tareas de imagen natural o médica con dataset pequeño.
- Clustering y exploración de datasets: agrupar imágenes no etiquetadas para detectar duplicados, subconjuntos o anomalías antes de entrenar otros modelos.
- Detección de anomalías visuales: comparar la distancia de un embedding nuevo a la distribución de referencia para señalar imágenes fuera de distribución.
- Prototipado rápido de pipelines de visión: sustituir el encoder en una canalización de extracción de características sin reentrenar, usando la API `tysirai.load("hf://tysirai/ViT-L-IN21k@v1")`.
- Verificación de fidelidad y reproducibilidad: usar el conjunto `fidelity` declarado para comprobar que la integración reproduce el checkpoint original de timm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta una comparación de fidelidad numérica frente al checkpoint de timm (coincidencia dentro de 0.0e+00 en 8 imágenes sintéticas de 256x320), no métricas de precisión en tareas aguas abajo.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; para un ViT-L/16 de referencia se sitúa en el orden de 4-8 GB en fp32 con lotes pequeños, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la única ruta documentada es la librería `tysirai` con carga desde `hf://tysirai/ViT-L-IN21k@v1`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (modelos de imagen, fuera de esos motores).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/ViT-L-IN21k | no disponible (ViT-L/16 de timm) | embedding de 1.024 dims | Apache-2.0 | HF (referencia al checkpoint de timm) |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | ViT-L/16 | embedding de 1.024 dims + cabeza ImageNet-1k | Apache-2.0 | HF (pesos completos) |
| Encoders preentrenados en retina del catálogo TysirAI | no disponible | no disponible | no disponible | HF |

La diferencia principal frente al checkpoint original de timm es que aquí se elimina la cabeza de clasificación y se expone solo el vector de características, y que los pesos se referencian en un commit concreto en lugar de copiarse al repositorio.

## Limitaciones y advertencias

- El modelo no ha visto ninguna imagen de retina; su uso en el dominio médico es únicamente como línea base, no como solución entrenada.
- Restricción explícita de la model card: uso solo para investigación, no para diagnóstico.
- Los datos de entrenamiento (ImageNet) están sujetos a sus términos de acceso, lo que puede condicionar derivados comerciales.
- Riesgo de sesgo heredado de ImageNet-21k/1k (sesgos de representación, categorías de objetos occidentales), no documentado por el autor.
- No se indican resolución de entrada, normalización ni transformaciones obligatorias en la model card (solo se menciona que la fidelidad se comprobó con "la misma transformación" que timm), lo que exige consultar el pipeline de referencia.
- El repositorio pesa 0,0 GB y depende de pesos externos; un cambio o eliminación del commit referenciado (`0930ab3...`) rompería la carga.
- No hay datos de benchmarks, latencia, memoria ni cuantizaciones, por lo que la planificación de infraestructura requiere medición propia.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k
- Checkpoint de referencia en timm: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Paper de AugReg: Steiner et al., How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers, TMLR 2022
- Código original de Vision Transformer: https://github.com/google-research/vision_transformer
- Ejemplos de TysirAI: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/retina/normal.jpg
