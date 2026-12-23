# yyuanuw/PEAR-LIBERO-negatives-lowclipPPO-epoch2

## Resumen

PEAR-LIBERO-negatives-lowclipPPO-epoch2 es un checkpoint de investigación publicado por el usuario yyuanuw en Hugging Face, consistente en un ajuste fino completo (full fine-tune) en bf16 del modelo mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, orientado a robótica y al benchmark LIBERO. El modelo tiene 27.356.728.560 parámetros (aproximadamente 27,36 mil millones) y un repositorio de 54,7 GB, coherente con pesos en precisión bf16.

El entrenamiento se realizó mediante SFT offline con tasa de aprendizaje 1,67e-6, tamaño de batch 32 y semilla 1234, sobre 12.719 rollouts propios (de los cuales 2.815 fueron exitosos). Según la model card, no se emplearon datos de LIBERO-Plus ni de PRO durante el entrenamiento. El checkpoint corresponde a la época 2 (paso 174), posterior al inicio de una deriva observada a partir del paso 155, y se describe explícitamente como un checkpoint de investigación.

Su relevancia es limitada fuera del contexto de investigación: no tiene descargas ni likes, no declara licencia ni idiomas soportados, y su pipeline es "robotics", por lo que debe tratarse como un artefacto experimental para estudiar aprendizaje de observaciones con negativos off-policy (PEAR) en tareas LIBERO, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5; se infiere familia Qwen, sin detalle en la información) |
| Parametros totales | 27.356.728.560 (aprox. 27,36 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5` y del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, del que este checkpoint es un ajuste fino completo. El tamaño de pesos (27,36 B parámetros) y el repositorio de 54,7 GB son consistentes con un transformer de gran tamaño almacenado en bf16.

El procedimiento de entrenamiento documentado es SFT offline con lr 1,67e-6, batch 32 y semilla 1234, sobre 12.719 rollouts propios con 2.815 éxitos, sin datos de LIBERO-Plus ni PRO. La model card indica que el checkpoint corresponde a la época 2 (paso 174) y que se sitúa después de una deriva que comenzó en el paso 155, lo que sugiere que el rendimiento puede haberse degradado respecto a checkpoints anteriores. El enfoque PEAR se asocia, según la propia descripción, a negativos off-policy mediante aprendizaje de observaciones con relaciones entre objetos en LIBERO. No se documentan detalles sobre RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base Qwen, no verificadas en la información disponible.
- Robótica y control de tareas: pipeline declarado "robotics", orientado al benchmark LIBERO.
- Aprendizaje de observaciones con relaciones entre objetos y manejo de negativos off-policy (enfoque PEAR), según la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline para robótica: el checkpoint permite analizar el efecto de incorporar negativos off-policy (rollouts fallidos) en el ajuste de un modelo de 27 B sobre LIBERO, comparando el paso 174 con checkpoints anteriores al inicio de la deriva (paso 155).
- Estudio de deriva de entrenamiento: al estar documentado el punto de degradación, sirve para diagnosticar inestabilidad en SFT con tasas de aprendizaje bajas y datasets de rollouts propios.
- Reproducción de experimentos PEAR: con semilla 1234, lr 1,67e-6 y batch 32 documentados, facilita la replicación de resultados en entornos LIBERO.
- Evaluación de generalización fuera de distribución: al no incluir datos de LIBERO-Plus ni PRO en el entrenamiento, puede emplearse como línea base para medir transferencia a esas variantes.
- Análisis de datos de entrenamiento: los 12.719 rollouts con 2.815 éxitos permiten estudiar la proporción de negativos y su impacto en el comportamiento del modelo.
- Fine-tuning posterior en tareas robóticas específicas: al ser un full fine-tune en bf16 con safetensors, puede servir de punto de partida para ajustes adicionales, siempre que se acepte su naturaleza experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36 B parámetros en bf16, se requieren aproximadamente 55 GB solo para pesos; en cuantización de 8 bits, alrededor de 28-30 GB; en 4 bits, alrededor de 15-17 GB (estimaciones teóricas, no confirmadas en la información).
- GPU recomendadas: para bf16 completo, GPU con 80 GB (A100 80GB, H100); para cuantización 8 bits, A100 40GB o similar; para 4 bits, GPUs de 24 GB como RTX 4090.
- Cabe en consumer GPU: solo con cuantización agresiva (4 bits) en tarjetas de 24 GB; no cabe en bf16 en GPUs de consumo.
- Opciones de despliegue: no disponibles en la información; al ser safetensors de un modelo tipo Qwen, sería compatible con frameworks estándar (vLLM, TGI, llama.cpp tras conversión), aunque no está verificado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-negatives-lowclipPPO-epoch2 | 27,36 B | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de robótica LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación: la propia model card lo califica como tal, por lo que no debe usarse en producción sin validación exhaustiva.
- Deriva documentada: el entrenamiento muestra deriva a partir del paso 155 y este checkpoint es el paso 174, por lo que su rendimiento puede ser inferior al de checkpoints anteriores.
- Licencia no disponible: no se declara licencia, lo que impide determinar si se permite uso comercial.
- Idiomas no disponibles: no se especifican idiomas soportados.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de contexto: no disponibles.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento en LIBERO ni en otras tareas.
- Cero descargas y cero likes: no hay validación comunitaria del artefacto.
- Entrenado solo con rollouts propios y sin LIBERO-Plus/PRO: la generalización a otras distribuciones no está verificada.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-lowclipPPO-epoch2
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
