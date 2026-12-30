# ttsfree/mirror-kittenml-kitten-tts-2-pico

## Resumen

`ttsfree/mirror-kittenml-kitten-tts-2-pico` es un espejo sin modificaciones de los ficheros de runtime del modelo de sintesis de voz KittenTTS 2 Pico, publicado originalmente por KittenML en `KittenML/kitten-tts-2-pico`. El espejo lo mantiene el proyecto TTSFree4U para garantizar que las voces sigan funcionando en su aplicacion si el repositorio original cambia de ubicacion o desaparece. Los derechos siguen perteneciendo a los autores originales y el espejo no anade ninguna licencia nueva.

El contenido del repositorio son modelos ONNX cuantizados a int4 (aproximadamente 3,97 MB por fichero de pesos) acompanados de ficheros `.npz` de embeddings de voz. Hay una variante de pesos por idioma: aleman (`de`), espanol (`es`), frances (`fr`), hindi (`hi`), italiano (`it`), portugues (`pt`) y ruso (`ru`), ademas del idioma original ingles documentado en la model card de origen.

Es relevante porque ejemplifica un modelo TTS extremadamente ligero (unos 4 MB por variante en int4) en formato ONNX, pensado para ejecutarse en el navegador o en entornos de bajos recursos, y porque documenta trazabilidad completa mediante hashes SHA-256 verificados contra una revision fijada del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de sintesis de voz text-to-speech en formato ONNX) |
| Parametros totales | no disponible (peso del fichero int4: 3.967.605 bytes en `es`, `de`, `it`, `pt`; 3.968.117 bytes en `hi`; 3.968.631 bytes en `fr`; 3.966.773 bytes en `ru`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, sin contexto conversacional) |
| Tipos de cuantizacion | int4 (sufijo `int4` en todos los ficheros de pesos ONNX) |
| Idiomas soportados | en, de, es, it, pt, ru, hi, fr (segun la model card de origen) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`*.onnx`) con embeddings de voz en NumPy `.npz` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: la model card de origen declara `library_name: onnx` y `pipeline_tag: text-to-speech`, y el espejo solo aporta los artefactos de inferencia cuantizados a int4 junto con los embeddings de voz. No se especifica si se trata de un transformer, un modelo acustico con vocoder, un modelo estilo Kokoro o una distillation de otro sistema.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF/DPO o alguna tecnica de alineacion. El espejo no incluye informacion sobre el proceso de entrenamiento. Los unicos datos verificables son los hashes SHA-256 de cada fichero, que permiten comprobar la integridad respecto a la revision original fijada (`a5632deac7d92f6178db814d933eba746a97f2dc`).

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, en formato ONNX.
- Voces por idioma mediante embeddings suministrados en ficheros `.npz` (`voices_es.npz`, `voices_de.npz`, `voices_fr.npz`, `voices_hi.npz`, `voices_it.npz`, `voices_pt.npz`, `voices_ru.npz`).
- Voces en espanol: sofia, elena, pablo y mateo (sustituyen a la unica voz Paradee el 2026-12-26, segun la nota del proyecto TTSFree4U).
- Voces en hindi: priya y arjun (mostradas como Anaya y Arjun en la aplicacion).
- Inferencia ligera con pesos cuantizados a int4, adecuada para ejecucion en cliente o servidores modestos.
- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; no tiene tool calling, ni soporte de agentes, ni capacidades de vision o audio de entrada.
- Capacidades multilingues limitadas a los idiomas listados (en, de, es, it, pt, ru, hi, fr), con una variante de pesos por idioma.

## Casos de uso

- Lectura de contenido en la web: integrar los ONNX en el navegador con ONNX Runtime para locutar articulos, blogs o avisos, aprovechando que cada variante de pesos ocupa aproximadamente 4 MB en int4.
- Accesibilidad: lectura en voz alta de texto para usuarios con discapacidad visual o dislexia en una aplicacion cliente, seleccionando el fichero `.onnx` y el `.npz` del idioma del usuario.
- Voces en una aplicacion de aprendizaje de idiomas: usar las variantes `en`, `es`, `fr`, `de`, `it`, `pt`, `ru` y `hi` para pronunciar frases modelo con voces distintas por idioma.
- Respuestas de voz en interfaces conversacionales de bajo coste: generar locuciones para chatbots o formularios cuando el backend no necesita un TTS en la nube.
- Sistemas embebidos o Raspberry Pi: ejecutar el modelo int4 en dispositivos con memoria muy limitada, sin depender de GPU ni de servicios externos.
- Reproduccion offline: aplicaciones que deben funcionar sin conexion (por ejemplo, en tablets o kioscos), descargando una sola vez los ficheros del idioma requerido.
- Respaldo de disponibilidad: mantener el espejo como fallback si el repositorio original de KittenML deja de estar accesible, con verificacion por SHA-256 de cada fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de origen no incluye metricas MOS, CER ni comparativas con otros sistemas TTS, y el espejo tampoco aporta mediciones propias.

