# sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA

## Resumen

LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA es un paquete (kit) para Windows que distribuye una cuantizacion GGUF de alta precision (UD-Q6_K_XL) del modelo Qwen4-35B-A3B en su variante "abliterated" de SC117, junto con el adaptador Loop de Strata. El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con arquitectura MoE y 3.000 millones de parametros activos (la denominacion "A3B" del identificador), orientado a generacion de texto local.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B en una GPU de consumo (los datos del autor se obtuvieron en una RTX 5070 Ti de 16 GB con 32 GB de RAM) gracias a la cuantizacion Q6_K_XL y al motor Strata con decodificacion especulativa y adaptador Loop. El repositorio es una model card y un instalador: no aloja los pesos, que se descargan aparte (52,2 GB de shards GGUF originales) desde el repositorio de SC117.

Los datos disponibles son escasos: no hay licencia, idiomas ni benchmarks academicos publicados; la informacion se limita a las prestaciones locales medidas por el autor y a las instrucciones de despliegue del kit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del identificador Qwen4-35B-A3B; detalles de capas no disponibles) |
| Parametros totales | 35B (segun identificador) |
| Parametros activos | 3B (segun identificador "A3B") |
| Longitud de contexto | 134.144 tokens (ventana usada en los benchmarks del autor); contexto inicial del kit: 8.192 tokens |
| Tipos de cuantizacion | GGUF UD-Q6_K_XL (opcion de mayor precision frente a IQ4 y Q5 del mismo kit) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (shards, 52,2 GB) |
| Modelo base | SC117/Qwen4-35B-A3B-abliterated-UD-GGUF |
| Variante | Abliterated + adaptador Loop (Strata) |
| Motor de ejecucion | Strata 0.2.42 / Control 0.1.94, q4-lite CUDA 13 engine 0.1.94 |
| Plataforma | Windows 64 bits, driver NVIDIA compatible con CUDA 13 |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen4-35B-A3B, es decir, un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token. La variante "abliterated" de SC117 elimina la direccion de rechazo en los pesos, lo que reduce las negativas del modelo a peticiones sensibles. Sobre esa base, el kit aplica el adaptador oficial Strata Loop (Qwen4-35B-A3B-Strata), que introduce un modo de razonamiento iterativo: el Loop ×2 con Auto drafting ejecuta dos pasadas con borrador automatico para mejorar la calidad a costa de throughput.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones de atencion (atencion lineal, GQA, etc.) mas alla de lo que implica el identificador del modelo. El kit incorpora mecanismos de despliegue especificos: decodificacion especulativa (`--spec 2` minimo, forzado por el instalador v1.3 en lanzamientos single-pass nativos), la variable `STRATA_PREFILL_LAYER_MAJOR=0` para prefill por capas y un workaround local de `--prefill` en Loop T2 (configuracion verificada, validacion GPU completa en Q6 pendiente en 0.1.94).

## Capacidades

- Generacion de texto con ventana de contexto de hasta 134.144 tokens en las pruebas del autor.
- Razonamiento iterativo mediante el adaptador Loop de Strata (modo ×2 con Auto drafting por defecto; ×1 para mayor throughput).
- Modo single-pass nativo sin adaptador Loop (con `--spec 2` minimo forzado por el instalador).
- Servidor de API local compatible con OpenAI en `http://127.0.0.1:8194/v1`, con ID de modelo `qwen4-35b-a3b-aether-abliterated-ud-q6_k_xl`.
- Integracion con la aplicacion ShaetherLm mediante perfil JSON generado (Settings → Connection → Strata).
- Variante abliterated: menor tasa de rechazo ante peticiones que el modelo base rechazaria.
- Capacidades de codigo, matematicas, tool calling o vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (la model card incluye una seccion en frances, pero no declara idiomas soportados por el modelo).

## Casos de uso

- Asistente local de contexto largo: con 134.144 tokens de ventana, el modelo puede procesar documentacion extensa (manuales, expedientes, repositorios) en una sola pasada en un equipo de escritorio con RTX 5070 Ti de 16 GB.
- Razonamiento iterativo de calidad: el modo Loop ×2 con Auto drafting esta pensado para tareas donde prima la calidad sobre la velocidad (analisis, redaccion tecnica), a 43,8 tok/s de generacion y 157 tok/s de lectura en la configuracion medida.
- Generacion de texto a maxima velocidad local: el modo ×1 alcanza 58,7 tok/s de generacion y 263 tok/s de lectura, adecuado para chat interactivo o generacion de borradores.
- Integracion en pipelines con API local compatible con OpenAI: el endpoint en el puerto 8194 permite conectar clientes existentes sin modificar codigo, siempre que se use un unico metodo de lanzamiento y se cierre el servidor IQ4 (comparten puerto).
- Investigacion sobre modelos abliterated: la variante permite estudiar el comportamiento de un MoE de 35B sin capa de rechazo en un entorno controlado y offline.
- Pruebas de cuantizacion y motores de inferencia: el kit compara Q6_K_XL frente a IQ4 y Q5 del mismo modelo, util para evaluar el compromiso precision/velocidad/memoria (26,9-28,8 GiB de RAM en Q6).
- Despliegue en estaciones Windows con GPU de consumo: el instalador automatiza descarga, verificacion SHA-256 de los 52,2 GB de shards y configuracion del motor CUDA 13.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones locales de rendimiento del kit:

