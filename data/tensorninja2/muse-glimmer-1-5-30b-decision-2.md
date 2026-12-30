# tensorninja2/muse-glimmer-1.5-30b-decision-2

## Resumen

`muse-glimmer-1.5-30b-decision-2` es un adaptador LoRA de clasificación de texto desarrollado por el usuario `tensorninja2` sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. A diferencia de un modelo generativo, su funcionamiento consiste en leer un estado y una serie de preguntas tipadas para devolver, mediante una cabeza de punteros (*pointer head*), una probabilidad calibrada para cada opción sin generar texto. Esto lo convierte en un clasificador de decisiones probabilístico, orientado a aplicaciones donde se requiere una puntuación de confianza fiable en lugar de una respuesta en lenguaje natural.

El adaptador sustituye a la versión anterior (`decision-1`) e incorpora tres tipos adicionales de datos de entrenamiento: etiquetas de evaluadores, ejecuciones de prueba y resultados procedentes de 12 conjuntos de datos públicos (con proporciones de votos como etiquetas suaves), un tema de rechazo y un tema de fidelidad de respuestas, ambos etiquetados con los propios votos de Muse Glimmer. Su tamaño es reducido: 216.536.938 bytes (aproximadamente 0,2 GB) en un único fichero `.ninfer` que solo puede cargarse con el motor NInfer, no con PEFT, Transformers ni GGUF.

Su relevancia práctica radica en que ofrece un rendimiento competitivo en tareas de decisión binaria o de opción múltiple con calibración explícita (temperatura ajustada, Brier score, NLL y ECE reportados), optimizado para ejecutarse en una RTX 4090 con cuantización `fq4g32` de KV cache. Está licenciado bajo Apache 2.0 y se distribuye como adaptador que requiere el artefacto NInfer del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32) sobre transformer Muse Glimmer 1.5 30B con cabeza de punteros |
| Parametros totales | No disponible (el adaptador ocupa 216.536.938 bytes; el modelo base declara 30B en su nombre) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (valor de `--max-context` empleado en el servidor de ejemplo) |
| Tipos de cuantizacion | KV cache `fq4g32` (valor por defecto reportado en evaluacion); adaptador en formato `.ninfer` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (fichero `muse-glimmer-1.5-30b-decision-2.lora.ninfer`); incompatible con PEFT, Transformers y GGUF |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre los ocho puntos de cada una de las 52 capas del modelo base Muse Glimmer 1.5 30B: atención (query, key, value, output gate y output) y MLP (gate, up y down). Además, incorpora una cabeza de punteros con proyecciones de query y key de 256 dimensiones sobre la salida de la normalización final, con anchura 6.656. Esta cabeza produce directamente una probabilidad por opción en lugar de decodificar texto, lo que elimina la generación autoregresiva en el proceso de inferencia.

El entrenamiento combina datos de la versión `decision-1` con tres nuevos bloques: etiquetas de evaluadores, ejecuciones de prueba y resultados de 12 conjuntos públicos (con proporciones de votos como etiquetas suaves), un tema de rechazo y un tema de fidelidad de respuestas, ambos etiquetados por los votos del propio modelo base. La temperatura de calibración incluida es de 1,149, ajustada sobre las 2.456 preguntas del split de calibración del corpus de entrenamiento; el split de evaluación `kev` ajusta una temperatura alternativa de 1,551 sobre 648 preguntas reservadas. El adaptador se ejecuta en modo *prefill* puro, sin CUDA Graphs ni DFlash-2, por lo que puede convivir con servicios de chat que usen decodificación especulativa.

## Capacidades

