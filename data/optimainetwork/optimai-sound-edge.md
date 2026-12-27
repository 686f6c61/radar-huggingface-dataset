# optimainetwork/OptimAI-Sound-Edge

## Resumen

OptimAI Sound Edge es un modelo de generacion de efectos de sonido (text-to-audio / foley) desarrollado por OptimAI, pensado para ejecutarse en el propio dispositivo sin GPU ni servidor. Genera efectos de sonido a 48 kHz mono a partir de una descripcion textual en ingles, con duraciones de 1 a 10 segundos por clip. Es un fine-tuning del tokenizador de audio MOSS-Audio-Tokenizer-Nano de OpenMOSS-Team, complementado con el encoder Sentence-Transformers `paraphrase-multilingual-MiniLM-L12-v2` para interpretar la descripcion de entrada.

Su relevancia reside en el despliegue: todo el modelo ocupa 118 MB en ONNX y corre tanto en Python (onnxruntime) como en navegador via onnxruntime-web sobre WebAssembly y WebGPU, lo que permite generar sonidos offline y mantener las peticiones en el dispositivo del usuario. El pipeline distribuido en cuatro ficheros (reader, student y cuatro decoders encadenados) usa un student que convierte ruido en codigos de audio en 8 pasos, mas un mecanismo de repulsion (`people.json`) que reduce voces no solicitadas.

