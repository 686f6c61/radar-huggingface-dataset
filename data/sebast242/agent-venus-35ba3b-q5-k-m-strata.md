# sebast242/Agent-Venus-35BA3B-Q5-K-M-STRATA

## Resumen

Agent-Venus 35BA3B Q5_K_M STRATA es una distribucion de pesos en formato GGUF del modelo Agent-Venus 35BA3B, publicada por el usuario sebast242 bajo el proyecto ShaetherLm. El modelo combina generacion de texto, uso de herramientas y capacidad de vision (image-text-to-text) y esta empaquetado especificamente para ejecutarse en local en Windows mediante el stack Strata (kit de instalacion con CUDA 13, motor de inferencia propio y una aplicacion de escritorio llamada ShaetherLm).

La nomenclatura indica una arquitectura MoE de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, etiquetada como qwen4-35b-a3b, por lo que deriva de la familia Qwen 4. El repositorio no incluye pesos utilizables por si mismo: su tamano es de 0,0 GB y toda la distribucion se realiza a traves de un kit externo de aproximadamente 43,45 GB (115 GiB de espacio libre en SSD) para instalacion limpia, o de 1,68 GB si se reutilizan pesos existentes.

Es relevante porque ilustra el patron actual de despliegue de agentes locales con vision en hardware de consumo: 16 GB de VRAM y 32 GB de RAM en una RTX 5070 Ti, con ventana de contexto de 65.536 tokens en el perfil de vision (133.120 en el perfil de texto), projectores de imagen en BF16 y un motor de inferencia con cuantizacion Q5_K_M para los pesos del transformador y cuantizacion int8 para la cache KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), etiquetada como qwen4-35b-a3b; encoder de imagen BF16 adicional para vision |
| Parametros totales | 35B (segun la model card) |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | 65.536 tokens en el perfil Vision; 133.120 tokens en el perfil Text |
| Tipos de cuantizacion | Q5_K_M para el modelo de lenguaje; int8 en la cache KV; projector de imagen BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (empaquetado dentro de un kit de instalacion de Strata para Windows) |

## Arquitectura y entrenamiento

El modelo es un transformador de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos, lo que reduce el coste de inferencia por token al activar solo una fraccion de los parametros. Incluye un encoder de imagen en BF16 que codifica cada imagen en 512 tokens, lo que permite concatenar contexto visual con texto dentro de la misma ventana y usar el modelo como image-text-to-text. El perfil de vision recorta el contexto a 65.536 tokens, mientras que el perfil exclusivamente textual alcanza 133.120 tokens.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, las fases de ajuste (RLHF, DPO) ni el mecanismo de atencion concreto. Por los identificadores de la model card, el modelo base mas probable es un Qwen 4 35B-A3B, pero el autor no documenta el proceso de entrenamiento original. En el plano del sistema, si se documenta la innovacion de despliegue: el motor Strata (Control 0.1.101, modulo de inferencia q4-lite CUDA 13 engine 0.1.101) usa decodificacion determinista en las pruebas publicadas, encoding dinamico de imagen en GPU con fallback a CPU y liberacion de la VRAM del projector tras el encoding.

## Capacidades

- Generacion de texto y conversaciones multi-turno con contexto de hasta 133.120 tokens en el perfil de texto.
- Uso de herramientas (tool-use) y function calling, orientado a agentes locales.
- Razonamiento en modo "High" de forma predeterminada en los kits publicados.
- Entrada de imagenes: lectura de capturas de pantalla y archivos de imagen, con 512 tokens por imagen.
- Extraccion de coordenadas de pixel sobre imagenes para tareas de interfaz (la prueba documentada devuelve el centro del boton azul en una imagen de 800x480 como (590, 160)).
- Control de escritorio en Windows a traves de ShaetherLm 1.8.0 (inspeccionar, hacer clic, desplazar o escribir en una ventana autorizada), con perfil local de Agent-Venus Vision; F8 revoca el acceso.
- Codigo y funciones de agente, segun la model card ("coding, agent tools and long conversations").
- Matematicas y multilingue: no documentado de forma especifica en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio: el modelo puede analizar una captura de pantalla y devolver coordenadas de elementos de la interfaz (se verifico con un boton en una imagen 800x480), lo que permite a ShaetherLm ejecutar clics o escritura sobre una ventana autorizada mediante el perfil Agent Desktop.
- Agentes locales de codigo: con tool-use y una ventana de 133.120 tokens, el modelo puede mantener el contexto de un repositorio en un IDE y encadenar llamadas a funciones en conversaciones largas sin salir del equipo.
- Asistente de soporte tecnico con capturas de pantalla: el usuario adjunta una imagen de un error y el modelo, con 512 tokens de contexto visual, describe el problema y propone pasos concretos en el mismo turno.
- Analisis de documentacion visual: lectura de tablas, capturas de paneles de configuracion o diagramas en local, sin enviar la imagen a un servicio en la nube si "Read images" esta activado.
- Conversaciones largas de investigacion: el perfil de texto, con 133.120 tokens, permite cargar articulos o transcripciones extensas y responder preguntas sobre ellos con un modelo de 3B parametros activos.
- API local compatible con OpenAI: los kits exponen `http://127.0.0.1:8200/v1` (perfil Vision) y `http://127.0.0.1:8199/v1` (perfil Text), lo que permite conectar el modelo a scripts o clientes existentes que esperan la API de OpenAI sin conectividad externa.
- Validacion de interfaz en pruebas de QA: generar capturas de una aplicacion y pedir al modelo que compruebe la presencia y la posicion de un boton concreto antes de ejecutar un test automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los unicos datos de rendimiento son mediciones internas del motor local en Windows, con RTX 5070 Ti (16 GB), 32 GB de RAM y 138.240 tokens de contexto configurado, sobre tres peticiones sinteticas de aproximadamente 12.000 tokens de prompt y 384 tokens generados, con muestreo determinista y una sola ejecucion por version:

