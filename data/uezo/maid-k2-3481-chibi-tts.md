# uezo/maid-k2-3481-chibi-tts

## Resumen

AI Maid K2-3481 es una voz sintetica en japones para el motor de sintesis de voz chibi-tts, desarrollada por el usuario uezo sobre el modelo base simulacra-inc/chibi-tts. Se trata de un modelo de text-to-speech de muy pequeno tamano (4.533.451 parametros en los metadatos del Hub) disenado a partir de una descripcion textual, sin imitar a ninguna persona real, y entrenado con datos sinteticos publicados en el repositorio maid-k2-3481-multilingual.

Su relevancia radica en que ofrece sintesis de voz japonesa de 24 kHz mono en tres formatos que comparten un mismo checkpoint: INT4 (3,10 MB), INT8 (5,05 MB) y FP32 (18,15 MB), lo que permite ejecutarlo tanto en navegador o Node.js mediante WebAssembly SIMD como en Python con PyTorch. El modelo emplea la libreria chibi-tts y el runtime chibi-runtime, y depende ademas de un modelo lector japones (chibi-yomi) y de su diccionario para convertir el texto en fonemas. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de la familia chibi-tts; salida de audio 24 kHz mono) |
| Parametros totales | 4.533.451 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de sintesis de voz, no de texto; consume texto completo por llamada) |
| Tipos de cuantizacion | INT4 (GGUF, 3,10 MB), INT8 (GGUF, 5,05 MB), FP32 (safetensors, 18,15 MB) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) y GGUF (INT4, INT8) |
| Frecuencia de muestreo de salida | 24 kHz, mono, PCM normalizado |
| Libreria | chibi-tts (Python) / chibi-runtime (JavaScript, WebAssembly SIMD) |
| Modelo base | simulacra-inc/chibi-tts |
| Voz identificadora | maid-k2-3481 (por defecto en JS cae a yamato si se omite) |
| Dependencias adicionales | chibi-yomi (lector japones, 6,76 MB en INT4) y diccionario |
| Fecha de creacion | 28 de diciembre de 2026 |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo mas alla de su pertenencia a la familia chibi-tts y su condicion de modelo de sintesis de voz con salida de audio a 24 kHz. El checkpoint comparte pesos entre las tres variantes publicadas (INT4, INT8 y FP32), lo que sugiere un modelo compacto de inferencia ligera orientado a ejecucion en navegador y Node.js. El proceso de sintesis requiere un modelo lector (chibi-yomi) que transcribe el texto japones a fonemas, mas un diccionario, antes de pasar por el modelo de voz.

Los datos de entrenamiento son sinteticos y se documentan en la carpeta training/README.md del repositorio. La voz fue disenada a partir de una descripcion textual y no imita a ninguna persona real, lo que reduce riesgos de suplantacion. No se han publicado datos sobre numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. Existe un ajuste opcional de duracion de fonemas que permite corregir risas y otros fenomenos prosodicos; en los ejemplos del autor, la risa 「うふふ」 se ajusta a 35 frames (unos 373 ms sin pausas) a velocidad 1.0, mientras el resto del habla conserva su temporizacion predicha.

## Capacidades

