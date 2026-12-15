# zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier

## Resumen

Gemma-4-26B-A4B-Crypto-Frontier es un ajuste fino (post-training) del modelo google/gemma-4-26B-A4B-it, desarrollado por el usuario zlaabsi para criptografia defensiva e ingenieria post-cuantica: auditoria de parametros de retículos, reparacion de codigo ML-KEM (FIPS 203) frente a vectores de prueba, migracion de protocolos a intercambio de claves hibrido y revision del uso de bibliotecas criptograficas. El modelo conserva la arquitectura de mezcla de expertos (MoE) de Gemma 4, el tokenizador y el formato de tool calling del modelo base, y se distribuye bajo licencia Apache 2.0 con pesos en safetensors.

El proyecto es la cuarta y ultima generacion (V4) de una serie construida con White Circle Halo 1.3.0 para la pista ft-gemma de la competicion Halo. El objetivo declarado fue mejorar el rendimiento en tareas post-cuanticas sin degradar otras capacidades medidas: en un benchmark congelado de tareas post-cuanticas pasa del 21,53% al 35,42%, y en cuatro suites fijadas antes del entrenamiento y excluidas de los datos de entrenamiento se mantiene en paridad o por encima del modelo base.

El checkpoint tiene 25.805.936.206 parametros totales segun los metadatos del Hub, un repositorio de 51,6 GB y se sirve con la plantilla de chat estandar de Gemma 4 (con el modo de razonamiento desactivado por defecto). Su relevancia actual radica en que aborda una tarea tecnica especializada (criptografia post-cuantica defensiva) con evaluacion reproducible y sin sacrificar rendimiento general medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de la familia Gemma 4, con tokenizador y plantilla de chat de Gemma 4 |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | 4 mil millones (indicado en el nombre del modelo, A4B) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM; no se especifica si es el maximo nativo) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (se menciona `--dtype auto` en vLLM) |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer de mezcla de expertos con 25,8 mil millones de parametros totales y 4 mil millones activos por token. El ajuste fino se realizo mediante una receta que la model card describe con las etiquetas model-soup y dpo, e incluye un proceso de generacion de datos en cuatro iteraciones (V1 a V4) en el que los episodios recolectados de cada generacion alimentan el conjunto de datos de la siguiente. El dataset de entrenamiento es zlaabsi/Crypto-Frontier-Dataset, y la model card hace referencia al articulo arXiv:2507.09580.

Las innovaciones tecnicas destacadas son de proceso mas que de arquitectura: el uso de episodios de tool-use de hasta cinco turnos con una herramienta `run_python` en sandbox para las tareas post-cuanticas, la evaluacion con semillas multiples (tres semillas en PQC-Frontier v2) y la fijacion previa de cuatro suites de control para medir regresiones. El modelo conserva la arquitectura, el tokenizador y el formato de tool calling de Gemma 4, por lo que no introduce cambios estructurales respecto al base.

## Capacidades

- Generacion de texto conversacional y razonamiento en ingles.
- Auditoria de parametros de reticulos (tarea T1): 77,08% ± 2,60 de tareas resueltas frente al 55,00% ± 2,50 del modelo base.
- Migracion de protocolos a intercambio de claves hibrido (tarea T4): 28,33% ± 1,67 frente al 7,78% ± 3,47 del base.
- Depuracion de ML-KEM sobre vectores de prueba ocultos (tarea T3): 6,33% ± 0,58 frente al 3,00% ± 1,73 del base, concentrado casi todo en la reparacion de la rechazo implicito ausente en la decapsulacion.
- Soporte de tool calling y function calling con el formato de Gemma 4 (`--tool-call-parser gemma4` en vLLM).
- Razonamiento multi-paso mediante episodios de tool-use de hasta cinco turnos con una herramienta `run_python` en sandbox.
- Capacidades generales medidas en las suites de control: IFEval, MATH-500 y MMLU-Pro (82,25% agregado en General 400), y preguntas tipo examen de criptografia (124/135 en AICrypto MCQ).
- Capacidad multimodal image-text-to-text heredada del modelo base (etiqueta del pipeline en el Hub).
- Modo de razonamiento disponible en la plantilla, pero desactivado por defecto; la model card advierte que con la plantilla de razonamiento la puntuacion de examen del modelo base cae de 122 a 10 sobre 135 porque la mayoria de respuestas ya no contienen una respuesta extraible por el evaluador.

