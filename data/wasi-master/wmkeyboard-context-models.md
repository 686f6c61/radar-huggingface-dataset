# wasi-master/wmkeyboard-context-models

## Resumen

WM Keyboard context models es una familia de cuatro modelos de lenguaje a nivel de palabra de muy pequeno tamano (entre 6,6 y 16,7 MB de pesos) desarrollados por wasi-master para el teclado virtual de codigo abierto WM Keyboard. Su funcion no es la generacion de texto libre, sino la prediccion de la siguiente palabra a partir de la oracion previa al cursor, y el ranking de sugerencias y la verificacion de autocorreccion dentro del propio teclado. Estan disenados para ejecutarse en el dispositivo (on-device), en telefonos, sin conexion a red.

Tecnicamente son transformadores a nivel de palabra con vocabularios sembrados a partir de las listas de palabras del teclado, destilados en parte desde Qwen2.5-1.5B como modelo profesor. Los pesos se distribuyen en un formato propietario llamado WMLM, con cuantizacion int8, que no es cargable por Transformers ni por llama.cpp: el unico lector disponible es el codigo Rust del propio motor del teclado.

Su relevancia es acotada pero concreta: cubre un nicho de prediccion de texto en ingles, banglish (bengali romanizado) e hinglish (hindi romanizado) con modelos de decenas de millones de parametros, utiles para teclados, sistemas de accesibilidad y aplicaciones de entrada de texto con requisitos estrictos de latencia y privacidad. No es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador a nivel de palabra (word-level transformer) |
| Parametros totales | 10,3 M (en_context, bn_rom_context), 16,1 M (en_context_large), no disponible para hi_rom_context |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (formato propietario WMLM) |
| Idiomas soportados | Ingles; banglish (bengali romanizado) con ingles; hinglish (hindi romanizado) con ingles |
| Licencia | MIT |
| Formato de pesos | WMLM (propietario, no compatible con Transformers, GGUF ni safetensors) |

## Arquitectura y entrenamiento

Los cuatro modelos son transformadores que operan sobre tokens a nivel de palabra, no de subpalabra. En los ficheros bilingues se usan etiquetas de idioma explicitas (`<lang:0>` para ingles y `<lang:1>` para la lengua romanizada), lo que permite al mismo modelo alternar entre ambos registros dentro de una misma frase. El vocabulario se construyo a partir de las listas de palabras del teclado WM Keyboard, con creditos de fuentes en el repositorio de datos del proyecto.

El entrenamiento combina datos publicos: Tatoeba, el Leipzig Corpora Collection, OpenSubtitles a traves de OPUS y MADLAD-400 (`hi_Latn`) para el modelo hinglish. El modelo ingles se entreno sobre 9,0 millones de sentencias y se destilo desde Qwen2.5-1.5B con un peso de 0,3 en la funcion de perdida; el modelo banglish uso 2,7 millones de sentencias mixtas con peso de destilacion 0,5. El modelo hinglish no tiene profesor listado. La model card no detalla el numero total de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La innovacion principal es el propio formato WMLM y el motor de inferencia en Rust (`lm.rs`), orientados a huella de memoria minima y ejecucion en movil.

## Capacidades

- Prediccion de la siguiente palabra a nivel de palabra a partir del contexto previo al cursor.
- Ranking de sugerencias del teclado y verificacion de autocorreccion.
- Soporte bilingue con etiquetas de idioma en los ficheros banglish e hinglish.
- Ejecucion on-device en Rust, sin dependencias de Python en tiempo de inferencia.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de vision, audio ni generacion de codigo.
- Capacidades multilingues limitadas a los pares ingles-banglish e ingles-hinglish.

## Casos de uso

