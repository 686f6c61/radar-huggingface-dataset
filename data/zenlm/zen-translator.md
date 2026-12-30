# zenlm/zen-translator

## Resumen

Zen Translator es un conjunto de pesos experimentales para traduccion de voz (spoken translation) publicado por Zen LM, proyecto co-desarrollado por Hanzo AI (San Francisco) y Zoo Labs Foundation. El repositorio contiene los artefactos `flow.pt`, `hift.pt` y `llm.pt` junto con los ficheros de configuracion y tokenizador, y se distribuye bajo etiqueta de pipeline `translation` y licencia Apache 2.0.

La arquitectura declarada por el autor es "Zen Speech Translation", compuesta por un modulo flow basado en CosyVoice2, un vocoder HiFT y un modelo de lenguaje. El autor afirma soporte para mas de 100 pares de idiomas, aunque el campo `language` de la model card solo declara `en`. El repositorio ocupa 2,6 GB.

Conviene destacar su naturaleza experimental. La propia model card advierte que estos pesos son de traduccion de voz y que, para traduccion de texto, debe usarse el preset Translate de `zenlm/zen-pro`. El atractivo actual del modelo es su licencia permisiva (Apache 2.0) y la existencia de un endpoint compatible con la API de chat de Hanzo, que permite probarlo sin despliegue propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen Speech Translation (CosyVoice2 flow + HiFT + LLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `en` declarado en la model card; el autor afirma mas de 100 pares de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) + ficheros de configuracion y tokenizador |

## Arquitectura y entrenamiento

El modelo se presenta como un sistema de traduccion de voz con tres componentes: un modulo flow derivado de CosyVoice2, un vocoder neuronal HiFT y un LLM. Esta combinacion es la tipica de los pipelines de traduccion de voz extremo a extremo actuales, donde el modulo flow transforma representaciones acusticas, el vocoder sintetiza la forma de onda y el LLM aporta la parte textual.

No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). Tampoco se especifican los parametros de cada submodulo ni el contexto maximo.

## Capacidades

- Traduccion de voz (spoken translation) segun la model card; los pesos son de voz, no de traduccion de texto.
- Soporte declarado de mas de 100 pares de idiomas, aunque el campo de idioma solo lista `en`.
- Integracion con API compatible con chat completions (`api.hanzo.ai/v1/chat/completions`, modelo `zen-translator`).
- Pensado para ejecutarse con la libreria `transformers`.
- Soporte de tool calling, agentes, vision o modo thinking: no disponible.
- Multilingue en texto: no documentado; para texto se remite a `zenlm/zen-pro`.

## Casos de uso

- Traduccion de audio a audio en laboratorio: los pesos (`flow.pt`, `hift.pt`, `llm.pt`) permiten montar un pipeline funcional con CosyVoice2 y evaluar calidad de voz traducida antes de invertir en un sistema propio.
- Prototipado de subtitulado y locucion multilingue: usando el endpoint compatible con chat completions de Hanzo se puede probar el modelo sin infraestructura GPU propia (con credito inicial de 5 USD).
- Investigacion academica en traduccion de voz: la licencia Apache 2.0 permite publicar resultados sobre un checkpoint abierto, algo poco comun en esta categoria.
- Pruebas comparativas frente a soluciones propietarias (por ejemplo, APIs de traduccion de voz cerradas) bajo condiciones controladas.
- Integracion en demos internas de atencion al cliente que requieran cambio de idioma en audio, siempre con revisión humana por ser un modelo experimental.
- Benchmarking de pipelines CosyVoice2+HiFT para equipos que ya utilizan esa arquitectura y quieren reutilizar los pesos como punto de partida.

No se recomienda su uso directo en produccion sin validacion, dado el aviso explicito del autor de que son pesos experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 2,6 GB en disco para los pesos en `.pt` (no cuantizados).
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamaño de los artefactos, se requiere al menos una GPU con 8-16 GB para cargar el pipeline completo, cifra orientativa y no confirmada por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; probablemente factible en RTX 3090/4090 si el pipeline cabe en 24 GB, pero sin datos oficiales.
- Opciones de despliegue: `transformers` (libreria declarada); compatibilidad con vLLM, llama.cpp u Ollama no documentada, dado que los pesos son `.pt` y no GGUF/safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han aportado modelos comparables en la informacion disponible. Como referencia de categoria, los sistemas de traduccion de voz como SeamlessM4T (Meta) o los pipelines CosyVoice2 cubren la misma tarea, pero no hay datos para comparar parametros, contexto, rendimiento ni licencia de manera rigurosa en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenlm/zen-translator | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face + API Hanzo |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo marcado por el propio autor como experimental: no se recomienda su uso en produccion sin evalúacion previa.
- Solo contiene pesos de traduccion de voz; para traduccion de texto hay que usar `zenlm/zen-pro` (preset Translate).
- El campo `language` de la model card solo declara `en`, lo cual entra en tension con la afirmacion de mas de 100 pares de idiomas: conviene validar idiomas disponibles empiricamente.
- No se han publicado benchmarks ni evaluaciones de calidad (BLEU, COMET, MOS, etc.).
- Riesgo de alucinacion y errores de traduccion no cuantificado.
- No hay informacion sobre sesgos, seguridad o filtrado de contenido.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de evaluaciones hacen prudente una revision legal y tecnica antes de desplegar.
- Dependencia de una arquitectura concreta (CosyVoice2 flow + HiFT) que condiciona el entorno de ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen-translator
- Coleccion Zen Translator: https://huggingface.co/collections/zenlm/zen-translator-spoken-translation
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Documentacion Zen LM: https://docs.zenlm.io
- Blog Zen LM: https://blog.zenlm.io
- Papers Zen LM: https://papers.zenlm.io
- Consola API Hanzo: https://console.hanzo.ai
- Modelo complementario para texto: https://huggingface.co/zenlm/zen-pro
