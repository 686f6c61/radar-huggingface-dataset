# poliyenko-maks/DeltixVL-2B

## Resumen

DeltixVL-2B es un modelo multimodal compacto (texto e imagen) publicado en Hugging Face por poliyenko-maks (WeaveNode Lab) como un ajuste fino de Qwen/Qwen3-VL-2B-Instruct. Está orientado a tareas agénticas, comprensión de pantallas (screen understanding), documentos y contexto visual, con soporte declarado para ruso e inglés.

Con una arquitectura basada en el transformer vision-language de Qwen3-VL y aproximadamente 2B de parámetros heredados del modelo base, el modelo se distribuye en safetensors (bf16) para Transformers y en GGUF (Q4_K_M más un proyector visual mmproj en f16) para llama.cpp, Ollama y LM Studio. Su propuesta principal es la inferencia local en Windows, Linux y Android sin GPU dedicada obligatoria, con licencia Apache-2.0.

Su relevancia actual radica en cubrir el nicho de modelos visión-lenguaje pequeños y desplegables en dispositivos de consumo o móviles, con una orientación explícita a flujos agénticos que analizan capturas de pantalla y automatizan interfaces. El repositorio se publicó y actualizó el 31 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes, por lo que debe considerarse un lanzamiento incipiente sin validación comunitaria todavía.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (heredada de Qwen3-VL; el autor la etiqueta como qwen3_vl) |
| Parámetros totales | 2B (según la nomenclatura del modelo; el recuento no está verificado en la información disponible) |
| Parámetros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (con mmproj en f16); pesos bf16 en safetensors |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |
| Tamaño del repositorio | 6,2 GB |
| Fecha de creación | 2026-12-31 |
| Fecha de última actualización | 2026-12-31 |

## Arquitectura y entrenamiento

DeltixVL-2B es un ajuste fino del modelo abierto Qwen/Qwen3-VL-2B-Instruct, por lo que hereda su arquitectura de transformer multimodal para entrada image-text-to-text. La model card no detalla la composición interna (número de capas, dimensión oculta, tipo de atención ni mecanismo de fusión de características visuales), y tampoco especifica el proceso de ajuste fino: no se indica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o SFT supervisado. Todos esos datos deben considerarse no disponibles.

La innovación declarada por el autor no es arquitectónica, sino de distribución y despliegue: el modelo se empaqueta en GGUF cuantizado Q4_K_M junto con un proyector visual mmproj en f16, de modo que funciona en llama.cpp vía C API, JNI y bindings, además de integrarse en Ollama y LM Studio. Esto habilita la ejecución local en Windows, Linux y Android sin depender obligatoriamente de Ollama ni de un acelerador gráfico dedicado. La model card menciona además que el modelo reconoce su rol de asistente, su nombre y su propósito.

## Capacidades

- Generación de texto multimodal: responde preguntas sobre imágenes y describe fotografías y capturas de pantalla.
- Lectura de texto en pantalla (OCR funcional) y comprensión de interfaces de usuario y documentos.
- Análisis de capturas de pantalla de aplicaciones para soporte a automatización e interacción con interfaces.
- Explicación de código y de errores mostrados en imágenes.
- Generación de instrucciones paso a paso orientadas a tareas agénticas.
- Integración en pipelines multimodales agénticos (etiquetado agent y agentic en el repositorio).
- Conversación multi-turno con comprensión de rol de asistente.
- Multilingüe limitado: ruso e inglés declarados oficialmente.
- Ejecución multiplataforma local mediante llama.cpp, Ollama y LM Studio.
- No se indica soporte de tool calling o function calling, ni razonamiento de múltiples pasos con etiquetas think, ni visión más allá de imagen estática; estos puntos deben considerarse no disponibles o no documentados.

## Casos de uso

- Asistencia local de escritorio: el modelo puede integrarse en una aplicación de escritorio para analizar capturas de pantalla del usuario y explicar qué muestra la interfaz, funcionando enteramente en local y con privacidad total al no requerir conexión a internet, gracias a su distribución en GGUF Q4_K_M.
- Automatización de UI y agentes de interacción: dado su etiquetado explícito como agéntico y su capacidad de leer interfaces, es adecuado para pipelines que interpretan una captura de pantalla y generan instrucciones de acción paso a paso sobre el enlace de controles.
- Soporte técnico con capturas de errores: un usuario puede enviar una imagen de un mensaje de error o de un error de compilación, y el modelo explica el problema y sugiere pasos de corrección que el autor declara como capacidad de "explicar código y errores en una imagen".
- Digitalización de documentos en inglés y ruso: lectura y extracción de texto de documentación escaneada o capturas, aprovechando el OCR y su soporte nativo de los dos idiomas declarados.
- Asistente móvil en Android: la model card destaca la ejecución en Android vía llama.cpp con JNI, lo que habilita asistentes de análisis de imágenes en dispositivos sin GPU dedicada.
- Chat local de propósito general con contexto visual: chats privados en Windows y Linux mediante LM Studio u Ollama para consultas sobre imágenes recibidas en una conversación.
- Revisión de código a partir de capturas de IDE: extracción del código visible en una captura y explicación de la lógica o detección de errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K, MMBench ni de ningún otro estándar. El repositorio, además, registra 0 descargas y 0 likes en el momento de la consulta, por lo que tampoco existen evaluaciones comunitarias publicadas.

