# WaveCut/Dexterity

## Resumen

Dexterity es una cuantización de 3 bits de SteelmanLabs/Dexter-1-0.8B, un modelo de computer use y agentes GUI desarrollado originalmente por Steelman Labs y empaquetado por WaveCut para su extensión de Chrome homónima. El modelo resuelve el problema de controlar un navegador mediante acciones de ratón (mover, hacer clic, arrastrar) a partir de capturas de pantalla y una instrucción en lenguaje natural, actuando como un agente visual de tipo VLA (vision-language-action) que observa la pestaña activa y ejecuta gestos sobre ella.

La relevancia de este repositorio radica en que consigue reducir el checkpoint original de 4,4 GB en float32 a un único fichero de 338 MB mediante cuantización trellis-coded (TCQ, esquema QTIP) a 3,05 bits por peso con corrección de error basada en Hessianas (LDLQ), manteniendo la fidelidad de las acciones del modelo original. El runtime decodifica el trellis en la GPU y reconstruye matrices en f16, por lo que el coste por paso de inferencia es equivalente al del modelo sin cuantizar (unos 1,43 GB de VRAM, o 3,1 GB en GPUs sin `shader-f16`), mientras que la descarga y el almacenamiento se reducen drásticamente. Esto permite ejecutar el modelo íntegramente en local sobre WebGPU dentro de una extensión de navegador, sin enviar frames ni pesos a ningún servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo VLA (vision-language-action) con encoder de visión, merger y modelo de lenguaje; detalles internos de capas no disponibles |
| Parametros totales | 0,8B (según el modelo base SteelmanLabs/Dexter-1-0.8B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TCQ (trellis-coded quantization, esquema QTIP) a 3,05 bits por peso en capas lineales, encoder de visión y merger; tabla de embeddings a 3 bits por fila; normas, convoluciones y cabezas en f16/f32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle propietario `dexter-tcq3.bin` para el runtime WebGPU de Dexterity; no es un checkpoint de `transformers` |

## Arquitectura y entrenamiento

El modelo base Dexter-1-0.8B es un modelo de computer use de 0,8B parámetros que combina un encoder de visión, un módulo merger y un modelo de lenguaje para producir acciones de ratón sobre interfaces gráficas. La cuantización de este repositorio no introduce ningún fine-tuning: solo modifica la precisión de los pesos. Cada capa lineal del modelo de lenguaje, del encoder de visión y del merger se codifica con TCQ a 3,05 bits por peso, con corrección de error LDLQ basada en Hessianas calculadas sobre escenas de calibración; la tabla de embeddings se codifica fila a fila a 3 bits. Normas, convoluciones y cabezas permanecen en f16 o f32.

En tiempo de carga, la GPU decodifica el trellis y escribe matrices en f16, de modo que el coste computacional por paso coincide con el de los pesos en f16. El fichero `dexter-tcq3.bin` (337.570.304 bytes) se genera con `tools/export_tcq.py` a partir del checkpoint original y se verifica por SHA-256 en la primera ejecución de la extensión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Control de ratón sobre interfaces web: mover el puntero, hacer clic, arrastrar y seleccionar elementos a partir de capturas de pantalla y una instrucción en inglés.
- Agentes GUI y browser use: el modelo observa una pestaña y decide la siguiente acción de ratón; la extensión complementa las acciones que el modelo no cubre (escribir texto, pulsar teclas, hacer scroll en la posición del puntero).
- Razonamiento de un paso por instrucción: está optimizado para ejecutar una acción concreta por instrucción, nombrando el elemento visible y su ubicación.
- Ejecución local en WebGPU: los frames y los pesos permanecen en la máquina del usuario, sin envío a servidores.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de generación de texto libre, código, matemáticas, tool calling genérico ni modo de razonamiento extendido.

## Casos de uso

- Automatización de tareas repetitivas en el navegador: el modelo puede ejecutar secuencias de clics sobre páginas conocidas (formularios, paneles de administración) siguiendo instrucciones concretas en inglés, con la ventaja de que todo el procesamiento ocurre en local dentro de la extensión.
- Asistentes de accesibilidad para navegación web: un usuario con dificultades motoras puede dictar instrucciones como "click the Help menu" y el modelo mueve el puntero y hace clic, mientras la extensión gestiona la escritura y el scroll.
- Pruebas de interfaz asistidas por agente: en tareas de ComponentBench v2, el modelo ejecuta acciones de ratón sobre páginas en vivo; con prompts al estilo del planner del release original alcanzó 4 de 5 demos, lo que lo hace útil como componente de pruebas exploratorias de UI.
- Investigación en agentes VLA de bajo coste: al ocupar 338 MB y ejecutarse en WebGPU, sirve como banco de pruebas para estudiar cuantización extrema (3 bits) en modelos de acción sin necesidad de GPUs dedicadas.
- Demostraciones educativas de computer use en el navegador: el modelo permite mostrar en una charla o tutorial cómo un agente visual decide acciones de ratón sobre una página, con latencia de paso de unos 505 ms en un Apple M2 Max.
- Prototipado de extensiones de automatización personal: desarrolladores que quieran integrar un agente de ratón en su propio producto pueden reutilizar el bundle y el runtime de Dexterity como punto de partida, verificando la integridad del fichero por SHA-256.

## Benchmarks y rendimiento

Calidad frente al modelo float32, medido en MLX sobre 27 entradas retenidas (8 escenas sintéticas × 3 posiciones de puntero y 3 frames de paridad del repositorio Dexter), con el puntero medido en un frame de 1280×800:

| Metrica | Capas lineales a 3 bits | Tabla de embeddings a 3 bits |
|---|---|---|
| Distancia del puntero al float32, mediana | 2,24 px | 0,17 px |
| Distancia del puntero, p90 | 8,4 px | 0,81 px |
| Mismo gesto | 27 de 27 | 27 de 27 |
| Episodios en bucle cerrado con resultado distinto al float32 | 0 de 32 | 0 de 32 |

En bucle cerrado (32 episodios: 16 tareas × 2 puntos de inicio, sobre captura estática hasta el primer clic, según el protocolo de `StepPlayer`), tanto float32 como esta variante alcanzan éxito 0,75, clic 0,844 y 4,62 pasos. La mayor distancia de puntero observada, 256 px, corresponde a una entrada en la que el modelo elige entre dos elementos.

En la extensión, sobre un Apple M2 Max (Chrome for Testing 151, vídeo de pestaña):

| Prueba | Resultado |
|---|---|
| 16 tareas de una sola acción en páginas sintéticas | 15 aciertos en todas las ejecuciones; el fallo es un clic 2 px por debajo del elemento "Help"; mediana de paso ~505 ms |
| ComponentBench v2, 5 demos de componentes en páginas en vivo | 1 de 5 con los prompts del release literales; 4 de 5 con líneas al estilo del planner del release |
| Menú contextual | No superado: el modelo se detiene en la esquina del menú y no hace scroll |

El informe del proyecto compara esta variante con RTN, HQQ, GPTQ (con y sin rotación), OrbitQuant y TCQ a 2 y 4 bits. TCQ a 4 bits se acerca más al float32 en píxeles (mediana 0,68 px) pero cambia 2 de los 32 episodios y ocuparía unos 410 MB. Con el modelo de lenguaje a 2 bits, el éxito en bucle cerrado cae a 0,63–0,72.

## Requisitos de hardware

- VRAM estimada: unos 1,43 GB de memoria GPU en carga con `shader-f16`; unos 3,1 GB en GPUs sin `shader-f16`.
- GPU recomendadas: el modelo está pensado para WebGPU en navegador; se ha probado en Apple M2 Max con Chrome for Testing 151. No se han publicado pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: por su huella de 1,43 GB, cabe en cualquier GPU de consumo con soporte WebGPU y `shader-f16`; no hay lista oficial de GPUs verificadas más allá del M2 Max.
- Opciones de despliegue: runtime WebGPU propio de Dexterity (extensión de Chrome y runtime en `github.com/iamwavecut/Dexterity`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `dexter-tcq3.bin` no es un checkpoint estándar.
- Latencia y throughput: mediana de paso de aproximadamente 505 ms en Apple M2 Max; no se han publicado cifras de throughput para otras plataformas.
- Plataformas: probado solo en macOS arm64; el resto de plataformas no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| WaveCut/Dexterity (este) | 0,8B (3,05 bits TCQ) | No disponible | Bundle WebGPU, 338 MB | Apache 2.0 | Cuantización de Dexter-1; ejecución local en Chrome |
| SteelmanLabs/Dexter-1-0.8B | 0,8B | No disponible | Checkpoint original (4,4 GB float32; 1,71 GB f16 con embeddings) | No disponible | Modelo base sin cuantizar |
| Otros modelos de computer use / GUI agents | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo rinde mejor con una acción de ratón concreta por instrucción; hay que nombrar el elemento visible y su ubicación.
- No tiene capacidad de teclado: la extensión gestiona la escritura, las teclas y el scroll en la posición del puntero.
- Probado solo en macOS arm64; el resto de plataformas no está verificado.
- El formato de pesos es específico del runtime de Dexterity; no se puede cargar directamente en `transformers`, vLLM ni llama.cpp.
- En ComponentBench v2 solo supera 1 de 5 demos con los prompts originales y 4 de 5 con prompts al estilo del planner; el menú contextual falla porque el modelo no hace scroll dentro del menú.
- La cuantización a 2 bits degrada el éxito en bucle cerrado a 0,63–0,72, por lo que 3 bits es el mínimo práctico documentado.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos; al ser un modelo de acción sobre píxeles, los errores se manifiestan como clics desplazados (hasta 256 px en una entrada ambigua) o gestos incorrectos.
- Solo soporta inglés.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base SteelmanLabs/Dexter-1-0.8B, cuya licencia no se detalla en la información disponible.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Dexterity
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Página del proyecto: https://iamwavecut.github.io/Dexterity/
- Repositorio GitHub: https://github.com/iamwavecut/Dexterity
- Instrucciones de instalación: https://github.com/iamwavecut/Dexterity#install
- Informe con todas las mediciones: https://github.com/iamwavecut/Dexterity/blob/main/research/README.md
- Chrome Web Store: https://chromewebstore.google.com/detail/ckcmmndmadbpgfglmnccdbdlhabndoml
- ZIP de la extensión: https://iamwavecut.github.io/Dexterity/download/dexterity-0.1.0.zip
- Créditos multimedia: https://github.com/iamwavecut/Dexterity/blob/main/release/media/CREDITS.md
