# pinaltech/envoy-translate

## Resumen

Envoy Translate es una coleccion de 71 modelos de traduccion automatica neuronal publicada por el desarrollador pinaltech como parte de la aplicacion Picacho. No se trata de un unico modelo, sino de un catalogo de redes Marian independientes, una por direccion de traduccion, que cubren 37 idiomas en ambos sentidos y permiten traducir cualquier par de ellos a traves del ingles como lengua pivote. El objetivo es la traduccion de correo electronico completamente en local, sin enviar datos a ningun servidor externo.

Los modelos son conversiones de los conocidos OPUS-MT de Helsinki-NLP (66 direcciones) y, donde OPUS-MT no dispone de una alternativa funcional, de los modelos del proyecto HPLT v2.0 (5 direcciones: ingles a japones, coreano, tailandes y persa, mas persa a ingles). Cada checkpoint original se cuantiza a 8 bits en formato q8_0 y se empaqueta junto con su tokenizer en un fichero unico con extension `.picamt`, que se ejecuta en CPU mediante la libreria candle de Hugging Face.

La relevancia de este repositorio es practica: demuestra un patron de despliegue de traduccion multilingue en el dispositivo con un coste de memoria muy bajo (unos 260 MB por modelo cargado, 500 MB para los cuatro modelos grandes "tc-big") y un rendimiento de 0,37 s para seis frases aleman-ingles con 16 hilos. El repositorio completo ocupa 6,6 GB, aunque la aplicacion descarga solo los idiomas que el usuario elige.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible por direccion; 71 modelos en el repositorio |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (8 bits); los checkpoints originales en fp32 |
| Idiomas soportados | 37 idiomas, todos los pares a traves del ingles |
| Licencia | Apache-2.0 (modelos OPUS-MT) y CC-BY-4.0 (modelos HPLT) |
| Formato de pesos | `.picamt` (config.json, source.spm, vocab.json y pesos GGUF empaquetados); checkpoints originales en safetensors/npz |
| Tamano por direccion | ~80 MB (q8_0); ~250 MB para los cuatro modelos "tc-big" |
| Tamano del repositorio | 6,6 GB |
| Libreria de inferencia | picacho (sobre candle) |
| Ejecucion | CPU |

## Arquitectura y entrenamiento

Cada direccion de traduccion es una red Marian independiente, la arquitectura de transformer encoder-decoder desarrollada originalmente para traduccion automatica neuronal y reutilizada por OPUS-MT y HPLT. No hay un entrenamiento propio por parte de pinaltech: el trabajo consiste en convertir los pesos publicados por Helsinki-NLP y HPLT, cuantizarlos a 8 bits (q8_0) y empaquetarlos con su tokenizer SentencePiece en un unico fichero.

La innovacion tecnica esta en el proceso de empaquetado y despliegue. La herramienta `pack-marian` renombra y transpone los pesos de HPLT igual que el conversor de Hugging Face, anade el token de padding con el que Marian de Hugging Face inicia la decodificacion (una fila de ceros) y conserva la codificacion posicional propia de Marian (`marian_positions` en la configuracion empaquetada). Algunas direcciones usan modelos de familia compartidos por varios idiomas (por ejemplo, lenguas romances a ingles o ingles a lenguas nordicas), que requieren un token de destino (`>>pol<<`) antepuesto a cada frase para seleccionar la lengua de salida. Los modelos se validaron traduciendo una frase de correo electronico de ida y vuelta.

## Capacidades

- Traduccion automatica de texto entre 37 idiomas, en ambos sentidos, con el ingles como pivote para pares que no tienen modelo directo (por ejemplo, chino a aleman via ingles).
- Traduccion de correo electronico en local, sin conexion a servicios externos.
- Modelos de familia con token de destino para seleccionar la lengua de salida en direcciones compartidas.
- Ejecucion en CPU mediante candle, sin necesidad de GPU.
- Descarga selectiva por idioma con verificacion de tamano y SHA-256 contra `catalog.json`.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento; es exclusivamente un traductor.

## Casos de uso

