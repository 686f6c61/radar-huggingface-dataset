# ResinCoreAI/laya-system-one

## Resumen

Laya System One es un modelo de clasificación de texto derivado por fine-tuning de `convaiinnovations/laya-multilingual`, desarrollado por ResinCoreAI para AURORAZ, el companion de escritorio de ResinCore. No genera texto: su función es leer el mensaje del usuario y responder en una sola pasada a un conjunto fijo de preguntas tipadas (emoción a mostrar, despedida, noticias serias, provocación juguetona). Es, en palabras del autor, el "System One" rápido del companion, un clasificador ligero que alimenta la capa de expresión del personaje.

El modelo se distribuye exclusivamente en formato ONNX con pesos externos (`model.onnx` + `model.onnx.data`), pesa aproximadamente 1,3 GB en el repositorio y se ejecuta en local mediante ONNX Runtime en el ordenador del propietario. La aplicación descarga los ficheros desde un commit fijado y verifica tamaño y SHA-256 antes de usarlos, de modo que el modelo no envía datos a ningún servidor.

Su relevancia es acotada y muy específica: no es un clasificador de emociones general ni un sistema de moderación, sino un componente de producto con un contrato de etiquetas cerrado (`d7-2026-10-18`) y umbrales calibrados por bucket. Para cualquier otro uso, el propio autor remite al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune del modelo base `convaiinnovations/laya-multilingual`; se desconoce la arquitectura interna del base) |
| Parametros totales | no disponible (el fichero de pesos externo ocupa 1.287.635.968 bytes, consistente con un modelo de tamaño medio, pero no se declara el número de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publica el export ONNX en el formato entregado; no se listan variantes cuantizadas) |
| Idiomas soportados | no disponible en la model card; el nombre del modelo base (`laya-multilingual`) sugiere soporte multilingüe, pero no se detalla |
| Licencia | AGPL-3.0 (el modelo base es Apache 2.0) |
| Formato de pesos | ONNX con pesos externos (`model.onnx` + `model.onnx.data`), más `tokenizer.json` y `system_one.json` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ni del fine-tune: no se indica si es un transformer encoder, el número de capas, la dimensión oculta ni el mecanismo de atención. Lo que sí se documenta es el proceso de adaptación: fine-tuning sobre las preguntas de AURORAZ con el conjunto de etiquetas `d7-2026-10-18`, calibración de temperaturas por bucket y fijación de umbrales de decisión (ambos recogidos en `system_one.json`), y exportación a ONNX con pesos externos. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, algo esperable en un clasificador.

La innovación técnica relevante no está en la arquitectura sino en el contrato de despliegue: inferencia local con ONNX Runtime, descarga desde un commit fijado (`/resolve/<commit>/<file>`) y verificación de integridad por tamaño y SHA-256 de los cuatro ficheros, usando el conjunto solo si todos coinciden. El tokenizador se distribuye como `tokenizer.json` de 34,4 MB.

## Capacidades

- Clasificación de emoción entre 11 emotes: greet, celebrate, acknowledge, attentive, relieved, sleepy, worried, sad, angry, cry y sulk.
- Detección de límites conversacionales (campo `boundary`, sí/no): despedida, abandono de la conversación, regreso tras un lapso largo, disculpa por ausencia o mención de hablar con otra persona.
- Detección de noticias serias (campo `news`, sí/no): pérdida, enfermedad, lesión, accidente o daño o trato injusto hacia el usuario.
- Detección de provocación juguetona (campo `tease`, sí/no).
- Respuesta a las cuatro preguntas en una sola pasada, sin generación de texto.
- Ejecución local mediante ONNX Runtime, sin envío de datos a servidores.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Expresión emocional de un companion de escritorio: el modelo lee cada mensaje del propietario y devuelve una de las 11 emotes para que la aplicación elija la expresión del personaje en su respuesta; su latencia de una pasada encaja con la necesidad de reacción inmediata.
- Gestión de cierres de conversación: la señal `boundary` permite a la aplicación detectar despedidas o abandonos y ajustar el tono o cerrar la sesión sin que el usuario tenga que decirlo explícitamente.
- Acompañamiento ante noticias graves: la señal `news` permite que el companion cambie a un registro sobrio y evite el tono juguetón cuando el usuario comparte una pérdida, enfermedad o accidente.
- Detección de juego y complicidad: la señal `tease` habilita respuestas en tono de broma cuando el usuario provoca al personaje, sin confundirlo con hostilidad real.
- Reencuentro tras ausencia: la combinación de `boundary` (regreso tras lapso largo, disculpa por ausencia) y `emotion` (relieved) permite recibir al usuario con una expresión adecuada al contexto.
- Despliegue en aplicaciones de escritorio con privacidad estricta: al ejecutarse en local vía ONNX Runtime y verificar los ficheros por hash, encaja en productos donde el procesamiento de conversaciones no puede salir del dispositivo.
- Componente de enrutado en pipelines de diálogo: las cuatro salidas tipadas pueden alimentar reglas de la aplicación (por ejemplo, silenciar sugerencias proactivas cuando `boundary` es positivo) antes de invocar un modelo generativo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no reporta cifras de benchmark.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el fichero de pesos externo ocupa 1.287.635.968 bytes (unos 1,29 GB), por lo que la inferencia en FP32 requiere del orden de 1,3 GB de memoria para los pesos, más el overhead de activaciones y del runtime.
- GPU recomendadas: no se especifican; al ser un export ONNX de tamaño moderado, debería caber en GPU de consumo, pero el autor no publica requisitos ni perfiles probados.
- GPU de consumo: previsiblemente sí en tarjetas con 4 GB o más de VRAM, aunque no está confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (el runtime previsto por la aplicación AURORAZ). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estas herramientas no serían el camino natural.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica alternativas comparables y este fine-tune responde a un contrato de etiquetas propietario (`d7-2026-10-18`) que no tiene equivalente público documentado. Como referencia interna, el propio modelo base `convaiinnovations/laya-multilingual` (Apache 2.0) es la alternativa indicada por el autor para usos distintos de las preguntas fijas de AURORAZ.

## Limitaciones y advertencias

- El modelo responde únicamente a las cuatro preguntas definidas; no es un clasificador general de emociones ni un sistema de moderación.
- No se publican cifras de benchmark ni métricas de precisión, recall o calibración, por lo que el rendimiento real es desconocido.
- Un clasificador rápido puede equivocarse; la propia aplicación trata sus respuestas como pistas para la expresión del companion, no como hechos sobre el propietario.
- No se documentan sesgos conocidos, pero al derivar de un modelo multilingüe sin datos de evaluación publicados, el comportamiento entre idiomas y registros es incierto.
- Riesgo de alucinación no aplicable en el sentido generativo (no produce texto), pero sí riesgo de falsos positivos y negativos en las cuatro señales.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte, incluida la publicación del código fuente modificado en determinados escenarios de uso en red; para uso comercial conviene revisar su compatibilidad con el producto. El modelo base es Apache 2.0 y sus avisos de copyright y licencia siguen aplicando a las partes derivadas.
- Los ficheros deben usarse desde un commit fijado y verificarse por tamaño y SHA-256; `model.onnx.data` debe situarse junto a `model.onnx` con ese nombre exacto, o la carga falla.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la evaluación previa a un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ResinCoreAI/laya-system-one
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Licencia GNU Affero General Public License v3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Licencia Apache 2.0 (modelo base): https://www.apache.org/licenses/LICENSE-2.0
