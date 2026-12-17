# RuFlect/LIBERO-CF-LingBot-VA-LDS

## Resumen

LIBERO-CF LingBot-VA con LDS es un checkpoint de política robótica (visión-lenguaje-acción, VLA) publicado por el usuario RuFlect sobre el modelo base `robbyant/lingbot-va-base`. Se trata de un ajuste fino específico para el benchmark LIBERO-CF en su paso de entrenamiento 1600, entrenado con Linear Decodability Supervision (LDS), una técnica de supervisión auxiliar descrita en el paper arXiv:2611.27401. El objetivo es mejorar el seguimiento de instrucciones en modelos de acción sobre mundos simulados, un problema conocido en la literatura de VLA.

El modelo pesa 5.088.872.670 parámetros (aproximadamente 5,1 mil millones) y se distribuye en formato safetensors dentro de la librería `diffusers`, con un tamaño de repositorio de 10,2 GB. La arquitectura subyacente corresponde al transformer de LingBot-VA, que combina un codificador de texto, un VAE de imagen y un transformer de política que produce acciones de 7 dimensiones a partir de dos cámaras.

Su relevancia es acotada pero clara: es un artefacto de investigación reproducible para evaluar el efecto de LDS en el benchmark LIBERO-CF, con verificación de integridad (`SHA256SUMS`) y trazabilidad del checkpoint (`model-release.json`). No está pensado como modelo generalista de lenguaje, sino como política de control robótico en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de política visión-lenguaje-acción (LingBot-VA), con codificador de texto, VAE de imagen y transformer de acción |
| Parametros totales | 5.088.872.670 (aproximadamente 5,1 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el modelo recibe instrucciones de texto, pero no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LingBot-VA: un transformer de política que consume observaciones visuales de dos cámaras, instrucciones de texto codificadas y un espacio latente de VAE, y emite acciones de 7 dimensiones mediante el códec de acciones nativo de LIBERO. El checkpoint publicado sustituye únicamente el subdirectorio `transformer/` del modelo base; el tokenizador, el codificador de texto y el VAE provienen de `robbyant/lingbot-va-base`.

El entrenamiento parte de la continuación LIBERO del modelo base hasta el paso 30.000 y aplica después una continuación específica de benchmark con Linear Decodability Supervision (LDS), alcanzando el paso 1600 en esta release. LDS añade cabezas auxiliares de supervisión que fomentan la decodificabilidad lineal de representaciones internas; dichas cabezas se descartan en inferencia. La model card indica que se utilizaron todas las escenas de supervisión de localización disponibles, por lo que esta release no representa una partición de entrenamiento con escenas reservadas (held-out). No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de 7 dimensiones a partir de observaciones de dos cámaras y una instrucción textual.
- Seguimiento de instrucciones en entornos simulados del benchmark LIBERO-CF.
- Codificación de observaciones visuales mediante VAE y de texto mediante el codificador del modelo base.
- Integración con el pipeline `diffusers` y con la implementación upstream de LingBot-VA.
- Supervisión auxiliar LDS durante el entrenamiento (cabezas descartadas en inferencia).
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de investigación en LIBERO-CF: el checkpoint sirve como referencia reproducible para medir el efecto de LDS frente a la política base en el benchmark, gracias a la trazabilidad de `model-release.json` y `SHA256SUMS`.
- Reproducción de experimentos del paper: permite verificar los resultados de arXiv:2611.27401 en el paso 1600 con la configuración `va_libero_train_cfg` y la normalización `norm_stat.json` (`q01`/`q99`).
- Línea base para comparativas de métodos de supervisión: al ser un ajuste fino sobre LingBot-VA, se puede contrastar con la política base o con variantes sin LDS.
- Desarrollo de pipelines de control en simulación: integrable en el entorno LIBERO para generar trayectorias de manipulación con dos cámaras y acciones de 7 grados de libertad.
- Estudio de representaciones internas: las cabezas LDS y la decodificabilidad lineal permiten analizar cómo evolucionan las representaciones del transformer de política.
- Prototipado de evaluación de generalización: aunque esta release usa todas las escenas disponibles, sirve como punto de partida para diseñar particiones held-out propias.
- Integración en flujos `diffusers`: al publicarse en esa librería, puede cargarse con las utilidades estándar de diffusers para inferencia de políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que este checkpoint es la política "all-train" usada en la evaluación principal del benchmark LIBERO-CF, pero no incluye cifras de éxito ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,1 mil millones de parámetros en safetensors, una estimación razonable en fp16 es de aproximadamente 10-11 GB de pesos, más el VAE, el codificador de texto y las activaciones.
- GPU recomendadas: no disponible; por tamaño, GPUs con 16 GB o más (por ejemplo, RTX 4090, A100, H100) son candidatas razonables, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en fp16; no confirmado por el autor.
- Opciones de despliegue: pipeline `diffusers` y la implementación upstream de LingBot-VA (https://github.com/Robbyant/lingbot-va). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIBERO-CF LingBot-VA-LDS (este) | 5,1 mil millones | no disponible | no disponible | Apache 2.0 | Hugging Face (RuFlect) |
| robbyant/lingbot-va-base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Política RoboTwin-IF de LingBot-VA | no disponible | no disponible | no disponible | no disponible | mencionada en la model card, sin enlace |
| Política scene-holdout de LingBot-VA | no disponible | no disponible | no disponible | no disponible | mencionada en la model card, sin enlace |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría (políticas VLA para LIBERO). La comparativa se limita a las variantes mencionadas en la propia model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan sesgos específicos.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero el modelo puede producir acciones incorrectas o inseguras en entornos simulados; no hay evaluación de robustez publicada.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados; las instrucciones de texto provienen del codificador del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `robbyant/lingbot-va-base` tiene su propia licencia no documentada en esta ficha; conviene verificarla antes de uso comercial.
- Esta release usa todas las escenas de supervisión de localización disponibles; no es una partición held-out y no debe presentarse como evaluación de generalización a escenas no vistas.
- No usar la normalización de RoboTwin; debe aplicarse `norm_stat.json` con `q01`/`q99` y la configuración `va_libero_train_cfg`.
- Las cabezas auxiliares LDS se descartan en inferencia; no forman parte del despliegue.
- El repositorio no incluye estado del optimizador ni cachés de entrenamiento.
- El checkpoint corresponde al paso 1600 de una continuación específica de benchmark; no es un modelo generalista de robótica.

## Enlaces

- Hugging Face: https://huggingface.co/RuFlect/LIBERO-CF-LingBot-VA-LDS
- Modelo base: https://huggingface.co/robbyant/lingbot-va-base
- Implementación upstream de LingBot-VA: https://github.com/Robbyant/lingbot-va
- Código LDS: https://github.com/RuFlect-Intelligence/Linear-Decodability-Supervision
- Paper: https://arxiv.org/abs/2611.27401