- Traduccion de correo electronico en el cliente de escritorio: Picacho integra estos modelos en su seccion Settings → Translation para traducir mensajes en el dispositivo, lo que resulta adecuado porque no se envia contenido sensible a ningun servidor.
- Aplicaciones de escritorio con requisito de privacidad: cualquier cliente de correo o mensajeria que necesite traduccion sin conexion puede empaquetar los ficheros `.picamt` de los idiomas relevantes y ejecutarlos en CPU con candle.
- Despliegue en equipos sin GPU: al ejecutarse en CPU y ocupar unos 260 MB por modelo cargado, es viable en portatiles y estaciones de trabajo modestas.
- Traduccion multilingue con pivote: un sistema que reciba mensajes en chino y deba mostrarlos en aleman puede encadenar los modelos chino-ingles e ingles-aleman sin necesidad de un modelo directo.
- Prototipado de pipelines de traduccion: el formato empaquetado y el catalogo con metadatos facilitan integrar la traduccion en herramientas de linea de comandos o scripts de procesamiento por lotes.
- Aplicaciones moviles: el README menciona una compilacion para Android arm64 en el spike de medicion, lo que indica viabilidad en dispositivos moviles con los modelos pequenos.
- Traduccion de contenido editorial o documentacion en 37 idiomas: la cobertura amplia de idiomas permite procesar lotes multilingues sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (BLEU, MMLU, etc.) en la informacion disponible. El README unicamente aporta mediciones de rendimiento de inferencia:

| Medicion | Valor |
|---|---|
| Aleman → ingles, 6 frases, 16 hilos | 0,37 s |
| Memoria cargada (modelos estandar) | ~260 MB |
| Memoria cargada (modelos tc-big) | ~500 MB |
| Tamano por direccion (q8_0) | ~80 MB |
| Tamano por direccion (tc-big) | ~250 MB |

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU.
- Memoria RAM: aproximadamente 260 MB por modelo cargado, unos 500 MB para los modelos "tc-big".
- GPU: no se requiere ninguna GPU; el modelo esta disenado para ejecutarse en CPU con candle.
- Cabe en cualquier equipo de consumo, incluidos portatiles y dispositivos Android arm64 (se menciona una compilacion arm64 en el spike de medicion).
- Opciones de despliegue: la libreria picacho sobre candle; el repositorio incluye `build.sh`, `fetch.sh` y la herramienta `pack`/`pack-marian` para generar los ficheros `.picamt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,37 s para seis frases aleman-ingles con 16 hilos en CPU; el throughput no se especifica.
- Almacenamiento: 6,6 GB para el repositorio completo, aunque la aplicacion descarga solo los idiomas elegidos (~80 MB por direccion en la mayoria de casos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Envoy Translate (este) | 71 modelos Marian, ~80 MB por direccion en q8_0 | no disponible | 37 (via ingles) | Apache-2.0 y CC-BY-4.0 | `.picamt` (GGUF empaquetado) |
| OPUS-MT (Helsinki-NLP) | Marian por direccion, checkpoints fp32 de ~300 MB | no disponible | amplia cobertura, modelos por par | Apache-2.0 | safetensors |
| HPLT v2.0 | Marian, modelos por direccion | no disponible | subconjunto de idiomas | CC-BY-4.0 | npz y SentencePiece |
| NLLB-200 (Meta) | hasta 54.500 millones (MoE) | no disponible | 200 | CC-BY-NC-4.0 (no comercial) | safetensors |

Envoy Translate se diferencia de OPUS-MT y HPLT por la cuantizacion a 8 bits y el empaquetado en un unico fichero, lo que reduce el tamano por direccion de ~300 MB a ~80 MB y permite ejecucion en CPU. Frente a NLLB-200, la cobertura de idiomas es menor (37 frente a 200) y el modelo es mucho mas ligero, pero la licencia es mas permisiva para uso comercial. No se dispone de datos de calidad de traduccion comparativos.

## Limitaciones y advertencias

- La calidad de traduccion depende de los modelos originales de OPUS-MT y HPLT; no se han publicado evaluaciones BLEU propias en la informacion disponible.
- La direccion malayo-ingles se marca como "weak" en el README, al usar el modelo multilingue de OPUS-MT.
- Los pares de idiomas sin modelo directo se traducen a traves del ingles, lo que puede acumular errores en la cadena de pivote.
- Los modelos de familia requieren el token de destino (`>>pol<<`) antepuesto a cada frase; omitirlo produce una traduccion a una lengua indeterminada.
- La licencia es mixta: Apache-2.0 para los modelos OPUS-MT y CC-BY-4.0 para los HPLT; cada fichero conserva la licencia de su modelo de origen, por lo que el uso comercial debe verificarse por direccion.
- El modelo esta pensado para correo electronico y puede rendir peor en otros dominios (tecnico, juridico, conversacional).
- No hay soporte de tool calling, agentes ni razonamiento multi-paso; es exclusivamente un traductor.
- La longitud de contexto no esta documentada, lo que limita la planificacion para documentos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/pinaltech/envoy-translate
- OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/Opus-MT
- Proyecto HPLT: https://hplt-project.org
- candle (Hugging Face): https://github.com/huggingface/candle
- Articulo OPUS-MT (EAMT 2020): Jörg Tiedemann y Santhosh Thottingal, "OPUS-MT — Building open translation services for the World"
