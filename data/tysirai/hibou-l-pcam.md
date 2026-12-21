# tysirai/Hibou-L-PCam

## Resumen

Hibou-L-PCam es un modelo de clasificación multiclase de imágenes de patología publicado por TysirAI bajo el identificador `tysirai/Hibou-L-PCam`. Se trata de un modelo derivado: reutiliza el codificador congelado del vision transformer Hibou-L de HistAI (arXiv:2406.05074) y le añade una cabeza lineal de regresión logística entrenada sobre la partición de entrenamiento de PatchCamelyon (PCam) para detectar tejido metastásico en el centro del parche. El repositorio no aloja los pesos del codificador, sino solo la cabeza lineal; el grafo de ejecución carga `histai/hibou-L` en el commit `31a3b9fe` y verifica su SHA-256.

El modelo resuelve una tarea concreta y acotada: clasificar parches histopatológicos de 96×96 píxeles en dos clases (metástasis presente o ausente), devolviendo logits, probabilidades opcionales y la etiqueta predicha. Es relevante como ejemplo de receta reproducible de evaluación lineal sobre un codificador fundacional de patología, con métricas publicadas en el propio model card (accuracy 0,946, AUROC 0,986, balanced accuracy 0,946 en el protocolo `histo/pcam@v1`).

La arquitectura subyacente es un vision transformer (ViT) de tipo fundacional para patología; el tamaño exacto de parámetros del codificador Hibou-L no se detalla en la información proporcionada. El modelo está marcado explícitamente como de uso exclusivo en investigación, no apto para diagnóstico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer (codificador Hibou-L congelado + cabeza lineal de regresión logística) |
| Parámetros totales | No disponible (el repositorio solo contiene la cabeza lineal; el codificador se carga externamente) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen de parche) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (clasificación de imágenes; sin entrada de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors (cabeza lineal en este repositorio; codificador en `histai/hibou-L`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes compuesto por dos piezas. La primera es el codificador `histai/hibou-L` en su versión sin cambios, un vision transformer fundacional para patología descrito en Nechaev et al. (arXiv:2406.05074), cargado desde su repositorio original en el commit `31a3b9fee16554c8552cb643d311733bce8faf7c` con verificación de SHA-256. La segunda es una cabeza de regresión logística de scikit-learn aplicada sobre características estandarizadas, con la estandarización plegada dentro de la cabeza, parámetro `C = 0.0001`, entrenada sobre las 262.144 imágenes del split de entrenamiento de PCam y con `C` seleccionado por accuracy en el split de validación oficial. El codificador permanece congelado durante todo el ajuste.

El protocolo de datos es `histo/pcam@v1`, orientado a la clasificación del tejido metastásico situado en el centro de un parche PCam. No se documenta en la información disponible ningún ajuste fino del codificador, ni datos de RLHF/DPO, ni innovaciones de decodificación especulativa o atención lineal. Los datos de preentrenamiento del codificador original se describen como "undisclosed pretraining slides" de `histai/hibou-L`.

## Capacidades

- Clasificación binaria/multiclase de parches histopatológicos: devuelve `cls:logits` (tensor B×C), `cls:probs` (opcional) y `cls:label` (opcional, int64).
- Extracción de características de imagen mediante el codificador ViT subyacente (Hibou-L).
- Entrada exclusivamente de imagen (`images`, tipo `image`); no acepta texto.
- Inferencia por lotes: los tensores de salida tienen dimensión de batch `B`.
- Integración mediante la librería `tysirai` con carga `tysirai.load("hf://tysirai/Hibou-L-PCam@v1")`.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, modo thinking, visión generalista, audio ni multilingüismo.

## Casos de uso

- Evaluación lineal de codificadores fundacionales de patología: sirve como referencia reproducible para medir la calidad de las representaciones de Hibou-L en la tarea PCam, con métricas publicadas (accuracy 0,946, AUROC 0,986) y protocolo fijado (`histo/pcam@v1`).
- Investigación en detección de metástasis en ganglios linfáticos: el modelo clasifica parches de 96×96 píxeles y puede emplearse en pipelines de investigación que analicen la presencia de tejido metastásico en el centro del parche, siempre con fines no diagnósticos.
- Comparación de cabezas de clasificación: al mantener el codificador congelado y variar solo la cabeza (regresión logística con `C = 0.0001`), permite estudiar el efecto de distintos clasificadores lineales sobre las mismas características.
- Validación de pipelines de despliegue: la interfaz `tysirai` con salidas `cls:logits`, `cls:probs` y `cls:label` facilita probar integraciones de inferencia por lotes en entornos de investigación.
- Reproducción de resultados con control de integridad: el grafo verifica el SHA-256 del codificador externo en el commit `31a3b9fe`, lo que resulta útil en estudios que requieren trazabilidad exacta de los pesos.
- Docencia y prototipado en patología computacional: ejemplo compacto de cómo combinar un ViT fundacional con una sonda lineal para una tarea de clasificación médica concreta.

## Benchmarks y rendimiento

| Métrica | Valor | Protocolo |
|---|---|---|
| Accuracy | 0,946 (IC 95 %: 0,943–0,948) | `histo/pcam@v1` |
| AUROC | 0,986 | `histo/pcam@v1` |
| Balanced accuracy | 0,946 | `histo/pcam@v1` |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del codificador Hibou-L no se especifica en la información proporcionada; el repositorio solo contiene la cabeza lineal).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería `tysirai` (`tysirai.load("hf://tysirai/Hibou-L-PCam@v1")`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Requisito adicional: el repositorio `histai/hibou-L` está restringido (gated); es necesario aceptar sus términos en el Hub y configurar un token de Hugging Face para cargar el codificador.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el propio codificador `histai/hibou-L` (Apache-2.0, mismo commit `31a3b9fe`) es la alternativa directa para tareas de patología sin la cabeza específica de PCam, pero no se han facilitado métricas comparativas.

## Limitaciones y advertencias

- Uso exclusivo en investigación: el model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse en decisiones clínicas ni diagnósticas.
- El repositorio solo contiene la cabeza lineal; los pesos del codificador se cargan desde `histai/hibou-L`, que está restringido y requiere aceptar términos y un token de Hugging Face.
- La tarea está limitada a la clasificación de parches PCam (tejido metastásico en el centro del parche); no es un modelo generalista de visión ni de texto.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento fuera de la distribución de PCam.
- No hay información sobre cuantización, latencia ni requisitos de hardware, lo que dificulta planificar despliegues en producción.
- Los datos de preentrenamiento del codificador original no se detallan ("undisclosed pretraining slides"), lo que limita el análisis de procedencia y sesgos.
- La licencia Apache-2.0 permite uso comercial según los términos, pero la restricción "research use only" del model card debe prevalecer para el uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Hibou-L-PCam
- Codificador original: https://huggingface.co/histai/hibou-L
- Pesos del codificador (commit fijado): https://huggingface.co/histai/hibou-L/resolve/31a3b9fee16554c8552cb643d311733bce8faf7c/model.safetensors
- Paper: Nechaev et al., "Hibou: A Family of Foundational Vision Transformers for Pathology", arXiv:2406.05074 — https://arxiv.org/abs/2406.05074
- Código original: https://github.com/HistAI/hibou
