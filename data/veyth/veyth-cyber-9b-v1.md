# Veyth/Veyth-Cyber-9B-v1

## Resumen

Veyth Cyber 9B v1 es un adaptador LoRA publicado por Veyth sobre el modelo base Qwen3.5-9B, disenado para evaluar trazas de pruebas de software y emitir un veredicto estructurado en formato JSON. El caso de uso principal que describe su autor es la verificacion de pruebas de tipo Anchor sobre Solana: dado un contexto con estado inicial, instrucciones y observaciones, y una regla de validacion, el modelo puntua una lista cerrada de etiquetas (por ejemplo, `mismatch`) y selecciona la de mayor puntuacion en una unica pasada de forward.

El adaptador esta especializado en analisis de logs, testing de software y prediccion estructurada, con enfasis en registros de ejecucion de Anchor y cambios de estado intermedios. No es un modelo generativo generalista: la interfaz de inferencia se reduce a un clasificador de opciones multiples con una ventana de 2.048 tokens. El repositorio pesa 0,2 GB e incluye el adaptador (173 MB), el tokenizador y un script de puntuacion (`cyber.py`).

Su relevancia actual es limitada pero concreta: ofrece un flujo reproducible y verificable (sumas de comprobacion SHA-256, modo de validacion sin GPU, ejecucion offline con `HF_HUB_OFFLINE=1`) para auditar trazas de pruebas en pipelines locales, con licencia Apache 2.0. El modelo no tiene descargas ni likes registrados en el momento de la consulta y su entrenamiento se basa en trazas sinteticas, lo que condiciona su generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-9B; rango 16, alpha 32 |
| Parametros totales | 43.278.336 parametros entrenables en el adaptador; pesos base de Qwen3.5-9B aparte (modelo base de 9B, detalle de parametros totales no disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (limite aplicado por el scorer al input formateado) |
| Tipos de cuantizacion | No disponible; la inferencia de referencia usa BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT), con tokenizador Bespoke Nimble y script `cyber.py` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA con rango 16 y alpha 32, aplicado a 248 proyecciones del modelo de lenguaje base Qwen3.5-9B, sumando 43.278.336 parametros entrenables. La inferencia se realiza en BF16 con atencion SDPA y produce una puntuacion de siguiente token por cada opcion de la lista de etiquetas, es decir, una puntuacion de eleccion en una sola pasada de forward. El prompt de decision y el tokenizador derivan de Bespoke Nimble 9B, adaptados para emitir un unico veredicto.

El entrenamiento consistio en puntuacion supervisada de opciones sobre trazas de prueba sinteticas, incluyendo comprobaciones de cuentas Anchor, cambios de estado intermedios y registros incompletos. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO. La seleccion del veredicto es determinista: se toma la etiqueta con mayor logit y, en caso de empate exacto, se registra `tied_choices` y se elige la primera etiqueta en el orden de entrada.

## Capacidades

- Clasificacion de trazas de prueba en un conjunto cerrado de etiquetas definidas por el usuario (dos o tres opciones con descripcion de cuando aplica cada una).
- Analisis de registros de ejecucion de software, en particular trazas de pruebas Anchor sobre Solana.
- Deteccion de discrepancias en cambios de estado intermedios, no solo en el estado final.
- Manejo de registros incompletos y contextos con acciones y observaciones parciales.
- Prediccion estructurada devuelta como JSON con el campo `decision` y, con `--scores`, los `logits` por opcion.
- Desempate explicito en caso de igualdad exacta de puntuaciones (`tied_choices`).
- Ejecucion local y offline una vez cacheado el modelo base (`HF_HUB_OFFLINE=1`).
- Verificacion previa de sumas de comprobacion y formato JSON con la opcion `--check`, sin GPU.
- No soporta generacion de texto libre, tool calling, agentes, vision, audio ni razonamiento multi-paso fuera del esquema de puntuacion de opciones.

## Casos de uso

