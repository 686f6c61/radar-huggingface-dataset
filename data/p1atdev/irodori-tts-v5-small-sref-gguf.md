# p1atdev/Irodori-TTS-v5-Small-Sref-GGUF

## Resumen

Irodori-TTS-v5-Small-Sref-GGUF es una distribucion en formato GGUF del modelo de sintesis de voz Irodori-TTS-v5-Small, desarrollado originalmente por Aratako y cuantizado/empaquetado por p1atdev. Se trata de un modelo text-to-speech de 1.305 millones de parametros (1,3B) especializado en japones, que incorpora un adaptador integrado llamado sref (CanonicalSpeakerBottleneck mas un prior GMM diagonal de cuatro bandas balanceado en F0), entrenado durante 6.000 pasos sobre 144.000 muestras. El modelo esta pensado para ejecutarse con la rama `sref` de speech.cpp, una implementacion en C++ de inferencia de modelos de voz.

La relevancia de esta ficha radica en que empaqueta un TTS de tamano medio en cuantizaciones que van desde los 1,1 GB (Q4_K) hasta los 4,9 GB (F32), lo que permite desplegar sintesis de voz neuronal en hardware modesto, incluyendo CPU, Metal, Vulkan y WebAssembly. El adaptador sref anade control fino sobre la identidad de la voz mediante semillas enteras deterministas y mezclas ponderadas de las mismas, algo poco habitual en modelos TTS abiertos de este tamano.