- Sintesis de voz japonesa (text-to-speech) con salida de audio a 24 kHz mono en formato PCM normalizado.
- Control de velocidad de habla en tiempo de sintesis mediante el parametro `speed` (valores sugeridos: 0.9, 1.0, 1.1).
- Ajuste opcional de duracion de fonemas para mejorar la naturalidad de risas y otras expresiones.
- Ejecucion en navegador y Node.js 22+ mediante chibi-runtime (WebAssembly SIMD) con pesos INT4 o INT8.
- Ejecucion en Python con PyTorch mediante chibi-tts y pesos FP32.
- Carga directa desde el Hub de Hugging Face en JavaScript (`uezo/maid-k2-3481-chibi-tts:int4` o `:int8`).
- Seleccion de voz por identificador (`maid-k2-3481`), con voz base `yamato` como alternativa si se omite.
- Reproduccion determinista en el ejemplo FP32 mediante semilla (`--seed 42`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling.

## Casos de uso

- Interfaz de asistente personal en navegador: la voz se integra con chibi-runtime y permite que una aplicacion web reproduzca respuestas habladas en japones sin servidor de inferencia externo, gracias a los 3,10 MB del GGUF INT4.
- Aplicaciones de escritorio o CLI en Node.js: con el ejemplo speak.mjs se puede generar un WAV local a partir de texto japones para herramientas de accesibilidad o scripts de notificacion, usando chibi-yomi para la conversion de texto a fonemas.
- Personajes virtuales y avatares conversacionales: el modelo esta disenado como voz sintetica de personaje (AI Maid K2-3481), adecuado para demos de VTuber, asistentes de voz o interfaces ludicas que requieran una voz consistente y controlable en velocidad.
- Prototipado de pipelines TTS en Python: con los pesos FP32 y PyTorch se puede ajustar la duracion de fonemas y experimentar con control prosodico antes de exportar a INT4 o INT8 para produccion.
- Generacion de audio para contenido educativo o guias en japones: el ajuste de velocidad (0.9 para ritmo lento) ayuda a producir locuciones mas inteligibles para aprendizaje de idioma o lectura de instrucciones.
- Investigacion sobre voces sinteticas y datos sinteticos: el modelo y su dataset asociado en maid-k2-3481-multilingual sirven como referencia reproducible para estudiar sintesis de voz ligera en navegador con licencia Apache 2.0.
- Integracion en sistemas de atencion al cliente en japones: la voz puede leer respuestas generadas por un LLM externo, manteniendo la inferencia de voz en el cliente y reduciendo costes de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula para los formatos GGUF. INT4 ocupa 3,10 MB y INT8 5,05 MB de pesos, por lo que la inferencia se ejecuta en CPU o WebAssembly. FP32 ocupa 18,15 MB y puede ejecutarse en CPU o en GPU con PyTorch.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna o navegador con WebAssembly SIMD es suficiente; en Python con PyTorch puede usar GPU por pequeno consumo de memoria.
- Compatibilidad con GPU de consumo: si, cabe con enormes margenes en cualquier GPU de consumo y tambien en dispositivos moviles y navegador.
- Opciones de despliegue: chibi-runtime 0.6.0 en navegador o Node.js 22+ (INT4/INT8), chibi-tts en Python con PyTorch (FP32), y carga directa de GGUF o safetensors desde Hugging Face.
- Dependencias de runtime: chibi-yomi (lector japones) y su diccionario; en JavaScript con INT4 de chibi-yomi ocupa 6,76 MB adicionales.
- Latencia y throughput: no disponible. Los tamanos de los repositorios y pesos son orientativos; no se publican cifras de latencia por frase.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AI Maid K2-3481 chibi-tts | TTS japones | 4.533.451 | INT4/INT8 GGUF, FP32 safetensors | Apache 2.0 | Ejecucion en navegador y Node.js; voz sintetica disenada por texto |
| maid-k2-3481-tiny-voca | TTS (ingles US y mandarin) | no disponible | no disponible | Apache 2.0 (segun repositorio del autor) | Variante del mismo personaje para Tiny Voca |
| simulacra-inc/chibi-tts (base) | TTS | no disponible | no disponible | no disponible | Modelo base; voz por defecto yamato |
| Style-Bert-VITS2 (maid-k2-3481-multilingual) | TTS | no disponible | no disponible | no disponible | Modelo de referencia de mayor tamano asociado al mismo dataset |

No se dispone de mas datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues en este checkpoint.
- Al ser un modelo TTS, no genera texto, codigo ni razonamiento; depende de un LLM externo para esas funciones.
- Riesgo de prosodia poco natural en risas y expresiones prolongadas, como indica el propio autor; se puede mitigar con el ajuste opcional de duracion de fonemas.
- La calidad depende del modelo lector chibi-yomi y de su diccionario, que deben descargarse aparte.
- No se ha publicado informacion sobre sesgos, datos de entrenamiento detallados ni evaluaciones objetivas de calidad.
- Aunque la voz se disena por descripcion textual, conviene revisar politicas de uso de voces sinteticas en productos comerciales y de cara al usuario final.
- Requiere navegador con WebAssembly SIMD y un bundler, o Node.js 22+, en el modo JavaScript.
- No se han publicado cifras de latencia o throughput; habria que medirlas en el entorno objetivo antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/uezo/maid-k2-3481-chibi-tts
- Modelo base: https://huggingface.co/simulacra-inc/chibi-tts
- Dataset y modelo Style-Bert-VITS2 asociado: https://huggingface.co/uezo/maid-k2-3481-multilingual
- Variante Tiny Voca (ingles y mandarin): https://huggingface.co/uezo/maid-k2-3481-tiny-voca
- Repositorio chibi-tts: https://github.com/simulacra-inc/chibi-tts
- Repositorio chibi-runtime: https://github.com/simulacra-inc/chibi-runtime
- Modelo lector chibi-yomi: https://huggingface.co/simulacra-inc/chibi-yomi
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
