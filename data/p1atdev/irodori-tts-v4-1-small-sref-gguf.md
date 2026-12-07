# p1atdev/Irodori-TTS-v4.1-Small-Sref-GGUF

## Resumen

Irodori-TTS-v4.1-Small-Sref-GGUF es una distribucion en formato GGUF del modelo de sintesis de voz Irodori-TTS-v4.1-Small, desarrollado originalmente por Aratako y empaquetado por p1atdev para su uso con la rama `sref` de su propio motor de inferencia speech.cpp. El modelo resuelve el problema de la sintesis de voz en japones con control de identidad de hablante mediante un adaptador integrado denominado sref, que combina un cuello de botella canonico de hablante (`CanonicalSpeakerBottleneck`) con un prior GMM diagonal de cuatro bandas equilibrado en F0. Con 884.495.286 parametros (aproximadamente 884M), se situa en la gama compacta de modelos TTS, lo que permite inferencia local en CPU y GPUs de consumo.

La relevancia de esta publicacion radica en su enfoque de despliegue: los pesos se distribuyen en cuatro cuantizaciones GGUF (Q8_0, Q4_K, F16 y F32) y el adaptador sref se ejecuta de forma determinista en CPU, Metal, Vulkan y Wasm, garantizando que el mismo fichero produzca la misma condicion de hablante en cualquier dispositivo. Esto lo hace adecuado para pipelines de sintesis reproducibles y para integracion en servidores compatibles con la API de OpenAI mediante el subcomando `speech serve`.

La licencia MIT y el soporte exclusivo del idioma japones delimitan su alcance: es una herramienta especializada para TTS japones con control fino de voz, no un modelo multilingue general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con adaptador sref: `CanonicalSpeakerBottleneck` + prior GMM diagonal de 4 bandas equilibrado en F0) |
| Parametros totales | 884.495.286 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits, codec en F32), Q4_K (4 bits), F16, F32 |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. La model card describe el componente diferencial: un adaptador sref compuesto por un `CanonicalSpeakerBottleneck` y un prior GMM diagonal de cuatro bandas equilibrado en F0, que condiciona la identidad del hablante a partir de semillas enteras o mezclas ponderadas de semillas con temperatura opcional sobre el prior. El decodificador sref (`SrefDecoder`) opera en CPU con precision float32/double y su generacion pseudoaleatoria usa `std::mt19937_64` con Box-Muller de 53 bits, lo que garantiza resultados identicos entre builds de CPU, Metal, Vulkan y Wasm.

El empaquetado GGUF esta pensado para la rama `sref` de speech.cpp (`speech.layout = 4`, `irodori-tts.sref = true`). No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El codec de audio se mantiene en F32 en la cuantizacion Q8_0, lo que preserva la calidad de la representacion acustica frente a la compresion de los pesos del modelo.

## Capacidades

- Sintesis de voz (text-to-speech) en japones a partir de texto de entrada.
- Control de identidad de hablante mediante semillas sref deterministicas (`--voice sref:12345`).
- Mezcla de voces ponderada entre multiples semillas, con temperatura opcional sobre el prior (`sref:256:0.5,4096:0.5?t=0.9`).
- Control de estilo mediante instrucciones en lenguaje natural (`--instructions "明るく楽しそうに話す"`).
- Salida de audio en formato WAV.
- Servidor compatible con la API de OpenAI (`/v1/audio/speech`) para integracion en aplicaciones existentes.
- Ejecucion determinista multiplataforma (CPU, Metal, Vulkan, Wasm) del prior y del decodificador sref.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Generacion de audiolibros en japones: el modelo sintetiza texto largo con una voz fija y reproducible mediante una semilla sref, lo que permite mantener consistencia de narrador entre capitulos y sesiones de generacion.
- Doblaje y locucion automatizada: el control de estilo por instrucciones permite ajustar el tono (por ejemplo, "hablar de forma alegre") sin reentrenar, adecuado para variaciones de registro en produccion de contenido.
- Asistentes de voz embebidos: al ejecutarse en CPU y en builds Wasm, puede integrarse en aplicaciones de escritorio o web sin GPU dedicada, con latencia determinista entre plataformas.
- Prototipado de personajes sinteticos: la mezcla ponderada de semillas con temperatura permite explorar timbres de voz intermedios para videojuegos o avatares, generando variantes sin datos de referencia adicionales.
- Integracion en servicios existentes: el servidor compatible con la API de OpenAI permite sustituir un proveedor de TTS en la nube por inferencia local manteniendo el contrato de la API (`/v1/audio/speech`).
- Pruebas de regresion de audio: la reproducibilidad bit a bit de la condicion de hablante entre dispositivos facilita tests automatizados de calidad de sintesis en pipelines de CI.
- Accesibilidad: lectura en voz alta de contenido japones para usuarios con discapacidad visual en entornos sin conectividad, gracias a las cuantizaciones Q4_K y Q8_0 de tamano reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 884M parametros, la cuantizacion Q4_K ocupa aproximadamente 0,5 GB de pesos y Q8_0 en torno a 0,9 GB, mas el codec en F32 y el overhead del runtime.
- GPU recomendadas: no se especifican en la informacion disponible; el modelo esta disenado para ejecutarse tambien en CPU.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no se confirma en la model card.
- Opciones de despliegue: speech.cpp (rama `sref`), con CLI (`speech tts`) y servidor compatible con OpenAI (`speech serve`); backends CPU, Metal, Vulkan y Wasm.
- Latencia y throughput: no disponibles. El diseno garantiza determinismo de la condicion de hablante entre dispositivos, no se documentan metricas de velocidad.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos que permitan una comparativa rigurosa. Como referencia de categoria, se trata de un modelo TTS japones de ~884M parametros con licencia MIT y distribucion GGUF; no se han facilitado resultados comparables de otros sistemas TTS.

| Modelo | Parametros | Contexto | Licencia | Formato | Idiomas |
|---|---|---|---|---|---|
| Irodori-TTS-v4.1-Small-Sref-GGUF | 884M | no disponible | MIT | GGUF | ja |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Soporte exclusivo del idioma japones; no se documenta capacidad multilingue.
- No se han publicado evaluaciones de sesgos, robustez ni calidad subjetiva (MOS) en la informacion disponible.
- Riesgo de alucinacion acustica o artefactos en entradas fuera de dominio, comun en modelos TTS; no cuantificado por el autor.
- La reproducibilidad exacta de voces solo se garantiza dentro del ecosistema C++ de speech.cpp: el PRNG C++ difiere del `PCG64` de NumPy usado en los scripts de entrenamiento en Python, por lo que una misma semilla entera produce voces distintas (aunque consistentes) entre Python y C++.
- Requiere la rama `sref` de speech.cpp con configuracion especifica (`speech.layout = 4`, `irodori-tts.sref = true`); no es compatible con runtimes GGUF genericos como llama.cpp sin adaptacion.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion comunitaria amplia.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar las condiciones del modelo base Aratako/Irodori-TTS-v4.1-Small por si impone requisitos adicionales.
- No se documentan limitaciones de longitud de contexto ni de longitud maxima de texto de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/p1atdev/Irodori-TTS-v4.1-Small-Sref-GGUF
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Repositorio speech.cpp: https://github.com/p1atdev/speech.cpp
