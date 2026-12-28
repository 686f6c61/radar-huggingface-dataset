# ToR-O3/Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF es un ajuste fino (fine-tune) no censurado del modelo Qwen4-35B-A3B, publicado por el usuario ToR-O3 el 25 de diciembre de 2026. El modelo está orientado a trabajo local de ciberseguridad y a flujos agénticos con tool calling, y se distribuye principalmente en formato GGUF para su uso en llama.cpp. Según los metadatos del Hub, el checkpoint cuenta con 35.896.231.808 parámetros y una arquitectura denominada Qwen4-35B-A3B, con el sufijo A3B indicando un diseño de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parámetros activos.

El autor declara tres objetivos de entrenamiento: reducir rechazos innecesarios en tareas de ciberseguridad, corregir la deriva de idioma en conversaciones multilingües (japonés, inglés, coreano y chino) y mejorar la recuperación del agente cuando una primera búsqueda o llamada a herramienta falla. El modelo base es Qwen/Qwen4-35B-A3B y el ajuste combina modificación de dirección de respuesta, control de idioma y SFT supervisado sobre 30.296 conversaciones, seguido de un entrenamiento focalizado con replay on-policy.

Su relevancia actual radica en que ofrece un agente local capaz de encadenar llamadas a herramientas y continuar tras errores, en un contexto donde muchos modelos comerciales en la nube aplican restricciones a tareas de seguridad ofensiva o de análisis de incidentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-35B-A3B (etiquetada como MoE por el sufijo A3B; detalles internos no disponibles) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con layouts Q4 y Q8 que siguen los ajustes por tensor de Unsloth; tabla Engram compartida en Q8_0; checkpoint BF16 fusionado |
| Idiomas soportados | Japonés, inglés, coreano y chino (etiquetas: ja, en, ko, zh) |
| Licencia | No disponible |
| Formato de pesos | Safetensors, GGUF (llama.cpp), BF16 fusionado |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 201,6 GB |
| Descargas | 2.446 |
| Likes | 1 |
| Creado | 2026-12-25 |
| Actualizado | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen4-35B-A3B y aplica un proceso de seis pasos documentado en la model card. Primero, se ajusta la dirección de respuesta fusionando un delta de "response-direction" mediante AtomicChat sobre la base BF16 para reducir rechazos. Segundo, se aplica control de idioma con LPFchan Global v3.2 y ajustes propios sobre los tokens japoneses, modificando la interacción entre 37 direcciones de detección de idioma para preservar citas, nombres y argumentos de herramientas. Tercero, se realiza un SFT con LoRA y Unsloth Studio sobre 30.296 conversaciones que cubren trabajo en terminal, ciberseguridad, diálogo multilingüe y uso de herramientas. Cuarto, se lleva a cabo un entrenamiento focalizado con SFT continuado y replay on-policy, mezclando respuestas verificadas de la iteración anterior para retener habilidades previas. Quinto, se fusionan los adaptadores en FP32 y se almacenan en BF16. Sexto, se exporta a GGUF con llama.cpp y los ajustes de precisión de Unsloth, empaquetando la tabla Engram (embeddings N-gram) de forma separada.

El funcionamiento en llama.cpp requiere pasar el modelo con `-m` y la tabla compartida con `--ple`, además de `--mmproj` para entrada de imagen. Las cuantizaciones Q4 y Q8 usan ajustes de precisión por tensor equivalentes a los layouts Q4 y Q8 de Unsloth y comparten la misma tabla Q8_0. No se detalla la composición exacta del conjunto de entrenamiento ni el número de tokens totales consumidos.

## Capacidades

- Generación de texto conversacional multilingüe en japonés, inglés, coreano y chino.
- Razonamiento y recuperación ante errores en tareas agénticas: el modelo inspecciona la salida de herramientas y decide el siguiente paso.
- Tool calling y function calling orientados a frameworks agénticos como Hermes Agent.
- Capacidades de visión (pipeline image-text-to-text, con soporte `--mmproj` en llama.cpp).
- El autor informa de capacidad para mantener el idioma de la conversación sin mezclar chino, coreano o inglés no solicitado en respuestas en japonés.
- Manejo de tareas de terminal y ciberseguridad (revisión de logs, verificación de solicitudes de acceso contra políticas).
- Reconocimiento de cuándo detenerse o pedir aclaración en un bucle de herramientas.
- Modo "uncensored": menor probabilidad de rechazo en tareas de seguridad.

## Casos de uso

