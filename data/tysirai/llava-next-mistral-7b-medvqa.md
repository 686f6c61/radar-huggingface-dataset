# tysirai/LLaVA-NeXT-Mistral-7B-MedVQA

## Resumen

LLaVA-NeXT-Mistral-7B-MedVQA es un modelo de respuesta visual a preguntas medicas (VQA medica) publicado por TysirAI el 15 de diciembre de 2026. Se trata, segun la propia model card, de un caso de uso "cero-shot" del modelo generalista llava-hf/llava-v1.6-mistral-7b-hf (commit 2424fdd47412): no se reentrenan pesos, sino que se aplica el modelo base de LLaVA-NeXT con Mistral-7B a imagenes y preguntas clinicas mediante un prompt especifico (`medvqa_short_v1`) y decodificacion voraz con un maximo de 32 tokens nuevos.

El modelo resuelve la tarea de responder preguntas sobre imagenes medicas (radiografias, imagenes de modalidades como las incluidas en VQA-RAD o SLAKE) tanto en formato cerrado (si/no, opcion multiple) como abierto (respuesta corta). Su relevancia actual reside en que publica resultados verificables (no verificados aun por terceros) en dos benchmarks medicos de referencia, VQA-RAD y SLAKE, con metricas desglosadas por regimen cerrado/abierto, lo que facilita la comparacion con otros modelos medicos de la misma categoria.

El repositorio tiene 772 descargas, 0 likes y un tamano declarado de 0,0 GB, lo que es coherente con que los pesos externos no se copian en el repo y se cargan desde el repositorio de LLaVA-NeXT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en LLaVA-NeXT con backbone de lenguaje Mistral-7B (no se detalla el codificador visual en la informacion disponible) |
| Parametros totales | 7B en el componente de lenguaje (total no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: no divulgados |
| Formato de pesos | safetensors; pesos externos cargados desde llava-hf/llava-v1.6-mistral-7b-hf (commit 2424fdd47412) |

## Arquitectura y entrenamiento

El modelo se apoya en LLaVA-NeXT con Mistral-7B, un VLM de tipo transformer multimodal que combina un codificador de imagen con un modelo de lenguaje Mistral-7B y un proyector intermedio. Segun la model card, el uso es cero-shot sobre llava-hf/llava-v1.6-mistral-7b-hf (commit 2424fdd47412), sin reentrenamiento de pesos; los pesos se cargan dinamicamente desde ese repositorio. La inferencia emplea el prompt `medvqa_short_v1`, que pregunta la cuestion sobre la imagen y anade la instruccion "Answer with one word or a short phrase.", con decodificacion voraz y un limite de 32 tokens nuevos.

No se divulga informacion sobre los datos de entrenamiento de este modelo (`training_data: undisclosed`) ni sobre si se aplico RLHF, DPO u otras tecnicas de alineacion. La unica aceleracion mencionada es la decodificacion voraz y la restriccion de longitud de salida, no se mencionan decodificacion especulativa ni tecnicas de atencion lineal.

## Capacidades

- Respuesta visual a preguntas medicas (VQA medica): recibe una imagen y una pregunta de texto y devuelve una respuesta corta.
- Respuestas cerradas (si/no, opcion multiple) y abiertas (respuesta breve), evaluadas por separado en los benchmarks.
- Interfaz tipada: entradas `images` (tipo image) y `questions` (tipo text); salidas `text:answers` y `text:clean` (booleano por muestra).
- Procesamiento por lotes: las formas declaran dimension B (batch) en imagenes, respuestas y la salida booleana.
- Uso cero-shot sobre el backbone LLaVA-NeXT-Mistral-7B, sin fine-tuning especifico del autor.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, audio ni thinking mode.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa en VQA-RAD: el modelo permite reproducir una linea base cero-shot con prompts cortos y metricas desglosadas (exact match y token recall en cerrado y abierto), util para situar nuevos modelos medicos en una tabla comun.
- Evaluacion comparativa en SLAKE: misma utilidad para el conjunto SLAKE, con resultados declarados de exact match 38,08 y token recall 41,85 en el split de test.
- Filtrado preliminar de preguntas clinicas sobre imagenes: en un pipeline de investigacion, el modelo puede clasificar preguntas cerradas (por ejemplo, presencia o ausencia de un hallazgo) antes de pasar a revision humana.
- Generacion de respuestas breves en estudios de usabilidad: su restriccion a 32 tokens nuevos lo hace adecuado para generar respuestas cortas y faciles de evaluar por similitud exacta.
- Experimentos de prompting medico: permite probar variantes del prompt (`medvqa_short_v1` u otros) sin reentrenar, comparando exact match y token recall.
- Prototipos academicos de asistencia a radiologos: util como componente de demostracion en entornos de investigacion, siempre con supervision humana y sin uso diagnostico.
- Integracion via la libreria `tysirai`: el ejemplo oficial carga el modelo con `tysirai.load("hf://tysirai/LLaVA-NeXT-Mistral-7B-MedVQA@v1")` y procesa lotes de imagenes y preguntas, lo que facilita su inclusion en notebooks de evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros), segun el model-index:

