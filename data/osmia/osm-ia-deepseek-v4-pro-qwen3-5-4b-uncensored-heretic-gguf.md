# OSMIA/OSM-IA-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

OSM-IA-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es una recarga (re-upload) de una cuantizacion GGUF realizada por mradermacher sobre el modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic. El autor de esta ficha en el Hub es OSMIA, que redistribuye los ficheros estaticos generados por mradermacher sin modificaciones (segun la propia model card, es una "reupload" del repositorio original de cuantizaciones).

El modelo base es una destilacion de 4.326.350.848 parametros (~4,3 B) etiquetada como "Qwen3.5" y "DeepSeek-V4-Pro", con ajuste fino supervisado (SFT) orientado a razonamiento, matematicas y STEM, y sometida a un proceso de "abliteration" o "decensoring" (etiquetas heretic, uncensored, decensored, abliterated) que elimina o reduce las capas de rechazo del modelo original. Soporta seis idiomas (ingles, chino, coreano, japones, espanol y ruso) y se distribuye bajo licencia Apache 2.0.

Su relevancia practica es la de un modelo pequeno (4 B) con modo de razonamiento y pesos GGUF listos para ejecucion local en hardware de consumo, lo que permite desplegarlo en portatiles y estaciones con GPU de gama media sin infraestructura de servidor. La ausencia de filtros de seguridad lo hace atractivo para investigacion sobre alineacion, red-teaming y generacion de contenido sin restricciones, pero tambien incrementa el riesgo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta qwen3_5; detalles internos no disponibles) |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; variantes i1 (imatrix) en repositorio separado; mmproj Q8_0 y f16 para multimodal |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del Hub: se trata de un transformer denso de ~4,3 B parametros asociado a la familia Qwen3.5 y entrenado mediante destilacion desde un modelo mayor etiquetado como "DeepSeek-V4-Pro". Las etiquetas indican un pipeline de ajuste fino supervisado (SFT) con enfasis en razonamiento, matematicas y STEM, ademas de un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) que da lugar a las variantes "heretic/uncensored/decensored".

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La etiqueta "mtp" (multi-token prediction) aparece en los tags, pero no se documenta su implementacion. Los ficheros mmproj incluidos sugieren soporte multimodal (vision), aunque la model card no describe el codificador visual ni sus capacidades.

## Capacidades

- Generacion de texto conversacional en seis idiomas (en, zh, ko, ja, es, ru).
- Razonamiento con modo "thinking" (etiquetas think en la salida, segun la etiqueta reasoning).
- Matematicas y tareas STEM, segun las etiquetas math y stem.
- Destilacion de un modelo mayor ("DeepSeek-V4-Pro") para tareas de razonamiento.
- Soporte multimodal aparente mediante los ficheros mmproj (Q8_0 y f16), aunque no se documenta en la model card.
- Comportamiento sin filtros de rechazo ("uncensored/abliterated"), orientado a contenido sin restricciones.
- Compatibilidad con text-generation-inference y transformers (tags del Hub).
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Investigacion sobre alineacion y red-teaming: el modelo permite estudiar el efecto de la abliteration comparando respuestas con y sin el proceso de eliminacion de rechazo, gracias a que existe la version base sin destilar y la version "heretic".
- Ejecucion local en portatiles: las cuantizaciones Q4_K_M (2,9 GB) y Q4_K_S (2,7 GB) caben en GPUs de consumo de 4-8 GB de VRAM, lo que permite prototipar asistentes conversacionales sin conexion.
- Generacion de codigo y matematicas en entornos educativos: las etiquetas math y stem y el modo de razonamiento lo hacen adecuado para tutoria automatica de ejercicios, siempre que se valide la salida.
- Traduccion y atencion multilingue: al cubrir en, zh, ko, ja, es y ru, puede usarse como base para traduccion asistida en esos seis idiomas, aunque sin garantia de calidad uniforme.
- Generacion de contenido sin restricciones para escritura creativa o ficcion: la variante uncensored evita rechazos en temas sensibles, util en guiones y narrativa adulta.
- Experimentacion multimodal: los ficheros mmproj permiten probar pipelines de vision-lenguaje en llama.cpp, aunque la falta de documentacion exige validacion previa.
- Destilacion y ajuste fino posterior: al ser Apache 2.0 y de 4 B, sirve como base para SFT propio en tareas especificas con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,1 GB (Q2_K), ~2,7 GB (Q4_K_S), ~2,9 GB (Q4_K_M), ~3,7 GB (Q6_K), ~4,7 GB (Q8_0), ~8,8 GB (f16), mas overhead de contexto y, si se usa vision, ~0,5-0,8 GB adicionales para mmproj.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM para cuantizaciones Q4-Q6 (RTX 3060, RTX 4060, RTX 4070); A100/H100 solo si se busca throughput alto o f16.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o superiores con Q4_K_S/Q4_K_M; en 8 GB con Q8_0 o f16.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (tag en el Hub), transformers con el modelo base en safetensors; tambien compatible con endpoints del Hub (endpoints_compatible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OSM-IA-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | 4,3 B | no disponible | Apache 2.0 | GGUF en Hub | Variante abliterated, 6 idiomas, multimodal via mmproj |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4,3 B | no disponible | Apache 2.0 | safetensors en Hub | Modelo base sin cuantizar del que deriva esta ficha |
| mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | 4,3 B | no disponible | Apache 2.0 | GGUF en Hub | Repositorio original de cuantizaciones; esta ficha es una reupload |
| mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF | 4,3 B | no disponible | Apache 2.0 | GGUF imatrix en Hub | Cuantizaciones ponderadas/imatrix, alternativa de mayor calidad por tamano |

No se dispone de datos de rendimiento comparativo con otros modelos de 4 B (por ejemplo, Qwen2.5-3B o Llama-3.2-3B) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta la arquitectura interna, el contexto maximo ni los datos de entrenamiento: cualquier evaluacion en produccion requiere pruebas propias.
- El proceso de abliteration elimina filtros de rechazo; el modelo puede generar contenido danino, ilegal o sesgado sin advertencia, lo que lo desaconseja para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion no cuantificado; los modelos pequenos de 4 B suelen tener mayor tasa de errores facticos que modelos mayores.
- La calidad multilingue no esta verificada; el espanol aparece en la lista de idiomas pero no hay evaluaciones publicadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cadena de cuantizaciones deben respetar tambien la licencia del modelo original de Qwen/DeepSeek, no detallada aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Los ficheros mmproj sugieren vision, pero no hay documentacion sobre el codificador visual ni sobre el formato de prompt multimodal.
- El tamano del repo (41,0 GB) incluye todas las cuantizaciones; descargar solo el fichero necesario para evitar consumo innecesario de disco.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA/OSM-IA-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Repositorio original de cuantizaciones: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Lista de descargas: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Discord de OSM IA: https://discord.gg/hKrYsatX9X
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
