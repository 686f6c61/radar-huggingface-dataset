# Suarify/kuih-tts-yazir-rojak-9mb-v0.1

## Resumen

kuih-tts-yazir-rojak-9mb-v0.1 es un modelo de sintesis de voz (text-to-speech) de 9,27 MB en formato ONNX int8, desarrollado por Suarify. Concretamente, es la voz `yazir_v1` (voz masculina apodada Yazir), construida sobre la arquitectura Kuih TTS y entrenada como una ruta directa "text stage + sound stage (GAN)" con ajuste fino a partir de la voz de referencia v0.2, usando aproximadamente 2.000 clips clonados de Yazir.

Su rasgo diferencial es que esta orientado al habla "rojak" (mezcla de idiomas) tipica de Malasia: combina ingles local, bahasa malayo (BM), chino mandarin (ZH) y entremezclados en una misma frase (EN/BM, ZH/EN, ZH/BM y trifasica ZH/EN/BM), con controles de tono (`speed`, `pitch`, `range`) y un post-filtro de ecualizacion (`--eq`) en el script de sintesis. El resultado es audio mono a 24 kHz.

Es relevante ahora porque demuestra que un TTS multilingue con code-switching se puede empaquetar en menos de 10 MB (int8 ONNX) y ejecutarse con `onnxruntime` en entornos modestos, sin token de Hugging Face ni acceso privado, bajo licencia Apache-2.0. No obstante, el propio autor advierte de que el modelo aun no ha sido verificado auditivamente ("not yet ear-checked by the owner") y el repositorio registra 0 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en dos etapas: text stage (capa local sobre vocabulario v1.1) + sound stage tipo GAN; parametros internos no detallados |
| Parametros totales | No disponible (tamano de artefacto: 9,27 MB int8 ONNX) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (TTS por frase; sin ventana de contexto declarada) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Ingles local (EN_LOCAL), bahasa malayo (BM), chino mandarin de Malasia (ZH_MY) y mezclas EN/BM, ZH/EN, ZH/BM y trifasica |
| Licencia | Apache-2.0 (con posibles licencias upstream en fuentes declaradas, p. ej. Wiktionary CC BY-SA 4.0 o fuentes en cantones CC BY 4.0) |
| Formato de pesos | ONNX (`yazir_v1_int8.onnx`), no alojado en git; ecosistema de inferencia con `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4` |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema "direct route" de Kuih TTS descrito por el autor: una etapa de texto que procesa los `input_ids` (int64, forma `[1, T]`) tras pasar por una capa local y un vocabulario v1.1; y una etapa de sonido modelada como GAN, que recibe ademas `speed`, `pitch` (semitones) y `range` (control de variacion tonal) y produce audio mono a 24 kHz. La salida final puede post-procesarse con `--eq` en `synth.py` (opciones `match`, `bright`, `off`), fuera del propio ONNX.

El modelo se obtuvo por ajuste fino directo desde la voz de referencia v0.2 sobre aproximadamente 2.000 clips clonados de Yazir (cuenta de Kaggle `suarifymalaysia`). La etapa de sonido estuvo limitada a 110 minutos de entrenamiento (2.841 pasos), con una perdida `held_spec_loss` que bajo de 4,26 a 2,05. El perfil `match` de ecualizacion se ajusto sobre 120 clips retenidos (alumno frente a clon, con desviaciones de hasta ~1 dB). No se documentan detalles sobre el conjunto de datos de texto, tecnicas de RLHF/DPO ni si hubo competicion o destilacion adicional.

## Capacidades

- Sintesis de voz masculina en un unico hablante (voz Yazir) a 24 kHz mono.
- Generacion de voz en bahasa malayo (BM), ingles local, chino mandarin de Malasia y combinaciones de los tres en una misma frase (code-switching "rojak").
- Control de velocidad de habla (`speed`, donde 1 es normal y >1 acelera).
- Control de tono en semitonos (`pitch`, por defecto 0) y de variacion tonal (`range`, donde 0,5 aplana y 1,5 da mayor vivacidad).
- Post-filtro de ecualizacion (`--eq match`, `bright` con ~+3 dB en 3,2 kHz, u `off` para salida cruda).
- Inferencia autocontenida con `onnxruntime` en CPU, sin necesidad de GPU ni token de Hugging Face.
- No se declaran capacidades de tool calling, agentes, vision, audio de entrada o modo de razonamiento.

## Casos de uso

- Locucion para atencion al cliente de bajo coste: con 9,27 MB int8, el modelo se inserta en un robot de voz o IVR local y sintetiza frases de bienvenida y respuesta frecuentes en BM y EN; el corpus de muestra incluye una frase de tipo `BUS` con CER 0,0.
- Interfaces de voz para comercios malasios con clientela multilingue: usa la mezcla ZH/EN ("你明天有空吗？我们可以meeting一下。") para respuestas en mandarin con prestamos en ingles, un patron habitual en Kuala Lumpur y Penang.
- Mensajeria asincrona y notificaciones personalizadas: con `speed` >1 y perfil `eq match` se generan avisos cortos de forma rapida y sin dependencia de la nube, util para entornos de privacidad estricta.
- Prototipado rapido de voces para desarrolladores: la licencia Apache-2.0 y el empaquetado ONNX permiten integrar la voz en demos, pruebas A/B de tono (`pitch`, `range`) o experimentos académicos sobre code-switching sin costes de licencia.
- Telefonia y recordatorios automatizados: las frases cortas del tipo "Saya akan sampai dalam lima belas minit, tunggu sejap ya" (CER 0,0) encajan con mensajes de estado en kioscos, reparto o reservas.
- Accesibilidad y lectura de texto en dispositivos de baja potencia: por su tamano y el uso de CPU, se puede embeber en Raspberry Pi, moviles o edge boxes para leer avisos o articulos en malayo y chino.
- Generacion de datos sinteticos de audio para entrenar ASR multilingue en ambito malasio: el modelo cubre las variedades BM, EN_LOCAL y ZH_MY con etiquetas por linea, lo que facilita crear corpus etiquetados.

