# yyuanuw/PEAR-LIBERO-objrel-L48-F32k-s1235-epoch2

## Resumen

PEAR-LIBERO-objrel-L48-F32k-s1235-epoch2 es un checkpoint de investigación publicado por el usuario yyuanuw en Hugging Face. Se trata de una política PEAR entrenada sobre LIBERO (el benchmark de manipulación robótica de largo horizonte) mediante ajuste fino con pérdidas de predicción de observación y *rejection sampling*. El nombre del repositorio indica una variante experimental denominada `objrel` con una configuración de 48 capas y ventana de 32k tokens, correspondiente al *run* `objrelfail32k_s1235` en su época 2.

El modelo se exporta solo con pesos, sin estado del optimizador, y está pensado para evaluarse con el *harness* PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (variante `ext3500_p3k`). No es un modelo de propósito general para texto o chat, sino un artefacto específico de investigación en robótica y agentes.

La relevancia actual radica en que los modelos base tipo Qwen con modo de razonamiento se están adaptando como políticas de control en tareas robóticas de largo horizonte; este checkpoint documenta un intento concreto de ese enfoque. Los metadatos del Hub indican 27.356.728.560 parámetros de pesos completos y un repositorio de 54,7 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3.5 (etiqueta `qwen3_5` en el Hub); configuración interna no disponible |
| Parametros totales | 27.356.728.560 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k tokens (inferida del sufijo `F32k` del nombre; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF ni cuantizaciones alternativas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es Qwen3.5, según la etiqueta `qwen3_5` del Hub, con aproximadamente 27,4 mil millones de parámetros en los pesos. El sufijo `L48` sugiere 48 capas y `F32k` una longitud de contexto de 32.000 tokens, aunque la model card no detalla la configuración interna ni si se trata de un modelo denso o de mezcla de expertos.

El entrenamiento descrito es un ajuste fino de una política PEAR sobre LIBERO, combinando pérdidas de predicción de observación y *rejection sampling*. Corresponde al *run* `objrelfail32k_s1235`, época 2, y el repositorio contiene únicamente los pesos, sin estado del optimizador. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF o DPO. El autor recomienda evaluar el checkpoint con el *harness* PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (`ext3500_p3k`).

## Capacidades

- Control de políticas en tareas de manipulación robótica del benchmark LIBERO (LIBERO-Plus/PRO), según la model card.
- Aprendizaje por predicción de observación: el entrenamiento incluye pérdidas orientadas a predecir observaciones futuras.
- *Rejection sampling* durante el ajuste fino para filtrar trayectorias.
- Modo de razonamiento configurable (el autor indica evaluar a "low reasoning effort"), propio de la familia Qwen3.5.
- Generación de texto y razonamiento genéricos: no confirmado para este checkpoint más allá de su uso como política.
- Soporte de *tool calling* y agentes multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de investigación en LIBERO-Plus/PRO: usar el checkpoint con el *harness* PEAR y `ext3500_p3k` para medir el rendimiento de la política en tareas de largo horizonte, tal como indica el autor.
- Reproducción experimental del *run* `objrelfail32k_s1235`: comparar la época 2 con otras épocas o variantes para estudiar el efecto de las pérdidas de predicción de observación y del *rejection sampling*.
- Estudio del razonamiento a bajo esfuerzo en robótica: analizar cómo el modo de razonamiento de Qwen3.5 afecta al control cuando se limita el presupuesto de cómputo de razonamiento.
- Base para *fine-tuning* adicional: partir de estos pesos (27,4 mil millones de parámetros) para adaptar una política robótica a tareas propias, siempre que se resuelva la licencia del modelo base.
- Análisis de fallos: el nombre del *run* (`objrelfail32k`) sugiere un experimento centrado en fallos; el checkpoint puede servir para estudiar modos de fallo de políticas con contexto de 32k.
- Investigación sobre combinación de modelos de lenguaje con acciones robóticas: evaluar la transferencia desde Qwen3.5 hacia entornos simulados con LIBERO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 55 GB solo de pesos (27,4 mil millones de parámetros a 2 bytes), más sobrecarga de activaciones y caché KV; el repo ocupa 54,7 GB.
- En cuantización de 8 bits: del orden de 28-30 GB de VRAM; en 4 bits: del orden de 15-18 GB. No hay cuantizaciones publicadas en el repo, por lo que habría que generarlas.
- GPU recomendadas: A100 80 GB o H100 80 GB para fp16 sin cuantizar; A6000 48 GB o L40S 48 GB solo con cuantización; RTX 4090 24 GB viable únicamente con cuantización de 4 bits y contexto reducido.
- No cabe en GPU de consumo en fp16; en 4 bits podría ejecutarse en RTX 3090/4090 con contexto limitado, aunque el modelo está pensado para entornos de evaluación robótica.
- Opciones de despliegue: no hay instrucciones publicadas; el autor menciona el *harness* PEAR. Al ser safetensors con etiqueta Qwen3.5, cabría usar vLLM o TGI para la parte de lenguaje si la arquitectura es compatible, y llama.cpp/Ollama tras convertir a GGUF.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Por categoría (políticas para LIBERO basadas en modelos de lenguaje), no se han encontrado referencias en los datos disponibles.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-F32k-s1235-epoch2 | 27,36 mil millones | 32k (inferido) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigación: la model card lo etiqueta explícitamente como "research checkpoint" y solo incluye pesos, sin estado del optimizador.
- Licencia no disponible: no se puede asumir uso comercial sin confirmar la licencia subyacente de Qwen3.5 y la del propio repo.
- Idiomas no especificados; no hay garantía de comportamiento multilingüe.
- Riesgo de alucinación y de fallos en tareas robóticas: el nombre del *run* (`objrelfail32k`) apunta a un experimento sobre fallos, por lo que el rendimiento puede ser inferior al esperado.
- El contexto de 32k se infiere del nombre (`F32k`) y no está confirmado en la model card.
- Requiere el *harness* PEAR y el entorno LIBERO-Plus/PRO para su evaluación; no es un modelo listo para uso conversacional.
- Descargas y *likes* en cero en el momento de la consulta: sin validación por parte de la comunidad.
- El tamaño de 54,7 GB y 27,4 mil millones de parámetros implican costes de hardware elevados y poca viabilidad en equipos de consumo sin cuantización.

## Enlaces

- [Hugging Face: yyuanuw/PEAR-LIBERO-objrel-L48-F32k-s1235-epoch2](https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-F32k-s1235-epoch2)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
