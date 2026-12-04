# shalomlijo/bublr-translation-models

## Resumen

Bublr translation models es un repositorio espejo que recopila los modelos de traducción automática que Mozilla publica para Firefox Translations, empaquetados para su uso por parte de Bublr, un servicio que permite traducir publicaciones en el navegador del propio usuario. No se trata de un modelo entrenado por el autor del repositorio (shalomlijo), sino de una copia sin modificaciones de los artefactos oficiales de Mozilla, distribuida con el motor Bergamot para que navegadores sin traductor integrado puedan descargarlos y ejecutar la traducción en local.

Técnicamente, los modelos son redes neuronales de traducción de tipo Marian (transformer encoder-decoder) optimizadas para inferencia en el navegador mediante el motor bergamot-translator v0.6.0, compilado a WebAssembly. La cobertura es amplia: más de 50 idiomas, con pares que van y vienen del inglés y con el inglés como pivote para el resto de combinaciones. El repositorio ocupa 4,0 GB e incluye un `manifest.json` con los ficheros por par de idiomas, sus versiones y los hashes SHA-256 publicados por Mozilla.

Su relevancia radica en que permite la traducción completamente en el dispositivo, sin enviar texto a servidores externos, lo que tiene implicaciones directas de privacidad y latencia. La licencia MPL-2.0 facilita su reutilización e integración en productos derivados, siempre que se respeten las obligaciones de copyleft a nivel de fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) optimizado para Bergamot |
| Parametros totales | no disponible (varia por par de idiomas; no se publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los artefactos se distribuyen en el formato nativo de Bergamot; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | af, ar, az, be, bg, bn, bs, ca, cs, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, hu, id, is, it, ja, kn, ko, lt, lv, ml, mr, ms, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, ta, te, th, tl, tr, ug, uk, ur, vi, zh-Hans, zh-Hant |
| Licencia | MPL-2.0 |
| Formato de pesos | binarios del motor Bergamot (bergamot-translator v0.6.0, build WASM 3.x); organizados como `<pair>/<version>/<file>` segun `manifest.json` |

## Arquitectura y entrenamiento

Los modelos son de traducción neuronal basados en la arquitectura Marian, un transformer encoder-decoder diseñado originalmente para traducción automática y adoptado por el proyecto Bergamot para su ejecución eficiente en el navegador. La inferencia se realiza con bergamot-translator v0.6.0, compilado a WebAssembly, lo que permite ejecutar la traducción en el dispositivo del usuario sin depender de infraestructura de servidor.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición de los datasets, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Los modelos se entrenaron originalmente por Mozilla y el proyecto Bergamot (browser.mt), y este repositorio únicamente los redistribuye. La innovación técnica principal no está en el entrenamiento, sino en la optimización para inferencia en el navegador: modelos compactos, cuantización interna del motor y ejecución WASM. Los pares de idiomas van y vienen del inglés; el resto de combinaciones pivotan a través del inglés. Se incluyen variantes específicas para móviles (modelos más pequeños) cuando Mozilla las publica, con sus hashes SHA-256 correspondientes.

## Capacidades

- Traducción automática entre más de 50 idiomas, con el inglés como eje central y pivote para pares no ingleses.
- Ejecución completamente en el dispositivo mediante WebAssembly (bergamot-translator v0.6.0), sin envío de texto a servidores.
- Soporte de pares bidireccionales con el inglés (por ejemplo, `es-en`, `en-ja`) y traducción indirecta vía inglés para el resto.
- Variantes de modelo para escritorio y para móvil, con ficheros y hashes diferenciados en el `manifest.json`.
- Verificación de integridad mediante SHA-256 tal como los publica Mozilla.
- No incluye tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es exclusivamente un motor de traducción.

## Casos de uso

- Traducción de publicaciones en el navegador: Bublr descarga el modelo del par de idiomas necesario y traduce el contenido en el dispositivo del lector, preservando la privacidad del texto.
- Navegadores sin traductor integrado: al usar Bergamot vía WASM, cualquier navegador moderno puede ofrecer traducción local sin depender de APIs en la nube.
- Aplicaciones de lectura y RSS: integración del motor para traducir titulares y cuerpos de artículos antes de mostrarlos, con latencia baja y sin coste por token.
- Herramientas de accesibilidad y educación: traducción de materiales de estudio o documentación en local, útil en entornos con conectividad limitada o requisitos de confidencialidad.
- Despliegue en dispositivos móviles: uso de las variantes móviles más pequeñas publicadas por Mozilla para reducir consumo de memoria y almacenamiento.
- Archivado y espejo de artefactos: el `manifest.json` con versiones y hashes permite replicar los modelos de forma verificable, útil para organizaciones que necesitan disponibilidad garantizada de los artefactos de Mozilla.
- Investigación en traducción de bajo consumo: base para experimentos de traducción neuronal en el borde (edge) con modelos Marian compactos y motor WASM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al ser modelos Marian compactos ejecutados vía WASM, el requisito principal es memoria del navegador, no VRAM de GPU dedicada.
- No se dispone de cifras oficiales de VRAM ni de memoria por par de idiomas; el repositorio completo ocupa 4,0 GB, pero cada par se descarga por separado.
- No requiere GPU: la inferencia se realiza en CPU mediante WebAssembly en el navegador.
- Opciones de despliegue: bergamot-translator (v0.6.0, build WASM 3.x) integrado en el navegador; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Bublr translation models (este repo) | Marian / Bergamot | Más de 50, con inglés como pivote | MPL-2.0 | Navegador (WASM) | Espejo de los modelos de Firefox Translations |
| Modelos originales de Firefox Translations (Mozilla) | Marian / Bergamot | Mismo conjunto | MPL-2.0 | Navegador (WASM) | Fuente original; este repositorio es una copia |
| OPUS-MT (Helsinki-NLP) | Marian | Cientos de pares | Principalmente CC-BY 4.0 | Servidor (PyTorch, Transformers) | Mayor variedad de pares, no optimizado para navegador |
| NLLB-200 (Meta) | Transformer denso | 200 idiomas | CC-BY-NC 4.0 | Servidor (GPU) | Mayor cobertura, pero licencia no comercial y pesos mucho mayores |

## Limitaciones y advertencias

- Es un espejo, no un modelo propio: la calidad, los sesgos y las limitaciones dependen de los artefactos originales de Mozilla y del proyecto Bergamot.
- La traducción indirecta vía inglés puede degradar la calidad en pares que no incluyen el inglés.
- No se documentan sesgos específicos ni tasas de alucinación; como todo sistema de traducción neuronal, puede producir traducciones fluentes pero incorrectas en dominios especializados.
- La licencia MPL-2.0 impone obligaciones de copyleft a nivel de fichero: las modificaciones de los ficheros cubiertos deben publicarse bajo la misma licencia.
- El uso está orientado a inferencia en navegador con Bergamot; no se garantiza compatibilidad con otros runtimes.
- No hay información sobre longitud máxima de contexto ni sobre el comportamiento con textos muy largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Los hashes SHA-256 permiten verificar integridad, pero conviene comprobar que coinciden con los publicados por Mozilla antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shalomlijo/bublr-translation-models
- Bublr: https://bublr.life
- Proyecto Bergamot: https://browser.mt
- Colección Remote Settings de Mozilla (traducciones): https://firefox.settings.services.mozilla.com/v1/buckets/main/collections/translations-models/records