- Teclados moviles con prediccion de siguiente palabra: el modelo lee la oracion antes del cursor y ofrece la palabra mas probable, con latencia de milisegundos gracias a sus 10-16 M de parametros y pesos int8 de unos 10-17 MB.
- Autocorreccion en tiempo real: el teclado usa el modelo para puntuar candidatos de correccion y descartar los que no encajan con el contexto, reduciendo falsos positivos en palabras ambiguas.
- Entrada de texto sin conexion: al ejecutarse on-device, permite prediccion en dispositivos sin red o con privacidad estricta, sin enviar pulsaciones a un servidor.
- Soporte para comunidades banglish e hinglish: los ficheros `bn_rom_context.wmlm` e `hi_rom_context.wmlm` cubren la escritura romanizada, habitual en mensajeria y redes sociales, donde los teclados estandar suelen fallar.
- Sistemas de accesibilidad: la prediccion de palabra reduce el numero de pulsaciones necesarias para usuarios con movilidad reducida, con un coste de memoria despreciable.
- Investigacion en modelos de lenguaje ultra pequenos: sirve como referencia para estudiar destilacion desde modelos de 1,5 B a modelos de decenas de millones de parametros en tareas restringidas.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas internas del banco de pruebas del teclado, no comparables entre si porque usan conjuntos de test distintos:

| Modelo | Metrica | Resultado |
|---|---|---|
| en_context | Top-1 siguiente palabra (typing harness) | 0,203 |
| en_context_large | Top-1 siguiente palabra (typing harness) | 0,214 |
| hi_rom_context | Top-1 en 2.000 frases hinglish retenidas | 0,232 |
| hi_rom_context | Top-3 en 2.000 frases hinglish retenidas | 0,374 |
| bn_rom_context | Perplejidad mixta en frases retenidas | 119,5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 20 MB para cualquiera de los cuatro ficheros; no requiere GPU.
- GPU recomendadas: ninguna; el modelo esta pensado para CPU de telefono.
- Cabe en cualquier GPU consumer y en practicamente cualquier dispositivo movil moderno.
- Opciones de despliegue: solo el motor Rust del proyecto WM Keyboard (`native/wm-engine`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma publicada; por el tamano del modelo se espera latencia de pocos milisegundos en CPU movil, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso previsto |
|---|---|---|---|---|---|
| WM Keyboard context models | 6,6-16,7 M | no disponible | WMLM int8 | MIT | Prediccion de siguiente palabra on-device |
| Qwen2.5-1.5B (profesor) | 1,5 B | 32 K (segun model card publica) | safetensors, GGUF | Apache-2.0 | Generacion de texto general |
| Modelos n-gram de teclado | variable | n-1 palabras | propietario | variable | Prediccion de siguiente palabra |

La comparacion con Qwen2.5-1.5B es asimetrica: el modelo de Qwen es dos ordenes de magnitud mayor y de proposito general, mientras que estos modelos estan especializados en una unica tarea. No se dispone de comparativas publicadas frente a otros modelos de prediccion de teclado.

## Limitaciones y advertencias

- Los modelos reflejan los sesgos del texto de entrenamiento (Tatoeba, Leipzig, OpenSubtitles, MADLAD-400) y pueden sugerir palabras incorrectas u ofensivas, como advierte el propio autor.
- Riesgo de alucinacion limitado al ambito de la prediccion de palabra, pero presente: pueden proponer terminos sin relacion con el contexto.
- Longitud de contexto no documentada; no aptos para contextos largos.
- Cobertura linguistica muy restringida: ingles, banglish e hinglish; no hay soporte de castellano ni de otras lenguas.
- El formato WMLM es propietario y no cargable por herramientas estandar; el uso queda atado al motor del proyecto WM Keyboard.
- Las metricas publicadas no son comparables entre idiomas por usar conjuntos de test distintos.
- Licencia MIT en los pesos, pero las fuentes de datos tienen licencias propias (CC BY 2.0 FR, CC0, CC BY-SA 4.0 para Dakshina) que conviene revisar para redistribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/wasi-master/wmkeyboard-context-models
- Repositorio del teclado: https://github.com/wasi-master/wmkeyboard
- Lector del formato WMLM: https://github.com/wasi-master/wmkeyboard/blob/main/native/wm-engine/src/lm.rs
- Codigo de entrenamiento: https://github.com/wasi-master/wmkeyboard/tree/main/tools/wmlm
- Repositorio de datos: https://github.com/wasi-master/wmkeyboard-data
- Tatoeba: https://tatoeba.org/
- Leipzig Corpora Collection: https://wortschatz.uni-leipzig.de/en/download
- MADLAD-400: https://huggingface.co/datasets/allenai/MADLAD-400
- OPUS / OpenSubtitles: https://opus.nlpl.eu/
- Dakshina: https://github.com/google-research-datasets/dakshina
- Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