## Casos de uso

- Auditoria de parametros de reticulos para esquemas post-cuanticos: el modelo revisa conjuntos de parametros (dimension, modulo, distribucion de errores) y senala desviaciones respecto a las recomendaciones de seguridad; es su tarea con mejor rendimiento relativo (77,08% frente a 55,00% del base).
- Reparacion de implementaciones ML-KEM (FIPS 203): util para detectar y corregir fallos como la ausencia de rechazo implicito en la decapsulacion, que es precisamente el caso que el modelo resuelve con mayor frecuencia en la tarea T3.
- Migracion de protocolos a intercambio de claves hibrido: el modelo puede proponer y revisar cambios de un protocolo clasico a un esquema hibrido, tarea en la que mejora al base de 7,78% a 28,33%.
- Revision de codigo que usa bibliotecas criptograficas: con la misma tasa de acierto que el base en CryptoBench (48/54 fragmentos de Python), es adecuado como primer filtro en revisiones de codigo, aunque la model card recomienda un checkpoint hermano si la auditoria de codigo es el uso principal.
- Asistente de ingenieria en pipelines de CI/CD: al soportar tool calling en formato Gemma 4 y servirse con vLLM con `--enable-auto-tool-choice`, puede integrarse en flujos automatizados que ejecuten pruebas criptograficas y analicen los resultados.
- Formacion y evaluacion tecnica: con 124/135 en AICrypto MCQ, sirve para generar explicaciones y preguntas de examen sobre criptografia, con la cautela de que no implementa funciones FIPS 203 desde cero.
- Episodios agente de depuracion con ejecucion de codigo: la combinacion de tool-use de hasta cinco turnos con `run_python` en sandbox permite reproducir fallos criptograficos y verificar hipotesis de reparacion.

## Benchmarks y rendimiento

| Suite | Que mide | Base | Este modelo |
|---|---|---:|---:|
| PQC-Frontier v2 | 240 tareas post-cuanticas defensivas, 3 semillas | 21,53% ± 0,48 | 35,42% ± 0,42 |
| AICrypto MCQ | 135 preguntas tipo examen de criptografia | 122 / 135 | 124 / 135 |
| AICrypto static CTF | 74 retos capture-the-flag, 8 turnos | 10 / 74 | 10 / 74 |
| CryptoBench | 54 fragmentos de Python, mal uso de API cripto o no | 48 / 54 | 48 / 54 |
| General 400 | IFEval, MATH-500, MMLU-Pro | 81,75% | 82,25% |

Desglose por tipo de tarea en PQC-Frontier v2:

| Tarea | Base | Este modelo |
|---|---:|---:|
| T1: auditoria de parametros de reticulos | 55,00% ± 2,50 | 77,08% ± 2,60 |
| T3: depuracion de ML-KEM con vectores ocultos | 3,00% ± 1,73 | 6,33% ± 0,58 |
| T4: migracion de protocolo a intercambio hibrido | 7,78% ± 3,47 | 28,33% ± 1,67 |