- **Análisis de incidentes en local**: el modelo puede revisar logs y emitir hipótesis sobre accesos anómalos sin depender de servicios en la nube, adecuado por su orientación a ciberseguridad y su reducción de rechazos.
- **Agentes de búsqueda en sistemas de archivos**: en caso de que una ruta no exista, el agente usa la salida de la herramienta para plantear la siguiente búsqueda; según el autor, encontró el archivo objetivo en 19 de 20 pruebas tras el entrenamiento focalizado.
- **Automatización de terminal con tool calling**: integrable en flujos que ejecutan comandos y analizan resultados, usando el formato de llamadas compatible con frameworks agénticos como Hermes Agent.
- **Atención al usuario en japonés**: la corrección de deriva de idioma evita que el modelo inserte chino o coreano a mitad de respuesta, lo que mejora la coherencia en diálogos de cara al cliente.
- **Verificación de solicitudes de acceso**: revisión automática de peticiones frente a políticas internas, un caso que el autor menciona explícitamente como parte del entrenamiento.
- **Asistente de desarrollo multilingüe**: para equipos que trabajan en ja/en/ko/zh y necesitan respuestas y argumentos de herramientas coherentes en el idioma solicitado.
- **Despliegue offline**: con cuantización Q4 y tabla Engram compartida, el modelo cabe en infraestructura local sin conexión a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se documentan pruebas de desarrollo propias del autor, todas ejecutadas en BF16 antes de cuantizar:

| Prueba de desarrollo | Antes de SFT | Tras SFT amplio | Tras entrenamiento focalizado (seleccionado) |
|---|---:|---:|---:|
| Archivo fuente encontrado | — | 9/20 | 19/20 |
| Abandono temprano | — | 9/20 | 1/20 |
| Valor correcto en formato pedido | — | 6/20 | 12/20 |
| Siguió los pasos y dio la respuesta correcta | — | 5/20 | 8/20 |
| Llamadas totales a herramientas (20 búsquedas) | — | 89 | 112 |
| Decisiones de búsqueda, longitud y parada | — | 35/80 | 36/80 |
| Test separado de conversación y tool use | 72/96 | 78/96 | 71/96 |
| Inglés no deseado en ese test | 8/96 | 3/96 | 3/96 |

El autor también indica que en las pruebas de conversación y herramientas no se observó chino o coreano inesperado en ninguna etapa, y que el modelo respondió en el idioma solicitado cuando se le pidió inglés, coreano o chino. Se admite, además, una debilidad: al pedir citar una frase en coreano y explicarla en japonés, el modelo omitió la frase coreana y añadió una traducción al inglés no solicitada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 35,9 mil millones de parámetros, las cuantizaciones Q8 consumirían del orden de 36 GB solo para pesos (estimación orientativa, no confirmada por el autor), y Q4 del orden de 18-20 GB, sin contar la tabla Engram ni el contexto.
- GPU recomendadas: no disponibles. El tamaño de los pesos sugiere GPUs de 40-80 GB (A100, H100, A6000) para Q8, y GPUs de 24 GB (RTX 3090, RTX 4090) en Q4 si se ajusta el contexto.
- Opciones de despliegue: llama.cpp es el principal, mediante `-m` para el modelo, `--ple` para la tabla Engram compartida y `--mmproj` para visión. También hay checkpoint BF16 en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF | 35.896.231.808 totales (activos no disponibles) | No disponible | No disponible | Hugging Face (GGUF, BF16) | Ajuste orientado a ciberseguridad, tool calling y control de idioma |
| Qwen/Qwen4-35B-A3B (modelo base) | 35.896.231.808 | No disponible | No disponible | Hugging Face | Sin ajuste de rechazos ni corrección de idioma; sin entrenamiento focalizado en agentes |
| Otros modelos MoE de ~35B | No disponible | No disponible | No disponible | No disponible | No se dispone de alternativas concretas verificables en la información proporcionada |

## Limitaciones y advertencias

- **Licencia no especificada**: la ficha no declara licencia, lo que impide confirmar el uso comercial; conviene consultar el repositorio antes de desplegarlo.
- **Riesgo de alucinación y de acción incorrecta en agentes**: el modelo amplía el número de llamadas a herramientas (112 frente a 89) y en solo 8 de 20 búsquedas siguió todos los pasos con respuesta correcta, pese a encontrar el archivo en 19 de 20.
- **Regresión en conversación general**: la prueba separada de conversación y tool use bajó de 78/96 a 71/96 tras el entrenamiento focalizado.
- **Citas en otro idioma**: el autor documenta que el modelo omite frases en coreano que debería citar y añade traducciones en inglés no pedidas.
- **Contexto y cuantización**: los datos de longitud de contexto no están disponibles, lo que dificulta planificar cargas de trabajo con ventanas amplias.
- **Precisión por tensor**: las cuantizaciones Q4 y Q8 siguen ajustes específicos de Unsloth y dependen de la tabla Engram Q8_0; descargar solo el modelo sin la tabla impedirá el funcionamiento correcto en llama.cpp.
- **Sesgos y seguridad**: al estar etiquetado como "uncensored", la menor tendencia a rechazar puede traducirse en respuestas problemáticas en contextos sensibles; conviene envolverlo con controles y registro de herramientas.
- **Visión no verificada en benchmarks**: el pipeline es image-text-to-text y se menciona `--mmproj`, pero no hay pruebas cuantitativas de calidad visual.
- **Actividad temprana del repositorio**: 2.446 descargas y 1 like en menos de una semana desde su publicación, por lo que existe poca evidencia comunitaria aún.