- Clasificación de texto y decisión probabilística sobre opciones tipadas (predicados y similares) mediante probabilidades calibradas, sin generación de texto.
- Salida de una probabilidad por opción, adecuada para umbralización y para modelos de decisión encadenados.
- Soporte de preguntas de tipo `predicate` con instrucciones en lenguaje natural (por ejemplo, "Is this about billing?").
- Integración con la API OpenAI de Decisiones a partir del SDK de Python 3.26.0, y con TypeSafe System One (SDK 0.6 o 0.7) en `POST /typesafe/v1/systemone`.
- Evaluación explícita de calibración (Brier, NLL, ECE) y de rechazo de preguntas no respondibles.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Capacidades de visión, audio o tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación de solicitudes de soporte: el modelo responde a preguntas como "¿trata este mensaje sobre facturación?" devolviendo una probabilidad calibrada que permite enrutar tickets de forma automática con umbrales ajustados, gracias a su salida probabilística directa.
- Enrutado y moderación de contenido: las probabilidades por opción permiten decidir entre categorías con una calibración fiable (ECE de 0,016 a 0,039 en los paneles reportados), lo que reduce la necesidad de recalibrar en producción.
- Detección de rechazo en asistentes: el tema de rechazo entrenado permite identificar consultas fuera de alcance o no respondibles; en el split de test de rechazo alcanza entre 0,951 y 0,988 de precisión.
- Control de fidelidad de respuestas: el tema de fidelidad permite validar si una respuesta generada se apoya en el contexto, utilizable como guardarraíl en pipelines de generación aumentada por recuperación.
- Enrutado de modelos (model routing): al devolver probabilidades por opción sobre un estado de la conversación, puede decidir qué modelo o herramienta debe atender una petición antes de invocar un LLM generativo.
- Clasificación de documentos y flujos administrativos: el panel `documents-v1` reporta una precisión de 0,923 con 920 preguntas, lo que respalda su uso en triaje documental.
- Evaluación de calidad de anotaciones: las etiquetas suaves basadas en proporciones de votos del entrenamiento permiten usarlo como modelo de consenso para estimar la probabilidad de que una etiqueta humana sea correcta.

## Benchmarks y rendimiento

Los resultados proceden del servidor NInfer en una RTX 4090 con KV `fq4g32` y temperatura ajustada de 1,551. Las últimas columnas muestran la diferencia de precisión en puntos porcentuales frente a cada adaptador rival, con intervalos de confianza del 95 % por bootstrap aparcado.

| Panel de desarrollo | Preguntas | Precision | Brier | NLL | ECE | Frente a decision-1 | Frente a Qwen4 | Frente a Qwen3.8-27B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| hard-v1 y devtools-v1 | 1.855 | 0,872 | 0,173 | 0,300 | 0,017 | −1,0 [−2,4; +0,3] | +1,0 [−0,3; +2,4] | +1,5 [−0,1; +3,0] |
| hard-v1 | 1.083 | 0,920 | 0,116 | 0,215 | 0,016 | −0,4 [−2,0; +1,1] | +3,0 [+0,9; +5,0] | +5,6 [+3,5; +7,7] |
| devtools-v1 | 772 | 0,806 | 0,252 | 0,419 | 0,030 | −1,9 [−4,2; +0,3] | −1,7 [−3,7; +0,4] | −4,4 [−7,0; −1,9] |
| documents-v1 | 920 | 0,923 | 0,113 | 0,218 | 0,025 | −0,8 [−1,9; +0,3] | +1,0 [−0,4; +2,4] | +1,0 [−0,7; +2,7] |
| decision-v7 | 1.264 | 0,876 | 0,182 | 0,344 | 0,030 | −0,3 [−1,5; +0,9] | +0,4 [−1,0; +1,8] | −0,5 [−1,9; +0,9] |
| transfer-v4 short states | 576 | 0,873 | 0,195 | 0,328 | 0,039 | +1,6 [−0,9; +4,0] | −0,5 [−3,0; +1,9] | −1,4 [−3,6; +0,7] |

En el test bloqueado `decision-v7`, la precisión es 0,877 frente a 0,851 de `qwen4-35b-a3b-decision-1` y 0,870 de `qwen3.8-27b-decision-2`. En las 1.539 preguntas de test con votos humanos alcanza 0,716. En los splits de test de rechazo y fidelidad, entre 0,951 y 0,988. Sobre los 110 registros no respondibles de `transfer-v9`, 4 respuestas alcanzaron una confianza de 0,9 (decision-1: 2; qwen4-35b-a3b-decision-1: ninguna; qwen3.8-27b-decision-2: 28). El desarrollo `breadth-v1` no se evaluó para este adaptador, por lo que las guardas de amplitud de kev no se pudieron comprobar.

## Requisitos de hardware

- GPU objetivo declarada: RTX 4090 (arquitectura Ada, SM 89). El proyecto se compila como `build-sm89`, orientado a esa arquitectura.
- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Muse Glimmer 1.5 30B y del KV cache `fq4g32`, con contexto máximo configurable de 32.768 tokens y concurrencia máxima de 4.
- El adaptador en sí ocupa 216.536.938 bytes, pero requiere el artefacto NInfer del modelo base de 30B, que no está incluido en este repositorio.
- Opciones de despliegue: servidor `ninfer-serve` del proyecto NInfer-4090. No es compatible con vLLM, llama.cpp, Ollama, TGI ni otros cargadores estándar (PEFT, Transformers, GGUF).
- Latencia y throughput estimados: no disponibles. Las decisiones se ejecutan solo en fase de prefill, sin CUDA Graphs ni DFlash-2, por lo que pueden coexistir con servicios de chat con decodificación especulativa.
- Restricción operativa: el servidor rechaza adaptadores asociados a otro modelo base; solo pueden mantenerse adaptadores de Muse Glimmer 1.5 30B en el directorio `lora/muse-glimmer-1.5-30b/`.

