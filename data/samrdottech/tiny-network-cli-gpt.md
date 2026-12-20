# samrdottech/tiny-network-cli-gpt

## Resumen

Tiny Network CLI GPT es un modelo de lenguaje extremadamente pequeno (0,8 millones de parametros) entrenado desde cero con nanoGPT por samrdottech, un ingeniero de redes que lo construyo como ejercicio de aprendizaje. Su unica tarea es generar salidas de consola estilo Cisco (comandos `show ip interface brief`, `show vlan brief`, configuracion de interfaces y `ping`) a partir de un prompt textual. No es un asistente generalista: es un generador de texto especializado en un dominio muy acotado.

El modelo emplea una arquitectura GPT transformer de 4 capas, 4 cabezas de atencion y dimension de embedding de 128, con tokenizacion a nivel de caracter (vocabulario de 68 simbolos) y una ventana de contexto de 128 caracteres. Se entreno durante 5.000 iteraciones con batch size 12 y learning rate 1e-3 exclusivamente en CPU, alcanzando una perdida de validacion de 0,151. Todos los datos de entrenamiento (~1 MB) fueron generados sinteticamente por el script `make_data.py`, sin dispositivos, empresas ni redes reales.

Su relevancia es fundamentalmente educativa y experimental: demuestra que es posible entrenar un modelo funcional en una tarea acotada con recursos minimos (un portatil), y sirve como ejemplo reproducible de nanoGPT aplicado a un dominio tecnico concreto. No esta pensado para produccion ni para obtener informacion fiable sobre redes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT transformer (nanoGPT), 4 capas, 4 cabezas de atencion |
| Parametros totales | 0,8 millones (0.8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizacion a nivel de caracter, vocabulario de 68 simbolos) |
| Licencia | MIT |
| Formato de pesos | `ckpt.pt` (PyTorch pickle) y `meta.pkl` (pickle de metadatos) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT estandar implementada en nanoGPT: un transformer decoder-only con 4 capas, 4 cabezas de atencion, dimension de embedding de 128 y una ventana de contexto de 128 caracteres. La tokenizacion es a nivel de caracter con un vocabulario de 68 simbolos, lo que limita el modelo a secuencias cortas y a un alfabeto reducido propio de la salida de consola Cisco.

El entrenamiento se realizo desde cero en CPU con 5.000 iteraciones, batch size 12 y learning rate 1e-3, sobre aproximadamente 1 MB de datos generados sinteticamente por `make_data.py` (salidas de `show ip interface brief`, `show vlan brief`, configuracion de interfaces y `ping`). No se menciona uso de RLHF, DPO ni tecnicas de alineacion; el autor documenta una comparativa interna de tres configuraciones: 64 caracteres de contexto con 2.000 iteraciones (val loss 0,195), 128 caracteres con 2.000 iteraciones (0,161) y 128 caracteres con 5.000 iteraciones (0,151), mostrando que mas contexto y mas entrenamiento corrigen errores de formato como simbolos de ping inconsistentes y octetos IP mayores que 255.

## Capacidades

- Generacion de texto a nivel de caracter limitada a cuatro tipos de salida de consola Cisco: `show ip interface brief`, `show vlan brief`, configuracion de interfaces y `ping`.
- Generacion de salidas con formato verosimil: lineas de interfaz, VLANs, simbolos de ping (`!`, `.`) y estadisticas de round-trip.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: el vocabulario de 68 caracteres esta orientado a la sintaxis de consola Cisco.
- No dispone de modo de razonamiento ni de capacidades de vision o audio.
- No ejecuta comandos ni consulta redes reales; solo genera texto.

## Casos de uso

- Generacion de datos sinteticos de consola para pruebas: el modelo puede producir salidas de `show ip interface brief` o `show vlan brief` con formato verosimil para alimentar parsers, pruebas unitarias o pipelines de validacion de configuracion, ya que no contiene datos reales de dispositivos.
- Material didactico sobre nanoGPT: sirve como ejemplo reproducible de entrenamiento de un modelo desde cero en CPU para explicar tokenizacion a nivel de caracter, perdida de validacion y efecto del contexto en un dominio acotado.
- Pruebas de parsers de salida Cisco: las salidas generadas permiten ejercitar expresiones regulares o parsers de tablas de interfaces y VLANs sin necesidad de capturas reales de equipos.
- Demostraciones de inferencia minima en local: con 0,8M de parametros y checkpoint en pickle, se puede ejecutar en cualquier portatil con PyTorch para ilustrar el ciclo prompt-generacion de nanoGPT.
- Prototipado de formatos de salida: el autor documenta que el modelo aprende reglas de coherencia (simbolos de ping y tasa de exito alineados, IPs validas) tras 5.000 iteraciones, lo que permite estudiar como un modelo pequeno interioriza restricciones de formato.
- Benchmark de referencia para modelos diminutos: util como linea base de perdida de validacion (0,151) frente a configuraciones alternativas de contexto e iteraciones en experimentos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta perdida de validacion en tres configuraciones de entrenamiento:

| Version | Mejor val loss | Cambio |
|---|---|---|
| Contexto 64 caracteres, 2.000 iteraciones | 0,195 | Formato correcto, pero reglas rotas (seis simbolos de ping, octetos IP mayores que 255) |
| Contexto 128 caracteres, 2.000 iteraciones | 0,161 | Menor perdida, mismos errores |
| Contexto 128 caracteres, 5.000 iteraciones | 0,151 | Simbolos de ping y tasa de exito coherentes, IPs validas |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 0,8M de parametros el checkpoint ocupa unos pocos megabytes.
- GPU recomendadas: no requiere GPU; el autor entreno y ejecuta en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU de portatil.
- Opciones de despliegue: unicamente el script `sample.py` de nanoGPT con PyTorch (`python sample.py --out_dir=out-netcfg --device=cpu --start="ACC-SW2#ping"`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al tratarse de un modelo de 128 caracteres de contexto y 0,8M de parametros, la inferencia en CPU es practicamente instantanea, pero no se publican cifras.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. Como referencia estructural, cualquier modelo GPT a nivel de caracter entrenado con nanoGPT sobre un corpus sintetico de dominio acotado seria equivalente en categoria; no se dispone de datos de terceros para una tabla comparativa.

## Limitaciones y advertencias

- El modelo no copia la IP introducida en el prompt a la linea "Sending ... to": genera una IP distinta. El autor indica que mas contexto y mas entrenamiento no corrigieron este comportamiento a este tamano.
- Solo conoce cuatro tipos de salida de comando y no puede ejecutar comandos ni consultar una red real.
- Las salidas parecen reales pero no lo son; nunca deben usarse como fuente de hechos sobre redes.
- La tokenizacion a nivel de caracter con vocabulario de 68 simbolos limita el modelo a la sintaxis de consola Cisco y a contextos de 128 caracteres.
- `ckpt.pt` y `meta.pkl` son ficheros pickle de Python: solo deben cargarse ficheros de confianza por el riesgo de ejecucion de codigo arbitrario.
- Licencia MIT: permite uso comercial, pero el modelo no ofrece garantias de correccion ni aptitud para produccion.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/samrdottech/tiny-network-cli-gpt
- nanoGPT (Karpathy): https://github.com/karpathy/nanoGPT
