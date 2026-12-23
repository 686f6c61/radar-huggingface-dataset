# yyuanuw/PEAR-LIBERO-negatives-lowclipPPO-aux-epoch1

## Resumen

PEAR-LIBERO-negatives-lowclipPPO-aux-epoch1 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw, obtenido mediante fine-tuning completo del modelo mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (27B parámetros, según la nomenclatura del modelo base). El modelo se enmarca en PEAR (aprendizaje de observación basado en relaciones entre objetos) aplicado al benchmark LIBERO, y explora el uso directo de fallos (negatives) mediante un esquema de PPO con lower-clip implementado a través de un optimizador auxiliar separado.

El checkpoint corresponde a la época 1 de entrenamiento, antes del colapso del proceso, y se publica como referencia de investigación, no como modelo listo para producción. El entrenamiento consistió en SFT offline con precisión bf16, learning rate 1.67e-6, batch de 32 y semilla 1234, sobre 12.719 rollouts propios (de los cuales 2.815 fueron éxitos), sin datos de LIBERO-Plus ni PRO en el conjunto de entrenamiento.

Su relevancia es acotada: sirve como evidencia reproducible de una técnica concreta (integración de trayectorias fallidas en el bucle de optimización) y como punto de partida para quienes investigan aprendizaje por refuerzo en robótica con modelos de lenguaje grandes. No hay descargas ni valoraciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only; detalles internos no disponibles) |
| Parametros totales | 27B (inferido de la nomenclatura del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (el entrenamiento se realizó en bf16) |

## Arquitectura y entrenamiento

El checkpoint parte de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un modelo de la familia Qwen3.8 con 27B parámetros ajustado previamente para tareas de robótica en LIBERO. Sobre esa base se realiza un fine-tuning completo en bf16 con SFT offline (learning rate 1.67e-6, batch 32, semilla 1234) sobre 12.719 rollouts propios, de los cuales 2.815 son éxitos. El conjunto de entrenamiento excluye explícitamente datos de LIBERO-Plus y PRO.

La innovación técnica declarada es el uso directo de fallos: un esquema de PPO con lower-clip que empuja hacia abajo la probabilidad de las trayectorias negativas mediante un optimizador auxiliar separado (ruta "aux"). El checkpoint corresponde a la época 1, antes de que el proceso colapsara, lo que lo convierte en un artefacto de diagnóstico más que en un modelo final. No se detalla la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Control robótico en el entorno de simulación LIBERO, heredado del modelo base.
- Aprendizaje a partir de trayectorias fallidas (negatives) mediante PPO con lower-clip y optimizador auxiliar.
- Fine-tuning completo en bf16 sobre rollouts propios, reproducible con la semilla 1234.
- Capacidades generales de lenguaje del modelo base Qwen3.8 (generación de texto, razonamiento, código), aunque no se documentan en la model card.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo robótico: el checkpoint permite reproducir la época 1 del esquema PPO con lower-clip y comparar el efecto de incorporar fallos en el entrenamiento frente a SFT puro.
- Diagnóstico de colapso de entrenamiento: al ser el estado previo al colapso, sirve para analizar en qué punto y por qué se degrada el proceso de optimización con optimizador auxiliar.
- Línea base para ablaciones: permite medir el impacto de excluir LIBERO-Plus y PRO del conjunto de entrenamiento en el rendimiento final.
- Estudio de la ruta "aux": se puede aislar el efecto del optimizador separado para trayectorias negativas frente a un PPO estándar.
- Reproducción de experimentos: los hiperparámetros completos (lr, batch, semilla, número de rollouts) están documentados, lo que facilita la replicación en entornos de investigación.
- Punto de partida para fine-tuning posterior: investigadores que quieran continuar el entrenamiento desde la época 1 pueden cargar este checkpoint en lugar de partir del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para un modelo de 27B en bf16 se requieren del orden de 54 GB de pesos, más memoria para el contexto; en cuantización de 4 bits bajaría a unos 14-16 GB, pero no se confirma que existan cuantizaciones publicadas.
- GPU recomendadas: no disponible. Por tamaño, un modelo de 27B en bf16 requiere GPU de clase A100 80GB, H100 o similar; no cabe en GPUs de consumo como RTX 4090 sin cuantización.
- Cabe en consumer GPU: no disponible (depende de cuantización no publicada).
- Opciones de despliegue: no disponible. Al ser un checkpoint de robótica para LIBERO, el despliegue esperado es dentro del entorno de simulación correspondiente, no como servidor de inferencia de texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-negatives-lowclipPPO-aux-epoch1 | 27B (inferido) | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | 27B (inferido) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros checkpoints PEAR-LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de licencia para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un checkpoint de investigación en la época 1, antes del colapso del entrenamiento; no debe usarse en producción.
- La licencia no está especificada, lo que impide confirmar si se permite uso comercial.
- No se documentan idiomas soportados, longitud de contexto ni formatos de pesos.
- El conjunto de entrenamiento excluye LIBERO-Plus y PRO, por lo que el rendimiento en esas variantes no está garantizado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Solo 2.815 de los 12.719 rollouts son éxitos, lo que implica una proporción mayoritaria de trayectorias fallidas en el entrenamiento.
- No hay descargas ni valoraciones registradas, lo que limita la validación externa del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-lowclipPPO-aux-epoch1
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