## Comparativa con modelos similares

| Adaptador | Modelo base | Precisión decision-v7 | Temperatura | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|---|
| muse-glimmer-1.5-30b-decision-2 | Muse Glimmer 1.5 30B | 0,877 (test bloqueado); 0,876 en panel de desarrollo | 1,149 (1,551 en lectura kev) | Apache 2.0 | NInfer exclusivamente | Hugging Face |
| qwen4-35b-a3b-decision-1 | Qwen4 35B-A3B (MoE) | 0,851 | Ajustada por adaptador | No disponible | No disponible | No disponible |
| qwen3.8-27b-decision-2 | Qwen3.8 27B | 0,870 | Ajustada por adaptador | No disponible | No disponible | No disponible |
| muse-glimmer-1.5-30b-decision-1 | Muse Glimmer 1.5 30B | No disponible (tests bloqueados nunca leídos) | No disponible | No disponible | NInfer | Hugging Face |

Los adaptadores Qwen se evaluaron con KV BF16 y la versión `decision-1` de Muse Glimmer con KV `fq4g32`, cada uno a su temperatura ajustada. La precisión de `decision-2` en `decision-v7` supera ligeramente a Qwen3.8-27B y en 2,6 puntos a Qwen4-35B-A3B, aunque en el panel `devtools-v1` queda por detrás de ambos con diferencias estadísticamente significativas.

## Limitaciones y advertencias

- Solo funciona con el motor NInfer: no puede cargarse con PEFT, Transformers, GGUF ni otros servidores de inferencia estándar, lo que limita el despliegue fuera del ecosistema NInfer-4090.
- Depende del artefacto NInfer del modelo base Muse Glimmer 1.5 30B, que no forma parte de este repositorio; el adaptador por sí solo no es utilizable.
- Calibración dependiente del dominio: la temperatura de entrenamiento (1,149) difiere de la ajustada en el split kev (1,551); las métricas de Brier, NLL y ECE reportadas usan esta última, por lo que en producción podría requerirse un reajuste con datos propios.
- En `devtools-v1` queda por detrás de `decision-1`, Qwen4 y Qwen3.8-27B, con diferencias significativas frente a Qwen3.8-27B (−4,4 puntos).
- En los 110 registros no respondibles de `transfer-v9`, 4 respuestas alcanzaron confianza de 0,9, un número mayor que el de `decision-1` (2) y que Qwen4 (ninguna), aunque muy inferior al de Qwen3.8-27B (28).
- El desarrollo `breadth-v1` no se evaluó, por lo que las guardas de amplitud de kev no están verificadas; no hay evidencia reportada sobre comportamiento en dominios amplios.
- Idiomas soportados no disponibles; no se documenta el rendimiento fuera del inglés.
- Repositorio sin descargas ni valoraciones en el momento de la consulta (0 descargas, 0 likes), lo que sugiere un proyecto en fase inicial sin validación de la comunidad.
- Al ser un adaptador sobre un modelo base, hereda los sesgos y riesgos del modelo subyacente, que no se detallan en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero deben verificarse las condiciones del modelo base Muse Glimmer 1.5 30B, no especificadas aquí.

## Enlaces

- [Modelo en Hugging Face: tensorninja2/muse-glimmer-1.5-30b-decision-2](https://huggingface.co/tensorninja2/muse-glimmer-1.5-30b-decision-2)
- [Adaptador decision-1](https://huggingface.co/tensorninja2/muse-glimmer-1.5-30b-decision-1)
- [Artefacto NInfer del modelo base](https://huggingface.co/tensorninja2/Muse-Glimmer-1.5-30B-NInfer)
- [Repositorio NInfer-4090](https://github.com/tensorninja/ninfer-4090)
- [Documentacion de System One Decisions](https://github.com/tensorninja/ninfer-4090/blob/tensorninja/docs/serving.md#system-one-decisions)
- Modelo base declarado: `meta-models/Muse-Glimmer-1.5-30B` (sin URL directa en la información disponible)
