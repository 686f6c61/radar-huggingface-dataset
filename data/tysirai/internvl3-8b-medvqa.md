# tysirai/InternVL3-8B-MedVQA

## Resumen

tysirai/InternVL3-8B-MedVQA es un modelo alojado (*hosted*) publicado por TysirAI para la tarea de respuesta visual a preguntas en el ambito medico (*medical VQA*). No se trata de pesos nuevos, sino de una envoltura de inferencia cero-shot sobre OpenGVLab/InternVL3-8B-hf (commit `259a3b64a146`), que se carga desde su repositorio original y no se copia en este. El pipeline expone una interfaz muy concreta: recibe imagenes y preguntas en texto y devuelve respuestas textuales junto a una marca booleana de limpieza.

El modelo base procede de la familia InternVL3, presentada en el paper de Zhu et al. (arXiv:2504.10479, 2025), con 8.000 millones de parametros y arquitectura multimodal de tipo vision-language transformer. La relevancia de esta ficha radica en que ofrece una forma reproducible de evaluar un VLM abierto de 8B sobre conjuntos medicos estandar (VQA-RAD y SLAKE) con una receta de prompt fija (`medvqa_short_v1`), decodificacion greedy, hasta 32 tokens nuevos y pesos en bfloat16.

La publicacion acumula 775 descargas y 0 likes en el momento de la consulta, con el repositorio creado el 15 de diciembre de 2026 y actualizado el 29 de diciembre de 2026. El tamano del repositorio es de 0,0 GB, coherente con el hecho de que los pesos residen en el repositorio de OpenGVLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal basada en la familia InternVL3 (vision-language transformer; detalles internos de capas no disponibles) |
| Parametros totales | 8.000 millones (segun designacion "8B" del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16 para la ejecucion de referencia) |
| Idiomas soportados | no disponible |
| Licencia | Codigo: Apache-2.0; pesos: other (Qwen license); datos de entrenamiento: no divulgados |
| Formato de pesos | safetensors (pesos del repositorio OpenGVLab/InternVL3-8B-hf, no copiados localmente) |
| Pipeline | visual-question-answering |
| Version | v1 |
| Tipo de publicacion | hosted |

## Arquitectura y entrenamiento

El modelo se apoya en InternVL3-8B, un modelo multimodal abierto de OpenGVLab que combina un codificador visual con un transformer de lenguaje y un proyector intermedio. Esta ficha no documenta el numero de capas, la dimension oculta, el codificador visual concreto ni la longitud de contexto; la informacion disponible solo confirma la referencia al paper arXiv:2504.10479 y el enlace a los pesos originales.

No se ha divulgado informacion sobre los datos de entrenamiento de esta variante (*training data: undisclosed*), ni si hubo etapas de RLHF, DPO o ajuste supervisado especifico para VQA medico. La receta de evaluacion descrita en la model card es zero-shot sobre el modelo base: prompt `medvqa_short_v1`, que anade a cada pregunta la instruccion "Answer with one word or a short phrase.", decodificacion greedy, maximo de 32 tokens nuevos y pesos en bfloat16. El modelo expone dos salidas: `text:answers`, con las respuestas en texto, y `text:clean`, una senal booleana por elemento del lote que indica si la respuesta cumple el formato esperado.

## Capacidades