## Requisitos de hardware

- El modelo base es de 2B; el autor indica que está diseñado para ejecutarse localmente en ordenadores de consumo y dispositivos móviles "sin GPU". No se publican cifras concretas de VRAM.
- El formato GGUF Q4_K_M sugiere una huella de memoria del orden de unos pocos GB, pero el enunciado es inferencia no verificada y no debe tratarse como dato del autor; la información disponible no confirma valores exactos de VRAM ni de RAM necesaria.
- El proyector visual mmproj en f16 debe cargarse obligatoriamente para procesar imágenes.
- Opciones de despliegue declaradas: llama.cpp (C API, JNI, bindings), Ollama (`ollama run hf.co/poliyenko-maks/DeltixVL-2B:Q4_K_M`), LM Studio y Transformers con los pesos safetensors.
- Plataformas soportadas: Windows, Linux y Android.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeltixVL-2B | ~2B (no verificado) | no disponible | no disponible | Apache-2.0 | HF (0 descargas, 0 likes) |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | no disponible en la información proporcionada | no disponible en la información proporcionada | Apache-2.0 | HF, ampliamente desplegado |
| Otros VL de ~2B de la familia Qwen2-VL/Qwen2.5-VL | ~2B | no disponible en la información proporcionada | no disponible en la información proporcionada | Apache-2.0 | HF |

La comparación cuantitativa no está disponible: la información proporcionada solo incluye el modelo base y las etiquetas del repositorio. DeltixVL-2B es un ajuste fino del propio Qwen3-VL-2B-Instruct, por lo que la única diferencia documentada respecto al base es la orientación a casos agénticos, la distribución en GGUF más mmproj y el soporte declarado de ejecución en Android. No hay datos públicos para afirmar si mejora o empeora al modelo base en ningún benchmark.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones comparativas del modelo; su rendimiento real frente al base Qwen3-VL-2B-Instruct es desconocido.
- El repositorio tiene 0 descargas y 0 likes y la fecha de creación es del 31 de diciembre de 2026; es un lanzamiento sin validación de la comunidad.
- El recuento de parámetros y las cifras de VRAM no están verificados en la información disponible; no deben tomarse como datos firmes para dimensionar infraestructura.
- Los idiomas oficialmente declarados son solo ruso e inglés; el comportamiento en castellano no está documentado.
- La longitud de contexto no está publicada, lo que impide garantizar usos con documentos o conversaciones muy largos.
- No se documenta soporte de tool calling ni function calling, pese al etiquetado agéntico; su uso en pipelines agenticos debe validarse si se requiere llamadas a herramientas.
- Riesgo de alucinación y sesgos: no se reportan estudios de sesgo ni mitigaciones; al tratarse de un ajuste fino sin documentación de datos de entrenamiento, no se puede caracterizar ni el sesgo ni el sobreajuste a los datos de ajuste.
- La licencia Apache-2.0 permite uso comercial, pero la model card no aporta las condiciones del ajuste fino ni confirma la procedencia completa de los datos de entrenamiento usados por el autor.
- Al ser un modelo de 2B, la capacidad de razonamiento, matemáticas y comprensión visual compleja es limitada en comparación con modelos de mayor tamaño; no hay mediciones que lo confirmen, pero es una limitación inherente al tamaño.
- El proyector mmproj en f16 es obligatorio para el procesamiento de imágenes; si se carga solo el GGUF del modelo, la entrada visual no funcionará.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/poliyenko-maks/DeltixVL-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- GGUF principal: https://huggingface.co/poliyenko-maks/DeltixVL-2B/resolve/main/DeltixVL-2B-Q4_K_M.gguf
- Proyector visual (mmproj): https://huggingface.co/poliyenko-maks/DeltixVL-2B/resolve/main/DeltixVL-2B-mmproj-f16.gguf
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Ejecución en Ollama: `ollama run hf.co/poliyenko-maks/DeltixVL-2B:Q4_K_M`
