# yyuanuw/PEAR-LIBERO-objrel-L48-S

## Resumen

PEAR-LIBERO-objrel-L48-S es un checkpoint de investigación de robótica desarrollado por el usuario yyuanuw, obtenido mediante ajuste fino completo (bf16) del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. Se trata de un modelo de 27.356.728.560 parámetros (aproximadamente 27,4 mil millones) con arquitectura Qwen3.5, orientado a la tarea de robótica LIBERO y al marco PEAR (off-policy negatives via object-relation observation learning).

El checkpoint corresponde a la época 4 de un entrenamiento SFT offline con lr 1,67e-6, batch 32 y semilla 1234, sobre 12.719 rollouts propios (de los cuales 2.815 son éxitos). La variante concreta añade una pérdida de acción RS y una cabeza de relación de objetos en la capa 48, con la pérdida de la cabeza calculada únicamente sobre los episodios exitosos.

Su relevancia es limitada y de carácter estrictamente investigador: no tiene descargas ni likes, no declara licencia ni idiomas, y no se han publicado resultados de benchmarks. Es un artefacto de experimentación para estudiar el aprendizaje de observaciones de relación entre objetos en entornos robóticos, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, según tag `qwen3_5`) |
| Parametros totales | 27.356.728.560 (~27,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante el ajuste) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only |
| Tarea (pipeline) | robotics |
| Tamano del repositorio | 54,7 GB |

## Arquitectura y entrenamiento

El modelo parte de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un modelo de la familia Qwen3.5 etiquetado como `qwen3_5`, con 27.356.728.560 parámetros. El ajuste fino es completo en precisión bf16 y no se indica que exista mezcla de expertos, por lo que no se reportan parámetros activos.

El entrenamiento es un SFT offline con tasa de aprendizaje 1,67e-6, tamaño de batch 32 y semilla 1234, realizado sobre 12.719 rollouts propios, de los que 2.815 son exitosos. El checkpoint presentado corresponde a la época 4. La innovación técnica declarada es la combinación de una pérdida de acción RS con una cabeza de relación de objetos situada en la capa 48, cuya pérdida se aplica solo a los episodios exitosos. El autor indica explícitamente que no se emplearon datos de LIBERO-Plus ni PRO en el entrenamiento. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5 (no verificados en la información disponible).
- Predicción de acciones robóticas en el entorno LIBERO mediante la pérdida de acción RS.
- Cabeza de relación de objetos en la capa 48 para aprendizaje de observaciones de relación entre objetos.
- Aprendizaje a partir de negativos off-policy (marco PEAR).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en aprendizaje robótico off-policy: el checkpoint permite reproducir y analizar el efecto de los negativos off-policy en el marco PEAR sobre LIBERO, comparando la época 4 con otras épocas y variantes.
- Estudio de cabezas auxiliares de relación de objetos: la cabeza en la capa 48 con pérdida restringida a episodios exitosos sirve para evaluar si la supervisión sobre éxitos mejora la representación de relaciones entre objetos.
- Experimentos de ablación de hiperparámetros: con lr 1,67e-6, batch 32 y semilla 1234 fijados, el checkpoint es un punto de referencia para comparar cambios en la composición de rollouts o en la función de pérdida.
- Evaluación de generalización en LIBERO: al haberse entrenado sin datos de LIBERO-Plus ni PRO, permite medir la transferencia a esas variantes no vistas.
- Reproducción de líneas base para robótica con modelos de lenguaje: sirve como referencia de un ajuste fino completo en bf16 sobre un modelo de 27,4 B para tareas de manipulación.
- Análisis de fallos en rollouts: el desequilibrio entre 12.719 rollouts y solo 2.815 éxitos permite estudiar cómo afecta la proporción de negativos al rendimiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 27,4 B en bf16 requiere del orden de 55 GB solo para los pesos, lo que exige al menos una GPU de 80 GB o reparto entre varias GPU; en cuantización de 8 bits rondaría los 28 GB y en 4 bits unos 14-15 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: no disponible. Por tamaño, encajaría en A100 80 GB, H100 80 GB o H200; en consumer GPU solo mediante cuantización agresiva y reparto de memoria.
- Opciones de despliegue: no disponible. El repositorio solo contiene pesos safetensors; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-S | 27,4 B | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | ~27 B (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de robótica LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre alternativas comparables de la misma categoría para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint de investigación en la época 4, no un modelo final ni validado para producción.
- No declara licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No se publican idiomas soportados ni longitud de contexto.
- No hay resultados de benchmarks que respalden su rendimiento.
- El entrenamiento se limita a 12.719 rollouts propios con solo 2.815 éxitos, lo que implica una proporción elevada de negativos y un riesgo de sesgo hacia trayectorias fallidas.
- No se incluyeron datos de LIBERO-Plus ni PRO, por lo que el comportamiento en esas variantes es incierto.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- El repositorio ocupa 54,7 GB y no incluye cuantizaciones, lo que dificulta su despliegue en hardware limitado.
- Cero descargas y cero likes: no existe evidencia comunitaria de uso ni de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-S
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
