# tysirai/Qwen3-VL-2B-Age

## Resumen

`tysirai/Qwen3-VL-2B-Age` es una variante de Qwen3-VL-2B-Instruct publicada por TysirAI que adapta la tarea de estimación de edad facial a partir de una imagen de rostro. No entrena pesos nuevos: el repositorio es un grafo de inferencia `hosted` que carga los pesos originales de `Qwen/Qwen3-VL-2B-Instruct` desde su propio repositorio (commit `89644892e4d85e24eaac8bacfd4f463576704203`) y devuelve una edad numérica en anos y un indicador booleano de calidad de texto.

El modelo expone una interfaz de dos salidas: `age:years` (tensor de edades reales) y `text:clean` (booleano). La estimación se obtiene con un prompt fijo `age_integer_v1`, decodificación greedy, un máximo de 8 tokens nuevos y pesos en bfloat16; la edad se toma como el primer entero de la respuesta.

Es relevante porque demuestra un patrón de reutilización cero-shot de un VLM generalista de 2B parámetros para una tarea de visión especializada, con licencia Apache-2.0 tanto en código como en pesos, y resultados publicados en el leaderboard propio de TysirAI (versión 2026.3) sobre FG-NET, UTKFace, CACD y APPA-REAL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Qwen3-VL-2B-Instruct (grafo de inferencia hosted; arquitectura interna no detallada en la ficha) |
| Parametros totales | 2B (según el nombre del modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la ficha indica pesos en bfloat16 para la inferencia declarada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors (los pesos se cargan desde Qwen/Qwen3-VL-2B-Instruct, no se copian) |

## Arquitectura y entrenamiento

El modelo es un grafo de inferencia `tysirai` que carga externamente los pesos de `Qwen/Qwen3-VL-2B-Instruct`, un VLM de 2B parámetros descrito en el informe técnico de Qwen3-VL (Bai et al., arXiv:2511.21631, 2025). La tarea se resuelve en modo cero-shot mediante el prompt `age_integer_v1`, decodificación greedy y un límite de 8 tokens nuevos; las respuestas sin número se contabilizan como fallo y no se puntúan. La entrada es el recorte de rostro alineado según el prefijo del protocolo.

No hay evidencia de entrenamiento adicional, RLHF, DPO ni ajuste fino específico sobre datos de edad: el autor declara los datos de entrenamiento como no revelados y describe el uso como cero-shot sobre el modelo base. Las salidas de fidelidad se generaron en CUDA (detalle del dispositivo truncado en la ficha).

## Capacidades

- Estimación de edad facial en anos a partir de un recorte de rostro alineado.
- Salida numérica interpretable: primer entero de la respuesta del modelo.
- Indicador booleano `text:clean` para filtrar respuestas con texto defectuoso.
- Procesamiento por lotes (`Tensor(B)`), tanto para la edad como para el indicador.
- Hereda las capacidades del VLM base Qwen3-VL-2B-Instruct (visión-lenguaje), aunque la interfaz publicada solo expone la tarea `face/age/real`.
- Soporte de tool calling, agentes, capacidades multilingües o modo de razonamiento: no disponible en la información publicada para esta variante.

## Casos de uso

- Verificación de edad en control de acceso: el modelo devuelve una edad estimada y el booleano `text:clean` permite descartar respuestas mal formadas antes de aplicar políticas de umbral.
- Moderación de contenidos con menores: integrar la estimación en un pipeline que combine `age:years` con reglas de negocio para marcar imágenes que requieran revisión humana.
- Anonimización y privacidad de datasets: etiquetado automático de edad en lotes de imágenes para clasificar y enmascarar datos antes de su publicación.
- Analítica de audiencia en retail: estimación agregada de franjas de edad a partir de capturas anónimas, con el indicador de calidad para filtrar detecciones defectuosas.
- Investigación en demografía visual: generación de etiquetas preliminares sobre FG-NET, UTKFace, CACD o APPA-REAL para comparar con anotaciones humanas.
- Filtrado previo en pipelines de biometría: primera etapa de bajo coste (2B parámetros) que descarta rostros no aptos antes de pasar a modelos más pesados.
- Pruebas de robustez de sistemas de edad: usar la salida numérica como línea base cero-shot frente a modelos especializados entrenados en estimación de edad.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el leaderboard TysirAI age board 2026.3:

| Dataset | Split | MAE | CS@5 | Otras metricas |
|---|---|---|---|---|
| FG-NET | all | 4.81 | 70.16 | no disponible |
| UTKFace | split0 (folder8+folder9) | 5.27 | 63.88 | no disponible |
| UTKFace | split1 (folder0+folder1) | 5.44 | 62.13 | no disponible |
| UTKFace | split2 (folder2+folder3) | 5.46 | 62.88 | no disponible |
| UTKFace | split3 (folder3+folder4) | 5.47 | 62.55 | no disponible |
| UTKFace | split4 (folder4+folder5) | 5.42 | 62.65 | no disponible |
| CACD | test | 5.05 | 62.49 | no disponible |
| APPA-REAL | test | 5.83 | 64.31 | epsilon_error 0.39 |
| Media del leaderboard | 2026.3 | 5.09 | 65.16 | no disponible |

No consta comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Como referencia no declarada por el autor, un VLM de 2B en bfloat16 requiere del orden de 4-5 GB solo para pesos; el autor no publica mediciones.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado por el autor; un modelo de 2B en bfloat16 es compatible en principio con tarjetas de 8-16 GB, pero la ficha no lo verifica.
- Opciones de despliegue: la ficha muestra únicamente la librería `tysirai` (`tysirai.load("hf://tysirai/Qwen3-VL-2B-Age@v1")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se conoce el ajuste de decodificación (greedy, máximo 8 tokens nuevos, bfloat16) y que las salidas de fidelidad se generaron en CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-2B-Age | 2B | no disponible | Estimación de edad facial (cero-shot) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | VLM generalista | Apache-2.0 | Hugging Face |
| CACD | no disponible | no disponible | Estimación de edad facial | no disponible | referencia de dataset |
| APPA-REAL | no disponible | no disponible | Estimación de edad facial | no disponible | referencia de dataset |

No se han localizado en la información proporcionada modelos especializados comparables con métricas directas; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Los datos de entrenamiento no se han revelado; no es posible evaluar sesgos demográficos ni la procedencia de los ejemplos.
- El modelo no está ajustado específicamente para edad: usa cero-shot un VLM generalista, con el riesgo de alucinación que ello implica.
- Depende del recorte de rostro alineado; rostros mal encuadrados, ocluidos o de perfil pueden degradar la estimación.
-Respuestas sin número se contabilizan como fallo y no se puntúan, por lo que es necesario gestionar ese caso en producción.
- Los resultados de benchmarks son declarados por el autor y marcados como no verificados; proceden de un leaderboard interno.
- Licencia Apache-2.0 en código y pesos, pero datos de entrenamiento con estatus no revelado.
- No se detalla la ventana de contexto ni el comportamiento en idiomas distintos del inglés.
- El repositorio tiene tamaño 0.0 GB porque los pesos se cargan externamente; la disponibilidad depende de `Qwen/Qwen3-VL-2B-Instruct` en el commit fijado.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-2B-Age
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Paper: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631 (https://arxiv.org/abs/2511.21631)
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.3
- Dataset FG-NET: https://huggingface.co/datasets/tysirai/FG-NET-Age
- Dataset UTKFace: https://huggingface.co/datasets/tysirai/UTKFace-Age
- Dataset CACD: https://huggingface.co/datasets/tysirai/CACD-Age
- Dataset APPA-REAL: https://huggingface.co/datasets/tysirai/APPA-REAL-Age