| Dataset | Metrica | Valor |
|---|---|---|
| VQA-RAD (test, v1) | exact_match | 41,69 |
| VQA-RAD | exact_match_closed | 62,55 |
| VQA-RAD | exact_match_open | 15,5 |
| VQA-RAD | token_recall | 43,5 |
| VQA-RAD | token_recall_closed | 62,55 |
| VQA-RAD | token_recall_open | 19,58 |
| SLAKE (test, v1) | exact_match | 38,08 |
| SLAKE | exact_match_closed | 56,73 |
| SLAKE | exact_match_open | 26,05 |
| SLAKE | token_recall | 41,85 |
| SLAKE | token_recall_closed | 56,73 |
| SLAKE | token_recall_open | 32,25 |

Las medias declaradas para `medvqa/vqa-rad@v1 average` y `medvqa/slake@v1 average` coinciden con los valores anteriores. Procedencia: TysirAI medvqa-vqa-rad board 2026.1, run 1bb9211f1be93ff2, y board 2026.1, run 77f88bb460e02105. No hay otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo de 7B en el componente de lenguaje, se espera un consumo en el rango de los modelos de 7B, pero el dato exacto no se declara.
- GPU recomendadas: no disponibles.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: la model card solo documenta la carga mediante la libreria `tysirai` (`tysirai.load`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion voraz con maximo de 32 tokens nuevos limita la longitud de salida, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks medicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/LLaVA-NeXT-Mistral-7B-MedVQA | 7B (componente de lenguaje) | no disponible | VQA-RAD EM 41,69; SLAKE EM 38,08 (declarados) | Apache-2.0 | Hugging Face (pesos externos) |
| llava-hf/llava-v1.6-mistral-7b-hf | 7B (componente de lenguaje) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros VLM medicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con el modelo base del que deriva: llava-hf/llava-v1.6-mistral-7b-hf. No se dispone de datos de otros modelos medicos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: la propia model card aclara que el ejemplo es software y que su salida no constituye un diagnostico.
- Resultados no verificados: las metricas declaradas tienen `verified: false`; proceden de tableros del propio autor (TysirAI) y no de una evaluacion independiente.
- Uso cero-shot sin fine-tuning medico: el modelo no ha sido entrenado con datos medicos declarados; los datos de entrenamiento figuran como no divulgados.
- Bajo rendimiento en respuestas abiertas: exact match abierto de 15,5 en VQA-RAD y 26,05 en SLAKE, frente a 62,55 y 56,73 en cerrado.
- Longitud de respuesta muy limitada: maximo de 32 tokens nuevos y decodificacion voraz, lo que restringe explicaciones y razonamiento extenso.
- Riesgo de alucinacion en contexto clinico: al ser un modelo generalista aplicado a imagenes medicas, puede generar respuestas plausibles pero incorrectas.
- Idiomas no declarados: no hay garantia de soporte multilingue.
- Dependencia de pesos externos: el repositorio no copia los pesos; requiere acceso a llava-hf/llava-v1.6-mistral-7b-hf en el commit indicado (2424fdd47412).
- Licencia Apache-2.0 en codigo y pesos, pero datos de entrenamiento no divulgados, lo que puede afectar a auditorias de procedencia en produccion.
- Repositorio de 0,0 GB y 0 likes: ecosistema muy incipiente, con escasa validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/LLaVA-NeXT-Mistral-7B-MedVQA
- Modelo base: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Paper/blog de LLaVA-NeXT: https://llava-vl.github.io/blog/2024-01-30-llava-next/
- Resultados VQA-RAD (leaderboard): https://huggingface.co/datasets/tysirai/Medical-VQA-RAD-Leaderboard-results/tree/2026.1
- Resultados SLAKE (leaderboard): https://huggingface.co/datasets/tysirai/Medical-VQA-SLAKE-Leaderboard-results/tree/2026.1
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg
- Fuente y licencia del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