| Configuracion | Lectura (tok/s) | Generacion (tok/s) | RAM (GiB) |
|---|---:|---:|---:|
| Loop ×1 | 263 | 58,7 | 26,9 |
| Loop ×2 (por defecto) | 157 | 43,8 | 28,8 |

Entorno de medida: RTX 5070 Ti (16 GB VRAM), 32 GB RAM, Windows, Strata engine 0.1.89, ventana de 134.144 tokens. Son medias de peticiones completadas, no velocidades garantizadas; la longitud del prompt, la reutilizacion de cache y la configuracion afectan al rendimiento.

## Requisitos de hardware

- VRAM: no se indica un minimo de VRAM en la model card; el kit se valida en una RTX 5070 Ti de 16 GB.
- RAM: 26,9 GiB (Loop ×1) y 28,8 GiB (Loop ×2) medidos con 32 GB de RAM instalados.
- Disco: al menos 90 GB libres en una carpeta SSD escribible; descarga de 52,2 GB de shards GGUF.
- GPU recomendadas: RTX 5070 Ti (16 GB) es la unica configuracion validada por el autor. Otras GPU NVIDIA con CUDA 13 no estan documentadas.
- GPU de consumo: cabe en una RTX 5070 Ti de 16 GB con 32 GB de RAM, segun las mediciones del autor. No se documenta comportamiento en GPU con menos VRAM.
- Software: Windows de 64 bits, driver NVIDIA compatible con CUDA 13, Strata 0.2.42, Control 0.1.94, q4-lite CUDA 13 engine 0.1.94.
- Opciones de despliegue: kit Windows v1.3 (INSTALL.cmd / START.cmd), servidor Strata con API compatible con OpenAI en el puerto 8194, o la aplicacion ShaetherLm mediante perfil JSON. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 58,7 tok/s (×1) y 43,8 tok/s (×2) de generacion; 263 y 157 tok/s de lectura, respectivamente, en el entorno medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este kit (Qwen4-35B-A3B abliterated Q6_K_XL + Strata Loop) | 35B totales / 3B activos | 134.144 tokens (medido) | 58,7 tok/s gen. (×1), 43,8 tok/s gen. (×2) en RTX 5070 Ti | no disponible | Hugging Face (model card) + kit en GitHub ShaetherLm v1.6.3 |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (base) | 35B / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Variantes IQ4 y Q5 del kit ShaetherLm | 35B / 3B activos | no disponible | no disponible (menor precision, menor uso de disco/RAM) | no disponible | GitHub ShaetherLm |

No hay datos suficientes para comparar con modelos de terceros de la misma categoria; la unica comparacion documentada es interna entre cuantizaciones (Q6 frente a IQ4 y Q5) y entre modos (×1 frente a ×2).

## Limitaciones y advertencias

- El repositorio no contiene los pesos: es una model card; los shards GGUF deben descargarse por separado (52,2 GB) desde SC117/Qwen4-35B-A3B-abliterated-UD-GGUF.
- Licencia no declarada: no puede asumirse uso comercial sin verificar las condiciones del modelo base Qwen4 y del adaptador Strata.
- Al ser una variante abliterated, la eliminacion de la direccion de rechazo puede aumentar la probabilidad de respuestas a peticiones sensibles o inapropiadas; no es recomendable para productos expuestos a usuarios sin moderacion adicional.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad ni de benchmarks.
- Las cifras de rendimiento son medias del autor en un entorno concreto (RTX 5070 Ti, 32 GB RAM, Strata 0.1.89) y no estan garantizadas; el tamano del prompt, la cache y la configuracion las modifican.
- Validacion pendiente: el workaround local de `--prefill` en Loop T2 esta verificado en configuracion pero la validacion completa en GPU con Q6 queda pendiente en la version 0.1.94.
- Conflicto de puerto: los kits IQ4 y Q6 usan el puerto 8194 por defecto; hay que cerrar el servidor IQ4 antes de lanzar el Q6.
- Requisitos estrictos de plataforma: solo Windows de 64 bits con CUDA 13; no se documenta soporte en Linux ni en macOS.
- Idiomas soportados no declarados: no debe asumirse calidad multilingue.
- El repositorio tiene 0 descargas y 1 like en el momento de redactar la ficha, lo que indica adopcion muy limitada y escasa verificacion por terceros.
- Rendimiento de referencia del autor frente a la model card de SC117: no se dispone de comparacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA
- Pesos base (UD-Q6_K_XL): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/main/UD-Q6_K_XL
- Adaptador oficial Strata Loop: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Release ShaetherLm 1.6.3: https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.6.3
- Guia del kit para Windows: https://github.com/sebast242-creator/Qwen4-35B-Abliterated-Q6-Loop-Strata-for-Windows
- Strata 0.2.42 / Control 0.1.94: https://github.com/Niko1221/Strata/releases/tag/v0.2.42
- Captura consola Q6 ×1: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA/blob/main/q6%20x1.png
- Captura consola Q6 ×2: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA/blob/main/q6%20x2.png
