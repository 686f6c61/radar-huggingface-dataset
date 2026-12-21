# tysirai/Hibou-B-PCam

## Resumen

Hibou-B-PCam es un modelo de clasificación binaria de parches histopatológicos de cáncer de mama, publicado por TysirAI bajo el identificador `tysirai/Hibou-B-PCam`. No es un modelo de lenguaje: es un clasificador de imágenes médicas construido sobre el encoder de visión `histai/hibou-b`, un Vision Transformer fundacional para patología presentado en el artículo de Nechaev et al. (arXiv:2406.05074).

La arquitectura es un esquema de dos etapas: el encoder ViT `hibou-b` permanece congelado y sobre sus características se ajusta una regresión logística (scikit-learn) con estandarización incorporada en la cabeza, regularización C = 0,0001, entrenada sobre el split de entrenamiento de PCam (262.144 parches). La tarea concreta es detectar tejido metastásico en el centro de un parche PCam, con salida de logits, probabilidades y etiqueta.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo reproducible de adaptación de un encoder fundacional de patología a una tarea concreta con una cabeza lineal, con métricas publicadas en PCam (accuracy 0,935, AUROC 0,984) y con la advertencia explícita de uso solo en investigación, no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (encoder `histai/hibou-b` congelado) + cabeza de regresión logística lineal |
| Parametros totales | no disponible (el repositorio solo contiene la cabeza; el encoder se carga desde `histai/hibou-b`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC0-1.0 |
| Formato de pesos | safetensors (solo la cabeza; el encoder se referencia externamente por commit) |

## Arquitectura y entrenamiento

El modelo combina un encoder ViT fundacional de patología, `histai/hibou-b` (commit `7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c`), que se mantiene congelado, con una cabeza lineal de clasificación. La cabeza es una regresión logística de scikit-learn sobre características estandarizadas, con la estandarización plegada dentro de la cabeza y coeficiente de regularización C = 0,0001. El ajuste se realizó sobre el split de entrenamiento de PCam (262.144 parches) y la selección de C se hizo por accuracy en el split oficial de validación.

El preentrenamiento del encoder procede de diapositivas histológicas no divulgadas de `histai/hibou-b`; el ajuste de la cabeza usa el conjunto `tysirai/PatchCamelyon-Cls@v1`. La receta está documentada en `src/tysirai/packs/histo/recipes/hibou-b-pcam-v1.yaml`. Los pesos del encoder no se alojan en este repositorio: el grafo los carga desde `histai/hibou-b` en el commit indicado y verifica su SHA-256. El repositorio de `histai/hibou-b` está restringido (gated), por lo que es necesario aceptar sus términos en el Hub y configurar un token de Hugging Face.

## Capacidades

- Clasificación binaria de parches histopatológicos de mama (tejido metastásico en el centro del parche PCam).
- Salida de logits (`cls:logits`, tensor B×C), probabilidades opcionales (`cls:probs`) y etiqueta opcional (`cls:label`, int64).
- Entrada de tipo imagen (`images`).
- Inferencia mediante la librería `tysirai` con carga desde el Hub (`tysirai.load("hf://tysirai/Hibou-B-PCam@v1")`).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un clasificador de visión especializado.

## Casos de uso

- Investigación en patología computacional: evaluar la transferibilidad de encoders ViT fundacionales (`hibou-b`) a tareas de clasificación de metástasis en ganglios linfáticos mediante cabezas lineales congeladas.
- Reproducción de experimentos: la receta y las métricas publicadas permiten reproducir el ajuste de la cabeza sobre PCam y comparar con otros encoders.
- Línea base (baseline) en pipelines de clasificación de parches: sirve como referencia rápida antes de entrenar modelos más complejos o de ajustar el encoder completo.
- Filtrado previo en conjuntos de diapositivas: aplicar el clasificador para priorizar parches candidatos a revisión por patólogos en entornos de investigación.
- Evaluación de métodos de adaptación congelada: comparar el rendimiento de una cabeza logística frente a fine-tuning completo o cabezas MLP sobre el mismo encoder.
- Docencia y formación: ejemplo reproducible de integración de un encoder gated del Hub con verificación de integridad por SHA-256 y una cabeza ligera.

## Benchmarks y rendimiento

Métricas publicadas en el protocolo PCam (`histo/pcam@v1`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,935 (intervalo del 95 %: 0,932 a 0,937) |
| AUROC | 0,984 |
| Balanced accuracy | 0,935 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no incluye el encoder; el consumo depende de `histai/hibou-b`, cuyos pesos se cargan externamente).
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: librería `tysirai` (carga desde el Hub con token de Hugging Face por el acceso restringido de `histai/hibou-b`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia contextual, el modelo se apoya en el encoder `histai/hibou-b` de la familia Hibou (Nechaev et al., arXiv:2406.05074), pero no se han publicado métricas frente a otros clasificadores de PCam en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento en PCam | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Hibou-B-PCam | no disponible (solo cabeza) | no aplica | accuracy 0,935; AUROC 0,984 | Apache-2.0 | Hugging Face (encoder gated) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso solo en investigación; el propio autor indica explícitamente que no es apto para diagnóstico.
- El encoder `histai/hibou-b` está restringido (gated): es necesario aceptar sus términos en el Hub y disponer de un token de Hugging Face para cargarlo.
- El repositorio solo contiene la cabeza lineal; los pesos del encoder no se copian y se verifican por SHA-256 en el commit `7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c`, por lo que cualquier cambio en el repositorio externo puede afectar a la carga.
- El preentrenamiento del encoder se realizó sobre diapositivas no divulgadas, lo que limita la trazabilidad completa de los datos.
- Modelo especializado en una única tarea (clasificación binaria de parches PCam); no generaliza a otras modalidades ni a texto.
- Riesgo de sesgo y de generalización fuera de la distribución de PCam no evaluado en la información disponible.
- Sin datos publicados de cuantización, latencia ni requisitos de hardware.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Hibou-B-PCam
- Encoder externo: https://huggingface.co/histai/hibou-b
- Pesos del encoder (commit fijado): https://huggingface.co/histai/hibou-b/resolve/7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c/model.safetensors
- Artículo: https://arxiv.org/abs/2406.05074
- Código original: https://github.com/HistAI/hibou
