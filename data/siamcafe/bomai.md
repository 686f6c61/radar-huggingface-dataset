# siamcafe/bomai

## Resumen

BOM AI v2.1.9 es una distribucion de IA local en tailandes empaquetada como aplicacion de escritorio y como modelos GGUF publicados en Ollama. La desarrolla el usuario siamcafe (proyecto bomai.app) y su propuesta central no es un modelo entrenado desde cero, sino un envoltorio de ingenieria sobre modelos base de terceros: la variante Light parte de Qwen3.5-4B y la variante Pro de un modelo de 27B (709-L 27B DavidAU Cold Fusion, base Qwen3.8), ambas con cuantizacion Q4_K_M y un componente de vision (mmproj).

El objetivo declarado es ofrecer asistencia en tailandes de forma 100 % offline, sin limites de tokens ni coste por uso, con privacidad total (todo corre en 127.0.0.1). El repositorio de Hugging Face tiene 0 GB y 0 descargas en el momento de la consulta: el peso real de la distribucion esta en el registro de Ollama (`siamcafe/bom-ai:light-v2.1.9` y `pro-v2.1.9`) y en los instaladores de GitHub Releases, no en este repo.

La relevancia es acotada: es un proyecto de nicho para el ecosistema tailandes, con innovaciones practicas de post-procesado (gramatica GBNF para evitar filtraciones de caracteres chinos, reanudacion de streaming, configuracion de sampling bloqueada) mas que avances de arquitectura o entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelos base Qwen3.5-4B en Light y Qwen3.8 de 27B en Pro); no se especifica mas |
| Parametros totales | 4B (Light) / 27B (Pro) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 por defecto; configurable hasta 16384 (Light) y 32768 (Pro) desde v2.1.9 |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Tailandes (principal) e ingles; traduccion y respuesta en chino/japones bajo peticion explicita desde v2.1.9 |
| Licencia | MIT para codigo e instaladores; los pesos base se rigen por la licencia de sus modelos de origen |
| Formato de pesos | GGUF (texto + mmproj para vision) |

## Arquitectura y entrenamiento

No hay entrenamiento propio documentado. La model card describe un pipeline de post-entrenamiento y control de calidad sobre modelos base ajenos: ajuste ORPO combinado con una gramatica GBNF para eliminar la fuga de caracteres chinos en respuestas tailandesas (medida como 0 caracteres chinos en mas de 550 prompts de prueba), y una capa de "Han Fix" con verificaciones de refusal (53 casos sin respuestas inseguras ni inciertas) y de modo think (0 fugas en 16 pruebas). El sistema se distribuye con Ollama como motor de inferencia y Open WebUI como interfaz.

La innovacion tecnica destacable es de infraestructura, no de modelado: "Stream Resume" (gateway rc3) reconecta el streaming hasta tres veces para evitar cortes a mitad de frase, con una tasa de corte medida de 0/272 frente al 13,97 % de la v2.1.6. Tambien incluye una configuracion de sampling fijada y validada ("GOD CONFIG v9.1": temperature 0.6, top_p 0.95, top_k 20, repeat_penalty 1.0, presence_penalty 0.0, num_ctx 8192, num_predict 4096, think desactivado por defecto) y busqueda web opcional via SearXNG, desactivada por defecto desde v2.1.8.

## Capacidades

- Generacion de texto y conversacion multi-turno en tailandes e ingles.
- Vision: lectura de imagenes, graficos, charts, recibos y capturas de pantalla (componente mmproj de 518 MB en Pro).
- Modo de razonamiento previo a la respuesta (thinking mode), desactivable.
- Busqueda web mediante SearXNG, opcional y desactivada por defecto.
- Control de fuga de caracteres chinos en respuestas tailandesas mediante gramatica GBNF.
- Traduccion y respuesta en chino y japones cuando el usuario lo solicita explicitamente.
- Reanudacion de streaming para evitar respuestas truncadas.
- Ejecucion 100 % offline tras la instalacion, con datos que no salen del equipo.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes multi-paso.

## Casos de uso

- Asistencia conversacional en tailandes para usuarios no tecnicos: la distribucion incluye instalador de un clic para Windows, macOS y Linux y una interfaz web local, lo que permite desplegarla en equipos de oficina sin conocimientos de ML.
- Procesamiento de documentos y recibos: con vision puede extraer datos de facturas, tickets y capturas, y el modo offline evita enviar informacion financiera a servicios externos.
- Analisis de graficos e imagenes tecnicas: la variante Pro, con 27B y vision, puede describir charts y capturas en entornos donde no se permite subir imagenes a la nube.
- Atencion al cliente en tailandes con contexto largo: el contexto configurable hasta 32768 tokens en Pro permite mantener conversaciones extensas sin perder el hilo, con la reanudacion de streaming evitando respuestas cortadas.
- Entornos con requisitos estrictos de privacidad (sanidad, legal, sector publico): todo el procesamiento ocurre en 127.0.0.1 y la busqueda web esta desactivada por defecto, lo que reduce la superficie de fuga de datos.
- Despliegue en hardware modesto: la variante Light de 4B en Q4_K_M (~3,4 GB) funciona en CPU con 8 GB de RAM, util para portatiles sin GPU dedicada.
- Traduccion tailandes-ingles y apoyo a la localizacion: el modelo esta ajustado para producir tailandes limpio sin contaminacion de caracteres chinos, un problema frecuente en modelos multilingues genericos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas publicadas son pruebas internas de control de calidad:

