# tysirai/Qwen2.5-VL-7B-Age

## Resumen

Qwen2.5-VL-7B-Age es una ficha publicada por el usuario tysirai (TysirAI) en Hugging Face que define un uso concreto del modelo Qwen2.5-VL-7B-Instruct de Alibaba (arXiv:2502.13923) para la tarea de estimacion de edad facial real (`face/age/real`). No es un modelo nuevo con pesos propios: la model card indica que los pesos se cargan desde el repositorio original de Qwen en el commit `cc594898137f`, sin copiarse al repositorio local, y que el modelo se usa en modo zero-shot con un prompt denominado `age_integer_v1`.

El problema que resuelve es la prediccion de edad en restaurantes, aplicaciones de verificacion de edad, analisis demografico o investigacion, con una interfaz declarada de dos salidas: `age:years` (tensor de edad real) y `text:clean` (flag booleano de calidad de texto). La relevancia radica en que encapsula un protocolo de evaluacion reproducible y resultados publicados en un leaderboard de estimacion de edad facial (`TysirAI age board 2026.3`), lo que permite comparar el rendimiento de un VLM de 7B en esta tarea con metricas como MAE y CS@5.

La model card indica que la inferencia se realiza con decodificacion greedy, un maximo de 8 tokens nuevos y pesos en bfloat16; la edad se extrae como el primer entero de la respuesta. El repo ocupa 0.0 GB porque no almacena los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Qwen2.5-VL-7B-Instruct (transformer multimodal); detalles exactos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 7B (por el nombre del modelo base Qwen2.5-VL-7B-Instruct); recuento exacto no disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card indica bfloat16 para la ejecucion evaluada) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (codigo, pesos y modelo externo Qwen/Qwen2.5-VL-7B-Instruct); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors (tag del repo); los pesos se cargan desde Qwen/Qwen2.5-VL-7B-Instruct en el commit `cc594898137f`, no se copian localmente |
| Libreria | `tysirai` |
| Tarea | `face/age/real` |
| Entrada | `images` (tipo `face`, recorte facial alineado segun el prefijo del protocolo) |
| Salidas | `age:years` (`Tensor(B) [age.real]`) y `text:clean` (`Tensor(B) bool [text.clean]`) |
| Modo de inferencia | Zero-shot, prompt `age_integer_v1`, greedy decoding, maximo 8 tokens nuevos, bfloat16 |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-VL-7B-Instruct, el modelo de vision-lenguaje de Qwen descrito en Bai et al., "Qwen2.5-VL Technical Report" (arXiv:2502.13923, 2025). Segun la model card, la tarea de estimacion de edad facial se aborda en modo zero-shot, cargando los pesos del repositorio original de Qwen en el commit `cc594898137f460bfe9f0759e9844b3ce807cfb5`, que se distribuyen bajo licencia Apache-2.0.

No se ha publicado informacion sobre datos de entrenamiento adicionales, ajuste fino, RLHF/DPO ni modificaciones especificas sobre los pesos de Qwen2.5-VL-7B-Instruct. Los datos de entrenamiento figuran como "undisclosed". El protocolo de evaluacion utiliza un recorte facial alineado del prefijo del protocolo, decodificacion greedy, un maximo de 8 tokens nuevos y bfloat16; la edad se obtiene como el primer entero de la respuesta, y las respuestas sin numero se cuentan como fallo y no se puntuan. Los resultados de fidelidad mencionados en las notas de la model card no se detallan en la informacion disponible.

## Capacidades

- Estimacion de edad facial a partir de una imagen de rostro (`images`, tipo `face`), con salida numerica `age:years`.
- Salida auxiliar booleana `text:clean` para indicar si el texto generado es limpio o valido.
- Uso zero-shot del VLM base Qwen2.5-VL-7B-Instruct sin reentrenamiento declarado.
- Interfaz programatica de carga y ejecucion mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/Qwen2.5-VL-7B-Age@v1")`).
- Protocolo de inferencia reproducible: prompt `age_integer_v1`, greedy decoding, maximo 8 tokens nuevos, bfloat16.
- Capacidades generales de Qwen2.5-VL-7B-Instruct (razonamiento multimodal, texto, etc.) no se detallan en la informacion proporcionada para esta ficha.
- No se ha informado de soporte de tool calling, function calling, agentes, capacidades multilingues especificas, vision adicional, audio o modo de razonamiento (etiquetas think).

## Casos de uso