## Requisitos de hardware

- VRAM estimada: no disponible; el peso de cada variante de pesos es de aproximadamente 3,97 MB en int4 y el embedding de voz `.npz` entre 1,04 MB (hindi) y 2,09 MB, por lo que el modelo cabe en cualquier entorno con memoria de decenas de MB.
- GPU recomendadas: no disponibles; por el tamano, no requiere GPU. Es viable en CPU.
- Cabe en cualquier GPU de consumo y en dispositivos embebidos, dado el tamano de los ficheros.
- Opciones de despliegue: ONNX Runtime (incluido `onnxruntime` en Python y `onnxruntime-web` en navegador); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son runtimes de modelos de lenguaje y no aplican a este formato).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KittenTTS 2 Pico (via este espejo) | no disponible (pesos int4 de ~4 MB por variante) | int4 ONNX | en, de, es, it, pt, ru, hi, fr | Apache-2.0 | Hugging Face (espejo de KittenML/kitten-tts-2-pico) |
| Kokoro-82M | 82 M | no disponible en la informacion | no disponible | Apache-2.0 (segun nota del proyecto TTSFree4U) | Hugging Face |
| Paradee-8M v1.3 | 8 M | no disponible en la informacion | no disponible | Apache-2.0 (destilado de Kokoro-82M) | Hugging Face (sahilmahendrakar/Paradee-8M-v1.3) |
| Phonon 40M (Gradium) | 40 M | no disponible en la informacion | no disponible | CC BY-NC 4.0 (no comercial) | Hugging Face |

La comparativa se limita a parametros y licencia porque la informacion disponible no incluye metricas de rendimiento ni contextos comparables para estos sistemas TTS.

## Limitaciones y advertencias

- El espejo no incorpora informacion sobre sesgos, comportamiento etico ni evaluacion de calidad subjetiva del modelo original.
- Al ser un modelo TTS, el riesgo de alucinacion se manifiesta como errores de pronunciacion o prosodia en texto fuera de dominio; no hay metricas disponibles.
- Los idiomas soportados son los declarados en la model card de origen, pero no hay indicacion de calidad por idioma ni de coberturas de acentos o variantes regionales.
- La licencia Apache-2.0 se mantiene, pero la nota de TTSFree4U advierte de que en su aplicacion hay una capa premium (Phonon 40M, CC BY-NC 4.0) no comercial que debe removerse o licenciarse antes de usar la aplicacion con anuncios o planes de pago; eso no afecta a los pesos de este espejo, pero conviene conocerlo si se reutiliza el codigo de TTSFree4U.
- La dependencia de eSpeak-NG (GPL-3.0-or-later) como fonemizador en el proyecto TTSFree4U puede condicionar el licensing final de una aplicacion que conglomere codigo.
- Es un espejo: cualquier actualizacion del modelo original no se refleja aqui hasta que el mantenedor del espejo la reproduzca. La revision fijada es `a5632deac7d92f6178db814d933eba746a97f2dc`.
- No hay garantia de soporte ni mantenimiento del espejo por parte del autor original.
- El repo figura con 0 descargas y 0 likes en el momento de la consulta y un tamano de 0.0 GB reportado por Hugging Face, lo que puede indicar que el repositorio aun no ha sido ampliamente distribuido.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-kittenml-kitten-tts-2-pico
- Repositorio original: https://huggingface.co/KittenML/kitten-tts-2-pico
- Aplicacion del proyecto: https://ttsfree4u.vercel.app
- Revision fijada del origen: `a5632deac7d92f6178db814d933eba746a97f2dc`
- Proyecto Paradee-8M v1.3 (mencionado en la alerta de licencias): https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- TTSFree (servicio relacionado): https://ttsfree.com/
- TTSFree India: https://ttsfree.in/
- TTSFree.net: https://ttsfree.net/en