El modelo esta publicado bajo licencia MIT, lo que facilita su uso comercial, y su ecosistema incluye una demo en Hugging Face Spaces y un servidor compatible con la API de audio de OpenAI. La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza TTS, por lo que varios campos tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neuronal (detalles internos no disponibles); adaptador sref con CanonicalSpeakerBottleneck y prior GMM diagonal de 4 bandas balanceado en F0 |
| Parametros totales | 1.305.378.232 (1,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; limite de generacion de hasta 60 s de audio por pasada |
| Tipos de cuantizacion | Q8_0 (1,6 GB), Q4_K (1,1 GB), F16 (2,7 GB), F32 (4,9 GB) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (para speech.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Irodori-TTS-v5-Small (tipo de transformer, capas, atencion, etc.). Lo que si se especifica es el componente diferencial de esta distribucion: un adaptador sref embebido compuesto por un CanonicalSpeakerBottleneck y un prior GMM diagonal de cuatro bandas balanceado en F0, entrenado durante 6.000 pasos sobre 144.000 muestras. Este adaptador permite condicionar la voz de salida mediante semillas enteras deterministas y mezclas ponderadas entre semillas, con temperatura opcional sobre el prior.

Un aspecto tecnico destacable es la determinismo del prior sref y del SrefDecoder: se implementan con `std::mt19937_64` y Box-Muller de 53 bits en CPU float32/double, de modo que el mismo fichero GGUF produce una condicion de hablante identica en CPU, Metal, Vulkan y Wasm. El autor advierte que el PRNG de C++ difiere del PCG64 de NumPy usado en los scripts de entrenamiento en Python, por lo que un mismo numero de semilla entero genera voces distintas (aunque consistentes) entre Python y C++. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens o el uso de RLHF/DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en japones a partir de texto de entrada.
- Control de estilo mediante etiquetas de alcance v5: `<whisper>`, `<emphasis>`, `<soft>`, `<fast>`, `<slow>`, `<stress>`, `<forceful>`.
- Etiquetas libres entre corchetes (`[...]`) para instrucciones adicionales.
- Caption de estilo mediante `--instructions` (por defecto `cfg_scale_instructions = 5.0`).
- Control de identidad de voz mediante semillas sref deterministas (`--voice sref:9001`).
- Mezcla de voces con pesos por semilla y temperatura opcional sobre el prior (`sref:9001:0.5,777:0.5?t=0.9`).
- Continuacion de audio: dado un audio original y su texto, el modelo lee una continuacion manteniendo la misma voz.
- Generacion de hasta 60 segundos de audio por pasada.
- Servidor compatible con la API de audio de OpenAI (`/v1/audio/speech`).
- Ejecucion determinista multiplataforma (CPU, Metal, Vulkan, Wasm).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada mas alla de la continuacion.

## Casos de uso

- Narracion y audiolibros en japones: el modelo puede leer textos largos por pasadas de hasta 60 segundos, manteniendo una voz consistente mediante una semilla sref fija, lo que resulta adecuado para contenido narrativo con identidad vocal estable.
- Locucion con estilo controlado: gracias a las etiquetas de alcance (`<whisper>`, `<fast>`, `<emphasis>`), se puede generar una misma frase con distintas interpretaciones para pruebas de doblaje o prototipado de contenido.
- Asistentes de voz embebidos: al caber en cuantizacion Q4_K (1,1 GB), el modelo puede desplegarse en dispositivos con recursos limitados o en el navegador via Wasm, sirviendo como motor TTS local sin dependencia de la nube.
- Generacion de voces sinteticas para videojuegos: la mezcla de semillas sref permite crear variantes de voz derivadas de un conjunto base, util para poblar personajes sin grabar actores.
- Continuacion de audio en produccion: con `--original-audio` y `--original-text`, se puede extender una locucion existente manteniendo la misma voz, util para corregir o ampliar fragmentos ya grabados.
- Servicio TTS compatible con OpenAI: mediante `speech serve`, se puede exponer el modelo en un endpoint `/v1/audio/speech` y sustituir proveedores comerciales en aplicaciones que ya usan esa interfaz.
- Prototipado rapido de interfaces de voz: la demo en Spaces y la CLI permiten iterar sobre estilos y semillas sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para Q4_K, 1,6 GB para Q8_0, 2,7 GB para F16 y 4,9 GB para F32, segun el tamano de los ficheros GGUF.
- GPU recomendadas: no se especifican modelos concretos; la inferencia esta soportada en CPU, Metal (Apple Silicon), Vulkan y Wasm, por lo que cabe en GPUs de consumo con al menos 2 GB de memoria para Q4_K o Q8_0.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 2-4 GB de VRAM para las cuantizaciones Q4_K y Q8_0.
- Opciones de despliegue: speech.cpp (rama `sref`, `speech.layout = 5`, `speech.requires = "0.15.1"`, `irodori-tts.sref = true`), CLI `speech tts` y servidor `speech serve` compatible con OpenAI. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, se trata de un TTS de 1,3B parametros, solo japones, licencia MIT y formato GGUF orientado a speech.cpp, lo que lo situa en la categoria de TTS abiertos de tamano medio desplegables en local; no se han encontrado en la informacion disponibles alternativas concretas con las que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo soporta japones; no se documentan otros idiomas.
- La informacion sobre sesgos, alucinaciones y calidad de sintesis no esta disponible en la model card.
- El determinismo de las semillas sref es consistente dentro de C++/speech.cpp, pero no entre Python y C++: un mismo entero de semilla produce voces distintas en cada entorno.
- `--voice-caption` queda reservado para `--voice none` y se rechaza si se combina con una voz `sref:*`.
- La generacion esta limitada a 60 segundos de audio por pasada.
- Requiere la rama `sref` especifica de speech.cpp (version 0.15.1 o superior) y la configuracion `speech.layout = 5`; no es compatible con otras herramientas GGUF sin adaptacion.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial a gran escala.
- No se documentan capacidades de clonacion de voz a partir de audio de referencia mas alla de la continuacion con `--original-audio`/`--original-text`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p1atdev/Irodori-TTS-v5-Small-Sref-GGUF
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Repositorio speech.cpp (rama sref): https://github.com/p1atdev/speech.cpp/tree/sref
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/p1atdev/Irodori-TTS-v5-Small-Sref-Demo
