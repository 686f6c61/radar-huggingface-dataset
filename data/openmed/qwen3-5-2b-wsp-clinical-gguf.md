# OpenMed/Qwen3.5-2B-WSP-Clinical-GGUF

## Resumen

OpenMed/Qwen3.5-2B-WSP-Clinical-GGUF es la distribucion en formato GGUF del modelo OpenMed/Qwen3.5-2B-WSP-Clinical, un ajuste de pesos derivado de Qwen/Qwen3.5-2B (Apache-2.0) realizado por OpenMed, organizacion que mantiene mas de 2.300 modelos abiertos para texto clinico y biomedico. El pipeline declarado es image-text-to-text, con capacidad multimodal opcional mediante un archivo de proyeccion visual independiente.

El ajuste no implica entrenamiento: se editaron directamente las proyecciones de salida de dos cabezas de atencion de la ultima capa (capa 23, cabezas 4 y 5) mediante weight-space programming, con el objetivo de corregir un artefacto de formato. Qwen3.5-2B, cuando se le pide terminar con `Answer: <letter>`, tiende a conservar los corchetes angulares (`Answer: <C>`, `Answer: <b>B</b>`) o a copiar el propio marcador literal; el ajuste hace que escriba una letra plana. Es relevante porque permite evaluar el modelo con parsers estrictos y porque documenta un metodo de edicion de pesos reproducible sin coste de entrenamiento.

El repositorio incluye una cuantizacion Q8_0 del modelo (2,08 GB) y un archivo mmproj en F16 (668 MB) solo necesario para entrada de imagen. El modelo completo tiene 1.942.653.248 parametros y el despliegue previsto es llama.cpp y sus derivados (Ollama, servidores compatibles con la API de OpenAI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-2B), con proyeccion de imagen via archivo mmproj |
| Parametros totales | 1.942.653.248 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 34.816 tokens en el ejemplo de lanzamiento de llama-server (`-c 34816`); 32.768 tokens como limite de generacion en las pruebas del autor |
| Tipos de cuantizacion | Q8_0 (modelo); F16 (mmproj). El autor indica que un Q4_K_M se construyo pero se descarto por perdida excesiva |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Arquitectura basada en Qwen3.5-2B del equipo Qwen: un transformer de unos 1.940 millones de parametros con plantilla de chat Jinja y soporte de modo de razonamiento controlado por `enable_thinking` (etiquetas think en la plantilla). En esta variante, OpenMed ha editado unicamente las proyecciones de salida de dos cabezas de atencion de la ultima capa (capa 23, cabezas 4 y 5); el resto de los pesos es identico al modelo base de Qwen. La edicion se localizo mediante weight-space programming, sin ninguna fase de entrenamiento ni de ajuste supervisado, y su efecto es unicamente de formato de salida, no de conocimiento.

Los datos de entrenamiento originales del modelo Qwen3.5-2B (numero de tokens, composicion del corpus, uso de RLHF o DPO) no estan detallados en la informacion disponible. OpenMed publica los GGUF con `convert_hf_to_gguf.py` de llama.cpp en el commit `115deee8ecfb` a partir de los pesos publicos de su modelo fuente. El proceso de imagen se distribuye aparte como archivo mmproj F16 que reproduce el comportamiento multimodal del modelo completo.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento opcional (desactivado por defecto en la plantilla; hay que activar `enable_thinking=true`).
- Respuesta a preguntas medicas de opcion multiple con formato de salida controlado: el ajuste garantiza una letra plana en lugar de corchetes o marcadores literales.
- Capacidad multimodal de tipo image-text-to-text cuando se carga el archivo `mmproj-qwen3.5-2b-wsp-clinical-f16.gguf` (respuestas si/no sobre imagenes medicas en las comprobaciones del autor).
- Conversacion multi-turno y plantilla de chat Jinja integrada en llama-server.
- Prompts largos: hasta 34.816 tokens de contexto configurados en el ejemplo oficial.
- Razonamiento extendido con presupuestos de hasta 32.768 tokens de generacion (la salida media medida por el autor es de 8.522 tokens incluyendo el razonamiento).
- No se documentan soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de edicion de pesos: el modelo sirve como caso reproducible de weight-space programming aplicado a un artefacto de formato concreto, con limites y metricas publicadas por el autor (100 % de retencion del ajuste en Q8_0).
- Investigacion en NLP clinico sobre preguntas de examen: el autor lo valida sobre 640 preguntas de examen y 3.362 preguntas medicas de opcion multiple, por lo que es un banco de pruebas directo para estudiar el comportamiento de modelos de 2B en dominios medicos.
- Sistemas de puntuacion automatica de respuestas: al emitir una letra limpia, las respuestas se pueden parsear sin expresiones regulares tolerantes ni postprocesado heuristico.
- Clasificacion binaria sobre imagenes medicas: con el mmproj cargado, puede responder preguntas si/no sobre imagenes, util para prototipos de triaje o verificacion de pares imagen-pregunta en investigacion.
- Despliegue local con llama.cpp o Ollama: el tamanio de 2,08 GB en Q8_0 permite ejecutar el modelo en un portatil o en una estacion sin GPU dedicada, con la API compatible de OpenAI para integrarlo en scripts de investigacion.
- Analisis de prompts largos con razonamiento: su contexto de 34.816 tokens y su capacidad de generar hasta 32.768 tokens permiten experimentar con cadenas de razonamiento extensas sobre historiales de casos sinteticos o documentacion biomedica.
- Base para comparativas de cuantizacion: dado que el autor documenta el descarte de Q4_K_M, sirve como referencia Q8_0 para medir perdida de calidad por cuantizacion en tareas medicas de opcion multiple.

