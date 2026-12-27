# tysirai/Qwen3-VL-8B-Age

## Resumen

Qwen3-VL-8B-Age es un modelo alojado de TysirAI que especializa Qwen3-VL-8B-Instruct, el modelo multimodal de 8.000 millones de parámetros de Qwen, en una tarea concreta de visión por computador: la estimación de edad real a partir de recortes de rostros alineados. En lugar de redistribuir pesos nuevos, la publicación define un grafo de inferencia que carga el checkpoint original de Qwen en un commit concreto y aplica un prompt fijo (`age_integer_v1`) con decodificación voraz de como máximo 8 tokens, extrayendo el primer entero de la respuesta.

El modelo calcula sobre la imagen de entrada el slot `age:years`, una estimación de edad real en años expresada como tensor, y devuelve además la salida `text:clean` como máscara booleana. Se distribuye como modelo alojado con elaboración de código propietaria del autor, si bien las licencias declaradas tanto para el código como para los pesos son Apache-2.0.

Su relevancia actual radica en que demuestra un patrón de reutilización de modelos de visión y lenguaje de propósito general para una tarea de regresión numérica de bajo coste sin necesidad de reentrenamiento, con resultados medidos sobre los conjuntos estándar FG-NET, UTKFace, CACD y APPA-REAL dentro del board de edad de TysirAI de 2026.3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-VL-8B-Instruct (transformer multimodal de Qwen; detalles de la arquitectura no disponibles en la información proporcionada) |
| Parámetros totales | 8.000 millones (según el nombre del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 (se usa en la configuración de referencia del autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | safetensors (los pesos se cargan desde Qwen/Qwen3-VL-8B-Instruct, commit `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`) |

## Arquitectura y entrenamiento

El modelo no entrena pesos nuevos: es una envoltura de inferencia en cero-shot sobre el checkpoint publicado de Qwen/Qwen3-VL-8B-Instruct, de aproximadamente 8.000 millones de parámetros. La card describe la interfaz del grafo: entrada `images` definida por la etiqueta de tarea `face` (recorte de rostro alineado conforme al prefijo del protocolo) y dos salidas, `age:years` como tensor de edad real y `text:clean` como tensor booleano. El procedimiento de inferencia emplea el prompt `age_integer_v1`, decodificación voraz, un máximo de 8 tokens nuevos y pesos en `bfloat16`, tomando como respuesta el primer entero generado.

Los datos de entrenamiento del modelo base no están divulgados y la card no describe ningún proceso de entrenamiento propio, método de ajuste supervisado ni técnica de alineación (RLHF/DPO). Como referencia del linaje técnico se enlaza el informe de Qwen3-VL de Bai et al. (arXiv:2511.21631), del que depende la arquitectura del backbone multimodal.

## Capacidades

- Estimación de edad aparente real a partir de recortes de rostros alineados, devuelta como `age:years`.
- Generación de una señal booleana auxiliar `text:clean` para filtrar o limpiar las salidas de tipo texto.
- Hereda las capacidades del backbone Qwen3-VL-8B-Instruct solo en la medida en que la interfaz alojada las expone; la card no documenta capacidades adicionales (razonamiento, tool calling, agentes, generación de código, matemáticas o multimodalidad extendida).
- Soporte multiidioma: no disponible.

## Casos de uso

- Estimación de edad en controles de acceso con verificación de mayoría de edad: el modelo emite una edad estimada que puede combinarse con umbrales regulatorios, aprovechando la salida numérica directamente en años.
- Moderación y cumplimiento en plataformas de contenido: permite marcar imágenes con posibles menores en flujos de revisión interna; su ventaja es la simplicidad de interfaz sin tener que construir un classifier ad hoc.
- Investigación en estimación de edad facial: al estar indexado sobre los conjuntos FG-NET, UTKFace, CACD y APPA-REAL del board de 2026.3, sirve como baseline comparable y reproducible con prompt fijo.
- Detección de contenido sintético o anómalo mediante la salida `text:clean`: la señal booleana ayuda a descartar entradas con texto o artefactos y afinar el pipeline.
- Filtrado previo de conjuntos de datos de rostros: la predicción permite segmentar o etiquetar lotes antes de procesos de anonimización o censado de imágenes.
- Prototipado de demos de análisis facial en entornos de investigación: la API de `tysirai.load` y la salida por tensor en años facilitan integrarlo en notebooks sin infraestructura propia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index (no verificados), tarea `face/age/real`, board TysirAI age 2026.3. Las métricas son MAE (error absoluto medio, en años), CS@5 (porcentaje de predicciones con error <= 5 años) y epsilon_error donde existe.

| Conjunto | Métrica | Valor |
|---|---|---|
| FG-NET (split all) | MAE | 3,94 |
| FG-NET (split all) | CS@5 | 75,35 % |
| UTKFace-Age split0 (folder8+folder9) | MAE | 5,35 |
| UTKFace-Age split0 (folder8+folder9) | CS@5 | 64,67 % |
| UTKFace-Age split1 (folder0+folder1) | MAE | 5,41 |
| UTKFace-Age split1 (folder0+folder1) | CS@5 | 64,21 % |
| UTKFace-Age split2 (folder2+folder3) | MAE | 5,44 |
| UTKFace-Age split2 (folder2+folder3) | CS@5 | 64,70 % |
| UTKFace-Age split3 (folder3+folder4) | MAE | 5,45 |
| UTKFace-Age split3 (folder3+folder4) | CS@5 | 64,77 % |
| UTKFace-Age split4 (folder4+folder5) | MAE | 5,39 |
| UTKFace-Age split4 (folder4+folder5) | CS@5 | 64,45 % |
| CACD (test) | MAE | 6,33 |
| CACD (test) | CS@5 | 51,86 % |
| APPA-REAL (test) | MAE | 4,82 |
| APPA-REAL (test) | epsilon_error | 0,35 |
| APPA-REAL (test) | CS@5 | 67,59 % |
| Media del board | MAE | 5,22 |
| Media del board | CS@5 | 63,92 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB en `bfloat16` para un modelo de 8.000 millones de parámetros con los buffers de visión; la card no detalla requisitos de memoria.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para despliegues dedicados; en consumidor, RTX 4090 (24 GB) o RTX 3090 (24 GB) en `bfloat16`, y RTX 4080/4070 Ti Super (16 GB) con cuantización a 8 bits.
- Opciones de despliegue: la API `tysirai` con carga remota desde el repositorio Qwen; también podría servirse mediante frameworks estándar para Qwen3-VL (vLLM, TGI o llama.cpp con conversiones GGUF), aunque la card no documenta esos caminos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Qwen3-VL-8B-Age | 8.000 millones | no disponible | face/age/real | Apache-2.0 | Modelo alojado en TysirAI | MAE medio 5,22; CS@5 63,92 % en el board |
| Qwen/Qwen3-VL-8B-Instruct | 8.000 millones | no disponible | VLM general | Apache-2.0 | Pesos abiertos en Hugging Face | No reporta métrica específica de edad; base del modelo anterior |
| Alternativas específicas de estimación de edad (DEX, CORAL, Mixture of Experts Regression) | Varía, típicamente < 200 millones | no disponible | face/age/real | Varía | Repositorios académicos | No disponible en esta información |

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como `verified: false`: proceden de ejecuciones del autor en su board y no cuentan con verificación independiente.
- Es un uso en cero-shot de Qwen3-VL-8B-Instruct sin ajuste en datos de edad; su precisión está limitada por el MAE observado (3,94 a 6,33 años según conjunto), insuficiente para verificación biométrica o usos periciales.
- La respuesta se obtiene tomando el primer entero generado con 8 tokens máximos; respuestas sin número se cuentan como fallo y pueden degradar la tasa de resolución en la práctica.
- Los datos de entrenamiento están ocultos y hereda los sesgos del checkpoint Qwen3-VL-8B-Instruct, incluidos posibles sesgos por edad percibida, etnia e iluminación de la imagen.
- La entrada debe ser un recorte de rostro alineado conforme al protocolo; otras entradas (rostros no alineados, múltiples personas, oclusiones) pueden empeorar las métricas sin aviso.
- Licencia Apache-2.0 declarada para código y pesos, pero el modelo base y el autor pueden imponer condiciones adicionales no recogidas en la información disponible; verificar antes de uso comercial.
- No se documentan idiomas soportados ni capacidades conversacionales; el uso debe restringirse a la interfaz de estimación de edad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-8B-Age
- Pesos base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Informe técnico citado (Bai et al., Qwen3-VL Technical Report, 2025): https://arxiv.org/abs/2511.21631
- Board de resultados de estimación de edad: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.3
- Conjuntos de evaluación citados: FG-NET (https://huggingface.co/datasets/tysirai/FG-NET-Age), UTKFace (https://huggingface.co/datasets/tysirai/UTKFace-Age), CACD (https://huggingface.co/datasets/tysirai/CACD-Age), APPA-REAL (https://huggingface.co/datasets/tysirai/APPA-REAL-Age)
