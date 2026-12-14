# numexai/numex

## Resumen

Numex AI es una plataforma de asistente conversacional en turco desarrollada por la empresa turca Numex AI, con sede en Estambul y activa desde 2021. El repositorio de Hugging Face `numexai/numex` no contiene pesos de modelo: es una tarjeta promocional del servicio, tal y como el propio autor indica en la model card. No se trata, por tanto, de un modelo abierto descargable, sino de la fachada pública de un producto SaaS con planes de pago.

La propuesta del producto se centra en el procesamiento nativo del turco frente a enfoques basados en traducción, mediante una pipeline de cinco capas (refuerzo del prompt, modelo, corrección y tono en turco, control de calidad y respuesta final). La plataforma agrega capacidades de chat, generación de código, análisis de documentos, búsqueda web, visión, voz y un sistema multiagente con modos propietarios denominados Detective Mode y DeepView.

No se publican datos técnicos verificables: ni arquitectura, ni número de parámetros, ni tokens de entrenamiento, ni resultados de benchmarks. La información disponible es exclusivamente comercial y de producto, por lo que cualquier evaluación técnica rigurosa del modelo subyacente resulta imposible con los datos actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (perfil Numex Pro, según la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr); resto no disponible |
| Licencia | numex-kullanim-sartlari (términos de uso propietarios) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo subyacente. La model card describe una pipeline de inferencia de cinco etapas (refuerzo del prompt, ejecución del modelo, corrección y ajuste de tono en turco, control de calidad y entrega de la respuesta), pero no especifica si el motor es un transformer propio, un modelo de terceros ajustado o una combinación de varios. El sistema se presenta como multiagente, con modos que reparten una petición entre modelos especializados y un árbitro que selecciona la respuesta más correcta con justificación (Detective Mode), o que generan un plan maestro con varios expertos (DeepView).

Tampoco se detallan los datos de entrenamiento: no hay cifras de tokens, composición del corpus, ni mención a RLHF, DPO o ajuste por preferencias. La única afirmación técnica concreta es la existencia de perfiles de inferencia diferenciados (Pro con contexto de 128K, Fast para tareas cortas, Vision para imágenes y Code para desarrollo), enrutados en el servidor según el plan del usuario. La infraestructura declarada son servidores dobles con 256 GB de RAM cada uno, alojados en Turquía y con cumplimiento de la normativa KVKK.

## Capacidades

- Generación de texto conversacional en turco, con corrección de tono y estilo orientada a un registro natural.
- Generación, explicación y depuración de código, con editor Codex y área Canvas con previsualización en vivo.
- Análisis de documentos PDF y Word: resumen, preguntas sobre el contenido y comparación entre documentos.
- Búsqueda web con respuestas resumidas y citación de fuentes.
- Comprensión de imágenes mediante el perfil Numex Vision.
- Entrada y salida de voz para comandos y sesiones conversacionales.
- Orquestación multiagente: descomposición de tareas complejas en subtareas asignadas a agentes especializados.
- Modo agente con planificación de varios pasos y presentación de cambios en formato diff.
- Modos de razonamiento propietarios: Detective Mode (varios modelos más árbitro) y DeepView (plan maestro con seis capas de traza de pensamiento).
- Personajes especializados invocables con `@` (por ejemplo, `@FatmaAna`, `@MuhasebeciYunus`, `@LokmanHekim`).
- Conversaciones compartibles mediante enlace y notificaciones dentro de la aplicación.

## Casos de uso

