# Tabahi/ZerZabar

## Resumen

ZerZabar es un conjunto de modelos de grafema a fonema (G2P, grapheme-to-phoneme) que convierten texto escrito en transcripcion fonetica IPA. Lo desarrolla Tabahi y se distribuye a traves de la libreria `zerzabar` (instalable con `pip install ZerZabar`), con pesos en formato PyTorch (`.pt`) de 1,3 GB en total para el repositorio.

El sistema cubre 253 idiomas mediante un Transformer de caracteres pequeno por grupo de escritura (abjad, brahmic, cjk, cirilico, japones, latin, tailandes-jemer, vietnamita y un modelo de respaldo), complementado con un lexico de pronunciacion embebido en cada archivo de pesos que se consulta antes de invocar la red neuronal. Es relevante para pipelines de sintesis de voz (TTS), reconocimiento de voz y herramientas linguisticas que necesitan transcripciones IPA consistentes en muchos idiomas con un unico paquete.

La licencia es GPL-3.0 tanto para el codigo como para los pesos, con la particularidad de que los lexicos incluidos conservan la licencia de sus fuentes originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de caracteres (un modelo pequeno por grupo de escritura) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos almacenados en float16 y ejecutados en float32 |
| Idiomas soportados | 253 idiomas organizados en 9 grupos de escritura (ver model card) |
| Licencia | GPL-3.0 (codigo y pesos); los lexicos conservan la licencia de sus fuentes |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La model card describe "one small character Transformer per language group and one for the languages of no group, 253 languages in all". Es decir, no hay un unico modelo multilingue sino una familia de modelos pequenos especializados por sistema de escritura: `abjad`, `brahmic`, `cjk`, `cyrillic`, `japanese`, `latin`, `other_alphabetic`, `thai_khmer`, `vietnamese` y `fallback`. Algunos grupos tienen variantes adicionales para idiomas concretos (arabe, ruso e ingles, por ejemplo).

Cada archivo de modelo incluye ademas el lexico de pronunciacion de su grupo, que se consulta antes que la red neuronal. La salida de `phonemize` indica por palabra si la transcripcion proviene del lexico (`lexicon`) o del modelo (`spelled`), y devuelve fonemas, marcas de acento y numero de palabra. Los pesos se guardan en float16 y se ejecutan en float32.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Si se menciona que se uso dato de entrenamiento solo-GPL (KaamelDict, persa), excluido de los lexicos distribuidos.

## Capacidades

- Conversion de grafema a fonema (G2P) con salida en IPA para 253 idiomas.
- Segmentacion en palabras y fonemas, con marcas de acento (`stress`) y numero de palabra (`word_num`).
- Consulta prioritaria de un lexico de pronunciacion embebido antes de la red neuronal.
- Manejo de tonos y diacriticos en idiomas como chino, vietnamita y tailandes (ejemplos en la model card).
- Cobertura de sistemas de escritura muy diversos: abjad, brahmic, CJK, cirilico, japones, latin, tailandes-jemer y otros alfabeticos.
- Modelo de respaldo (`fallback`) para idiomas sin grupo asignado y para "cualquier otro idioma aproximadamente".
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Sintesis de voz (TTS) multilingue: el modelo proporciona la transcripcion IPA que alimenta un sintetizador acustico; al cubrir 253 idiomas con un unico paquete se simplifica la construccion de voces en varios idiomas.
- Reconocimiento automatico del habla: se puede usar como referencia para alinear transcripciones o normalizar diccionarios de pronunciacion en pipelines de ASR.
- Generacion de diccionarios de pronunciacion: la salida por palabra con origen (`lexicon` o `spelled`) permite auditar que terminos ya estan en el lexico y cuales se generan por red.
- Ensayo de pronunciacion para aprendizaje de idiomas: la salida IPA con marcas de acento sirve para mostrar al estudiante la pronunciacion esperada de una frase.
- Normalizacion fonetica en investigacion linguistica: comparar realizaciones entre variantes (la model card incluye variantes como `es-419`, `pt-BR`, `fr-CA`, `vi-c` y `vi-s`).
- Procesamiento de texto para busqueda o comparacion fonetica: convertir nombres propios o terminos extranjeros a IPA para indexacion o coincidencia aproximada.
- Generacion de subtitulos o lectura asistida: alimentar sistemas de lectura en voz alta que requieren transcripcion fonetica previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 1,3 GB, pero la libreria descarga `manifest.json` y cada modelo por separado en el primer uso, por lo que el consumo en disco y en memoria depende del grupo de idiomas utilizado.
- Los modelos son "small character Transformer", por lo que se espera que quepan en GPU de consumo; no se especifica el tamano exacto de cada uno.
- No se proporcionan requisitos de VRAM, GPU recomendadas ni metricas de latencia o throughput.
- Opciones de despliegue: la libreria oficial `zerzabar` (`pip install ZerZabar`), que gestiona la descarga y ejecucion de los modelos PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato |
|---|---|---|---|---|
| ZerZabar | Transformer de caracteres por grupo + lexico | 253 | GPL-3.0 | PyTorch (`.pt`) |
| eSpeak NG | G2P basado en reglas | decenas | GPL-3.0 | codigo/reglas |
| Phonemizer (espeak/festival) | Envoltorio sobre motores G2P | decenas | GPL-3.0 (espeak) | libreria |
| ByT5-G2P (variantes) | Transformer de caracteres | variable | variable | PyTorch/safetensors |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada sobre ZerZabar y se incluyen solo como referencia de categoria; no hay benchmarks publicados que permitan comparar rendimiento.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial o la integracion en productos propietarios puede verse condicionado por las obligaciones de copyleft.
- Los lexicos embebidos conservan la licencia de sus fuentes (listadas en `DICT_LICENSES.tsv` y `NOTICE.md`); algunas fuentes con licencia no comercial o sin redistribucion fueron excluidas, pero conviene revisar caso por caso.
- El modelo de respaldo cubre "cualquier otro idioma aproximadamente", por lo que la precision en idiomas sin grupo dedicado puede ser menor.
- No se han publicado benchmarks ni evaluaciones de error fonetico, por lo que no hay garantia cuantitativa de precision.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto (el modelo opera a nivel de palabra, no de documento largo).
- La fecha de creacion del repositorio indicada en Hugging Face (2026-12-17) y el bajo numero de descargas (62) sugieren un proyecto reciente y poco validado por la comunidad.
- No hay informacion sobre el pipeline de Hugging Face ni sobre idiomas declarados en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Tabahi/ZerZabar
- Repositorio GitHub: https://github.com/tabahi/zerzabar
- Instalacion: `pip install ZerZabar`
