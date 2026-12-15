# UsefulHands/translang-models

## Resumen

TransLang models es una coleccion de modelos de traduccion automatica neuronal (NMT) empaquetados por UsefulHands para la extension de navegador TransLang, que ofrece traduccion offline en navegadores sin traductor nativo (Edge, Brave, Opera, Firefox). Los modelos no son de desarrollo propio: son copias sin modificar de los modelos de Firefox Translations de Mozilla, ejecutados mediante el motor Bergamot (basado en Marian NMT).

La coleccion cubre 34 pares de idiomas en ambos sentidos (68 direcciones), siempre con el ingles como pivote: en-tr, en-de, en-fr, en-es, en-pt, en-ru, en-ja, en-ko, en-zh, en-ar, en-hi, en-vi, en-pl, en-uk, entre otros. El repositorio ocupa 2,3 GB e incluye versiones de modelo por direccion (v1.0 a v2.3), lo que permite seleccionar la variante mas reciente de cada par.

Su relevancia radica en que ofrece traduccion neuronal de calidad en el navegador, sin conexion a servidores externos y con verificacion de integridad SHA-256 de cada archivo, lo que lo hace adecuado para escenarios de privacidad estricta y despliegue en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, motor Bergamot) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos int8 para ejecucion en navegador segun el ecosistema Bergamot) |
| Idiomas soportados | 34 idiomas en pares bidireccionales con el ingles (68 direcciones): tr, de, fr, es, pt, ru, ja, it, id, ko, ar, hi, vi, fa, pl, th, ro, el, uk, be, nl, cs, sv, hu, he, ur, bn, da, fi, zh, nb, bg, sk, hr |
| Licencia | MPL-2.0 |
| Formato de pesos | no disponible (formato nativo de Bergamot/Marian) |

## Arquitectura y entrenamiento

Cada direccion de traduccion es un modelo neuronal independiente de tipo transformer encoder-decoder, derivado de la familia Marian NMT y ejecutado por el motor Bergamot, disenado especificamente para inferencia en navegador con requisitos de memoria reducidos. No se trata de un modelo multilingue unico, sino de un conjunto de modelos por par de idiomas, cada uno con su propia version (por ejemplo, en-de v2.1, en-ja v2.3, en-ar v2.2).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los modelos son copias sin modificar de los publicados por Mozilla en su registro de modelos de Firefox Translations, por lo que el entrenamiento y las innovaciones tecnicas corresponden al proyecto Firefox Translations. La extension TransLang verifica el hash SHA-256 de cada archivo antes de su uso.

## Capacidades

- Traduccion automatica neuronal bidireccional entre el ingles y 34 idiomas, con 68 direcciones disponibles.
- Ejecucion completamente offline en el navegador mediante el motor Bergamot.
- Verificacion de integridad de los pesos mediante SHA-256 antes de la carga.
- Soporte de pares con alfabetos no latinos: arabe, hindi, urdu, bengali, tailandes, hebreo, griego, ruso, ucraniano, bielorruso, japones, coreano y chino.
- No incluye generacion de texto abierta, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Traduccion de paginas web en el navegador: la extension TransLang carga el modelo del par de idiomas correspondiente y traduce el contenido de la pagina localmente, sin enviar texto a servidores externos, lo que preserva la privacidad del usuario.
- Navegacion en entornos sin conectividad o con red restringida: al ejecutarse offline, los modelos permiten traducir contenido en equipos air-gapped o con conexiones intermitentes.
- Extensiones y aplicaciones de navegador para Firefox, Edge, Brave y Opera: cualquier extension que necesite traduccion integrada puede reutilizar estos modelos con el motor Bergamot en lugar de depender de APIs en la nube.
- Traduccion de documentos y correos en cliente: integracion en herramientas de escritorio basadas en Bergamot para traducir texto sensible sin salida de datos.
- Procesamiento de contenido multilingue en lotes pequenos: los 68 pares permiten normalizar contenido de 34 idiomas al ingles y viceversa en pipelines locales.
- Cumplimiento normativo y proteccion de datos: al no requerir transmision de texto a terceros, encaja en escenarios con requisitos de soberania de datos o RGPD estrictos.
- Traduccion de interfaces y contenido de usuario en aplicaciones web: el reducido consumo de memoria de Bergamot facilita la ejecucion en dispositivos de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 2,3 GB, pero cada direccion se carga por separado, por lo que el consumo por modelo es una fraccion de ese total.
- GPU recomendadas: no aplica; el motor Bergamot esta disenado para ejecucion en CPU dentro del navegador.
- Cabe en consumer GPU: si, aunque el caso de uso previsto es CPU en cliente.
- Opciones de despliegue: motor Bergamot (integrado en Firefox Translations y en la extension TransLang); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TransLang models (UsefulHands) | no disponible | no disponible | NMT por pares, offline en navegador (Bergamot) | MPL-2.0 | Hugging Face, 68 direcciones |
| Firefox Translations (Mozilla) | no disponible | no disponible | NMT por pares, offline en navegador (Bergamot) | MPL-2.0 | Registro de modelos de Mozilla |
| Marian NMT (Helsinki-NLP) | variable por modelo | no disponible | NMT encoder-decoder | variable (MIT/Apache en muchos modelos) | Hugging Face |
| NLLB-200 (Meta) | hasta 54,5B (MoE) | no disponible | NMT multilingue unico | CC-BY-NC 4.0 | Hugging Face |

TransLang models es esencialmente una redistribucion de Firefox Translations con verificacion de hash; frente a Marian NMT y NLLB-200, su ventaja es la ejecucion offline en navegador con huella reducida, a costa de no ser un modelo multilingue unico y de no publicar parametros ni contexto.

## Limitaciones y advertencias

- No es un modelo de desarrollo propio: son copias sin modificar de Firefox Translations de Mozilla; las limitaciones de calidad y cobertura son las de esos modelos.
- Solo traduce entre el ingles y cada idioma; no hay traduccion directa entre dos idiomas no ingleses sin pasar por el ingles como pivote.
- No se dispone de datos sobre parametros, longitud de contexto ni cuantizacion, lo que dificulta estimar requisitos y rendimiento.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos NMT, especialmente en frases largas, terminologia especializada y idiomas de bajos recursos.
- La licencia MPL-2.0 permite uso comercial, pero exige cumplir sus obligaciones de copyleft a nivel de archivo y de distribucion del codigo fuente modificado.
- No se han publicado benchmarks que permitan comparar su calidad con alternativas.
- La extension verifica SHA-256, pero el usuario debe confiar en la integridad del repositorio de origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UsefulHands/translang-models
- Politica de privacidad de TransLang: https://usefulhands.github.io/translang-privacy/
- Motor Bergamot: https://github.com/browsermt/bergamot-translator
- Registro de modelos de Firefox Translations (Mozilla): https://firefox.settings.services.mozilla.com (coleccion `translations-models`)
