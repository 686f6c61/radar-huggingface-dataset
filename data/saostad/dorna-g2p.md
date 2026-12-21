# saostad/dorna-g2p

## Resumen

Dorna G2P 1 es un clasificador de homógrafos para persa (farsi) desarrollado por el usuario saostad, pensado como componente del proyecto Smart Voices (síntesis de voz). Su función concreta es desambiguar la lectura de 286 grafías ambiguas del persa eligiendo los fonemas correctos según el contexto de la frase. El resto de palabras las resuelve un motor grapheme-to-phoneme (G2P) base, de modo que Dorna actúa como capa de desambiguación y no como sistema TTS completo.

El modelo no es una red neuronal de gran tamaño: se describe como un clasificador naive Bayes por grafía que puntúa palabras cercanas, vecinos inmediatos y límites de frase, entrenado sobre el dataset HomoRich-G2P-Persian. Se distribuye como un fichero `context.json` con pesos aprendidos que se integra en el motor Rust de Smart Voices. Su relevancia radica en que ataca un problema clásico del persa escrito (la omisión de vocales cortas y los homógrafos con lecturas distintas) con una tasa de acierto del 93,34% sobre el conjunto de test elegible y del 98,85% en los casos de alta confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador naive Bayes por grafia (no es una red neuronal transformer); puntua palabras cercanas, vecinos inmediatos y limites de frase |
| Parametros totales | No disponible (pesos almacenados en `context.json`; no se reporta numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo evalua vecindad local de palabras, no una ventana de tokens definida) |
| Tipos de cuantizacion | No aplica (modelo basado en reglas y pesos estadisticos, no cuantizable) |
| Idiomas soportados | Persa (fa) |
| Licencia | No disponible |
| Formato de pesos | JSON (`context.json`) |

## Arquitectura y entrenamiento

El modelo es un clasificador estadistico naive Bayes por grafia ambigua. Para cada una de las 286 grafias objetivo, el clasificador puntua las palabras cercanas, los vecinos inmediatos y los limites de frase, y elige la lectura fonetica mas probable. No emplea atencion, embeddings ni capas transformer; el "modelo" es un conjunto de pesos aprendidos almacenados en `context.json` y evaluados por una implementacion en Rust (`src/persian.rs`) dentro de Smart Voices.

El entrenamiento usa el dataset HomoRich-G2P-Persian con su split recomendado de train y test. El pipeline del trainer retiene un objetivo solo cuando aparece una vez, elimina frases duplicadas de train y excluye del entrenamiento las frases tokenizadas del test. Se usaron 357.377 frases fuente retenidas mas 24 ejemplos ponderados que cubren habla coloquial, cantantes y terminos ambiguos. Sobre 93.595 casos de test elegibles y deduplicados, 93.570 tuvieron entrada en el modelo. Elegir la lectura mas frecuente en train acerto 53.510 casos; el clasificador contextual acerto 87.342 (93,34%). En el margen de despliegue, proceso 69.030 casos con 68.239 correctos (98,85%). Los casos restantes se delegan al motor G2P existente. La reproducibilidad se documenta con `python3 train.py --data /tmp/homorich --output /tmp/context.json`, y `config.json` fija la revision del dataset, digests SHA-256 e hiperparametros.

## Capacidades

- Desambiguacion de homografos en persa: elige fonemas para 286 grafias ambiguas en funcion del contexto.
- Puntuacion contextual basada en palabras cercanas, vecinos inmediatos y limites de frase.
- Integracion con un motor G2P base que resuelve palabras ordinarias y lecturas de baja confianza.
- Soporte de correcciones personales mediante ficheros TOML (`persian-pronunciations.toml`) con entradas `written`, `phones`, `profile`, `example`.
- API de control local: `GET` y `PUT /v1/persian` con array de entradas y `GET /v1/persian/revision`.
- Soporte de perfiles y metadatos de artista en las peticiones de sintesis (`persianProfile`, `persianArtist`).
- No es un modelo generativo: no produce texto, codigo ni razonamiento; es un componente de pronunciacion.

