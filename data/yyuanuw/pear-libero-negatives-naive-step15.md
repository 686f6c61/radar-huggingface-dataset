# yyuanuw/PEAR-LIBERO-negatives-naive-step15

## Resumen

PEAR-LIBERO-negatives-naive-step15 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw en Hugging Face. Se trata de un ajuste fino completo (full fine-tune) en precisión bf16 del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, orientado a tareas de manipulación robótica evaluadas en el benchmark LIBERO. El modelo pertenece a la familia Qwen3.5 (tag `qwen3_5`) y cuenta con 27.356.728.560 parámetros totales según los metadatos del Hub.

El checkpoint se centra en el uso directo de trayectorias fallidas como señal de entrenamiento: aplica RS (relation supervision) junto con un mecanismo de "naive push-down" con negative NLL sobre los tokens de fallo, en la forma estándar de un único optimizador. El autor lo describe como el último guardado antes de un "collapse stop" registrado en el paso 15, por lo que se trata de un artefacto de investigación y no de un modelo listo para producción.

Su relevancia es acotada al ámbito de la investigación en aprendizaje por imitación y uso de negativos off-policy: el entrenamiento se realizó con SFT offline sobre 12.719 rollouts propios (2.815 exitosos), sin datos de LIBERO-Plus ni de PRO en el conjunto de entrenamiento, lo que lo convierte en una referencia reproducible para estudiar el efecto de los negativos en el aprendizaje de relaciones objeto-relación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, según el tag `qwen3_5` del Hub, con 27,36 mil millones de parámetros totales. No se dispone de detalles adicionales sobre la configuración interna (número de capas, dimensiones, mecanismos de atención ni si incorpora componentes híbridos). El modelo base es mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, sobre el que se realizó un ajuste fino completo en bf16.

El entrenamiento consistió en SFT offline con tasa de aprendizaje 1.67e-6, tamaño de lote 32 y semilla 1234, sobre 12.719 rollouts propios de los cuales 2.815 fueron exitosos. La innovación técnica declarada es el uso directo de fallos mediante RS más "naive push-down" con negative NLL sobre los tokens de fallo, en una formulación de optimizador único. No se incluyeron datos de LIBERO-Plus ni de PRO durante el entrenamiento. El autor indica que este guardado es el último antes de un "collapse stop" registrado en el paso 15, lo que sugiere inestabilidad durante el entrenamiento.

## Capacidades

- Aprendizaje de relaciones objeto-relación en entornos robóticos del benchmark LIBERO.
- Políticas de manipulación entrenadas mediante SFT offline sobre rollouts propios.
- Uso de trayectorias fallidas como señal de aprendizaje (negativos off-policy).
- Capacidad de generación de texto y razonamiento heredada del modelo base Qwen3.5, aunque no documentada en la model card.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación con negativos: el checkpoint permite reproducir y analizar el efecto de aplicar negative NLL sobre tokens de fallo en tareas LIBERO, comparando contra variantes sin negativos o con otras formulaciones.
- Estudio de estabilidad del entrenamiento: al ser el último guardado antes de un collapse stop en el paso 15, sirve como caso de estudio de degradación y colapso en ajustes finos de modelos de 27B.
- Evaluación de políticas robóticas en LIBERO: puede emplearse como política base para medir tasas de éxito en las tareas del benchmark, siempre que se disponga del entorno de simulación correspondiente.
- Análisis de la contribución de datos exitosos frente a fallidos: con 2.815 éxitos sobre 12.719 rollouts, el modelo permite estudiar el equilibrio entre señal positiva y negativa.
- Reproducción de experimentos de RS (relation supervision): útil para validar implementaciones de supervisión de relaciones objeto-relación en modelos de lenguaje aplicados a robótica.
- Punto de partida para ajustes posteriores: puede servir como inicialización para experimentos que corrijan la inestabilidad observada, aunque su estado de colapso lo hace poco recomendable para uso directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 54,7 GB solo para pesos (27,36B parámetros × 2 bytes), más memoria para activaciones y KV cache; el tamaño del repo es de 54,7 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 27-30 GB, más overhead.
- VRAM estimada en cuantización de 4 bits: alrededor de 14-16 GB, más overhead (no se han publicado pesos cuantizados para este checkpoint).
- GPU recomendadas: A100 80GB, H100 80GB o H200 para bf16; configuraciones multi-GPU para tensor parallelism.
- Cabe en GPU de consumo: en bf16 no cabe en RTX 4090 (24 GB); en cuantización de 4 bits podría caber en RTX 4090 o RTX 3090, aunque no hay pesos cuantizados publicados.
- Opciones de despliegue: no disponibles en la documentación; al ser safetensors, sería compatible con frameworks como vLLM o TGI si la arquitectura Qwen3.5 está soportada, extremo no confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-negatives-naive-step15 | 27,36B | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de robótica LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación con colapso registrado: el autor indica que es el último guardado antes de un "collapse stop" en el paso 15, por lo que su rendimiento puede estar degradado.
- Cero descargas y cero likes en el Hub: no hay evidencia comunitaria de uso ni validación independiente.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas no especificados: no se puede garantizar el soporte multilingüe.
- Entrenado únicamente con rollouts propios y sin datos de LIBERO-Plus ni PRO: la generalización a otras distribuciones de tareas no está validada.
- Riesgo de alucinación y sesgos: no documentados, pero inherentes a un modelo de lenguaje de 27B ajustado con SFT offline.
- Contexto máximo no documentado: no se puede planificar el uso en tareas que requieran ventanas largas.
- Uso en producción no recomendado: se trata de un artefacto experimental con estado de colapso conocido.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-naive-step15
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
