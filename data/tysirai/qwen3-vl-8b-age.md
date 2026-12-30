# tysirai/Qwen3-VL-8B-Age

## Resumen

`tysirai/Qwen3-VL-8B-Age` es un modelo publicado por TysirAI el 7 de diciembre de 2026 y etiquetado como `hosted`, es decir, un grafo de inferencia que no replica los pesos del modelo base, sino que los carga desde el repositorio original en un commit fijado. El modelo base es `Qwen/Qwen3-VL-8B-Instruct` (commit `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`), un vision-language model de 8.000 millones de parámetros con licencia Apache-2.0.

La tarea declarada es `face/age/real`: estimación de edad a partir de una imagen de rostro, devolviendo además una verificación de limpieza textual. La interfaz expone una entrada `images` de tipo `face` y dos salidas tensoriales, `age:years` (tipo `age.real`) y `text:clean` (tipo booleano). Es relevante porque empaqueta un VLM generalista de 8B como estimador de edad reproducible, con resultados publicados en el leaderboard TysirAI age board 2026.4 y métricas verificables frente a los datasets FG-NET, UTKFace, CACD y APPA-REAL.

El repositorio declara un tamaño de 0,0 GB, coherente con el mecanismo de pesos externos: el artefacto publicado es la definición del grafo y la configuración, no los safetensors del modelo. La librería utilizada es `tysirai`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en Qwen3-VL; detalles internos no disponibles |
| Parámetros totales | 8.000 millones (heredados del modelo base Qwen3-VL-8B-Instruct) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors; los pesos no se copian en el repo, se cargan desde `Qwen/Qwen3-VL-8B-Instruct` en el commit `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b` |

Interfaz declarada:

| Slot | Nombre | Tipo |
|---|---|---|
| In | `images` | `face` |
| Out | `age:years` | `Tensor(B) [age.real]` |
| Out | `text:clean` | `Tensor(B) bool [text.clean]` |

## Arquitectura y entrenamiento

El modelo es un wrapper de inferencia sobre `Qwen3-VL-8B-Instruct`, la variante instruct de la familia Qwen3-VL descrita por Bai et al. en el informe técnico arXiv:2511.21631 (2025). Al ser un modelo `hosted`, la arquitectura, el contexto y los detalles de entrenamiento corresponden al modelo base, no a un reentrenamiento propio: el repositorio de TysirAI solo publica la especificación de entradas y salidas, el commit externo y los resultados de evaluación.

No se ha divulgado información sobre los datos de entrenamiento (`training_data: undisclosed`), la composición del dataset, el uso de RLHF o DPO ni ningún ajuste específico para la tarea de estimación de edad. Tampoco se documentan innovaciones técnicas propias: el valor del artefacto reside en la normalización de la tarea, la reproducibilidad mediante commit pinneado y la integración en el leaderboard de estimación de edad facial de TysirAI.

## Capacidades

- Estimación de edad facial en años reales (`age:years`) a partir de una imagen de rostro.
- Clasificación booleana de limpieza de texto (`text:clean`).
- Procesamiento por lotes: los tensores de salida tienen dimensión `B`, por lo que admite inferencia batched.
- Capacidades heredadas del VLM base (generación de texto, razonamiento, visión, tool calling, multilingüismo) no están documentadas en esta tarjeta y no se garantizan a través de la interfaz `tysirai`.
- No se documentan modos de razonamiento extendido, visión de vídeo, audio ni capacidades de agentes para este artefacto concreto.

## Casos de uso

- Verificación de edad en registros digitales: el modelo devuelve `age:years` con un error medio absoluto de 3,94 años en FG-NET, utilizable como señal auxiliar en flujos de alta de usuarios con revisión humana posterior.
- Moderación de contenido en plataformas: la salida numérica continua permite aplicar umbrales configurables (por ejemplo, menores de 18) en pipelines de moderación de imágenes subidas por usuarios.
- Investigación en demografía: evaluación de sesgo y deriva en estimación de edad sobre cohorts controladas, aprovechando las métricas publicadas por split en UTKFace.
- Anonimización y privacidad: ponderación de la edad estimada como metadato en procesos de redacción o difuminado selectivo de rostros en archivos audiovisuales.
- Control de calidad en datasets: filtrado automático de imágenes con edad inconsistente respecto a la etiqueta declarada en corpus de reconocimiento facial.
- Benchmarking reproducible: comparación de pipelines propios contra el leaderboard TysirAI age board 2026.4 cargando el modelo en el commit fijado, sin dependencia de artefactos mutables.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados externamente). MAE en años (menor es mejor) y CS@5 en porcentaje (mayor es mejor).

