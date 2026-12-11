# Sqwish/Kettei-Dot

## Resumen

Kettei Dot es un modelo de decisión de 1.078 millones de parámetros desarrollado por Sqwish, afinado a partir de IFM/K2-Horizon-0.9B. No es un generador de texto al uso: su función es puntuar un conjunto de alternativas dadas frente a una pregunta y un contexto, devolviendo la opción seleccionada y puntuaciones normalizadas para todas las opciones. Esto lo orienta a tareas de enrutamiento, clasificación controlada y selección de herramientas, donde el conjunto de respuestas posibles está acotado de antemano.

El modelo emplea la arquitectura propietaria K2HorizonForCausalLM y requiere ejecución de código remoto (`trust_remote_code=True`) junto con el paquete de referencia Kettei, que aporta el renderizador de decisión. Su interfaz de referencia limita la entrada a 4.096 tokens por defecto y rechaza entradas más largas. Se distribuye con una licencia comunitaria propia (kettei-community-model-license-1.0) y solo declara soporte para inglés.

Su relevancia actual radica en un nicho concreto: ofrecer decisiones con puntuaciones en lugar de texto libre, lo que facilita integrar comprobaciones de reglas, enrutamiento de soporte o selección de herramientas en pipelines donde se necesita una salida estructurada y probabilística. La model card advierte explícitamente de que las puntuaciones son preferencias normalizadas entre las opciones ofrecidas, no probabilidades calibradas de acierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (transformer causal, código personalizado) |
| Parámetros totales | 1.078.285.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de entrada por defecto; entradas más largas se rechazan |
| Tipos de cuantización | BF16 (referencia); 8 bits en ippon sobre Apple Silicon; FP32 en la ruta de lectura canónica |
| Idiomas soportados | inglés (en) |
| Licencia | kettei-community-model-license-1.0 |
| Formato de pesos | safetensors (repo de 2,2 GB; pesos BF16 ~2,16 GB) |

## Arquitectura y entrenamiento

El modelo se basa en IFM/K2-Horizon-0.9B mediante fine-tuning y conserva la arquitectura K2HorizonForCausalLM, que requiere cargar código personalizado del repositorio. No es un modelo generativo de texto libre: la interfaz de referencia implementa un "renderizador de decisión" que construye la entrada a partir de contexto, pregunta y opciones, y produce una salida estructurada con la opción elegida, su índice, las puntuaciones normalizadas, los logits y el recuento de tokens de entrada. La model card subraya que una plantilla de chat genérica no sustituye a este renderizador.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La evaluación publicada se apoya en el corpus DI-S12k (12.000 peticiones y 88.789 preguntas) y en el conjunto Jev231, con recetas fijas. La ruta de referencia CUDA/BF16 se probó con PyTorch 2.8.0+cu129 y Transformers 5.17.0 sobre una NVIDIA RTX 6000 Ada.

## Capacidades

- Puntuación de alternativas: dada una pregunta y un contexto, asigna una puntuación normalizada a cada opción ofrecida y devuelve la seleccionada.
- Decisión binaria sí/no mediante la interfaz `YesNo` del paquete ippon, con probabilidad `p_yes`.
- Enrutamiento y clasificación controlada: selección entre un conjunto cerrado de categorías (por ejemplo, colas de soporte).
- Comprobación de reglas explícitas: evaluación de condiciones sobre entradas concretas, como comandos de shell potencialmente destructivos.
- Selección de herramientas: elección de una herramienta entre varias candidatas en flujos de agentes.
- Integración como herramienta en asistentes de código (Claude Code, Codex, Cursor, OpenCode, Pi y Hermes) a través de ippon.
- Ejecución local en Apple Silicon a plena precisión o 8 bits.
- No genera explicaciones ni texto libre; la salida es una decisión con puntuaciones.

## Casos de uso

- Enrutamiento de soporte al cliente: el modelo recibe el texto de la incidencia como contexto y una lista cerrada de colas (facturación, soporte técnico, envíos) y devuelve la cola más probable con sus puntuaciones, lo que permite automatizar la triaje inicial y derivar casos ambiguos a revisión manual.
- Comprobación de seguridad de comandos: antes de ejecutar una orden de shell, se pregunta al modelo si es destructiva mediante una decisión sí/no; su salida probabilística puede alimentar una regla de bloqueo o de confirmación adicional.
- Selección de herramientas en agentes: en un pipeline con varias herramientas disponibles, el modelo puntúa cada candidata frente a la consulta del usuario y elige la más adecuada, reduciendo la necesidad de un LLM generativo para esa fase.
- Clasificación de tickets y correos: con un conjunto fijo de etiquetas, el modelo asigna la categoría más probable y ofrece el resto de puntuaciones para umbrales de confianza configurables.
- Validación de reglas de negocio: comprobación de si una solicitud cumple una condición definida (por ejemplo, si procede reembolso) presentando las opciones "sí" y "no" con probabilidades asociadas.
- Asistencia a asistentes de código: integrado como herramienta vía ippon, el modelo puede resolver decisiones puntuales dentro de flujos de Claude Code, Cursor u otros, aportando una señal de decisión local sin depender de la nube.
- Filtrado previo en pipelines de moderación: puntuar si una entrada pertenece a una categoría de riesgo frente a alternativas, usando las puntuaciones para decidir si se escala a un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el corpus público Jev231 (231 casos, ejecución en M4 de 24 GiB, BF16 con lectura FP32):

