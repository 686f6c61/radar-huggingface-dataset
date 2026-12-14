# onocloud/onoai-titanium-2.5-pro-ONNX-WebGPU

## Resumen

OnoAI Titanium 2.5 Pro (ONNX/WebGPU) es una distribución en formato ONNX del modelo OnoAI Titanium 2.5 Pro, publicada por el usuario onocloud en Hugging Face. Está empaquetada específicamente para su ejecución con onnxruntime-genai y transformers.js sobre el backend WebGPU, lo que permite inferencia de generación de texto directamente en el navegador. El repositorio ocupa 14,5 GB y su acceso está restringido (gated): es necesario aceptar las condiciones de la licencia propietaria onocloud-sovereign-license antes de descargarlo.

Los metadatos indican que el modelo está orientado a casos de uso agénticos —agentic-coding, autonomous-agent— y a generación de texto conversacional, con soporte declarado de inglés y árabe. La etiqueta muse_glimmer sugiere una arquitectura o familia interna del autor, pero no se publican en la información disponible ni el número de parámetros, ni la longitud de contexto, ni los datos de entrenamiento. La relevancia de esta ficha radica en que documenta una variante de despliegue en cliente (navegador) de un modelo propietario, un formato poco frecuente en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia: muse_glimmer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantizacion exacta no especificada) |
| Idiomas soportados | inglés (en), árabe (ar) |
| Licencia | onocloud-sovereign-license (licencia propietaria, acceso restringido) |
| Formato de pesos | ONNX (runtime: onnxruntime-genai, WebGPU) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo (transformer, MoE, híbrida u otra), ni el número de parámetros, ni la composición del dataset de entrenamiento, ni si se aplicaron técnicas de alineación como RLHF o DPO. La única señal arquitectónica es la etiqueta muse_glimmer, que apunta a una familia de modelos definida por el autor sin documentación pública accesible en esta ficha.

Lo que sí está documentado es el formato de despliegue: el modelo se distribuye como artefactos ONNX optimizados para onnxruntime-genai y transformers.js con backend WebGPU, lo que implica que la inferencia se ejecuta en el cliente (navegador) aprovechando la GPU del dispositivo del usuario. No se dispone de detalles sobre técnicas de optimización aplicadas (cuantización, fusión de operadores, decodificación especulativa) más allá del propio formato ONNX.

## Capacidades

- Generación de texto conversacional en inglés y árabe.
- Orientación declarada a flujos agénticos: la etiqueta autonomous-agent sugiere soporte para razonamiento multi-paso y ejecución de tareas autónomas, aunque no se documenta el mecanismo concreto (tool calling, function calling) en la información disponible.
- Etiqueta agentic-coding: el modelo está posicionado para asistencia y generación de código en contextos agénticos.
- Ejecución en navegador mediante WebGPU con onnxruntime-genai y transformers.js, lo que habilita inferencia local en cliente sin servidor.
- Capacidades multilingües limitadas a los dos idiomas declarados (en, ar).
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni otras modalidades.

## Casos de uso

- Asistente conversacional en navegador: el modelo puede ejecutarse íntegramente en el cliente vía WebGPU, lo que permite ofrecer un chat con generación de texto sin enviar datos a un servidor, útil en escenarios con requisitos de privacidad o soberanía de datos.
- Asistencia de código en el IDE web: gracias a la orientación agentic-coding, puede integrarse en entornos de desarrollo basados en navegador para sugerencias y refactorizaciones locales, siempre que el dispositivo cuente con GPU compatible con WebGPU.
- Automatización de tareas agénticas en el cliente: la etiqueta autonomous-agent sugiere su uso en flujos de varios pasos ejecutados localmente (por ejemplo, rellenado de formularios o navegación asistida), aunque la ausencia de documentación sobre tool calling obliga a validar esta capacidad antes de producción.
- Atención al cliente en árabe e inglés: el soporte bilingüe declarado permite desplegar respuestas conversacionales en ambos idiomas, con la ventaja de ejecución local para reducir costes de infraestructura.
- Procesamiento de documentos confidenciales en el navegador: al no requerir backend, encaja en flujos donde el texto no debe salir del dispositivo del usuario (sanidad, legal, sector público).
- Prototipado y demos de IA en cliente: el formato ONNX + WebGPU facilita publicar demos interactivas en páginas web sin infraestructura de servidor, útil para validar experiencia de usuario antes de invertir en despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 14,5 GB, lo que da una cota superior del espacio en disco necesario para descargar los pesos ONNX; el tamaño exacto en VRAM depende de la cuantización, que no está especificada.
- Al ejecutarse sobre WebGPU, el requisito principal es un navegador con soporte WebGPU (Chromium moderno) y una GPU compatible; no se documentan GPU concretas recomendadas.
- No se dispone de datos sobre si cabe en GPU de consumo (RTX 4090, etc.) ni sobre el reparto entre memoria de GPU y memoria del sistema.
- Opciones de despliegue documentadas: onnxruntime-genai y transformers.js con backend WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (modelos propietarios empaquetados en ONNX para WebGPU con licencia soberana), por lo que no es posible establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- Licencia propietaria onocloud-sovereign-license con acceso restringido (gated): es obligatorio aceptar condiciones en Hugging Face y deben revisarse los términos de uso comercial antes de cualquier despliegue en producción.
- No se documentan parámetros, contexto, arquitectura ni datos de entrenamiento, lo que impide evaluar el rendimiento esperado y la idoneidad técnica con rigor.
- Solo se declaran dos idiomas (inglés y árabe); no hay soporte documentado de castellano.
- Riesgo de alucinación no cuantificado: al no existir benchmarks publicados, no hay evidencia de fiabilidad en tareas de razonamiento, código o matemáticas.
- La ejecución en navegador vía WebGPU depende de la GPU del cliente y del soporte del navegador; el rendimiento puede variar de forma significativa entre dispositivos.
- El tamaño del repositorio (14,5 GB) puede hacer inviable la descarga en clientes con ancho de banda o almacenamiento limitados.
- Las capacidades agénticas (autonomous-agent, agentic-coding) se anuncian mediante etiquetas, sin documentación técnica que confirme el soporte de tool calling o razonamiento multi-paso.
- No hay evidencia de uso en producción ni de comunidad (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-titanium-2.5-pro-ONNX-WebGPU