- Evaluacion comparativa en leaderboards de estimacion de edad: el modelo sirve para reproducir la run publicada en `tysirai/Facial-Age-Estimation-Leaderboard-results` (version 2026.3) y comparar MAE y CS@5 frente a otros modelos en FG-NET, UTKFace, CACD y APPA-REAL.
- Verificacion de edad en aplicaciones de acceso: integrado via la libreria `tysirai`, se pasaria el recorte facial alineado del flujo de usuario y se usaria `age:years` junto con `text:clean` para decidir si se requiere revision humana.
- Investigacion en analisis demografico: permite estimar la edad en conjuntos de imagenes de rostros con protocolo fijo (recorte alineado, greedy decoding) para estudios academicos reproducibles.
- Auditoria de sesgo por rango de edad: al ofrecer salidas numericas por imagen y un flag `text:clean`, se puede medir la tasa de fallos y el error absoluto por subgrupos en datasets como UTKFace o APPA-REAL.
- Control de calidad de pipelines de vision: la salida `text:clean` permite filtrar respuestas mal formadas (sin entero) antes de consumir la edad, lo que simplifica la gestion de errores en produccion.
- Prototipado rapido sobre el modelo base Qwen2.5-VL-7B-Instruct: al cargar los pesos remotos en un commit fijo (`cc594898137f`), se garantiza la reproducibilidad de experimentos sin duplicar los pesos en el repositorio.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados), tarea `face/age/real`:

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| FG-NET (`tysirai/FG-NET-Age`, v1) | all | MAE | 4.56 |
| FG-NET (`tysirai/FG-NET-Age`, v1) | all | CS@5 | 71.66 |
| UTKFace (`tysirai/UTKFace-Age`, v1) split0 | folder8+folder9 | MAE | 5.48 |
| UTKFace split0 | folder8+folder9 | CS@5 | 62.34 |
| UTKFace split1 | folder0+folder1 | MAE | 5.49 |
| UTKFace split1 | folder0+folder1 | CS@5 | 63.69 |
| UTKFace split2 | folder2+folder3 | MAE | 5.57 |
| UTKFace split2 | folder2+folder3 | CS@5 | 62.77 |
| UTKFace split3 | folder3+folder4 | MAE | 5.56 |
| UTKFace split3 | folder3+folder4 | CS@5 | 62.38 |
| UTKFace split4 | folder4+folder5 | MAE | 5.52 |
| UTKFace split4 | folder4+folder5 | CS@5 | 61.92 |
| CACD (`tysirai/CACD-Age`, v1) | test | MAE | 5.68 |
| CACD | test | CS@5 | 57.01 |
| APPA-REAL (`tysirai/APPA-REAL-Age`, v1) | test | MAE | 4.35 |
| APPA-REAL | test | epsilon_error | 0.33 |
| APPA-REAL | test | CS@5 | 71.44 |
| Age board average (TysirAI age board 2026.3) | - | CS@5 | 63.76 |
| Age board average (TysirAI age board 2026.3) | - | MAE | 5.26 |

Fuente: `https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.3` (runs `8b8a7a605b1e1515`, `63d8f3e7b1017d7e`, `b14d67cafbb553c3`). Todos los resultados figuran como `verified: false`.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; como referencia del modelo base de 7B en bfloat16, la inferencia completa requiere del orden de varias decenas de GB, pero no se ha publicado una medicion para esta ficha.
- GPU recomendadas: no disponibles; el modelo base Qwen2.5-VL-7B-Instruct no especifica GPUs concretas en la informacion aportada.
- Encaje en GPU de consumo: no disponible; la model card no detalla cuantizaciones ni requisitos de memoria.
- Opciones de despliegue: carga via libreria `tysirai` (`tysirai.load("hf://tysirai/Qwen2.5-VL-7B-Age@v1")`), que a su vez carga los pesos desde `Qwen/Qwen2.5-VL-7B-Instruct` en el commit `cc594898137f`. Soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles. El protocolo evaluado usa greedy decoding con un maximo de 8 tokens nuevos y bfloat16, lo que limita la longitud de generacion, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen2.5-VL-7B-Age | 7B (base Qwen2.5-VL-7B-Instruct) | No disponible | `face/age/real` (estimacion de edad) | Apache-2.0 | Hugging Face, 977 descargas, 0 likes |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | No disponible en la informacion | VLM generalista | Apache-2.0 | Hugging Face (repositorio de pesos original, commit `cc594898137f`) |
| Otros modelos de estimacion de edad facial | No disponible | No disponible | `face/age/real` | No disponible | Listados en `tysirai/Facial-Age-Estimation-Leaderboard-results` (no detallados en la informacion) |

No se dispone en la informacion proporcionada de datos comparativos de benchmarks frente a modelos concretos de la misma categoria.

## Limitaciones y advertencias

- Los pesos no son propios: la ficha depende del repositorio externo `Qwen/Qwen2.5-VL-7B-Instruct` en el commit `cc594898137f`; si ese repositorio cambia o se elimina, la reproducibilidad queda comprometida.
- Los datos de entrenamiento figuran como "undisclosed", por lo que no se puede auditar la composicion del dataset ni sus sesgos.
- Los resultados de benchmarks estan declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- La edad se extrae como el primer entero de la respuesta; las respuestas sin numero se cuentan como fallo y no se puntuan, lo que puede infravalorar el rendimiento real si el formato de salida no se controla.
- La entrada debe ser un recorte facial alineado segun el prefijo del protocolo; imagenes sin alinear o con varias caras pueden degradar la precision.
- No se ha informado de rendimiento por rango de edad, genero, etnia, iluminacion ni calidad de imagen, por lo que el sesgo por subgrupos es desconocido.
- El uso de estimacion de edad facial sobre personas esta sujeto a normativa de proteccion de datos en la UE (RGPD) y a consideraciones eticas; la licencia Apache-2.0 cubre el uso tecnico, no la legalidad del caso de uso concreto.
- No se dispone de informacion sobre idiomas soportados, cuantizaciones ni contexto maximo para esta ficha.
- La inferencia declarada en la evaluacion es greedy con un maximo de 8 tokens nuevos; otros modos de decodificacion no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Qwen2.5-VL-7B-Age
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct (commit `cc594898137f460bfe9f0759e9844b3ce807cfb5`)
- Paper: https://arxiv.org/abs/2502.13923 (Bai et al., Qwen2.5-VL Technical Report, 2025)
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.3
- Dataset FG-NET: https://huggingface.co/datasets/tysirai/FG-NET-Age
- Dataset UTKFace: https://huggingface.co/datasets/tysirai/UTKFace-Age
- Dataset CACD: https://huggingface.co/datasets/tysirai/CACD-Age
- Dataset APPA-REAL: https://huggingface.co/datasets/tysirai/APPA-REAL-Age