- Atención al cliente en turco: la pipeline de corrección y tono permite respuestas naturales en registro coloquial, y el contexto de 128K del perfil Pro admite historiales largos de conversación multi-turno.
- Análisis de contratos y documentación legal: carga de PDF con extracción de cláusulas de rescisión o resumen de obligaciones, usando el módulo de análisis de documentos.
- Asistencia contable para autónomos turcos: el personaje `@MuhasebeciYunus` responde sobre plazos de declaración de IVA y facturación electrónica, un caso de uso verticalizado sobre conocimiento fiscal local.
- Desarrollo de software: depuración de fugas de memoria en componentes React mediante Detective Mode, que contrasta la respuesta de varios modelos antes de entregar la diagnosis.
- Diseño de arquitectura de sistemas: DeepView permite convocar a varios expertos (`@Backend`, `@DevOps`, `@Security`) para producir un plan integrado de un producto SaaS.
- Investigación con fuentes actualizadas: el modo de búsqueda web recupera información reciente y la resume con citas, útil para informes que requieren datos posteriores al corte de entrenamiento.
- Automatización de tareas multietapa: el modo agente planifica pasos y entrega los cambios como diff, adecuado para refactorizaciones supervisadas.
- Accesibilidad: entrada y salida por voz, alto contraste y compatibilidad con lectores de pantalla para usuarios con dificultades visuales o motoras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica despliegue local: el repositorio no contiene pesos y el acceso es exclusivamente mediante la plataforma SaaS o la API del proveedor.
- VRAM estimada para inferencia: no disponible, al desconocerse el tamaño y la arquitectura del modelo.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: API propietaria, paquetes npm `@numex-ai/core` y `@numex-ai/numex`, CLI y SDK del proveedor. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo diferencia un perfil Fast para respuestas rápidas y un perfil Pro para análisis profundo, sin cifras.

## Comparativa con modelos similares

No es posible establecer una comparativa técnica fiable porque se desconocen los parámetros, la arquitectura y el rendimiento del motor subyacente. A modo orientativo de categoría (asistentes regionales propietarios con API), se indican alternativas de referencia:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Numex AI | no disponible | 128K (perfil Pro) | propietaria (numex-kullanim-sartlari) | SaaS y API |
| Trendyol LLM | 7B (aproximado, familia basada en Qwen) | no disponible en esta ficha | abierta | pesos en Hugging Face |
| Cosmos LLaMA3 (variantes turcas) | 8B | 8K típico | abierta | pesos en Hugging Face |
| Asistentes generalistas propietarios (GPT-4o, Gemini) | no disponible | 128K o superior | propietaria | API |

La diferencia principal es que Numex no ofrece pesos descargables ni evaluación independiente, mientras que las alternativas abiertas de la tabla permiten inspección, ajuste y despliegue propio.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar, inspeccionar ni ejecutar el modelo localmente.
- Ausencia total de datos técnicos verificables (arquitectura, parámetros, dataset, benchmarks), lo que impide una evaluación objetiva.
- Riesgo de alucinación desconocido; no hay documentación sobre tasas de error ni sobre el funcionamiento del control de calidad de la pipeline.
- Cobertura lingüística declarada únicamente para turco; el rendimiento en castellano u otros idiomas no está documentado.
- Licencia propietaria sujeta a los términos de uso del proveedor, con posibles restricciones para uso comercial, redistribución o integración en productos de terceros; conviene revisar el enlace de licencia antes de cualquier uso en producción.
- Dependencia de un proveedor único: la disponibilidad, los precios y las condiciones pueden cambiar sin control del integrador.
- Los modos Detective Mode y DeepView son marcas del proveedor sin descripción técnica pública de su funcionamiento interno.
- Los límites de uso por plan (5 mensajes diarios como invitado, 15 en el plan gratuito) condicionan pruebas de carga y evaluación a gran escala.
- La fecha de creación del repositorio (2026) y la falta de descargas o interacción no permiten validar la madurez del servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/numexai/numex
- Sitio web oficial: https://www.numexai.com.tr
- Términos de uso y licencia: https://www.numexai.com.tr/client/terms.html
- Paquete npm core: https://www.npmjs.com/package/@numex-ai/core
- Paquete npm del asistente: https://www.npmjs.com/package/@numex-ai/numex
- Aplicación de demostración en Hugging Face Spaces: https://huggingface.co/spaces/numexai/numex-market
- Repositorio Codex: https://github.com/numexai/numex-codex
- Repositorio CLI: https://github.com/numexai/numex-cli
- Repositorio API: https://github.com/numexai/numex-api
- Repositorio SDK: https://github.com/numexai/numex-sdk
- Repositorio educativo: https://github.com/numexai/numex-okul
- Repositorio del market: https://github.com/numexai/numex-market
- Documentación de personajes: https://github.com/numexai/numex_nedir/blob/main/urunler/08-karakterler.md
