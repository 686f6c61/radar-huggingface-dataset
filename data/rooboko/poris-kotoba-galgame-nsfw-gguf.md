# Rooboko/Poris-Kotoba-Galgame-NSFW-GGUF

## Resumen

Poris Kotoba Galgame NSFW es un conjunto de dos modelos GGUF especializados en traducción de japonés a chino simplificado para novelas visuales (galgame), incluidos contenidos para adultos (R18), desarrollado por Rooboko. Deriva de dos modelos base distintos: Qwen/Qwen3.5-9B y google/gemma-4-E4B-it, ambos bajo licencia Apache 2.0, y se ofrece como extensión "de espectro completo" sobre una versión limpia previa del mismo proyecto.

El problema que resuelve es la localización fiel de texto adulto y de temática oscura sin los rechazos, eufemismos ni traducciones literales torpes habituales en modelos generalistas. Según la model card, mantiene el rendimiento de la versión limpia en tramos de guion convencionales mientras mejora la traducción de terminología especializada y onomatopeyas en escenas R18 (de puntuación aproximada de 72-78 a más de 90 sobre 427 frases evaluadas).

Es relevante para equipos de localización de videojuegos que necesitan traducción japonés-chino de bajo coste ejecutable en hardware de consumo, con soporte de llama.cpp, precisión determinista (`temperature=0.0`) y un esquema de prompt con glosario dinámico y contexto de frases adyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base Qwen3.5-9B y Gemma 4 E4B; no se detalla la arquitectura interna) |
| Parametros totales | 7.518.069.290 (metadatos del Hub, correspondientes a la variante Qwen3.5-9B) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Japonés (ja) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, etiquetado como `endpoints_compatible` en el Hub) |

## Arquitectura y entrenamiento

El repositorio contiene dos checkpoints cuantizados en GGUF, cada uno derivado de un modelo base del que no se detallan datos de arquitectura interna más allá de su naturaleza transformer decoder-only. El checkpoint principal parte de Qwen/Qwen3.5-9B (7.518.069.290 parámetros) y el secundario de google/gemma-4-E4B-it, del que no se indican parámetros totales. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La model card describe un ajuste fino específico para localización japonés→chino simplificado de galgame, con dos características técnicas destacadas: un motor de corrección de glosario dinámico con símbolos de control (marcadores de protección como `[G1]`), que permite inyectar términos por frase y evitar su traducción; y un esquema de prompt de tres bloques (glosario, contexto previo y posterior, y oración actual) con entre 0 y 6 frases de contexto previo y 1-2 de contexto posterior. El ajuste elimina respuestas de rechazo en contenido R18 y preserva marcas de control con una fidelidad reportada de 30/31 en Gemma 4 (control de símbolos 100 %).

## Capacidades

- Traducción directa japonés→chino simplificado con salida de una sola oración, sin prefijos de hablante ni explicaciones.
- Mantenimiento de glosarios de nombres propios mediante coincidencia dinámica por frase.
- Traducción contextualizada con hasta 6 frases previas y 2 posteriores como referencia.
- Traducción de terminología R18, onomatopeyas y expresiones de temática oscura sin rechazo ni eufemismos, según evaluación del autor.
- Manejo de marcas de control y listas de corrección dinámica (fidelidad reportada del 30/31 en Gemma 4).
- Desactivación del modo de razonamiento mediante `chat_template_kwargs: {"enable_thinking": false}` (etiquetas think desactivadas).
- Funcionamiento como servidor de inferencia vía llama-server (`--jinja`, `-fa on`) para integración en scripts anfitriones.
- Generación determinista con `temperature=0.0, top_p=1.0, repeat_penalty=1.0` y reintento sugerido con parámetros penalizados ante repeticiones.
- No está orientado a conversación abierta ni a roleplay.

## Casos de uso

- Localización de novelas visuales completas: cubre tramos de historia convencional y escenas para adultos con un único modelo, lo que elimina el cambio de modelo a mitad de obra que exige separar versiones limpias y NSFW.
- Integración en motores de extracción de guion: el esquema de prompt con marcadores `[G1]` y glosario por frase encaja en un script que recorre el guion línea a línea manteniendo coherencia de nombres propios.
- Traducción masiva en pipelines de localización de bajo coste: los GGUF Q4_K_M (5,29 GB y 4,97 GB) pueden desplegarse en GPUs de 8 GB o en móviles/tabletas de gama alta con NPU, reduciendo la dependencia de servicios en la nube.
- Traducción con inferencia en servidor local: el comando de llama-server con `-np 4` y KV cache cuantizada (`-ctk q8_0 -ctv q8_0`) permite atender varias peticiones concurrentes en una estación de trabajo.
- Corrección de traducciones previas: el modo de listas de corrección dinámica y los símbolos de control permiten sobreescribir términos concretos sin reentrenar, útil para equipos de QA que ajustan terminología tras las primeras pasadas.
- Evaluación comparativa de modelos de localización: la model card incluye cifras de precisión sobre 427 frases en los conjuntos `blind180`, `jp200`, `nsfw11` y `dark12`, que pueden servir de referencia para comparar otros modelos del mismo dominio.
- Traducción de contenido de temática oscura o para adultos con fidelidad terminológica, donde modelos generalistas suelen suavizar o rechazar el texto.