- Auditoria de pruebas Anchor en CI: el modelo recibe la traza de la prueba y la regla de validacion, y devuelve `match` o `mismatch` en una sola pasada; se puede integrar como paso previo a la publicacion de artefactos para detectar desviaciones de estado intermedias que un assert final no captura.
- Validacion de invariantes de contratos Solana: definiendo opciones como `invariante_valida`, `violacion_intermedia` y `traza_incompleta`, el modelo clasifica ejecuciones que implican varias instrucciones sobre una cuenta y senala en que caso no se cumple la regla.
- Triaje de logs de pruebas fallidas: con un contexto acotado a 2.048 tokens, se puede clasificar el motivo de fallo en categorias predefinidas por el equipo (error de expectativa, dato corrupto, registro incompleto) y enrutar el fallo al equipo correspondiente.
- Control de calidad de datasets de trazas: al puntuar cada traza contra una regla fija, se filtran registros etiquetados de forma incoherente antes de usarlos en entrenamiento o analisis posterior.
- Verificacion de registros de ejecucion en entornos sin red: la ejecucion offline con `HF_HUB_OFFLINE=1` permite auditar trazas en maquinas aisladas, siempre que el modelo base y el adaptador se hayan cacheado previamente.
- Comprobacion de integridad de artefactos de release: el paso `--check` valida checksums y formato JSON solo con Python, sin GPU, lo que permite usarlo como verificacion barata en pipelines que no disponen de acelerador.
- Clasificacion rapida de casos de prueba en un conjunto cerrado de veredictos: para equipos que necesitan una etiqueta por ejecucion y no una explicacion en lenguaje natural, el esquema de puntuacion de opciones evita la variabilidad de la generacion libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el propio autor indica que el modelo base Qwen3.5-9B en BF16 ocupa unos 19 GB en cache; el adaptador suma 173 MB. La inferencia de referencia se ejecuta en BF16, por lo que se necesita VRAM suficiente para alojar el modelo base completo en BF16 mas el adaptador y el contexto de hasta 2.048 tokens.
- GPU de referencia: NVIDIA L40S de 48 GB, segun la model card.
- GPU recomendadas: cualquier GPU con soporte BF16 y al menos ~20-24 GB de VRAM; las GPUs de consumo de la gama alta (por ejemplo, RTX 4090 de 24 GB) podrian alojar el modelo base en BF16 de forma ajustada, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: el repositorio proporciona un script propio (`cyber.py`) que carga el adaptador PEFT sobre el modelo base; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la puntuacion se realiza en una sola pasada de forward por consulta, pero no se publican mediciones.
- Entorno requerido: Linux x86-64, Python 3.11, GPU CUDA con BF16 y `huggingface_hub==1.16.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veyth Cyber 9B v1 | Adaptador LoRA de 43,3 M sobre Qwen3.5-9B | 2.048 tokens | Clasificacion de trazas de prueba y logs | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen3.5-9B | ~9B (modelo base) | No disponible en la informacion | Modelo generativo generalista | No disponible en la informacion | Hugging Face (aludido como dependencia) |
| Bespoke Nimble 9B | 9B | No disponible en la informacion | Tokenizador y prompt de decision reutilizados por Veyth Cyber | No disponible en la informacion | Hugging Face |

No se dispone en la informacion proporcionada de modelos directamente comparables en la tarea de clasificacion de trazas de prueba de Anchor con licencia y datos publicados. La comparativa con el modelo base Qwen3.5-9B se incluye solo como referencia de origen arquitectonico.

## Limitaciones y advertencias

- Entrenado sobre trazas sinteticas: la generalizacion a trazas reales de produccion o a contratos Anchor distintos de los patrones sinteticos no esta documentada.
- Ventana de contexto limitada a 2.048 tokens: el scorer rechaza el input si el texto formateado supera este limite, lo que impide procesar trazas largas o logs extensos.
- Idioma: solo ingles; el contexto y las etiquetas en castellano no estan soportados de forma declarada.
- Riesgo de alucinacion reducido por el esquema de clasificacion (solo elige entre etiquetas dadas), pero la eleccion puede ser incorrecta si la regla o las descripciones de las opciones son ambiguas.
- Clasificacion estrictamente en una sola etiqueta, sin justificacion textual; los desempates se resuelven por orden de entrada, lo que puede introducir sesgo posicional cuando las puntuaciones coinciden.
- Requiere descargar el modelo base Qwen3.5-9B (~19 GB) ademas del adaptador; el uso local completo no es exigente en disco pero si en VRAM si se usa BF16.
- Licencia Apache 2.0 con NOTICE de atribucion y checksums publicados; conviene revisar el NOTICE para cumplir con la atribucion en redistribuciones.
- Sin descargas ni likes registrados en el momento de la consulta: no hay evidencia comunitaria de validacion independiente.
- La aplicacion y la API alojadas de Veyth usan modelos servidos distintos de este adaptador, segun la model card; el adaptador esta pensado para uso local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veyth/Veyth-Cyber-9B-v1
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision concreta del modelo base citada en la model card: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Tokenizador y prompt Bespoke Nimble 9B: https://huggingface.co/bespokelabs/Bespoke-Nimble-9B/tree/e93fabce8fcee46e7e8b45e2d955b8a4f0035917
- Licencia: https://huggingface.co/Veyth/Veyth-Cyber-9B-v1/blob/main/LICENSE
- Atribuciones: https://huggingface.co/Veyth/Veyth-Cyber-9B-v1/blob/main/NOTICE
- Checksums: https://huggingface.co/Veyth/Veyth-Cyber-9B-v1/blob/main/SHA256SUMS
- Scorer incluido en el repo: https://huggingface.co/Veyth/Veyth-Cyber-9B-v1/blob/main/cyber.py
- Ejemplo de entrada: https://huggingface.co/Veyth/Veyth-Cyber-9B-v1/blob/main/example.json
- Sitio de Veyth: https://veyth.app