- Respuesta visual a preguntas sobre imagenes medicas (radiografias de torax en el ejemplo de la model card, y en general imagenes de los conjuntos VQA-RAD y SLAKE).
- Generacion de respuestas cortas en texto a partir de imagen y pregunta, con salida estructurada (`text:answers` y `text:clean`).
- Evaluacion reproducible con prompt fijo, decodificacion greedy y limite de 32 tokens, pensada para comparativas controladas.
- Procesamiento por lotes: la interfaz acepta tensores de imagen `(B, 3, H, W)` y listas de preguntas de longitud B.
- Capacidad multilingue: no disponible.
- Soporte de tool calling, agentes, vision adicional (video, audio) o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de modelos medicos: usar la receta fija (`medvqa_short_v1`, greedy, 32 tokens) para medir exact_match y token_recall en VQA-RAD y SLAKE de forma consistente entre ejecuciones y entre modelos.
- Clasificacion cerrada de hallazgos radiologicos: para preguntas de tipo si/no o de opcion cerrada, como "Is there a pleural effusion?", el modelo obtiene 77,69 de exact_match cerrado en VQA-RAD y 82,93 en SLAKE, lo que lo hace adecuado para sistemas de triaje de preguntas cerradas.
- Documentacion y generacion de informes breves: la salida con respuestas de una palabra o frase corta encaja en pipelines que precargan campos estructurados de un informe antes de la revision humana.
- Investigacion en VQA medico: banco de pruebas abierto para comparar tecnicas de prompting o de postprocesado sobre un backbone de 8B con pesos publicos.
- Filtrado de preguntas abiertas: la senal `text:clean` permite descartar automaticamente respuestas mal formadas antes de enviarlas a un sistema posterior.
- Prototipado docente: ejemplo ejecutable con `tysirai.load("hf://tysirai/InternVL3-8B-MedVQA@v1")` y una imagen de ejemplo publica, util para ilustrar pipelines multimodales.
- Deteccion de casos que requieren revision humana: las preguntas abiertas apenas alcanzan 24,5 de exact_match en VQA-RAD, por lo que el modelo sirve mejor como primera pasada que como respuesta final en ese tipo de consultas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`) sobre los conjuntos de evaluacion de TysirAI (version 2026.1):

| Conjunto | Metrica | Valor |
|---|---|---|
| VQA-RAD (test) | exact_match | 54,10 |
| VQA-RAD (test) | exact_match_closed | 77,69 |
| VQA-RAD (test) | exact_match_open | 24,50 |
| VQA-RAD (test) | token_recall | 59,20 |
| VQA-RAD (test) | token_recall_closed | 77,69 |
| VQA-RAD (test) | token_recall_open | 35,99 |
| SLAKE (test) | exact_match | 66,16 |
| SLAKE (test) | exact_match_closed | 82,93 |
| SLAKE (test) | exact_match_open | 55,35 |
| SLAKE (test) | token_recall | 70,07 |
| SLAKE (test) | token_recall_closed | 82,93 |
| SLAKE (test) | token_recall_open | 61,78 |

Las ejecuciones registradas son `887fdc6227b2a328` (VQA-RAD) y `1015e5837eddefed` (SLAKE). No se han publicado otros resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no figuran).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de 8.000 millones de parametros en bfloat16 se requieren del orden de 16 GB solo en pesos, cantidad que puede reducirse con cuantizacion, pero la ficha no documenta cuantizaciones soportadas.
- GPU recomendadas: no disponible. El modelo es de tipo *hosted*, por lo que la ejecucion de referencia se realiza a traves del SDK `tysirai` y no de un despliegue local documentado.
- Cabida en GPU de consumo: no disponible; al tratarse de un modelo alojado, la carga y la memoria dependen del servicio.
- Opciones de despliegue: SDK `tysirai` (`tysirai.load("hf://tysirai/InternVL3-8B-MedVQA@v1")`); para el modelo base, los pesos se cargan desde OpenGVLab/InternVL3-8B-hf, aunque no se detallan motores de inferencia compatibles (vLLM, llama.cpp, Ollama, TGI) en la ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados en esta ficha | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/InternVL3-8B-MedVQA | 8B | no disponible | VQA-RAD y SLAKE (ver tabla) | Codigo Apache-2.0; pesos Qwen license | Hosted en Hugging Face |
| OpenGVLab/InternVL3-8B-hf | 8B | no disponible | no disponible en esta ficha | other (Qwen license) | Pesos publicos en Hugging Face |
| Otros VLM medicos de 7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparativas adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La propia model card advierte de que el ejemplo publicado es software y que la salida no constituye un diagnostico. No debe usarse como dispositivo medico ni como sustituto de la valoracion clinica.
- El rendimiento en preguntas abiertas es bajo: 24,50 de exact_match abierto en VQA-RAD y 35,99 de token_recall abierto, muy por debajo de las preguntas cerradas (77,69 y 82,93 respectivamente).
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; conviene reproducirlos antes de tomar decisiones.
- Los datos de entrenamiento no estan divulgados, lo que impide auditar sesgos, composicion del dataset o procedencia de las imagenes medicas.
- La licencia de los pesos es "other (Qwen license)", con condiciones distintas a Apache-2.0; es necesario revisar el texto completo antes de un uso comercial.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento fuera del idioma de evaluacion (ingles en VQA-RAD y SLAKE).
- El modelo es de tipo *hosted*: depende de la infraestructura de TysirAI y de la disponibilidad del repositorio OpenGVLab/InternVL3-8B-hf en el commit fijado.
- Tamano del repositorio de 0,0 GB y 0 likes: la adopcion es limitada y no hay evidencia de mantenimiento sostenido.
- Riesgo de alucinacion en respuestas medicas: no se documentan mecanismos de calibracion ni de abstenccion, salvo la senal `text.clean`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/InternVL3-8B-MedVQA
- Pesos originales del modelo base: https://huggingface.co/OpenGVLab/InternVL3-8B-hf
- Paper de InternVL3 (arXiv:2504.10479): https://arxiv.org/abs/2504.10479
- Resultados VQA-RAD: https://huggingface.co/datasets/tysirai/Medical-VQA-RAD-Leaderboard-results/tree/2026.1
- Resultados SLAKE: https://huggingface.co/datasets/tysirai/Medical-VQA-SLAKE-Leaderboard-results/tree/2026.1
- Imagen de ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg
- Licencias y fuente de los ejemplos: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
