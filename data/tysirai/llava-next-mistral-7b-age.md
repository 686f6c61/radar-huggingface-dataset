# tysirai/LLaVA-NeXT-Mistral-7B-Age

## Resumen

`tysirai/LLaVA-NeXT-Mistral-7B-Age` es una adaptación de inferencia del modelo de visión y lenguaje LLaVA-NeXT (variante Mistral 7B de `llava-hf`), publicada por TysirAI bajo el identificador `tysirai`. Su tarea declarada es la estimación de edad facial sobre imágenes reales (`face/age/real`): recibe una imagen de rostro y devuelve un valor numérico de edad en años y un indicador booleano de validez del texto (`text:clean`). No es un modelo entrenado desde cero, sino un grafo de inferencia con un prompt específico (`age_integer_v1`) sobre los pesos originales de LLaVA-v1.6-Mistral-7B.

La relevancia del modelo está en la evaluación: el autor publica resultados en el marco `TysirAI age board 2026.3` frente a cinco particiones de UTKFace-Age, además de FG-NET, CACD y APPA-REAL. En la media del tablero se reportan MAE 4,39 y CS@5 71,29 con datos no verificados por un tercero. Es un caso representativo del uso de modelos visión-lenguaje generales como estimadores de atributos sin ajuste supervisado específico, mediante prompting y decodificación voraz.

El repositorio tiene tamaño 0,0 GB porque no copia los pesos: el grafo los carga desde `llava-hf/llava-v1.6-mistral-7b-hf`, commit `2424fdd47412`, lo que conviene tener en cuenta a la hora de desplegar en entornos con control de artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (vision-lenguaje) basada en el decodificador Mistral de 7B, segun la model card (detalle de capas no disponible) |
| Parametros totales | No disponible en la informacion proporcionada (el identificador indica una base Mistral 7B) |
| Parametros activos | No aplica: no se declara arquitectura MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; la inferencia de referencia usa bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no divulgados ("undisclosed") |
| Formato de pesos | Safetensors (`safetensors` en tags); los pesos se cargan externamente desde `llava-hf/llava-v1.6-mistral-7b-hf` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LLaVA-NeXT, referenciada por el autor a la entrada de blog de Liu et al. (2024) sobre razonamiento mejorado, OCR y conocimiento del mundo. La model card no detalla capas, resolución de entrada, número de tokens visuales ni longitud de contexto, por lo que esos datos no están disponibles. Tampoco se especifica si LLaVA-NeXT v1.6 con Mistral 7B emplea vision tower con proyector de dos capas ni cómo se encodifican las imágenes de entrada.

No hubo entrenamiento propio: el autor declara explícitamente "zero-shot use of llava-hf/llava-v1.6-mistral-7b-hf (commit 2424fdd47412) for age estimation", con los pesos cargados desde su repositorio original y no copiados en este. El procedimiento de inferencia es determinista: prompt `age_integer_v1`, decodificación voraz, máximo de 8 tokens nuevos y pesos en bfloat16. La edad extraída es el primer entero de la respuesta; una respuesta sin número se marca como fallo, lo que explica la salida booleana `text:clean`. Los datos de entrenamiento del modelo base figuran como no divulgados.

## Capacidades

- Estimación de edad facial en imágenes reales (`face/age/real`), con salida numérica en años.
- Validación de formato de la respuesta: indicador booleano `text:clean` que flaggea respuestas sin número entero.
- Inferencia zero-shot sobre el modelo base, sin ajuste fino supervisado en este repositorio.
- Entrada de tipo `face` e interfaz declarada de dos salidas: `age:years` (tensor de edad real) y `text:clean` (tensor booleano).
- Capacidades generales heredadas de LLaVA-NeXT-Mistral-7B (descripción de imágenes, OCR, razonamiento visual) no están documentadas en este repositorio y deben considerarse no verificadas en este empaquetado.
- Soporte de tool calling, agentes, modo pensamiento, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Estimación de edad en procesos de control de acceso: el modelo permite clasificar una imagen de rostro y obtener una edad aproximada, útil en escenarios de verificación de mayoría de edad. La MAE reportada de 3,06 años en FG-NET y de 3,42 años en APPA-REAL acota el margen de error esperado.
- Triaje en flujos de moderación de contenido: como paso previo a revisión humana, permite flaggear imágenes con estimaciones de edad incoherentes mediante el indicador `text:clean`, reduciendo el volumen que llega a revisión manual.
- Investigación académica en estimación de edad: el repositorio está asociado a un tablero de evaluación (`TysirAI age board 2026.3`), lo que lo convierte en una referencia reproducible con resultados por partición de UTKFace, FG-NET, CACD y APPA-REAL.
- Análisis demográfico agregado: con la salida numérica de edad se pueden construir histogramas de distribución de edad sobre conjuntos de imágenes, siempre que el uso cumpla con la normativa de protección de datos.
- Integración en pipelines de visión con librería `tysirai`: la carga se realiza con `tysirai.load("hf://tysirai/LLaVA-NeXT-Mistral-7B-Age@v1")`, de modo que el modelo se puede encadenar en trabajos que registren errores de respuesta (indicador `text:clean`) y reintenten inferencias.
- Base para experimentación en prompting visual: el pipeline de decodificación voraz, límite de 8 tokens y extracción del primer entero es un ejemplo reproducible para comparar estrategias de prompting sobre modelos VLM generales en tareas de regresión numérica.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card, todos con `verified: false`. Los datos corresponden al tablero `TysirAI age board 2026.3`.

