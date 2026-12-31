# OpenLatentLab/LATENT-Pocket

## Resumen

LATENT-Pocket es una edición empaquetada y cuantizada de un modelo de lenguaje de 0,8B parámetros orientado a inferencia local en dispositivos, publicada por OpenLatentLab (LATΞNT LABS) bajo licencia Apache 2.0. El modelo deriva de una cadena de adaptaciones: Qwen3.5-0.8B de Qwen, sobre el que se aplicó una variante "abliterated" por Huihui-AI, seguida de una cuantización Q4_K_M generada por Michael Radermacher (mradermacher) y, finalmente, un empaquetado propio de LATΞNT LABS que añade una receta de generación portable, un manifiesto de integridad y sumas de verificación SHA-256.

El objetivo declarado es práctico y acotado: tareas de reescritura breve en inglés sencillo ("Plain English"), como condensar un párrafo técnico en una frase o acortar un mensaje conservando fechas y nombres propios. La receta incluida fija temperatura 0.3, penalización de repetición 1.08 y un límite de respuesta de 512 tokens, y el autor recomienda prompts cortos.

Su relevancia radica en el formato y el tamaño: un único archivo GGUF de 528 MB en cuantización Q4_K_M con 752.393.024 parámetros en los metadatos del Hub, pensado para ejecutarse en móvil, portátil o cualquier runtime local compatible. No obstante, el repositorio es de creación muy reciente (31 de diciembre de 2026) y no presenta descargas ni valoraciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-0.8B (detalle exacto no disponible en la información proporcionada) |
| Parámetros totales | 752.393.024 (metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la receta limita la *respuesta* a 512 tokens, no la ventana de contexto) |
| Tipos de cuantización | Q4_K_M (única incluida en el repo) |
| Idiomas soportados | no disponibles (la edición está orientada al inglés, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento del modelo base en la documentación proporcionada. Se sabe que LATENT-Pocket es un GGUF derivado de `mradermacher/Huihui-Qwen3.5-0.8B-abliterated-GGUF`, que a su vez proviene de `huihui-ai/Huihui-Qwen3.5-0.8B-abliterated`, adaptación de la comunidad sobre `Qwen/Qwen3.5-0.8B`. El autor afirma que los archivos de pesos conservan los bytes originales: LATΞNT LABS no reentrena ni modifica los pesos, sino que construye una capa de configuración alrededor de ellos.

Esa capa incluye un archivo `recipe.json` con los parámetros de generación (temperatura 0.3, penalización de repetición 1.08, límite de 512 tokens de respuesta), un `manifest.json` con archivos y revisiones exactos, un archivo `SHA256SUMS` y un `NOTICE.md` de atribución. El término "abliterated" hace referencia a una modificación de direcciones de rechazo en los pesos, práctica habitual en adaptaciones comunitarias; no se detallan el método ni el dataset empleados.

## Capacidades

- Generación de texto conversacional, con pipeline `text-generation` y etiqueta `conversational`.
- Reescritura y condensación de texto: reducción de párrafos complejos a frases cortas y acortado de mensajes preservando entidades como fechas y nombres.
- Ejecución en dispositivo: etiquetado como `on-device` y `local-inference`, con empaquetado pensado para importación verificada en la aplicación LATΞNT.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante el formato estándar del Hub.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible; no hay documentación que lo acredite.
- Capacidades multilingües: no disponible; la model card describe los casos de uso en inglés.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Resumen operativo en movilidad: condensar notas o avisos largos en una frase usando la receta incluida (temperatura 0.3, 512 tokens de respuesta), con la ventaja de que el modelo cabe en un archivo de 528 MB.
- Normalización de mensajes de mantenimiento o logística: acortar comunicados conservando hora y fecha, el uso que ilustra la propia model card ("suspend admissions at 17:30 on Friday").
- Primer filtro en pipelines de soporte: generar respuestas breves y predecibles con temperatura baja antes de escalar a un modelo mayor, reduciendo coste en entornos sin GPU.
- Asistente embebido en aplicaciones de escritorio: distribución del GGUF junto a la app, verificación de integridad con SHA-256 y ejecución con llama.cpp u Ollama sin infraestructura adicional.
- Prototipado de funcionalidades conversacionales: validar flujos de chat y prompts en local antes de migrar a un modelo de mayor tamaño, aprovechando la compatibilidad con endpoints del Hub.
- Escenarios con requisitos de privacidad: procesar texto sensible en el propio dispositivo, sin enviar datos a un servicio remoto, gracias a la inferencia local y a la ausencia de claves o permisos en la Stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 528 MB; hay que sumar memoria para el contexto y la sobrecarga del runtime, como advierte la model card.
- GPU recomendadas: no disponible; la orientación declarada es on-device y de inferencia local, sin especificar modelos de GPU.
- Cabida en GPU de consumo: sí, por tamaño el archivo cabe en tarjetas con 2 GB o más de VRAM y en memoria unificada de dispositivos móviles; la model card no confirma configuraciones concretas.
- Opciones de despliegue: aplicación LATΞNT (con comprobación de tamaño y digest SHA-256), cualquier runtime local compatible con la arquitectura del GGUF, y el modo compatible con endpoints del Hub. La model card no enumera runtimes por nombre; los "LATΞNT Mods" requieren la aplicación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LATENT-Pocket | 752.393.024 | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en el Hub |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hub de Qwen |
| Huihui-Qwen3.5-0.8B-abliterated | ~0,8B | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hub (huihui-ai) |
| Huihui-Qwen3.5-0.8B-abliterated-GGUF | ~0,8B | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hub (mradermacher) |

Las tres alternativas de la tabla son las fuentes de la cadena de derivación, no modelos independientes; los datos de licencia y contexto de esas fichas no aparecen en la información proporcionada para esta ficha.

## Limitaciones y advertencias

- Alucinación: el autor advierte explícitamente de que los pesos comunitarios pueden producir texto inexacto, sensible o inesperado, y recomienda revisar la salida antes de actuar sobre ella.
- Derivación "abliterated": la modificación para reducir rechazos puede hacer que el modelo responda a peticiones que un modelo alineado rechazaría; no se detalla qué filtros se han visto afectados.
- Chinchón de idioma: no se documentan idiomas soportados; la edición está planteada para inglés, por lo que el rendimiento en castellano no está verificado.
- Ventana de contexto: no disponible; además, la receta limita las respuestas a 512 tokens, lo que descarta salidas largas sin cambiar la configuración.
- Prompts cortos: la model card indica que los prompts cortos funcionan mejor, lo que limita tareas de razonamiento multipaso o instrucciones extensas.
- Dependencia del runtime: los "LATΞNT Mods" y la importación verificada requieren la aplicación LATΞNT; fuera de ella solo se garantiza la carga del GGUF con la receta.
- Privacidad y seguridad: la Stack importada no contiene conversaciones, permisos de acceso ni claves, pero el modelo no incorpora garantías de seguridad adicionales.
- Madurez del repositorio: creado y actualizado el 31 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; sin evaluación independiente disponible.
- Licencia: Apache 2.0 permite uso comercial; deben mantenerse los avisos de atribución de `NOTICE.md` para los creadores originales.

## Enlaces

- [Modelo en Hugging Face (OpenLatentLab/LATENT-Pocket)](https://huggingface.co/OpenLatentLab/LATENT-Pocket)
- [Organización OpenLatentLab](https://huggingface.co/OpenLatentLab)
- [Open Models](https://openlatent.net/app/#models)
- [Documentación de LATΞNT](https://openlatent.net/docs)
- [Modelo fuente (huihui-ai/Huihui-Qwen3.5-0.8B-abliterated)](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-0.8B-abliterated)
- [Modelo base (Qwen/Qwen3.5-0.8B)](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [GGUF intermedio (mradermacher/Huihui-Qwen3.5-0.8B-abliterated-GGUF)](https://huggingface.co/mradermacher/Huihui-Qwen3.5-0.8B-abliterated-GGUF)
- Archivos del repositorio: `LATENT-Pocket-Q4_K_M.gguf`, `LATENT-Pocket.json`, `recipe.json`, `manifest.json`, `SHA256SUMS`, `NOTICE.md`, `LICENSE`