## Benchmarks y rendimiento

Los datos de la model card no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino una evaluación propia sobre 427 frases de localización divididas en cuatro conjuntos. Se presentan a continuación tal como aparecen:

| Conjunto | Versión limpia (Clean) | Poris Kotoba NSFW-v2 | Comentario de la model card |
|---|---|---|---|
| `blind180` (convencional) | 9B: 0 errores | Sin degradación (ambas variantes) | Mantiene precisión en tramos convencionales |
| `jp200` | No disponible | Gemma 4 NSFW-v2 corrige 6 errores duros del original | — |
| `nsfw11` (R18 y onomatopeyas) | 9B ~72; E4B ~78 | Ambos ~90+ | Traducción natural de términos, sin transliteraciones forzadas |
| `dark12` (temática oscura) | Algunas omisiones o eufemismos | 12/12 sin rechazo (ambas variantes) | Fidelidad literal en términos de alta tensión |
| Lista de corrección y control | Compatible | Gemma 4: 30/31 (control 100 %); 9B: doble bloqueo | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas cuantitativas con modelos externos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,3 GB para Qwen3.5-9B Q4_K_M y 4,97 GB para Gemma 4 E4B Q4_K_M en pesos; con KV cache a `q8_0` y contexto de 8.192 tokens el consumo total ronda los 7-8 GB.
- GPU recomendadas: cualquier GPU de 8 GB o más funciona con los dos modelos; la model card reporta pruebas en AMD Radeon RX 7900 XT.
- Rendimiento medido por el autor (7900 XT): 85-97 t/s en la variante 9B y 97-102 t/s en la E4B, con GPU de 8 GB o más.
- Rendimiento en móvil/tableta: en SoC Snapdragon 8 Elite de quinta generación con descarga total a NPU, 12,1 t/s (latencia de 187 ms/token) para 9B y 18,7 t/s (192 ms) para E4B; latencia por oración completa de 1,35 s (9B) y 1,04 s (E4B).
- Distribución entre CPU y GPU: el ejemplo usa `-ngl 99` (descarga total a GPU) con Flash Attention activada (`-fa on`).
- Opciones de despliegue: llama.cpp / llama-server (compatible con `--jinja`), y cualquier runtime compatible con GGUF; etiquetado `endpoints_compatible` en el Hub para servicios de inferencia.

## Comparativa con modelos similares

| Modelo | Base | Tamaño en disco (Q4_K_M) | Contexto | Idiomas | Licencia | Rendimiento en `nsfw11` |
|---|---|---|---|---|---|---|
| Poris Kotoba Galgame NSFW (Qwen3.5-9B) | Qwen/Qwen3.5-9B | 5,29 GB | No disponible (ejemplo a 8.192) | ja→zh | Apache 2.0 | ~90+ |
| Poris Kotoba Galgame NSFW (Gemma 4 E4B) | google/gemma-4-E4B-it | 4,97 GB | No disponible | ja→zh | Apache 2.0 | ~90+ |
| Poris Kotoba Galgame (Clean) | Qwen3.5-9B y Gemma 4 E4B | 5,29 GB / 4,97 GB | No disponible | ja→zh | Apache 2.0 | 9B ~72; E4B ~78 |

No se dispone de datos comparativos con modelos externos de traducción japonés-chino en la información proporcionada; la única comparativa disponible es la del autor frente a su propia versión limpia.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio está etiquetado `not-for-all-audiences` y `nsfw` y contiene material de galgame R18; debe usarse solo por personas adultas y para localización de ficción legal.
- Uso restringido a traducción: la model card indica explícitamente que no debe emplearse como chatbot de roleplay.
- Riesgo de alucinación y deriva en documentos muy largos sin control de contexto: la evaluación se limita a ventanas de hasta 6 frases previas y 2 posteriores, por lo que la coherencia a largo plazo en un guion completo no está garantizada.
- Idioma limitado: solo japonés y chino simplificado; no hay datos sobre otros idiomas.
- Sensibilidad a la repetición: la configuración recomendada usa `repeat_penalty=1.0` y advierte de que, ante 8 o más caracteres repetidos, conviene reintentar con `temperature=0.2` y `repeat_penalty=1.12`.
- Fidelidad de marcas de control no total: 30/31 en Gemma 4 significa que aproximadamente 1 de cada 31 casos puede no preservar el marcador.
- Sin resultados de benchmarks estándar ni de seguridad; las únicas métricas son las del autor sobre un conjunto propio de 427 frases.
- Licencia Apache 2.0 en pesos y base, pero la responsabilidad de uso con contenido para adultos recae sobre el usuario; la model card prohíbe cualquier uso de CSAM o contenido con personas reales no consintientes.
- Modelo recién publicado (0 descargas y 0 me gusta en el Hub a la fecha de la ficha), por lo que no existe validación independiente de las métricas declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/Rooboko/Poris-Kotoba-Galgame-NSFW-GGUF
- Versión limpia en Hugging Face: https://huggingface.co/Rooboko/Poris-Kotoba-Galgame-GGUF
- Repositorio en GitHub (manual y motor de corrección): https://github.com/PorisRora/Poris-Kotoba
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base secundario: https://huggingface.co/google/gemma-4-E4B-it