## Benchmarks y rendimiento

El autor publica una evaluacion ASR held-out con texto unicamente y `eq off`, con CER por linea (mediana 0,00):

| Idioma / tipo | CER | Frase |
|---|---|---|
| BM | 0.0 | Saya akan sampai dalam lima belas minit, tunggu sekejap ya. |
| EN_LOCAL | 0.176 | Eh boss, the parcel already reach or not ah? |
| ZH_MY | 0.0 | 这个周末我们一起去吃海南鸡饭吧。 |
| MIX_EN_BM | 0.0 | Tolong check email dulu, I need the report by petang ni. |
| MIX_ZH_EN | 0.0 | 你明天有空吗？我们可以meeting一下。 |
| MIX_ZH_BM | 0.0 | 这个地方很cantik，下次我们再来。 |
| MIX_TRI | 0.056 | 我已经send给你了, tolong semak, then reply me okay? |
| BUS | 0.0 | Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu? |
| EN_LOCAL | 0.0 | Can you call me back later? I'm driving now. |
| ZH_MY | 0.0 | 请问你们几点开门？ |

La mediana de CER es 0,00, pero la muestra es muy pequena (10 frases) y la evaluacion usa ASR, no juicio humano. El autor indica explicitamente que el modelo aun no ha sido escuchado por el propietario ("not yet ear-checked"). No hay comparativas con otros modelos TTS publicadas en la model card.

## Requisitos de hardware

- Inferencia por CPU con `onnxruntime`; el peso int8 de 9,27 MB cabe en cualquier equipo con unas pocas decenas de MB de RAM libre.
- No requiere GPU; se puede ejecutar en CPU de portatil, Raspberry Pi o moviles, sin token de Hugging Face.
- Para desarrollo y pruebas se necesita espacio local para `yazir_v1_int8.onnx` (no incluido en el repositorio git) y las dependencias `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4` y las herramientas de segmentacion y fonemas de mandarin.
- Latencia y throughput: no disponibles. La model card no publica cifras de RTF (factor de tiempo real) ni de rendimiento en hardware concreto.
- No se documenta soporte nativo para servidores como vLLM, TGI, llama.cpp u Ollama; el despliegue previsto es el script `synth.py` con `onnxruntime`.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Contexto / arquitectura | Comentario |
|---|---|---|---|---|---|
| kuih-tts-yazir-rojak-9mb-v0.1 | 9,27 MB int8 ONNX | BM, EN_LOCAL, ZH_MY y mezclas | Apache-2.0 | TTS por frase, etapa GAN | Especifico para code-switching malasio; sin verificacion auditiva |
| Piper | Modelos ONNX de decenas de MB | Muchas voces y lenguas | MIT (segun version) | TTS neuronal | No suele ofrecer mezclas de tres lenguas en una frase |
| Coqui XTTS v2 | Varios GB | Multilingue | Licencia Coqui CPML | TTS con clonacion de voz | Mucho mayor, requiere GPU para buen rendimiento |
| VITS / MMS-TTS (Meta) | Cientos de MB | Multilingue (MMS) | CC-BY-NC en algunos pesos | VITS / TTS neuronal | Cobertura amplia pero sin mezcla rojak nativa |

No se dispone de comparativas directas con otros modelos especificos de malayo o chino de Malasia en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha pasado una revision auditiva del propietario ("not yet ear-checked by the owner"); la calidad percibida puede diferir de la metrica CER.
- La evaluacion se basa en 10 frases y un ASR held-out; no hay evaluacion MOS (Mean Opinion Score) ni pruebas en dominios distintos.
- La voz esta entrenada sobre ~2.000 clips de un unico hablante (Yazir); no soporta clonacion ni cambio de hablante, y puede arrastrar sesgos prosodicos o de acento del corpus.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; los pesos ONNX no estan en git y el script espera una ruta local (`yazir_v1_int8.onnx` junto a `synth.py`).
- Riesgo de distorsion o artefactos en entradas largas o en frases fuera del dominio de entrenamiento; la model card no ofrece garantias.
- Las licencias upstream (p. ej. lexicon de Wiktionary CC BY-SA 4.0 o fuentes en cantones CC BY 4.0) pueden imponer condiciones adicionales al uso derivado; conviene revisar `LICENSE` y `NOTICE` del repositorio de GitHub.
- Se distribuye "AS IS" y sin garantia; no se asume responsabilidad por ningun uso del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio (en la propia model card): `samples/01_BM.wav` a `samples/10_ZH_MY.wav` bajo la ruta `resolve/main/samples/` del repositorio.
- Cuenta del autor en Kaggle: https://www.kaggle.com/suarifymalaysia (segun la model card).
