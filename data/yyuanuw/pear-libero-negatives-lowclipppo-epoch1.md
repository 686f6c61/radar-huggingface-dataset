# yyuanuw/PEAR-LIBERO-negatives-lowclipPPO-epoch1

## Resumen

PEAR-LIBERO-negatives-lowclipPPO-epoch1 es un checkpoint de investigación publicado por el usuario yyuanuw (Hugging Face), resultado de un ajuste fino completo (full fine-tune) en bf16 del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. Está etiquetado como modelo de robótica y orientado al benchmark LIBERO, y forma parte de la línea PEAR (object-relation observation learning) aplicada a robótica con negativos off-policy.

El entrenamiento consistió en SFT offline con learning rate 1,67e-6, batch de 32 y semilla 1234, sobre 12.719 rollouts propios (2.815 de ellos exitosos), sin datos de LIBERO-Plus/PRO en el entrenamiento. El checkpoint corresponde a la época 1 (step 87) de una variante denominada "negatives-lowclipPPO".

Es relevante como material de investigación reproducible para estudiar el efecto de negativos off-policy en el aprendizaje de observaciones de relaciones entre objetos en tareas robóticas de manipulación. No obstante, se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, por lo que no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (~27,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un modelo de la familia Qwen3.5 con aproximadamente 27,4 mil millones de parámetros. La arquitectura concreta (transformer denso o MoE, mecanismos de atención, etc.) no se detalla en la información disponible; el tag `qwen3_5` indica la familia, pero no se confirma si hay parámetros activos o mezcla de expertos.

El entrenamiento fue un full fine-tune en bf16 con SFT offline, learning rate 1,67e-6, batch 32 y semilla 1234, sobre 12.719 rollouts propios, de los cuales 2.815 fueron exitosos. La variante se denomina "negatives-lowclipPPO-epoch1", lo que sugiere el uso de negativos off-policy y de una etapa de PPO con clipping bajo, aunque el procedimiento exacto no se describe. El checkpoint corresponde al step 87 (época 1) de la ejecución "As-step20". No se incluyeron datos de LIBERO-Plus ni PRO en el entrenamiento.

## Capacidades

- Modelo de robótica orientado al benchmark LIBERO (manipulación de objetos en entornos simulados).
- Aprendizaje de observaciones basadas en relaciones entre objetos (object-relation observation learning), según la descripción del checkpoint.
- Entrenado con negativos off-policy, lo que sugiere capacidad para discriminar trayectorias exitosas frente a fallidas.
- Generación de texto y razonamiento general: heredados del modelo base Qwen3.5, aunque no se documentan explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo robótico: el checkpoint sirve como punto de partida o referencia para estudiar el efecto de negativos off-policy en tareas de manipulación del benchmark LIBERO, comparando su rendimiento con el modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only.
- Reproducción de experimentos: al documentarse hiperparámetros (lr 1,67e-6, batch 32, semilla 1234, 12.719 rollouts), permite reproducir o extender el ajuste fino en entornos de investigación con GPU de gran memoria.
- Evaluación de políticas robóticas en simulación: puede integrarse en pipelines de evaluación de LIBERO para medir tasas de éxito en tareas de manipulación, siempre que se disponga del entorno y del código de inferencia adecuado.
- Estudio de currículos con negativos: útil para analizar cómo influye la proporción de rollouts fallidos (2.815 éxitos de 12.719) en la calidad de la política aprendida.
- Base para ajustes finos posteriores: al ser un full fine-tune en bf16, puede servir como inicialización para experimentos adicionales con datos propios de robótica.
- Análisis de deriva respecto al modelo base: permite comparar pesos y comportamientos frente a mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only para caracterizar el efecto del entrenamiento SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos (27,4 mil millones de parámetros × 2 bytes), más memoria para activaciones y KV cache; el repositorio ocupa 54,7 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia en bf16 sin cuantizar; con cuantización a 8 bits podría caber en una A100 40 GB o similar, aunque no se han publicado pesos cuantizados.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; requeriría cuantización agresiva (4 bits) no disponible en el repositorio.
- Opciones de despliegue: no se documentan; al ser safetensors de un modelo Qwen3.5, sería compatible en principio con vLLM o TGI si la arquitectura está soportada, pero no hay confirmación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-negatives-lowclipPPO-epoch1 | ~27,4 mil millones | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | ~27 mil millones (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de robótica LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación: la propia model card lo califica como "Research checkpoint", no como modelo listo para producción.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial es incierto y requiere contactar con el autor.
- Sin idiomas declarados: no se documenta el soporte multilingüe.
- Riesgo de alucinación: no evaluado; al derivar de un modelo de lenguaje Qwen3.5, puede presentar los sesgos y errores típicos de estos modelos, aunque su uso previsto es robótico.
- Entrenamiento limitado: solo 12.719 rollouts propios (2.815 éxitos) y una época; el rendimiento puede ser inferior al de checkpoints más entrenados.
- Sin datos de benchmarks: no hay evidencia publicada de tasas de éxito en LIBERO.
- Cero descargas y cero likes: no hay validación comunitaria del checkpoint.
- Requisitos de hardware elevados: ~55 GB en bf16, lo que limita su uso a GPUs de gama alta.
- Ausencia de datos de LIBERO-Plus/PRO en el entrenamiento: puede generalizar peor en esas variantes.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-lowclipPPO-epoch1
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