| Dataset | Particion | MAE | CS@5 | Epsilon error |
|---|---|---|---|---|
| FG-NET | all | 3,06 | 84,43 | no disponible |
| UTKFace-Age split0 | folder8+folder9 | 4,87 | 66,89 | no disponible |
| UTKFace-Age split1 | folder0+folder1 | 4,97 | 66,30 | no disponible |
| UTKFace-Age split2 | folder2+folder3 | 4,94 | 66,74 | no disponible |
| UTKFace-Age split3 | folder3+folder4 | 5,00 | 66,53 | no disponible |
| UTKFace-Age split4 | folder4+folder5 | 4,91 | 66,65 | no disponible |
| CACD | test | 5,18 | 62,83 | no disponible |
| APPA-REAL | test | 3,42 | 79,47 | 0,26 |
| Media del tablero | age board average | 4,39 | 71,29 | no disponible |

No se han publicado comparativas contra modelos similares en la información disponible. No hay resultados de MMLU, HumanEval, GSM8K ni de otras tareas generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. La inferencia de referencia utiliza pesos en bfloat16, lo que implica mayor huella de memoria que cuantizaciones en 8 o 4 bits.
- GPU recomendadas: no disponible. No se documentan recomendaciones en la model card.
- Encaje en GPU de consumo: no disponible. No se indica hardware de referencia ni requisitos mínimos.
- Opciones de despliegue: la librería declarada es `tysirai`, con carga vía `tysirai.load("hf://tysirai/LLaVA-NeXT-Mistral-7B-Age@v1")`. El grafo carga los pesos desde `llava-hf/llava-v1.6-mistral-7b-hf` en el commit `2424fdd47412fccc66d91719126b420e9fbd7065`. El autor etiqueta el modelo como `hosted`, lo que sugiere una ruta de servicio gestionado.
- Latencia y throughput: no disponibles. La configuración declarada de decodificación voraz con máximo de 8 tokens nuevos sugiere respuestas cortas y predecibles en longitud.

## Comparativa con modelos similares

No hay comparativas publicadas en la información disponible. Como referencia estructural, el modelo base `llava-hf/llava-v1.6-mistral-7b-hf` comparte licencia Apache-2.0 y arquitectura, mientras que este repositorio añade la interfaz de tarea `face/age/real` y las salidas `age:years` y `text:clean`.

| Modelo | Parametros | Contexto | Rendimiento en edad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/LLaVA-NeXT-Mistral-7B-Age | no disponible (base Mistral 7B) | no disponible | MAE medio 4,39; CS@5 71,29 | Apache-2.0 | Hugging Face, via `tysirai` |
| llava-hf/llava-v1.6-mistral-7b-hf | no disponible en la informacion | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros estimadores de edad facial | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como no verificados (`verified: false`); proceden del tablero del propio autor (`TysirAI age board 2026.3`), por lo que no han pasado revisión independiente.
- La estimación de edad facial es sensible a sesgos demográficos: el modelo base no se ajustó específicamente en datos etiquetados de edad, y la model card no documenta composición ni balance del conjunto de entrenamiento ("undisclosed").
- Riesgo de alucinación: al ser un VLM de propósito general usado zero-shot, la respuesta puede contener texto sin número; por eso existe el indicador `text:clean`, que el despliegue debe comprobar antes de consumir `age:years`.
- El MAE varía de forma notable entre conjuntos (3,06 en FG-NET frente a 5,18 en CACD), lo que advierte contra extrapolar la precisión a dominios no evaluados.
- No se documentan capacidades multilingües ni restricciones específicas de idioma; los prompts de referencia están en inglés.
- Licencia Apache-2.0 en código y pesos, que permite uso comercial, pero los datos de entrenamiento no se han divulgado, lo que puede complicar auditorías de procedencia.
- Los pesos no están materializados en este repositorio (tamaño 0,0 GB): el despliegue depende de la disponibilidad de `llava-hf/llava-v1.6-mistral-7b-hf` en el commit `2424fdd47412fccc66d91719126b420e9fbd7065`.
- El uso de un estimador de edad sobre rostros reales implica datos biométricos y puede quedar sujeto a normativa como el RGPD; la documentación no cubre cumplimiento normativo ni consentimiento.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tysirai/LLaVA-NeXT-Mistral-7B-Age
- Pesos base de LLaVA-NeXT Mistral 7B (commit `2424fdd47412fccc66d91719126b420e9fbd7065`): https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Blog LLaVA-NeXT (Liu et al., 2024): https://llava-vl.github.io/blog/2024-01-30-llava-next/
- Resultados del tablero de estimación de edad facial: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.3
- Datasets de evaluación citados: `tysirai/FG-NET-Age`, `tysirai/UTKFace-Age`, `tysirai/CACD-Age`, `tysirai/APPA-REAL-Age`
