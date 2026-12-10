# onocloud/onoai-titanium-2.5-pro

## Resumen

OnoAI Titanium 2.5 Pro es un modelo de lenguaje multimodal desarrollado por OnoCloud, presentado como un sistema de tipo "soberano" orientado a empresas y con capacidades de agente autónomo. Según las etiquetas de su repositorio en Hugging Face, el modelo integra generación de texto, visión-lenguaje y generación de código, y se comercializa bajo una licencia propietaria denominada onocloud-sovereign-license que restringe su uso.

La información pública disponible es extremadamente limitada: el repositorio tiene un tamaño de 0.0 GB (lo que sugiere que los pesos no están alojados abiertamente o que el repositorio solo contiene metadatos y documentación), cuenta con 20 descargas y 0 likes, y el acceso está restringido mediante gating, requiriendo la aceptación de condiciones en Hugging Face. No se especifican parámetros totales, longitud de contexto ni arquitectura concreta en los metadatos.

Por su posicionamiento (multimodal, agente autónomo, generación de código, visión-lenguaje, "soberano" y "enterprise"), el modelo parece apuntar a despliegues corporativos con requisitos de residencia de datos, pero la ausencia de documentación técnica pública impide verificar sus capacidades reales. Esta ficha recoge únicamente lo que puede confirmarse a partir de los metadatos del repositorio y marca explícitamente como no disponible todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ar |
| Licencia | onocloud-sovereign-license (licencia propietaria) |
| Formato de pesos | no disponible (repositorio de 0.0 GB; acceso restringido) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. Las etiquetas del repositorio mencionan "muse_glimmer", "multimodal" y "vision-language", lo que sugiere una arquitectura capaz de procesar entradas de texto e imagen, pero no se detalla si se trata de un transformer denso, un modelo de mezcla de expertos (MoE), una arquitectura híbrida o cualquier otra variante. Tampoco se especifica el número de parámetros ni la longitud de contexto.

En cuanto al entrenamiento, no hay datos disponibles sobre el volumen de tokens, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. La etiqueta "autonomous-agent" indica que el modelo ha sido optimizado o entrenado para tareas de agente, pero no se aporta ninguna evidencia técnica al respecto.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline declarado: text-generation).
- Generación de código, según la etiqueta "code-generation".
- Capacidades de visión-lenguaje (etiqueta "vision-language"), lo que implica procesamiento de imágenes junto con texto.
- Orientación a agentes autónomos (etiqueta "autonomous-agent"), aunque no se detalla el soporte de tool calling ni de razonamiento multi-paso.
- Multilingüe limitado a inglés (en) y árabe (ar) según los metadatos.
- Posicionamiento "soberano" y "enterprise", que sugiere un enfoque en despliegues corporativos con control de datos, sin detalles técnicos publicados.
- No se confirma soporte de thinking mode, audio ni otras capacidades especiales.

## Casos de uso

- Atención al cliente en árabe e inglés: el modelo podría gestionar conversaciones multi-turno en ambos idiomas, aunque se desconoce la ventana de contexto y por tanto la longitud máxima de historial que puede manejar.
- Generación de código en entornos empresariales: la etiqueta "code-generation" sugiere su uso para autocompletar, generar fragmentos o asistir en tareas de programación, integrándose en pipelines internos bajo la licencia propietaria.
- Procesamiento de documentos con imágenes: gracias a su capacidad vision-language, podría extraer información de capturas, formularios o documentos escaneados combinando texto e imagen.
- Flujos de agente autónomo: la etiqueta "autonomous-agent" apunta a su uso en tareas multi-paso, como automatización de procesos internos, aunque no se especifica el soporte de function calling.
- Despliegues con requisitos de soberanía de datos: el enfoque "sovereign" y "enterprise" sugiere su uso en organizaciones que necesitan mantener los datos dentro de su infraestructura, sujeto a los términos de la licencia.
- Asistentes internos bilingües (árabe/inglés) para empresas con operaciones en Oriente Medio, aprovechando el soporte declarado de ambos idiomas.
- Análisis de contenido multimodal en marketing o moderación, combinando texto e imagen, siempre que se confirme la disponibilidad de los pesos y las condiciones de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el número de parámetros y la arquitectura.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se confirman formatos GGUF, safetensors ni integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada, y la falta de datos sobre parámetros, contexto y rendimiento impide establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: el repositorio está gated y requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la evaluación independiente.
- Repositorio de 0.0 GB: no se confirma que los pesos estén disponibles públicamente; podría tratarse de un repositorio solo con documentación o metadatos.
- Licencia propietaria (onocloud-sovereign-license): las restricciones de uso comercial, redistribución y modificación no están detalladas en la información disponible, por lo que es imprescindible revisar los términos antes de cualquier despliegue en producción.
- Idiomas limitados a inglés y árabe: no se declara soporte de castellano ni de otros idiomas, lo que reduce su aplicabilidad en entornos hispanohablantes.
- Ausencia de datos técnicos: sin parámetros, contexto ni benchmarks publicados, no es posible evaluar el riesgo de alucinación, los sesgos conocidos ni el rendimiento real.
- Sin evidencia de auditorías o evaluaciones de seguridad publicadas.
- Las capacidades de agente y tool calling no están confirmadas técnicamente, solo sugeridas por etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-titanium-2.5-pro