| Metrica | Motor 0.2.47 | Motor 0.2.49 |
|---|---:|---:|
| Lectura de prompt (tok/s) | 1.143,4 | 1.391,1 |
| Generacion (tok/s) | 99,3 | 91,5 |
| Tiempo total del motor (s) | 43,1 | 38,5 |
| Vision en CPU (una imagen, s) | 9,17 | 10,50 |

Se documenta tambien una prueba puntual de vision con el projector en CPU que alcanzo 79 tok/s de generacion y devolvio las coordenadas exactas del boton. El autor advierte que estas mediciones no miden calidad de respuesta ni retencion de contexto largo, y que el rendimiento con vision en GPU y con doble GPU no se midio.

## Requisitos de hardware

- VRAM: aproximadamente 16 GB para el modelo Q5_K_M en el perfil de vision; la cache KV usa int8. El projector de imagen en BF16 se carga de forma dinamica en GPU y libera su VRAM tras el encoding.
- RAM: 32 GB recomendados (configuracion de referencia del autor).
- GPU de referencia: RTX 5070 Ti de 16 GB, validada por el autor. No hay datos publicados para A100, H100 u otras GPU de centro de datos.
- GPU de consumo: el modelo cabe en una GPU de 16 GB; no se documenta si cabe en tarjetas de 12 GB u 8 GB con Q5_K_M.
- Espacio en disco: 43,45 GB de descarga y 115 GiB libres en SSD para una instalacion limpia; 1,68 GB de descarga y 5 GiB libres si se reutiliza un kit existente.
- Sistemas operativos: Windows 11 (referencia); el kit emplea CUDA 13 y el motor q4-lite de Strata. No se documenta soporte para Linux o macOS.
- Despliegue: kit de Strata (motor propio, con `START.cmd` para uso como API independiente) y la aplicacion ShaetherLm 1.8.0. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI; los formatos se empaquetan en los kits del proyecto.
- Latencia y throughput: alrededor de 91-99 tok/s de generacion y 1.143-1.391 tok/s de lectura de prompt en la RTX 5070 Ti; 9-10,5 s de encoding de una imagen en CPU. El arranque queda excluido de las cifras del motor.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus 35BA3B Q5_K_M STRATA | 35B / 3B (segun model card) | 65.536 (Vision) / 133.120 (Text) | Si, encoder BF16, 512 tokens por imagen | no disponible | Repositorio de 0,0 GB; pesos via kit de Strata en GitHub |
| Qwen 4 35B-A3B (modelo base presumible) | 35B / 3B | no disponible en la informacion proporcionada | no confirmado | no disponible | no disponible |
| Alternativas MoE de ~30-35B en GGUF (familia Qwen 3, Mixtral, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos en la informacion proporcionada para establecer una comparativa cuantitativa de rendimiento; la comparacion se limita a los datos de la model card de este repositorio.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos (0,0 GB); la instalacion depende de los kits alojados en GitHub y del software Strata/ShaetherLm, no de la integracion estandar de `transformers`.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; hay que consultar al autor antes de integrarlo en produccion.
- Idiomas soportados no documentados.
- La cuantizacion Q5_K_M y la cache KV en int8 implican perdida de precision frente a BF16; no hay evaluaciones publicadas de esa degradacion.
- Los datos de rendimiento proceden de una sola ejecucion por version, con tres peticiones sinteticas, y el propio autor advierte que no miden calidad de respuesta ni retencion de contexto largo.
- La validacion del kit actual es offline (paquete y plan de lanzamiento) y, segun la model card, "no establece rendimiento de inferencia en GPU".
- La prueba de vision documentada es un caso unico (una imagen, un boton); no constituye una evaluacion de robustez del sistema de vision.
- Con "Read images" desactivado en ShaetherLm, el analisis de imagen recurre al servicio en la nube de Groq y requiere clave de API; si se activa, el fallo se reporta localmente sin enviar la imagen a Groq.
- El control de escritorio puede actuar sobre ventanas autorizadas; conviene revisar los permisos y usar F8 para revocar el acceso.
- El motor 0.2.49 reduce el tiempo total frente a 0.2.47 pero baja el throughput de generacion de 99,3 a 91,5 tok/s; el autor recomienda conservar el kit antiguo si rinde mejor.
- Las pruebas se limitan a Windows 11 con una unica GPU de 16 GB; no se documenta comportamiento en Linux, macOS, doble GPU ni vision acelerada por GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sebast242/Agent-Venus-35BA3B-Q5_K-M-STRATA
- Releases de ShaetherLm 1.8.0 (kits de instalacion): https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.8.0
- Guia de instalacion en GitHub: https://github.com/sebast242-creator/Agent-Venus-35BA3B-Q5-K-M-Strata-for-Windows
- Space de ShaetherLm: https://huggingface.co/spaces/sebast242/ShaetherLm
- SHA-256 del kit de vision v1.3: https://github.com/sebast242-creator/ShaetherLm/releases/download/1.8.0/ShaetherLm_Strata_Agent-Venus-35BA3B-Q5_K_M_VISION_Windows_Kit_v1.3.zip.sha
- Guia ilustrada en ingles (PDF): https://github.com/sebast242-creator/ShaetherLm/blob/main/ShaetherLm_V1.8.0_Guide_EN.pdf
- Guia en frances (PDF): https://github.com/sebast242-creator/ShaetherLm/blob/main/ShaetherLm_V1.8.0_Guide_FR.pdf
