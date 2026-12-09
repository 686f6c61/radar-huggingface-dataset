# rjwittams/firefox-translations-models

## Resumen

Firefox Translations models es una copia sin modificaciones de 26 modelos de traducción automática neuronal publicados por Mozilla para su función Firefox Translations. Cubren las direcciones entre inglés y trece idiomas: árabe, alemán, griego, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino. Cada par tiene su propio modelo, de modo que el repositorio contiene los 26 artefactos que habilitan la traducción bidireccional con el inglés.

Técnicamente son modelos Marian, la arquitectura de traducción neuronal secuencia a secuencia desarrollada por Microsoft Research y adoptada por el ecosistema Bergamot, el runtime de traducción en el navegador que Mozilla integra en Firefox. Están entrenados y empaquetados para ejecutarse localmente en el cliente, sin enviar texto a servidores externos, lo que los hace adecuados para traducción privada en el navegador y en aplicaciones web.

El repositorio no es trabajo original del autor de la copia (rjwittams): es un espejo creado para el proyecto Earshot, una página de transcripción en el navegador, porque el almacenamiento de modelos de Mozilla solo responde a peticiones procedentes de dominios de Mozilla y de localhost. La relevancia de esta ficha es documentar una vía práctica de acceso a los modelos de traducción de Firefox para proyectos de terceros, con licencia MPL 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer seq2seq de traducción neuronal) |
| Parametros totales | no disponible (modelos compactos por par de idiomas; el repo completo ocupa 0,8 GB para 26 modelos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos empaquetados para el runtime Bergamot; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (pares con inglés, 26 direcciones) |
| Licencia | MPL 2.0 |
| Formato de pesos | no disponible (artefactos del registro de Mozilla para Bergamot; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Los modelos emplean la arquitectura Marian, un transformer encoder-decoder orientado a traducción automática neuronal. Es la misma familia que utiliza el proyecto Bergamot (browsermt), un fork optimizado de Marian para inferencia de baja latencia en el navegador mediante compilación a WebAssembly. Cada dirección de traducción es un modelo independiente, entrenado específicamente para ese par de idiomas, lo que explica que el repositorio contenga 26 artefactos en lugar de un único modelo multilingüe.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de decodificación en la documentación proporcionada. La model card indica únicamente que son los modelos publicados por Mozilla en su registro (`models.json`), que se copiaron conservando las rutas originales y que cada fichero se verificó contra el hash del registro en el momento de la copia.

## Capacidades

- Traducción automática neuronal bidireccional entre inglés y trece idiomas (26 direcciones).
- Ejecución local en el navegador mediante el runtime Bergamot, sin dependencia de servidores externos.
- Traducción de texto de entrada en la dirección concreta para la que está entrenado cada modelo.
- Idiomas cubiertos: árabe, alemán, griego, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traducción privada en el navegador: integración de los modelos con Bergamot para traducir páginas o texto sin enviar contenido a servidores, aprovechando que la inferencia ocurre en el cliente.
- Transcripción y subtitulado multilingüe: el caso original de Earshot, donde la transcripción en el navegador se traduce a otro idioma para ofrecer subtítulos localizados.
- Extensiones de navegador: cualquier extensión que necesite traducción local puede alojar estos modelos y cargarlos desde este repositorio, evitando la restricción de origen del almacenamiento de Mozilla.
- Aplicaciones web de bajo coste: al ejecutarse en el cliente, se elimina el coste de servidor de GPU para traducción, adecuado para proyectos con presupuesto limitado.
- Procesamiento de documentos confidenciales: traducción de textos sensibles sin salir del dispositivo del usuario, útil en entornos con requisitos de privacidad.
- Prototipado de pipelines de traducción: servir como referencia o línea base para comparar con modelos de traducción de mayor tamaño en tareas de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al ser modelos compactos ejecutados mediante Bergamot en WebAssembly, están pensados para correr en el navegador del usuario, sin GPU dedicada.
- VRAM estimada para inferencia: no disponible; el consumo es de CPU y memoria del navegador, no de VRAM.
- GPU recomendadas: no aplica para el caso de uso previsto (inferencia en cliente).
- Cabe en hardware consumer: sí, por diseño; el repo completo ocupa 0,8 GB para los 26 modelos, de modo que cada modelo individual es de tamaño reducido.
- Opciones de despliegue: runtime Bergamot (browsermt/bergamot-translator); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Firefox Translations models (esta ficha) | no disponible (compactos) | no disponible | MPL 2.0 | Traducción en navegador con Bergamot |
| Marian NMT (Helsinki-NLP) | variable por par | no disponible | varía (a menudo CC-BY) | Traducción seq2seq, amplia cobertura de pares |
| NLLB-200 (Meta) | hasta 54B | 512 tokens | CC-BY-NC | Traducción multilingüe masiva, 200 idiomas |
| M2M-100 (Meta) | 418M / 1,2B | 1024 tokens | MIT | Traducción multilingüe directa entre pares |

La comparación con NLLB-200 y M2M-100 es orientativa: estos últimos son modelos multilingües de gran tamaño pensados para servidor, mientras que los modelos de Firefox están optimizados para latencia y tamaño en el cliente. No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una copia de modelos de Mozilla, no trabajo original; los derechos y la licencia MPL 2.0 corresponden a Mozilla.
- Cada modelo cubre una única dirección con el inglés; no hay traducción directa entre dos idiomas no ingleses sin pasar por el inglés.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto; al ser modelos de traducción, el riesgo principal es la calidad de traducción en dominios especializados.
- La licencia MPL 2.0 permite uso comercial, pero conviene revisar las obligaciones de compartición de modificaciones sobre los ficheros cubiertos.
- El acceso a los modelos originales de Mozilla está restringido por origen; esta copia existe precisamente para sortear esa restricción, lo que implica una dependencia de un espejo de terceros.
- No se documentan formatos de pesos estándar (safetensors, GGUF), lo que limita su uso fuera del runtime Bergamot.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rjwittams/firefox-translations-models
- Proyecto Firefox Translations de Mozilla: https://github.com/mozilla/translations
- Runtime Bergamot: https://github.com/browsermt/bergamot-translator
- Demo Earshot: https://huggingface.co/spaces/rjwittams/earshot
- Registro de modelos de Mozilla: https://storage.googleapis.com/moz-fx-translations-data--303e-prod-translations-data/db/models.json