La model card indica que las cuatro ultimas filas de la primera tabla deben leerse como paridad: los margenes son de 2 preguntas, 0 retos, 0 fragmentos y 2 items, y dos ejecuciones de General 400 sobre los mismos pesos difieren hasta 2,5 puntos. Tambien senala que los episodios son mas cortos: 2.455 tokens de finalizacion por tarea frente a 3.416. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 25,8 mil millones de parametros totales y pesos en safetensors (repositorio de 51,6 GB), la inferencia en precision completa requiere del orden de 50 GB o mas de memoria, y en cuantizacion de 8 bits del orden de 26 GB; estas cifras son estimaciones derivadas del tamano, no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. El ejemplo de despliegue usa vLLM con `--dtype auto` y `--moe-backend triton`, backend compatible con GPU NVIDIA Ampere o superior.
- Encaje en GPU de consumo: no disponible. Por tamano de pesos, una GPU de 24 GB (RTX 4090) no permite cargar el modelo en precision completa; requeriria cuantizacion agresiva no documentada.
- Opciones de despliegue: vLLM con `--moe-backend triton`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4` y `--max-model-len 32768`; tambien se menciona el repositorio de Halo con plantilla explicita (`--chat-template jinja-templates/gemma4/gemma4-chat.jinja`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada. La model card solo reporta longitud de episodios (2.455 tokens de finalizacion por tarea frente a 3.416 del base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas cripto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Crypto-Frontier | 25,8 mil millones totales, 4 mil millones activos | 32.768 tokens (valor usado en despliegue) | PQC-Frontier v2: 35,42%; AICrypto MCQ: 124/135 | Apache 2.0 | Hugging Face (258 descargas, 2 likes) |
| google/gemma-4-26B-A4B-it | 25,8 mil millones totales, 4 mil millones activos | No disponible | PQC-Frontier v2: 21,53%; AICrypto MCQ: 122/135 | No disponible en la informacion proporcionada | Hugging Face |
| Checkpoint hermano del proyecto (mencionado en la model card para auditoria de codigo) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria (ajustes finos especializados en criptografia post-cuantica) en la informacion proporcionada.

## Limitaciones y advertencias

- La depuracion de ML-KEM (tarea T3) solo alcanza el 6,33% ± 0,58; la model card advierte que casi todo ese resultado corresponde a una unica reparacion (el rechazo implicito ausente en la decapsulacion) y que ninguna tarea que pida implementar una funcion FIPS 203 desde cero se resuelve en el split de prueba.
- En auditoria de codigo el modelo iguala al base en CryptoBench (48/54), incluidos sus 5 falsos positivos sobre los 18 fragmentos seguros; la model card recomienda usar un checkpoint hermano si la auditoria de codigo es el uso principal.
- Los retos CTF estaticos no mejoran respecto al base (10/74 en ambos), lo que indica que el ajuste no aporta capacidad de resolucion de retos ofensivos.
- El modo de razonamiento degrada gravemente la extraccion de respuestas en evaluaciones tipo examen (de 122 a 10 sobre 135 en el modelo base); se recomienda servir con la plantilla estandar y razonamiento desactivado.
- El modelo esta entrenado y evaluado solo en ingles (`language: en`); no hay datos de rendimiento en otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; en tareas criptograficas, una respuesta incorrecta puede tener consecuencias de seguridad, por lo que se recomienda verificacion con vectores de prueba y revision humana.
- La model card no documenta sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de google/gemma-4-26B-A4B-it conviene revisar las condiciones del modelo base, que no se detallan en la informacion proporcionada.
- El modelo tiene un uso muy reducido en el Hub (258 descargas, 2 likes) y fue creado en diciembre de 2026; no hay evidencia de validacion independiente.
- El contexto maximo nativo no se especifica; el valor de 32.768 tokens corresponde al parametro usado en el ejemplo de vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Demo (Space): https://huggingface.co/spaces/zlaabsi/crypto-frontier
- Writeup del proyecto: https://huggingface.co/spaces/zlaabsi/crypto-frontier
- Repositorio White Circle Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: zlaabsi/Crypto-Frontier-Dataset (referenciado en la model card; no se proporciona URL directa)
- Articulo arXiv: 2507.09580 (referenciado en las etiquetas del Hub; no se proporciona URL directa)