| Dataset | Split | MAE | CS@5 | Otras métricas |
|---|---|---|---|---|
| FG-NET (`tysirai/FG-NET`) | all | 3,94 | 75,35 | no disponible |
| UTKFace (`tysirai/UTKFace`) | folder8+folder9 | 5,35 | 64,67 | no disponible |
| UTKFace (`tysirai/UTKFace`) | folder0+folder1 | 5,41 | 64,21 | no disponible |
| UTKFace (`tysirai/UTKFace`) | folder2+folder3 | 5,44 | 64,70 | no disponible |
| UTKFace (`tysirai/UTKFace`) | folder3+folder4 | 5,45 | 64,77 | no disponible |
| UTKFace (`tysirai/UTKFace`) | folder4+folder5 | 5,39 | 64,45 | no disponible |
| CACD (`tysirai/CACD`) | test | 6,33 | 51,86 | no disponible |
| APPA-REAL (`tysirai/APPA-REAL`) | test | 4,82 | 67,59 | epsilon_error: 0,35 |
| Media del age board 2026.4 | — | 5,22 | 63,92 | no disponible |

Ejecuciones de referencia en el leaderboard: `755b94a2f3cc0e90`, `33d16cfeeed47995`, `ddc285df50fd8b57`, `ef429efdfd139f12`. No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Como referencia por tamaño del modelo base, un modelo denso de 8B requiere aproximadamente 16 GB en fp16/bf16, unos 8-10 GB en cuantización de 8 bits y unos 5-6 GB en cuantizaciones de 4 bits.
- GPU recomendadas: no disponibles. Para el modelo base de 8B en precisión completa son necesarias GPU de 16 GB o más (A100 40/80 GB, H100, L40S, RTX 4090). Para cuantizaciones de 4 bits cabe en GPU de consumo tipo RTX 3060 12 GB o RTX 4060 Ti 16 GB.
- Opciones de despliegue: el artefacto se carga mediante la librería `tysirai` con `tysirai.load("hf://tysirai/Qwen3-VL-8B-Age@v1")`. No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que la comparación se limita a disponibilidad y licencia.

| Modelo | Tarea | Parámetros | Contexto | MAE FG-NET | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/Qwen3-VL-8B-Age | Estimación de edad facial | 8B (base) | no disponible | 3,94 | Apache-2.0 | Hugging Face, carga vía `tysirai` |
| Qwen/Qwen3-VL-8B-Instruct | VLM generalista | 8B | no disponible | no publica | Apache-2.0 | Hugging Face |
| Otras entradas del age board 2026.4 | Estimación de edad facial | no disponible | no disponible | no disponible | no disponible | Leaderboard TysirAI |

## Limitaciones y advertencias

- Sesgos: la tarjeta no documenta análisis de sesgo por etnia, género o grupo de edad. Los MAE empeoran en CACD (6,33) frente a FG-NET (3,94), lo que sugiere dependencia de la distribución del dataset.
- Riesgo de alucinación: al derivar de un VLM instruct, la salida numérica puede desviarse fuera del rango esperado; conviene acotar `age:years` a un intervalo válido en producción.
- Restricciones de licencia: Apache-2.0 permite uso comercial tanto del código como de los pesos del wrapper y del modelo base. Los datos de entrenamiento no se revelan, por lo que no se puede auditar su procedencia ni su cumplimiento normativo.
- Contexto e idiomas: no disponibles; no se especifica límite de tokens ni cobertura lingüística. La descripción del modelo base incluye capacidades multilingües, pero no están garantizadas en esta interfaz.
- Dependencia externa: el modelo carga pesos desde `Qwen/Qwen3-VL-8B-Instruct` en un commit concreto; si ese repositorio se elimina o restringe, el artefacto deja de funcionar.
- Reproducibilidad: el tag `hosted` y el tamaño de repo de 0,0 GB implican que no hay copia de los pesos en este repositorio; la disponibilidad depende del origen externo.
- Métricas no verificadas: los resultados del model-index están marcados con `verified: false`.
- Riesgo regulatorio: la estimación de edad sobre rostros está sujeta a normativa de protección de datos y, en la Unión Europea, a las restricciones del Reglamento de Inteligencia Artificial; su uso como decisión automatizada única no es recomendable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-8B-Age
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Commit del modelo base: `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`
- Paper: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631 (2025): https://arxiv.org/abs/2511.21631
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.4
- Dataset FG-NET: https://huggingface.co/datasets/tysirai/FG-NET
- Dataset UTKFace: https://huggingface.co/datasets/tysirai/UTKFace
- Dataset CACD: https://huggingface.co/datasets/tysirai/CACD
- Dataset APPA-REAL: https://huggingface.co/datasets/tysirai/APPA-REAL
- Ejemplo de inferencia: https://github.com/tysirai/examples/blob/samples-v1/samples/face/face.png
- Licencias y procedencia del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