## Benchmarks y rendimiento

Resultados publicados por el autor (modelo a precision completa salvo donde se indica; preguntas medicas de opcion multiple, thinking activado, una muestra por pregunta):

| Metrica | Qwen3.5-2B | Tras el ajuste | Q8_0 GGUF |
|---|---:|---:|---:|
| Respuestas con corchetes (`Answer: <C>`, `Answer: <b>B</b>`) sobre 3.362 preguntas | 740 | 4 | no disponible |
| Copia del marcador literal (`Answer: <letter>`) | 90 | 3 | no disponible |
| Letra plana | 2.457 | 3.293 | no disponible |
| Sin linea de respuesta (mayoria cortadas en el limite) | 75 | 62 | no disponible |
| Retencion del ajuste en el archivo | n/a | n/a | 100,0 % (limite >= 95 %) |
| Acuerdo si/no con el modelo completo (355 preguntas de imagen medica) | n/a | n/a | 352 (99,2 %), limite >= 90 % |
| Aciertos en 640 preguntas de examen | n/a | 455 (modelo completo) | 438 (-2,7 puntos, IC 95 % -6,3 a +0,8; limite maximo 4,0 puntos) |
| Corchetes o marcador aun presentes en la respuesta (640 preguntas) | n/a | n/a | 6 (0,9 %), limite <= 2 % |

Notas del autor: 21 de las 640 respuestas se cortaron en el limite de 32.768 tokens. Las puntuaciones de acierto del modelo fuente, en cualquier formato de lectura, estan en la ficha del modelo sin cuantizar y son practicamente equivalentes antes y despues del ajuste: la edicion corrige como se escribe la respuesta, no lo que el modelo sabe.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,1 GB para el modelo Q8_0; unos 0,7 GB adicionales si se carga el mmproj F16 para imagenes (en torno a 2,8 GB en total). El contexto de 34.816 tokens incrementa el consumo de KV cache.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo tambien funciona en CPU.
- Cabe en GPU de consumo: si, con holgura en tarjetas de 8 GB y superiores, e incluso en 4 GB para el modelo de texto solo con contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-server -hf OpenMed/Qwen3.5-2B-WSP-Clinical-GGUF:Q8_0 --port 8080 --jinja -c 34816`), Ollama y cualquier runtime compatible con GGUF; el repo esta marcado como endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor solo reporta que las respuestas son largas, con una media de 8.522 tokens por respuesta incluyendo el razonamiento, lo que condiciona el tiempo de respuesta en el modo con thinking activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed/Qwen3.5-2B-WSP-Clinical-GGUF | 1,94 B | 34.816 tokens (ejemplo de lanzamiento) | Edicion de pesos para formato de respuesta medica, GGUF con soporte de imagen | Apache-2.0 | Hugging Face, 520 descargas |
| OpenMed/Qwen3.5-2B-WSP-Clinical | 1,94 B | no disponible | Modelo fuente a precision completa del que derivan los GGUF | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B | ~2 B (familia Qwen3.5-2B) | no disponible | Modelo base generalista sin el ajuste de formato | Apache-2.0 | Hugging Face |
| OpenMed (catalogo general) | variable | no disponible | Mas de 2.300 modelos abiertos para NER clinico, desidentificacion y ensayos clinicos | Apache-2.0 (SDK) | Hugging Face y SDK Python |

No se dispone de datos de benchmarks de terceros ni de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso solo en investigacion: el autor indica explicitamente que no es un dispositivo medico y que no debe usarse para diagnostico ni tratamiento; toda respuesta debe revisarla una persona cualificada.
- Un modelo de 2B comete muchos errores en preguntas medicas y puede equivocarse con seguridad; los aciertos en 640 preguntas de examen (438 en Q8_0) deben leerse en ese contexto.
- El ajuste solo actua sobre el formato de la respuesta: con prompts que no muestran el marcador `<letter>`, la edicion tiene menos margen de actuacion.
- En entrada de imagen solo se verifico que las respuestas coinciden con las del modelo completo (99,2 % de acuerdo), no que esas respuestas sean correctas.
- La cuantizacion Q8_0 pierde 2,7 puntos frente al modelo completo en las 640 preguntas de examen, con un intervalo de confianza que permite perdidas de hasta ~6 puntos; el Q4_K_M se descarto por exceder los limites del autor.
- Algunas respuestas muy largas se truncan en el limite de generacion (21 de 640 en las pruebas del autor).
- Idioma: solo ingles; el modelo no declara soporte multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a un modelo de 2B en dominio clinico; el autor advierte de respuestas erroneas con tono seguro.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero las advertencias del autor limitan el uso a investigacion y excluyen aplicaciones clinicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/Qwen3.5-2B-WSP-Clinical-GGUF
- Modelo fuente (sin cuantizar): https://huggingface.co/OpenMed/Qwen3.5-2B-WSP-Clinical
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- llama.cpp (commit de conversion): https://github.com/ggml-org/llama.cpp
- Cuenta de OpenMed en X: https://x.com/OpenMed_AI
- No se han encontrado papers ni demos adicionales en la informacion disponible.
