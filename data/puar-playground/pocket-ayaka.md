# puar-playground/pocket-ayaka

## Resumen

Pocket Ayaka es un modelo pequeno de sintesis de voz (text-to-speech) de una sola voz, desarrollado por puar-playground como proyecto derivado de kyutai/pocket-tts. Convierte texto en mandarin, ingles y texto mixto en audio a 24 kHz sin necesidad de audio de referencia. El modelo tiene 18,9 millones de parametros segun la model card (un modelo de flujo autorregresivo de 16,3 M y un decodificador Mimi de 2,6 M), mientras que los metadatos del Hub reportan 28.678.259 parametros de pesos completos.

Su relevancia practica reside en el tamano: es mas rapido que tiempo real en la CPU de un portatil y su version ONNX en float16 ocupa 37 MB, lo que permite sintesis local y en navegador mediante onnxruntime-web. La voz corresponde al personaje Kamisato Ayaka de *Genshin Impact*, entrenada con grabaciones del dataset simon3000/genshin-voice y audio sintetico generado con IndexTTS2. La licencia es CC BY-NC 4.0, por lo que el uso comercial queda excluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de flujo autorregresivo (transformer con KV cache) mas decodificador Mimi; exportable a dos grafos ONNX |
| Parametros totales | 18,9 M segun model card (16,3 M AR + 2,6 M Mimi); 28.678.259 pesos completos segun metadatos del Hub |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Float16 en los grafos ONNX (37 MB), convertidos a float32 al cargar; pesos nativos en float32/safetensors. Precision de cuantizacion adicional no disponible |
| Idiomas soportados | Chino (mandarin) e ingles, incluido texto mixto zh/en |
| Licencia | CC BY-NC 4.0 (solo uso no comercial); el codigo heredado de Pocket TTS mantiene licencia MIT |
| Formato de pesos | Safetensors, ONNX y PyTorch (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de Pocket TTS: una etapa autorregresiva de flujo que genera latentes token a token con KV cache, con una cabeza de deriva (drift head) y una cabeza de fin de secuencia (eos head), acoplada a un decodificador Mimi que transforma los latentes de un fragmento completo en audio a 24 kHz. La exportacion ONNX separa ambas etapas en `flow_lm_fp16.onnx` (un paso del transformer AR) y `mimi_decoder_fp16.onnx` (latentes a audio), con `flow_lm.json` para el token de inicio de audio, el token de inicio de texto y los tamanos. El frontend de texto (normalizacion, pinyin, tokenizador y troceado) no forma parte de los grafos: los ids de token se obtienen con las funciones `encode` y `chunk` del repositorio de codigo.

El entrenamiento parte de kyutai/pocket-tts y se adapta a la voz de Ayaka con grabaciones del dataset simon3000/genshin-voice y habla generada a partir de ellas con bilibili IndexTTS2. La conversion de texto a pinyin para los polifonos depende de pypinyin 0.55.0, version fijada por el autor de forma explicita. No se han publicado en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset ni procedimientos de RLHF o DPO.

## Capacidades

- Sintesis de voz de una sola voz a partir de texto en mandarin, ingles y texto mixto zh/en, con salida float32 a 24 kHz.
- Sintesis sin audio de referencia: el timbre es fijo y no requiere clonacion.
- Slicing en streaming mediante `stream()` para reproducir audio a medida que se genera.
- Control de la variabilidad con parametros `temperature` (por defecto 0,3) y `seed`.
- Inferencia mas rapida que tiempo real en CPU de portatil y ejecucion en GPU con `tts.to("cuda")`.
- Despliegue en navegador con onnxruntime-web a traves de los grafos ONNX en float16.
- Normalizacion y conversion de triphonos/polifonos en mandarin mediante el frontend de texto del repositorio de codigo.
- No dispone de tool calling, vision, audio de entrada ni razonamiento multi-paso: es un modelo especializado exclusivamente en TTS.

## Casos de uso

- Prototipos de narracion en mandarin e ingles: permite generar audios cortos en local en una CPU de portatil, lo que agiliza iteraciones de guion y locucion sin depender de servicios en la nube.
- Demos de TTS en navegador: los grafos ONNX en float16 (37 MB) permiten cargar el modelo con onnxruntime-web y sintetizar fragmentos de texto sin backend, sujeto a la inclusion del frontend de texto en el cliente.
- Lectura de articulos tecnicos bilingues: el soporte de texto mixto zh/en con polifonos resueltos por pypinyin 0.55.0 lo hace apto para leer notas que mezclan terminos ingleses y chino.
- Prototipado de personajes en proyectos de videojuegos o fan games sin animo comercial: al ser una voz de personaje con licencia CC BY-NC 4.0, encaja en pruebas de concepto y proyectos de fans.
- Generacion de subtitulos o audiolibros personales no comerciales: el streaming con `synthesize` y `stream` permite reproducir mientras se genera y reducir la latencia percibida.
- Evaluacion de tecnicas de sintesis de voz en investigacion: su tamano pequeno y su separacion en flujo AR y decodificador Mimi facilitan experimentos reproducibles con `temperature` y `seed`.
- Integracion en aplicaciones de asistencia por voz en prototipos academicos: la API de transformers (`AutoModel.from_pretrained` con `trust_remote_code=True`) reduce el codigo de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma que la inferencia es mas rapida que tiempo real en una CPU de portatil, sin cifras de latencia, throughput ni MOS.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado el tamano de 18,9 M de parametros segun la model card (los pesos safetensors del repo ocupan 0,2 GB en total). No se dan cifras exactas de VRAM.
- GPU recomendadas: no hay una lista oficial; el autor indica que puede ejecutarse en GPU con `tts.to("cuda")`, por lo que cabe en cualquier GPU consumer, incluida una RTX 4090.
- Cabe en GPU consumer: si, con margen amplio; el modelo esta pensado para ejecutarse incluso en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True`, PyTorch (script `synthesize.py` del repositorio), y ONNX con onnxruntime-web en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: el autor afirma que es mas rapido que tiempo real en la CPU de un portatil; no se proporcionan cifras de latencia ni de RTF.

## Comparativa con modelos similares

No se dispone de datos de benchmarks para comparar el rendimiento con otros modelos TTS en la informacion proporcionada. A continuacion se comparan los parametros y condiciones conocidas:

| Modelo | Parametros | Idiomas | Licencia | Clonacion de voz | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Ayaka | 18,9 M (model card) / 28,7 M (Hub) | zh, en | CC BY-NC 4.0 | No (voz fija) | Hugging Face, repo GitHub, ONNX |
| kyutai/pocket-tts (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| IndexTTS2 (bilibili) | No disponible | No disponible | No disponible | No disponible | Usado por el autor para generar datos de entrenamiento |

## Limitaciones y advertencias

- Licencia restrictiva: CC BY-NC 4.0 excluye cualquier uso comercial de pesos y codigo del proyecto. El codigo heredado de Pocket TTS mantiene licencia MIT, pero el modelo entrenado queda bajo la licencia no comercial.
- Derechos de propiedad intelectual de terceros: la voz reproduce a Kamisato Ayaka de *Genshin Impact*; los derechos pertenecen a miHoYo/HoYoverse y a la actriz de doblaje, y la licencia no concede ningun derecho sobre el personaje ni sobre la voz.
- Proyecto fan no oficial: no esta afiliado ni respaldado por miHoYo/HoYoverse ni por la actriz de voz. No debe emplearse para suplantar a personas.
- Riesgo de alucinacion y artefactos de audio: al ser un modelo generativo con muestreo (`temperature` y `seed`), pueden aparecer inestabilidades en la prosodia o en la pronunciacion. Subir la temperatura incrementa la variabilidad; bajarla estabiliza, segun la documentacion del autor.
- Dependencia critica de pypinyin 0.55.0: la version del diccionario de pypinyin determina la lectura de los polifonos en mandarin; cambiar la version puede alterar la pronunciacion.
- Limitaciones de idioma: solo chino mandarin e ingles; no hay soporte documentado para otros idiomas o acentos.
- Dependencia de `trust_remote_code`: la carga con transformers requiere ejecutar codigo remoto del repositorio, lo que implica revisar el codigo antes de usar en entornos sensibles.
- Alcance reducido: no hay soporte de entrada de audio, control de emociones, cambios de voz ni transferencia de estilo; es un TTS de una sola voz fija.
- Condiciones de uso adicionales: el autor remite a `NOTICE.md` y a la carpeta `licenses/` para conocer restricciones y licencias de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/puar-playground/pocket-ayaka
- Repositorio de codigo: https://github.com/puar-playground/pocket-ayaka
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Dataset de voz: https://huggingface.co/datasets/simon3000/genshin-voice
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Documento de condiciones de uso: `NOTICE.md` y carpeta `licenses/` del repositorio
