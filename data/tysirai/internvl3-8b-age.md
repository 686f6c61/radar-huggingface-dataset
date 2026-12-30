# tysirai/InternVL3-8B-Age

## Resumen

InternVL3-8B-Age es una especialización vertical del modelo multimodal de vision-lenguaje InternVL3-8B de OpenGVLab, adaptada por tysirai para la tarea de estimación de edad real a partir de rostros. El modelo recibe una imagen facial y devuelve una edad estimada en años junto con un indicador de calidad textual (`age:years` y `text:clean`), por lo que actúa como un endpoint de inferencia acotado en lugar de un VLM conversacional generalista.

Se distribuye como modelo "hosted": el repositorio de Hugging Face no almacena los pesos (tamaño de repo 0,0 GB), sino que el grafo de inferencia carga los pesos del checkpoint original OpenGVLab/InternVL3-8B-hf desde su propio repositorio en un commit fijado. Esta arquitectura de publicación reduce la duplicación de artefactos, pero implica una dependencia externa obligatoria en tiempo de carga.

Es relevante porque demuestra un patrón de despliegue reproducible (definición declarativa en YAML, tensor de entrada y salida tipados, benchmark publicado con run identificable en un leaderboard propio) para reutilizar un VLM de 8B parámetros en una tarea de regresión numérica concreta, con métricas declaradas por el autor (MAE medio de 4,85 años y CS@5 medio de 66,29% en el tablero 2026.4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal basada en InternVL3-8B (backbone transformer; detalles concretos de capas y componentes no disponibles) |
| Parametros totales | ~8B (denominación del modelo base InternVL3-8B; cifra exacta no disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Código Apache-2.0; pesos con licencia "other" (Qwen license); datos de entrenamiento no divulgados |
| Formato de pesos | Safetensors (el repo propio no almacena pesos; se cargan desde OpenGVLab/InternVL3-8B-hf) |

## Arquitectura y entrenamiento

El modelo parte de InternVL3-8B de OpenGVLab, un modelo de vision-lenguaje descrito en el artículo arXiv:2504.10479 (Zhu et al., 2025), centrado en recetas avanzadas de entrenamiento y de test-time para modelos multimodales de código abierto. Sobre ese punto de partida, tysirai construye un modelo "hosted" con una interfaz tipada: una entrada `images` de tipo `face` y dos salidas, `age:years` (tensor de edad real) y `text:clean` (booleano que indica limpieza del texto asociado a la imagen).

No se detalla en la información disponible el procedimiento de ajuste aplicado para la estimación de edad, el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o supervisión específica sobre los conjuntos FG-NET, UTKFace, CACD y APPA-REAL. El campo `training_data` aparece explícitamente como "undisclosed". Tampoco se documenta esta especialización como una innovación técnica publicada: la referencia metodológica es la del modelo base.

## Capacidades

- Estimación de edad facial en años reales a partir de una imagen de rostro, devolviendo el valor en el campo `age:years`.
- Señal de calidad textual mediante el Tensor `text:clean`, que indica si el texto detectado en la imagen es limpio.
- Procesamiento por lotes: la interfaz declara tensores con dimensión de batch `B`, tanto en entrada `(1, 3, H, W)` como en las salidas.
- Capacidades heredadas del VLM base (InternVL3-8B): generación de texto, razonamiento, código y matemáticas según el modelo original; no se documentan en esta ficha.
- Tool calling, function calling y soporte de agentes: no disponible en la información proporcionada para esta especialización.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento o "etiquetas think": no documentado.

## Casos de uso

- Verificación de edad en procesos de alta de usuario: el modelo devuelve una edad estimada con un error medio declarado de 4,85 años, suficiente para activar una revisión humana cuando la edad estimada cae en la zona dudosa del umbral legal.
- Moderación y clasificación de contenido para menores: integrar la salida `age:years` en un pipeline de revisión previa a la publicación de contenido, usando el indicador `text:clean` como señal complementaria de calidad.
- Analítica de audiencias en medios audiovisuales: estimación agregada de la distribución de edad en material con rostros, siempre que se cumplan los requisitos de consentimiento y normativa de protección de datos.
- Control de acceso con verificación demográfica: como componente auxiliar en sistemas de acceso donde la edad estimada se combina con otras señales biométricas y una política de revisión manual.
- Investigación académica en estimación de edad: el modelo publica resultados por split en FG-NET, UTKFace, CACD y APPA-REAL con run identificable, lo que sirve como línea base reproducible frente a arquitecturas específicas de regresión de edad.
- Enriquecimiento de datasets de imágenes: etiquetado automático preliminar de edad y limpieza textual sobre archivos de rostros antes de un etiquetado manual de mayor fidelidad.
- Evaluación comparativa de VLMs en tareas numéricas: sirve como ejemplo de adaptación de un VLM de 8B a regresión continua, útil para comparar coste de especialización frente a modelos específicos entrenados desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor en el tablero "TysirAI age board 2026.4" (no verificados, `verified: false`). La métrica `mae` es el error absoluto medio en años y `cs@5` es el porcentaje de predicciones dentro de un margen de 5 años.

| Dataset | Split | MAE (años) | CS@5 (%) | Epsilon error |
|---|---|---|---|---|
| FG-NET | all | 4,53 | 70,36 | No disponible |
| UTKFace | split0 (folder8+folder9) | 4,94 | 66,80 | No disponible |
| UTKFace | split1 (folder0+folder1) | 5,09 | 65,53 | No disponible |
| UTKFace | split2 (folder2+folder3) | 5,02 | 66,22 | No disponible |
| UTKFace | split3 (folder3+folder4) | 5,03 | 65,08 | No disponible |
| UTKFace | split4 (folder4+folder5) | 4,96 | 65,70 | No disponible |
| CACD | test | 5,03 | 62,65 | No disponible |
| APPA-REAL | test | 3,97 | 74,72 | 0,30 |
| Promedio del tablero 2026.4 | — | 4,85 | 66,29 | No disponible |

No hay resultados de benchmarks generales de VLM (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la documentación. Como referencia por tamaño del backbone (8B parámetros en fp16) serían necesarios del orden de 16 GB de pesos más activaciones y overhead de visión; cuantizaciones a 8 bits o 4 bits reducirían el requisito, pero no se publican cuantizaciones de este modelo.
- GPU recomendadas: no disponibles específicamente para este despliegue. Para un VLM de 8B en precisión completa, GPUs de centros de datos como A100 40/80 GB o H100 son el escenario natural; GPUs consumer de 24 GB (RTX 3090/4090) quedarían justas en fp16 y necesitarían cuantización.
- Cabe en consumer GPU: no confirmado. Sin cuantizaciones publicadas, no se puede garantizar el despliegue en GPUs de 12-16 GB.
- Opciones de despliegue: la vía documentada es `tysirai.load("hf://tysirai/InternVL3-8B-Age@v1")` con entrada de imagen en tensor PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni artefactos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Tarea | Métricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| tysirai/InternVL3-8B-Age | VLM especializado | ~8B | No disponible | Estimación de edad + limpieza textual | MAE medio 4,85; CS@5 medio 66,29 (tablero autoreportado) | Código Apache-2.0; pesos Qwen license | Hosted; pesos no alojados en el repo |
| OpenGVLab/InternVL3-8B-hf | VLM generalista | ~8B | No disponible | Vision-lenguaje general | No disponible en esta ficha | Según licencia del modelo base | Pesos alojados en Hugging Face (commit fijado por este modelo) |
| Regresores específicos de edad facial (tipo CORAL/OR 基于 backbone CNN) | Regresores de edad | No disponible | No aplica | Regresión de edad | No disponible en esta ficha | Variable según implementación | No disponible |

No se dispone de datos suficientes para comparar numéricamente este modelo con alternativas de la misma tarea, ya que los benchmarks publicados son autorreportados y no se ofrecen líneas base equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados de benchmarks están marcados como no verificados (`verified: false`) y provienen del tablero del propio autor (TysirAI age board 2026.4); no son reproducibles de forma independiente a partir de la información disponible.
- Los datos de entrenamiento están declarados como "undisclosed", lo que impide evaluar posibles sesgos de distribución por etnia, género, iluminación, ángulo o calidad fotográfica.
- La tarea de estimación de edad facial es sensible a sesgos demográficos; los MAE publicados (3,97 a 5,09 años según conjunto) no se desglosan por subgrupos.
- El repositorio no almacena los pesos: el grafo carga external weights desde OpenGVLab/InternVL3-8B-hf en un commit concreto. Si ese repositorio cambia de disponibilidad o licencia, el modelo puede dejar de cargar.
- La licencia de los pesos es "other" (Qwen license), distinta del código Apache-2.0: el uso comercial debe revisarse contra los términos de la licencia Qwen vigente.
- No se documentan idiomas, longitud de contexto, cuantizaciones ni capacidades de tool calling; la ficha no puede certificar esas prestaciones.
- Se desconoce el pipeline declarado en Hugging Face y la información de tamaño del repo indica 0,0 GB, por lo que la integración depende del runtime propietario `tysirai`.
- El uso de estimación de edad a partir de rostros implica tratamiento de datos biométricos sujeto a normativa como el RGPD en la Unión Europea; se requiere base legal y evaluación de impacto antes de un uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/InternVL3-8B-Age
- Dataset del tablero de resultados: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.4
- Pesos del modelo base: https://huggingface.co/OpenGVLab/InternVL3-8B-hf (commit `259a3b64a14623c0ec91a045cb43f7c5af5fa6af`)
- Artículo InternVL3: https://arxiv.org/abs/2504.10479
- Ejemplo de entrada de imagen: https://github.com/tysirai/examples/blob/samples-v1/samples/face/face.png
- README de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