La licencia es Apache 2.0 y se distribuye como repositorio ONNX de 0,2 GB. El autor reporta una tasa de resultados usables del 91,7% sobre 1.100 peticiones fuera de entrenamiento, evaluada de forma automatica (no por personas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ONNX de textos a codigos de audio a waveform: lector de texto + modelo student de difusion/muestreo en 8 pasos + 4 decoders neuronales (basado en MOSS-Audio-Tokenizer-Nano) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: descripcion textual de una o dos frases) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados en ficheros `.onnx.data` externos) |
| Idiomas soportados | ingles y multilingue (evaluado en 17 idiomas en la metrica de voces no deseadas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con datos externos (`reader.onnx`, `student.onnx`, `decoder-0.onnx` a `decoder-3.onnx`, `people.json`, `sound.json`) |

## Arquitectura y entrenamiento

El modelo se organiza como una cadena de grafos ONNX. El componente `reader.onnx` codifica la descripcion textual; `student.onnx` transforma ruido en codigos de audio en 8 pasos de muestreo; y los cuatro decoders (`decoder-0.onnx` a `decoder-3.onnx`) convierten esos codigos en la forma de onda final a 48 kHz. Este esquema de student de 8 pasos mas decoders es caracteristico de los modelos de generacion de audio modernos basados en tokenizacion para representar el audio de forma compacta y reconstruirla de forma fiel.

El entrenamiento parte de un fine-tuning sobre `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano`, con la descripcion interpretada por `paraphrase-multilingual-MiniLM-L12-v2`. No se detallan el numero de tokens de entrenamiento ni la composicion exacta del dataset. Se incorpora ademas un mecanismo de guia negativa por vocabulario (`people.json`): a partir del tercer paso de muestreo, la generacion se empuja en direccion opuesta a las frases "speech, people talking, crowd voices" cuando la peticion no solicita explicitamente personas, reduciendo voces no pedidas de ~12% a ~10%. Los decoders finales se ejecutan en piezas solapadas segun el plan de `sound.json` para mantener la memoria baja en navegador.

## Capacidades

- Generacion de efectos de sonido a partir de descripciones en texto (foley): puertas, pasos, lluvia, teclas, multitudes, etc., con una o dos acciones por peticion.
- Salida a 48 kHz, mono (el fichero tiene dos canales identicos), con duraciones de 1 a 10 segundos.
- Generacion de multiples tomas de un mismo sonido variando la `seed`.
- Ejecucion offline y on-device (sin GPU ni servidor), tanto en Python (onnxruntime) como en navegador (onnxruntime-web sobre WebAssembly y WebGPU).
- Interpretacion de descripciones en ingles, con soporte multilingue heredado del modelo de texto base.
- Reduccion de voces no deseadas mediante la guia negativa `people.json`.
- No se reporta tool calling, function calling ni comportamiento de agente.

## Casos de uso

- Efectos de sonido para cortometrajes y trailers: el modelo genera ambientes concretos (una puerta que cruje, pisadas en grava) en menos de 10 segundos, aprovechables como borradores rapidos antes de una sesion de foley profesional.
- Integracion en motores de juego y pipelines de produccion de contenido: la generacion offline evita dependencias de servidor y permite crear sonidos variados (cambiar `seed`) para que el mismo evento no suene identico.
- Aplicaciones web o moviles que deben funcionar sin conexion: al correr en WebAssembly/WebGPU con un paquete de 118 MB, el modelo se puede empaquetar y ejecutar en el cliente sin exponer las peticiones.
- Edicion de video social: generacion de ambientes de fondo (lluvia, calles, salas, multitudes) para clips cortos sin recurrir a bancos de sonido.
- Prototipado rapido de foley en DAWs o herramientas de animacion: dado que la salida es a 48 kHz mono y el modelo permite pedir varias tomas, sirve para preseleccionar ideas.
- Accesibilidad y demos generativas: demos en paginas web que sintetizan sonidos a la carta con latencia de 0,6 a 1,4 segundos por sonido adicional en un portatil de escritorio (Chrome sobre Apple M1 Pro).
- Generacion de sonidos para fleets de dispositivos edge, donde no se dispone de GPU ni conectividad fiable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (tipo MMLU, HumanEval o GSM8K) en la informacion disponible. Si se reportan metricas propias de evaluacion automatica:

| Metrica | Resultado | Notas |
|---|---|---|
| Resultados usables | 91,7% (91,7 / 91,2 / 91,1 en tres inicializaciones aleatorias) | Sobre 1.100 peticiones fuera de entrenamiento; comprobacion automatica (no silencio, no corte, coincidencia con la descripcion). No es un test de escucha humana. |
| Voces no solicitadas | ~10% de los sonidos sin peticion de personas | Sobre 1.532 peticiones en 17 idiomas; antes de `people.json` era ~12% |
| Modelos evaluadores | MOSS-Audio-8B-Instruct y Qwen3-Omni-30B-A3B-Instruct | Dos modelos abiertos de escucha; no hubo juicio humano |
| Latencia (escritorio, Chrome/M1 Pro) | 5 s de audio: 1,6-3,6 s primera vez, 0,6-1,4 s siguientes; 10 s de audio: 2,1-3,3 s y 1,0-2,1 s | Rango bajo en maquina tranquila, alto en maquina muy cargada; student y decoders en WebGPU |
| Latencia (1 hilo de CPU, sin GPU) | 5 s de audio: 6 s primera vez, 4 s siguientes | Sin chip grafico |
| Memoria en navegador | Hasta 820 MB extra sobre pagina vacia (10 s, 5 visitas, 3 sonidos cada una) | Es necesario pasar el runtime como bytes (`ort.env.wasm.wasmBinary`); no medido en telefono |

## Requisitos de hardware

- Inferencia en Python con onnxruntime y numpy: probablemente suficiente con CPU de escritorio; no se reporta VRAM porque el modelo no requiere GPU.
- Navegador: funciona con WebAssembly (1 hilo de CPU, sin GPU: 5 s de audio en 6 s la primera vez y 4 s despues) y con WebGPU para mayor velocidad (Chrome sobre Apple M1 Pro: 1,6-3,6 s para 5 s de audio la primera vez).
- GPU dedicadas (A100, H100, RTX 4090): no son necesarias; el modelo esta disenado para edge y no se ofrecen requisitos de VRAM.
- Memoria en navegador: hasta ~820 MB adicionales sobre una pagina vacia en el peor momento para clips de 10 s.
- Opciones de despliegue: `onnxruntime` en Python y `onnxruntime-web` (WebAssembly/WebGPU) en navegador. No se mencionan soporte para vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Configuracion WebGPU recomendada: `storageBufferCacheMode: "lazyRelease"` y `extra: { ep: { webgpuexecutionprovider: { maxNumPendingDispatches: "2" } } }`; los pesos externos se pasan como `externalData`.
- Planificacion de decoders: los dos ultimos decoders se ejecutan en piezas solapadas segun `decoder.plan` en `sound.json` (lead-in, piece) para limitar el pico de memoria.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OptimAI Sound Edge | Efectos de sonido (foley) | 118 MB (repo 0,2 GB) | On-device (CPU/WebGPU) | Apache 2.0 | Hugging Face |
| MOSS-Audio-Tokenizer-Nano (OpenMOSS-Team) | Tokenizador de audio (base) | no disponible | no disponible | no disponible | Hugging Face |
| MOSS-Audio-8B-Instruct | Modelo de audio con escucha | 8B (aproximado por nombre) | Servidor/GPU | no disponible | Hugging Face |
| Qwen3-Omni-30B-A3B-Instruct | Modelo omni (usado como evaluador) | 30B (MoE) | Servidor/GPU | no disponible | Hugging Face |

No hay datos de rendimiento comparativos directos entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Duracion limitada a 1-10 segundos por sonido y salida mono (dos canales identicos).
- Voces no pedidas: aparece una voz en aproximadamente 1 de cada 3 sonidos de animales y 1 de cada 5 de vehiculos, dibujos animados, campanas y stingers cortos; cambiar la semilla a menudo no lo evita. Se recomienda escuchar antes de usar.
- Lugares concurridos (calles, mercados, cafes) pueden incluir personas aunque no se pidan.
- Punto debil en sonidos con tono: campanas, carillones, pitidos, bocinas y silbatos generan resultados pobres.
- La evaluacion es automatica (dos modelos abiertos, MOSS-Audio-8B-Instruct y Qwen3-Omni-30B-A3B-Instruct) y no se ha hecho un test de escucha humana; las cifras deben tomarse con cautela.
- La reduccion de voces mediante `people.json` es opcional: si se omite, el comportamiento vuelve al anterior (~12% de voces no pedidas).
- La memoria del navegador no se ha medido en moviles; las pruebas se limitan a escritorio (Chrome/M1 Pro).
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales (incluir aviso de copyright y sin garantia).
- Al ser un modelo basado en un tokenizador y en un student de 8 pasos, la fidelidad acustica frente a modelos de audio de mayor tamano no se reporta; la tasa del ~91% de usables se definio con comprobaciones automaticas sencillas (no silencio, no corte, coincidencia con la descripcion).

## Enlaces

- Hugging Face: https://huggingface.co/optimainetwork/OptimAI-Sound-Edge
- Sitio del autor: https://optimai.studio
- Modelo base (tokenizador): OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano (Hugging Face)
- Modelo de texto base: sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 (Hugging Face)
- onnxruntime-web (npm): https://www.npmjs.com/package/onnxruntime-web
- Ejemplos de audio en el repo: https://huggingface.co/optimainetwork/OptimAI-Sound-Edge/resolve/main/samples/door.mp3, .../rain.mp3, .../footsteps.mp3, .../waves.mp3, .../keyboard.mp3, .../crowd.mp3