## Casos de uso

- Sintesis de voz en persa (TTS): Dorna se usa como capa de desambiguacion antes del modelo acustico (Pocket v2 o Tiny Ava) para que palabras como homografos se pronuncien con la lectura correcta segun la frase.
- Lectura de noticias y textos en voz alta: el clasificador contextual resuelve grafias ambiguas frecuentes en frases largas, reduciendo errores de pronunciacion en locuciones automaticas.
- Asistentes de voz en persa: integrado en el pipeline de Smart Voices, permite que un asistente pronuncie nombres, terminos tecnicos y palabras coloquiales con la lectura esperada.
- Personalizacion de pronunciacion por perfil: usuarios o emisoras pueden definir reglas por perfil (por ejemplo, `profile = "radio"`) para ajustar lecturas regionales o personales sin reentrenar.
- Correccion de nombres propios y artistas: mediante diccionarios curados y metadatos de artista, el modelo aplica lecturas especificas en contenidos musicales o informativos.
- Trazado y depuracion de pronunciacion: el ejemplo `persian_phones` permite ejecutar una traza silenciosa con artista y frase por entrada estandar, util para auditar decisiones del clasificador.
- Reentrenamiento privado con correcciones locales: el trainer acepta `--corrections /path/to/persian-pronunciations.toml` para incorporar ejemplos opt-in y generar pesos adaptados, manteniendo los datos en local.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Casos de test elegibles y deduplicados | 93.595 |
| Casos con entrada en el modelo | 93.570 |
| Lectura mas frecuente en train (baseline) | 53.510 correctos |
| Clasificador contextual (global) | 87.342 correctos (93,34%) |
| Clasificador contextual en margen de despliegue | 69.030 casos, 68.239 correctos (98,85%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un LLM generativo. La exactitud reportada describe unicamente la seleccion de lectura sobre los objetivos evaluados; no se midio calidad acustica ni similitud de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un fichero JSON de pesos estadisticos evaluado en CPU.
- GPU recomendadas: no requiere GPU; se ejecuta en CPU dentro de la aplicacion Rust de Smart Voices.
- Cabe en cualquier equipo: el coste computacional es el de puntuar un naive Bayes sobre vecindad local de palabras.
- Opciones de despliegue: integracion en Smart Voices (Rust, `src/persian.rs`); API de control local (`/v1/persian`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de pesos neuronales.
- Latencia y throughput estimados: no disponible; el coste es despreciable frente a la sintesis acustica, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de desambiguacion de homografos en persa con caracteristicas equivalentes. Como referencia funcional, el propio proyecto menciona el motor G2P base de Smart Voices, que resuelve palabras ordinarias y lecturas de baja confianza, pero no se ofrecen datos comparativos de parametros, contexto ni rendimiento.

## Limitaciones y advertencias

- Solo cubre 286 grafias ambiguas; el resto de palabras depende del motor G2P base y de las lecturas de baja confianza.
- La exactitud reportada (93,34% global, 98,85% en margen de despliegue) se refiere unicamente a seleccion de lectura sobre los objetivos evaluados, no a calidad acustica ni a similitud de hablante.
- Los diccionarios de artistas y frases son puntos de partida curados y pueden requerir ajustes regionales o personales.
- Los pesos entrenados de forma privada contienen palabras individuales en las features de contexto, por lo que deben mantenerse en local.
- La licencia no esta disponible en la informacion proporcionada; debe verificarse antes de cualquier uso comercial.
- No es un modelo generativo: no debe usarse para generacion de texto, codigo, razonamiento ni tareas fuera de la desambiguacion fonetica en persa.
- El modelo esta orientado exclusivamente al persa; no soporta otros idiomas.
- Las ediciones invalidas en la configuracion de pronunciaciones deben corregirse antes de reanudar la sintesis en persa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saostad/dorna-g2p
- Dataset HomoRich-G2P-Persian: https://huggingface.co/datasets/MahtaFetrat/HomoRich-G2P-Persian
- Proyecto Smart Voices: https://github.com/saostad/smart-voices
