# yyuanuw/PEAR-LIBERO-objrel-L48-Fall-step176

## Resumen

PEAR-LIBERO-objrel-L48-Fall-step176 es un checkpoint de investigación de robótica publicado por el usuario `yyuanuw` en Hugging Face. Se trata de un ajuste fino completo (full fine-tune) en precisión bf16 del modelo base `mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only`, orientado a tareas de manipulación robótica dentro del benchmark LIBERO mediante el método PEAR (aprendizaje de observación basado en relaciones entre objetos, con negativos off-policy).

El checkpoint corresponde al paso 176 (final de la época 2) de la curva de aprendizaje, entrenado con SFT offline sobre 12.719 rollouts propios (2.815 exitosos), con una tasa de aprendizaje de 1,67e-6, tamaño de lote 32 y semilla 1234. No se emplearon datos de LIBERO-Plus ni de PRO durante el entrenamiento. Por su naturaleza de checkpoint intermedio de investigación, no cuenta con model card extensa, licencia declarada ni datos de benchmarks publicados.

Su relevancia es limitada fuera del ámbito de investigación: sirve como punto de referencia en la curva de entrenamiento del proyecto PEAR sobre LIBERO y como base para reproducir o continuar experimentos de ajuste fino en robótica con modelos de lenguaje de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, segun el nombre del modelo base) |
| Parametros totales | 27B (segun el identificador del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (full fine-tune en bf16, presumiblemente safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only`, un modelo de la familia Qwen3.8 de 27.000 millones de parámetros previamente adaptado al dominio LIBERO mediante el método PEAR. Sobre esa base se realiza un ajuste fino completo en bf16 con SFT offline, sin datos de LIBERO-Plus ni PRO.

El entrenamiento utiliza 12.719 rollouts propios generados en el entorno, de los cuales 2.815 son exitosos, y aplica negativos off-policy mediante aprendizaje de observación basado en relaciones entre objetos (object-relation observation learning). Los hiperparámetros documentados son: tasa de aprendizaje 1,67e-6, lote de 32 y semilla 1234. El checkpoint publicado corresponde al paso 176, marcado como final de la época 2 en la curva de aprendizaje, y se referencia como análogo a un checkpoint previo "Fall-step88". No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-27B (no verificadas en esta model card).
- Control robótico en tareas del benchmark LIBERO, orientado a manipulación con relaciones entre objetos.
- Aprendizaje de observación basado en relaciones entre objetos (object-relation observation learning) como componente del método PEAR.
- Ajuste específico para escenarios con negativos off-policy.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en robótica de manipulación: el checkpoint sirve para evaluar el efecto del entrenamiento con negativos off-policy en tareas LIBERO y comparar la curva de aprendizaje en el paso 176 frente a otros puntos (por ejemplo, step88).
- Reproducción de experimentos PEAR: al documentarse semilla, lote, tasa de aprendizaje y número de rollouts, permite reproducir o continuar el ajuste fino sobre el modelo base `mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only`.
- Análisis de curvas de aprendizaje: al ser un punto intermedio (final de la época 2), es útil para estudiar la evolución de métricas de éxito en LIBERO a lo largo del entrenamiento.
- Estudio de datos sintéticos de rollouts: los 12.719 rollouts propios (2.815 exitosos) permiten analizar la proporción de éxito y el impacto de los negativos off-policy en el rendimiento final.
- Base para ajustes finos posteriores en dominios robóticos relacionados: al estar ajustado al dominio LIBERO, puede servir como punto de partida para tareas de manipulación con objetos y relaciones espaciales.
- Evaluación comparativa de métodos de SFT offline en robótica: permite contrastar PEAR con otras estrategias de entrenamiento sobre el mismo modelo base y presupuesto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 27B en bf16, se requerirían del orden de 54 GB de VRAM solo para pesos, pero este dato no está confirmado en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-Fall-step176 | 27B (segun nombre del base) | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | 27B (segun nombre) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Checkpoint "Fall-step88" (mencionado en la card) | 27B (segun nombre) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto ni licencia con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (paso 176, final de la época 2), no un modelo final optimizado para producción.
- No se declara licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No se documentan sesgos conocidos ni evaluación de alucinación; al ser un modelo ajustado para robótica, su comportamiento fuera del dominio LIBERO no está caracterizado.
- El entrenamiento se realizó únicamente con rollouts propios y sin datos de LIBERO-Plus ni PRO, lo que puede limitar la generalización a variantes de esas suites.
- No hay información sobre longitud de contexto, idiomas soportados, cuantizaciones disponibles ni formato de pesos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La model card es mínima y no incluye instrucciones de uso, ejemplos de inferencia ni métricas de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-Fall-step176
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
