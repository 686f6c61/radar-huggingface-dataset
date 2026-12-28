# sinelanguage/sine-language-speech

## Resumen

Sine Language Speech es un conjunto de pesos de reconocimiento automático del habla (ASR) en streaming derivados del modelo Nemotron Speech Streaming 0.6B de NVIDIA, publicados por el proyecto Sine Language. Su propósito es servir de motor de transcripción en una extensión de Chrome que muestra las explicaciones matemáticas habladas como subtítulos en directo, ejecutándose íntegramente en el equipo del estudiante.

El repositorio no contiene un modelo ejecutable de forma autónoma: aporta únicamente los pesos del codificador (`encoder.data` en 4 bits para ONNX Runtime y WebGPU, y `encoder.int8.onnx` en 8 bits para CPU, copia sin modificar de la exportación de sherpa-onnx). La estructura de la red, el decodificador, el joiner y el vocabulario viajan dentro de la extensión. El modelo base tiene 0,6 mil millones de parámetros, trabaja con ventanas de streaming de 560 ms y está entrenado únicamente para inglés.

Es relevante porque demuestra un patrón de despliegue en el navegador: cuantización a 4 bits de un codificador ASR de NVIDIA empaquetada en ONNX para WebGPU, con una alternativa int8 para CPU, lo que permite transcripción de baja latencia sin salida de audio a servidores. El tamaño total del repositorio es de 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de ASR en streaming derivado de Nemotron Speech Streaming (arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | 0,6B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventana de streaming de 560 ms por bloque |
| Tipos de cuantizacion | 4 bits (ONNX Runtime, WebGPU) e int8 (ONNX, CPU) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | ONNX (`encoder.data`, `encoder.int8.onnx`) |

## Arquitectura y entrenamiento

Los pesos proceden del modelo base `nvidia/nemotron-speech-streaming-en-0.6b`, un reconocedor de voz en streaming de 0,6B parámetros de NVIDIA. El repositorio publica solo el codificador, dividido en dos variantes: `encoder.data`, una versión cuantizada a 4 bits preparada para ONNX Runtime y ejecutable sobre WebGPU en equipos con chip gráfico compatible con Chrome, y `encoder.int8.onnx`, una copia sin cambios de la exportación int8 de sherpa-onnx (ventanas de 560 ms, publicada en `csukuangfj2/sherpa-onnx-nemotron-speech-streaming-en-0.6b-560ms-int8-2026-04-25`) pensada para ejecución en CPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la cuantización a 4 bits del codificador para inferencia en navegador. El decodificador, el joiner y el vocabulario no se distribuyen en este repositorio: se incorporan en la extensión Sine Language, por lo que estos ficheros no funcionan por sí solos.

## Capacidades

- Reconocimiento automático del habla en streaming en inglés con bloques de 560 ms.
- Transcripción de audio en tiempo real orientada a subtitulado en directo de explicaciones matemáticas habladas.
- Ejecución local en el navegador mediante ONNX Runtime y WebGPU (variante 4 bits).
- Ejecución alternativa en CPU mediante ONNX int8 (variante `encoder.int8.onnx`).
- Procesamiento sin envío de audio a servidores externos, al ejecutarse en el equipo del usuario.
- No se documentan soporte de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Subtitulado en directo de clases de matemáticas: la extensión captura el audio del estudiante o del docente y el codificador transcribe en bloques de 560 ms, mostrando las expresiones habladas como subtítulos sobre la pantalla.
- Asistencia a estudiantes con discapacidad auditiva: la transcripción en tiempo real en el propio equipo permite seguir explicaciones orales sin depender de servicios en la nube.
- Aplicaciones educativas en el navegador: cualquier extensión o web app que necesite ASR en inglés puede reutilizar los pesos del codificador con ONNX Runtime y WebGPU.
- Dictado de problemas matemáticos: el flujo de audio se transcribe localmente para convertirlo en texto de entrada en herramientas de resolución de ejercicios.
- Anotación de sesiones de estudio: grabaciones de explicaciones orales en inglés pueden transcribirse en local por lotes usando la variante int8 en CPU.
- Prototipado de ASR en el borde: desarrolladores que quieran evaluar un codificador de 0,6B cuantizado a 4 bits en WebGPU sin infraestructura de servidor.
- Investigación sobre cuantización de modelos de voz: comparación directa entre la variante 4 bits y la int8 sobre el mismo codificador base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,0 GB en disco y la variante 4 bits del codificador está pensada para ejecutarse en la GPU integrada o dedicada accesible desde Chrome vía WebGPU.
- GPU recomendadas: no disponibles; se requiere un equipo con chip gráfico compatible con WebGPU para la variante de 4 bits, o CPU para la variante int8.
- Cabe en GPU de consumo: sí, siempre que el navegador exponga WebGPU; no se especifican modelos concretos de GPU.
- Opciones de despliegue: ONNX Runtime con WebGPU dentro de una extensión de Chrome; ONNX Runtime en CPU para la variante int8; la exportación original de sherpa-onnx es la fuente de la variante int8.
- Latencia y throughput: no disponibles; el diseño por bloques de 560 ms implica una latencia mínima de procesamiento de ese orden, aunque no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sine-language-speech | 0,6B (base) | Bloques de 560 ms | Ingles | NVIDIA Open Model License | Hugging Face (solo pesos del codificador) |
| nvidia/nemotron-speech-streaming-en-0.6b | 0,6B | Streaming | Ingles | NVIDIA Open Model License | Hugging Face (modelo base completo) |
| sherpa-onnx-nemotron-speech-streaming-en-0.6b-560ms-int8 | 0,6B | Bloques de 560 ms | Ingles | No disponible en la informacion proporcionada | Hugging Face (exportacion int8 para sherpa-onnx) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe documentado.
- El repositorio no es ejecutable por sí mismo: faltan estructura del modelo, decodificador, joiner y vocabulario, que residen en la extensión Sine Language.
- Los pesos están modificados respecto al modelo original de NVIDIA y no están avalados ni producidos por NVIDIA.
- La licencia NVIDIA Open Model License impone condiciones adicionales al uso comercial; es necesario revisar `LICENSE` y `NOTICE.txt` antes de redistribuir o integrar en productos.
- La cuantización a 4 bits puede degradar la precisión de transcripción frente al modelo en precisión completa; no se publican métricas de error (WER) que lo cuantifiquen.
- El modelo está orientado a un caso de uso concreto (subtitulado de matemáticas habladas), por lo que su comportamiento en otros dominios acústicos no está documentado.
- Riesgo de alucinación en segmentos de audio con ruido o silencio no cuantificado en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sinelanguage/sine-language-speech
- Modelo base: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- Exportación int8 de sherpa-onnx: https://huggingface.co/csukuangfj2/sherpa-onnx-nemotron-speech-streaming-en-0.6b-560ms-int8-2026-04-25
- Aplicación Sine Language: https://sinelanguageapp.com
