# omayib/Llama-3.2-1B-Chiptune-MIDI-ONNX

## Resumen

Llama-3.2-1B-Chiptune-MIDI-ONNX es una exportacion a ONNX, lista para ejecutarse en el navegador, de un modelo de generacion de musica simbolica en formato MIDI. El modelo base proviene de la fusion de un adaptador LoRA (entrenado por omayib) sobre MIDI-LLM_Llama-3.2-1B de slseanwu, que a su vez adapta Llama 3.2 1B de Meta para generar secuencias de eventos MIDI. El resultado es un modelo compacto de aproximadamente 1.200 millones de parametros capaz de componer musica estilo chiptune a partir de descripciones textuales.

La particularidad de esta ficha es su orientacion a despliegue cliente: los pesos estan cuantizados a int4 y optimizados para Transformers.js con backend WebGPU, lo que permite generar musica directamente en el navegador sin servidor de inferencia. El autor reporta velocidades de 57-76 tokens/s con una RTX 4060 en Chrome y una concordancia del 97% con el modelo PyTorch original.

Es relevante para desarrolladores que quieren integrar generacion de musica simbolica en aplicaciones web (demos, juegos, herramientas creativas) sin costes de infraestructura, aprovechando el ecosistema Llama 3.2 y el formato MIDI interpretable por cualquier sintetizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder autorregresivo (Llama 3.2) con LoRA fusionada |
| Parametros totales | ~1.200 millones (1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (block size 32, exportado con onnxruntime-genai): variantes q4 y q4f16 (KV cache fp16 o fp32) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | ONNX (model_q4f16.onnx, 0,92 GiB; model_q4.onnx, 1,04 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 1B, un transformer decoder estandar de Meta, adaptado por slseanwu como MIDI-LLM para modelar secuencias de eventos MIDI con un vocabulario extendido de tokens musicales (rango 128256-183281, mas un token BOS de MIDI con id 183282). Sobre esa base, omayib entreno un adaptador LoRA especializado en musica chiptune y lo fusiono en los pesos base, eliminando la sobrecarga de inferencia del adaptador.

La exportacion a ONNX se realizo con el model builder de onnxruntime-genai, aplicando cuantizacion int4 con block size 32 y atencion fusionada (GroupQueryAttention fusionada). La variante q4f16 usa KV cache en float16 y requiere un adaptador WebGPU con la feature `shader-f16`; la variante q4 usa KV cache en float32 y funciona en cualquier adaptador WebGPU. Los datos de entrenamiento del LoRA (numero de tokens, composicion) no estan disponibles, aunque las salidas siguen el estilo de captions de MidiCaps (tonalidad, tempo, instrumentos, ambiente).

## Capacidades

- Generacion de musica simbolica en formato MIDI a partir de descripciones textuales (captions estilo MidiCaps con clave, tempo, instrumentos y ambiente).
- Especializacion en estetica chiptune (musica estilo videojuegos retro).
- Salida estructurada como eventos de Anticipatory Music Transformer: tripletes (tiempo, duracion, nota) decodificables a MIDI estandar.
- Generacion autorregresiva en navegador via Transformers.js con backend WebGPU.
- Compatible con muestreo restringido al vocabulario MIDI (tokens 128256-183281 mas EOS 128001), lo que garantiza salidas validas.
- No genera texto conversacional; su pipeline es text-generation pero la salida son tokens musicales.

## Casos de uso

- Generacion de musica para videojuegos en el navegador: un juego web puede componer pistas chiptune procedurales en tiempo de ejecucion sin servidor, descargando el modelo una vez (unos 0,92-1,04 GiB) y generando localmente.
- Herramientas creativas web para compositores: una aplicacion donde el usuario describe "tempo rapido, tonalidad mayor, sintetizadores, ambiente alegre" y obtiene un borrador MIDI descargable para editar en un DAW.
- Demos interactivas de IA musical: prototipos que muestran generacion de musica con IA sin coste de GPU en servidor, ideales para portfolios o experimentos de WebGPU.
- Bandas sonoras generativas para contenido dinamico: generar variaciones musicales segun el estado del juego o la aplicacion (pantalla de menu, combate, victoria) cambiando la caption del prompt.
- Educacion musical: herramientas que ilustran la relacion entre descripcion textual, eventos musicales (tiempo, duracion, nota) y partitura MIDI.
- Prototipado de modelos ONNX en cliente: caso de referencia para desarrolladores que quieran aprender a cuantizar y desplegar LLMs con onnxruntime-genai y Transformers.js en WebGPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Concordancia top-1 con modelo PyTorch fusionado (WebGPU, q4) | 97% |
| Concordancia top-1 con modelo PyTorch fusionado (ONNX Runtime CPU, ambas variantes) | 94%+ |
| Velocidad de generacion (q4, RTX 4060, Chrome/Linux/Vulkan) | 57-76 tokens/s |

No se han publicado resultados en benchmarks estandarizados (MMLU, HumanEval, etc.) en la informacion disponible; al ser un modelo especializado en MIDI, tales benchmarks generales no serian representativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GiB de pesos (0,92 GiB para q4f16, 1,04 GiB para q4) mas KV cache; un buffer de VRAM de 2-3 GiB deberia ser suficiente.
- GPUs recomendadas: cualquier GPU con soporte WebGPU. Verificado en NVIDIA RTX 4060 (Chrome, Linux, Vulkan). Para q4f16 se requiere adaptador con feature `shader-f16`.
-Consumer GPUs: si, cualquier GPU moderna de consumo (RTX 30/40, RX 6000/7000, Apple Silicon) deberia ejecutarlo sobradamente, incluso con 4 GB de VRAM.
- Tambien funciona en CPU via ONNX Runtime (94%+ de concordancia), a menor velocidad.
- Despliegue: Transformers.js en navegador (WebGPU); ONNX Runtime en CPU. No esta orientado a vLLM, llama.cpp, Ollama ni TGI por su formato ONNX y su proposito de navegador.
- Latencia y throughput: 57-76 tokens/s con q4 en RTX 4060; no disponible para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tarea | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| Llama-3.2-1B-Chiptune-MIDI-ONNX | ~1,2B | ONNX int4 | Generacion MIDI (chiptune) | Llama 3.2 Community | Si (WebGPU) |
| slseanwu/MIDI-LLM_Llama-3.2-1B (base sin LoRA) | ~1,2B | no disponible | Generacion MIDI general | Llama 3.2 Community | no disponible |
| omayib/Llama-3.2-1B-Chiptune-MIDI (PyTorch fusionado) | ~1,2B | PyTorch (no ONNX) | Generacion MIDI (chiptune) | Llama 3.2 Community | No |
| MusicGen (Meta) | 300M-3,4B | PyTorch | Audio directo (no MIDI) | no disponible | No (servidor) |

La ventaja diferencial de esta ficha es la exportacion ONNX cuantizada para navegador; el modelo MusicGen genera audio directamente pero no esta pensado para ejecucion cliente ni produce MIDI editable.

## Limitaciones y advertencias

- Es un modelo de generacion musical, no conversacional: no debe usarse para texto general, razonamiento ni codigo.
- La variante q4f16 esta verificada solo en ONNX Runtime; todavia no se ha ejecutado en navegador, por lo que en produccion web se recomienda q4.
- La concordancia del 94-97% con el modelo PyTorch implica desviaciones menores por la cuantizacion int4; la calidad musical puede variar respecto al modelo original.
- Requiere descargar unos 0,92-1,04 GiB en el cliente, lo que afecta a la primera carga en aplicaciones web.
- La licencia Llama 3.2 Community License impone restricciones: limite de 700 millones de usuarios activos mensuales, obligacion de cumplir la Acceptable Use Policy de Meta y atribucion ("Built with Llama"). Revisar `LICENSE` y `USE_POLICY.md` antes de uso comercial.
- Los datos de entrenamiento del LoRA chiptune no estan documentados; posible sesgo hacia el estilo chiptune y las captions estilo MidiCaps, con rendimiento desconocido en otros generos.
- Riesgo de alucinacion musical: al ser autorregresivo, puede generar secuencias con poca coherencia armonica en generaciones largas; no disponible informacion sobre mitigaciones.
- Longitud de contexto no documentada; las composiciones largas pueden verse limitadas por la ventana del modelo base.

## Enlaces

- Ficha del modelo ONNX: https://huggingface.co/omayib/Llama-3.2-1B-Chiptune-MIDI-ONNX
- Modelo base fusionado (PyTorch): https://huggingface.co/omayib/Llama-3.2-1B-Chiptune-MIDI
- Modelo base MIDI-LLM: https://huggingface.co/slseanwu/MIDI-LLM_Llama-3.2-1B
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