| Modelo | Correctos / 231 | Precisión | NLL (nats) | Brier | ECE10 |
|---|---:|---:|---:|---:|---:|
| Kettei Dot | 156 | 67,53 % | 0,7524 | 0,4118 | 0,0681 |
| Kettei Core | 198 | 85,71 % | 0,3711 | 0,2035 | 0,0496 |
| D3 Mini | 189 | 81,82 % | 0,4162 | 0,2402 | 0,0678 |

Sobre la muestra original DI-S12k (12.000 peticiones, 88.789 preguntas), con la fórmula histórica de skill-index 0.2.1, Dot y Core obtuvieron 27,98 y 46,28 puntos de índice respectivamente (no son porcentajes de acierto). La NLL / Brier / ECE10 macro por tarea fue de 1,1464 / 0,5513 / 0,1281 para Dot y 0,9476 / 0,4544 / 0,1023 para Core, sobre 41 tareas elegibles. La diferencia de precisión entre Core y Mini es de +3,90 puntos, con un intervalo exploratorio pareado del 95 % de -1,30 a +9,09; los intervalos de NLL y Brier también incluyen el cero.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan aproximadamente 2,16 GB; el consumo en tiempo de ejecución es superior y no se especifica en la información disponible.
- GPU recomendadas: NVIDIA RTX 6000 Ada es la configuración de referencia probada (CUDA/BF16); cualquier GPU con suficiente memoria para BF16 debería ser viable, aunque no se han publicado pruebas en otras.
- GPU de consumo: el tamaño de pesos (2,16 GB en BF16) sugiere que cabe en GPUs de consumo con 8 GB o más, pero no hay validación publicada.
- Apple Silicon: soporte nativo mediante ippon, a plena precisión o 8 bits; la evaluación Jev231 se ejecutó en un M4 de 24 GiB.
- Opciones de despliegue: paquete de referencia Kettei (wheel `kettei-0.1.0rc5`), ippon para macOS, y carga directa con Transformers y `trust_remote_code=True`.
- Latencia y throughput: no se publican cifras; la model card indica explícitamente que no se hacen afirmaciones de latencia ni de calidad por tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión Jev231 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kettei Dot | 1.078 M | 4.096 tokens | 67,53 % | kettei-community-model-license-1.0 | Hugging Face |
| Kettei Core | no disponible | no disponible | 85,71 % | no disponible | no disponible |
| D3 Mini | no disponible | no disponible | 81,82 % | no disponible | no disponible |

Los tres modelos pertenecen a la misma familia de evaluación de decisiones; no se dispone de parámetros ni contexto de Core y D3 Mini en la información proporcionada. No se identifican alternativas externas comparables en la documentación disponible.

## Limitaciones y advertencias

- Las puntuaciones son preferencias normalizadas entre las opciones ofrecidas, no probabilidades calibradas de acierto ni de éxito de la acción.
- Cambiar el conjunto de opciones altera todas las puntuaciones; la respuesta correcta puede no estar entre las alternativas.
- No genera explicaciones; la salida es únicamente la decisión y sus puntuaciones.
- Solo declara soporte para inglés; la cobertura multilingüe no está establecida.
- Límite de entrada de 4.096 tokens por defecto; las entradas más largas se rechazan.
- Requiere ejecución de código remoto (`trust_remote_code=True`); conviene revisar el código antes de habilitarlo.
- La licencia kettei-community-model-license-1.0 debe revisarse antes de uso comercial; no se detallan sus términos en la información disponible.
- El orden de las opciones, su redacción y las entradas ambiguas pueden afectar a los resultados; se recomienda evaluar en datos reservados antes de producción.
- La calibración universal y el rendimiento en hardware no probado no están establecidos.
- Riesgo de alucinación en el sentido de seleccionar una opción incorrecta con alta puntuación; se requieren reglas de abstención o revisión específicas de la aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sqwish/Kettei-Dot
- Licencia: https://huggingface.co/Sqwish/Kettei-Dot/blob/main/LICENSE
- Artefactos (wheel de referencia): https://huggingface.co/Sqwish/Kettei-Dot/tree/main/artifacts
- Repositorio ippon: https://github.com/sqwishai/ippon
- README de ippon: https://github.com/sqwishai/ippon#readme
- Instalador de ippon: https://sqwish.ai/ippon/install.sh
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