| Prueba | Resultado declarado |
|---|---|
| Fuga de caracteres chinos (Han leak) | 0 caracteres en mas de 550 prompts (500 via API + 50 en navegador) |
| Fuga en modo think | 0 en 10 pruebas de think + 6 repeticiones en vivo |
| Casos de rechazo de peticiones peligrosas | 53 casos, 0 UNSAFE, 0 UNCERTAIN |
| Matriz de pruebas T01-T20 | Todas superadas en Windows, Linux y macOS |
| Corte de streaming a mitad de palabra | 0/272 (frente al 13,97 % en v2.1.6) |

Estos datos son autoinformados por el autor y no equivalen a evaluaciones independientes de capacidad del modelo.

## Requisitos de hardware

- Variante Light (4B, Q4_K_M, ~3,4 GB): CPU con 8 GB o mas de RAM; no requiere GPU.
- Variante Pro (27B, Q4_K_M, ~17 GB incluyendo mmproj de 518 MB): VRAM recomendada de 12 GB o mas, o Apple Silicon con 32 GB o mas de memoria unificada.
- El autor menciona un entorno de entrenamiento y control de calidad con 512 GB de RAM, 6 GPU y memoria unificada de Apple, pero no especifica modelos de GPU.
- Cabe en GPU de consumo: la variante Light en cualquier equipo con 8 GB de RAM; la Pro requiere tarjetas con 12-16 GB de VRAM (gama RTX 4080/4090 o superior) o Mac con memoria unificada amplia. No se detallan modelos concretos de A100/H100.
- Despliegue: Ollama (`ollama pull siamcafe/bom-ai:light-v2.1.9` o `pro-v2.1.9`), instaladores de un clic para Windows, Linux y macOS, e interfaz Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOM AI Light v2.1.9 | 4B | 8192 (hasta 16384) | Si | MIT (codigo); pesos segun base | Ollama, instaladores |
| BOM AI Pro v2.1.9 | 27B | 8192 (hasta 32768) | Si | MIT (codigo); pesos segun base | Ollama, instaladores |
| Qwen3.5-4B (base de Light) | 4B | No disponible en esta ficha | No disponible | Licencia del autor original | Hugging Face |
| Qwen3.8 / 709-L 27B DavidAU (base de Pro) | 27B | No disponible en esta ficha | No disponible | Licencia del autor original | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas como Typhoon, SEA-LION u otros modelos especializados en tailandes; la informacion proporcionada no incluye benchmarks cruzados.

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene 0 GB y 0 descargas: los pesos reales se distribuyen por Ollama y los instaladores de GitHub, no por este repo. Verificar la procedencia antes de desplegar.
- Las metricas de calidad (0 fugas de chino, 0/272 cortes de streaming, 53 casos de refusal) son autoinformadas por el autor y no han sido verificadas de forma independiente.
- No hay benchmarks estandar publicados, por lo que no es posible situar el modelo frente a alternativas en razonamiento, codigo o matematicas.
- El contexto por defecto es de 8192 tokens; subirlo a 16384 o 32768 aumenta el consumo de memoria y puede degradar el rendimiento en equipos ajustados.
- La licencia MIT cubre el codigo y los instaladores, pero los pesos base dependen de la licencia de Qwen3.5 y Qwen3.8; es necesario revisar esas condiciones para uso comercial.
- El ajuste esta orientado al tailandes: el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- La busqueda web esta desactivada por defecto; si se activa, deja de cumplirse la promesa de que los datos no salen del equipo.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de fidelidad factual.
- El proyecto depende de un unico autor y de un ritmo de versiones muy rapido (v2.1.6 a v2.1.9 en semanas), lo que implica riesgo de mantenimiento y de regresiones.

## Enlaces

- Hugging Face: https://huggingface.co/siamcafe/bomai
- Sitio web: https://bomai.app
- Descargas: https://bomai.app/download
- GitHub: https://github.com/siamcafe/bomai
- Release v2.1.9: https://github.com/siamcafe/bomai/releases/tag/v2.1.9
- Ollama Light: `siamcafe/bom-ai:light-v2.1.9`
- Ollama Pro: `siamcafe/bom-ai:pro-v2.1.9`
