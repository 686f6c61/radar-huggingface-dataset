# ryugyosoft/onwx-music

## Resumen

onwx-music es una aplicación de escritorio para Windows 11 que permite generar música a partir de texto ejecutando íntegramente el pipeline de inferencia en la NPU XDNA2 de los procesadores AMD Ryzen AI 300 y Ryzen AI Max. No se distribuye como un modelo aislado, sino como un motor de inferencia y una interfaz de tipo panel de hardware que orquesta los distintos componentes de ACE-Step 1.5 turbo y XL turbo: el codificador de texto (Qwen3-Embedding-0.6B), el codificador de letras, el DiT (24 capas en turbo, 32 en XL turbo) con un sampler de 8 pasos y el decodificador VAE.

El proyecto lo desarrolla ryugyosoft y se publica bajo licencia Apache 2.0. Su relevancia radica en que demuestra la viabilidad de la generación musical local sin GPU dedicada: solo la tokenización, la generación de ruido y la escritura de WAV quedan en CPU, mientras que las cargas pesadas de red neuronal se ejecutan en la NPU. El repositorio tiene un tamaño de 0,0 GB porque los pesos se descargan aparte desde la propia aplicación (turbo, unos 4,3 GB; XL turbo, unos 7,1 GB).

La aplicación incluye tres modos operativos: generación de una pista con control de tempo, tonalidad, estilo, estructura y semilla; un modo BGM de música de fondo infinita que encadena pistas con crossfade; y un historial que guarda cada pista con sus parámetros en JSON. La interfaz está disponible en japonés, inglés y chino simplificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ACE-Step 1.5 (codificador de texto Qwen3-Embedding-0.6B, codificador de letras, DiT con sampler de 8 pasos, decodificador VAE) ejecutado en NPU XDNA2 |
| Parametros totales | DiT de 1,5 mil millones (turbo) o 4 mil millones (XL turbo); total del pipeline no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limite practico: pistas de 10 a 600 segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones, ingles (entrada de texto y letras); interfaz tambien en chino simplificado |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (descarga gestionada por la aplicacion; tamano turbo ~4,3 GB, XL turbo ~7,1 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es ACE-Step 1.5, un sistema texto-a-audio de difusion que combina un codificador de texto basado en Qwen3-Embedding-0.6B, un codificador de letras, un transformer de difusion (DiT) y un decodificador VAE. onwx-music no reentrena el modelo: su aportacion es un motor de inferencia que reparte todos los módulos neuronales en la NPU XDNA2 de AMD, con el DiT configurado para un sampler de 8 pasos en las variantes turbo. La variante turbo usa un DiT de 24 capas y 1,5 mil millones de parámetros; la XL turbo, de 32 capas y 4 mil millones.

Los detalles de entrenamiento de ACE-Step 1.5 (número de tokens, composición del dataset, uso de RLHF o DPO) no se detallan en la información proporcionada. La model card sí menciona que el sistema oficial emplea un modelo de lenguaje denominado "5Hz LM" para reescribir y planificar los prompts antes de la generación, capacidad que onwx-music todavía no incorpora. El control de la generación se realiza mediante prompts en inglés, etiquetas de estructura (intro, verso, estribillo, puente, outro) y parámetros deterministas por semilla.

## Capacidades

- Generación de música a partir de descripciones de texto en inglés, con control de género, estado de ánimo, instrumento principal, textura, época, producción y groove.
- Control explícito de tempo (BPM o automático), compás, tonalidad y escala (mayor o menor).
- Generación con voz cantada o instrumental; selección de idioma de la letra y tipo de voz.
- Generación de letras con estructura manual o automática, incluyendo etiquetas de sección enriquecidas con adjetivos derivados del estilo.
- Determinismo por semilla: misma semilla y misma configuración producen la misma pista.
- Modo BGM de generación continua con crossfade configurable (0 a 12 segundos), precarga de la siguiente pista y condiciones de parada por número de pistas, horas o espacio en disco.
- Exportación de audio en WAV y FLAC, con historial de parámetros en JSON y reutilización de configuraciones.
- Interfaz multilingüe (japonés, inglés, chino simplificado) y acceso desde otros equipos de la red local.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Música de fondo para streaming y vídeo: el modo BGM genera pistas de forma continua con crossfade y las encadena sin intervención, lo que permite mantener una emisión musical ininterrumpida en un equipo sin GPU dedicada.
- Composición de bandas sonoras para juegos independientes: los controles de género, estado de ánimo, época y estructura permiten generar variaciones temáticas coherentes por semilla para distintos niveles o escenas.
- Prototipado rápido de ideas musicales: con tiempos de generación de 15 segundos para pistas de 30 segundos en turbo, un compositor puede iterar sobre decenas de variantes antes de decidir una dirección.
- Producción de jingles y sintonías cortas: las pistas de 10 a 30 segundos con control de tempo, tonalidad y voz encajan en cuñas publicitarias o identificadores de podcast.
- Generación de música adaptada a una letra existente: el modo de letras con estructura manual permite fijar el orden de las secciones y ajustar el acompañamiento instrumental alrededor del texto.
- Entornos con requisitos de privacidad o sin conectividad: al ejecutarse íntegramente en local sobre la NPU, no requiere enviar prompts ni audio a servicios externos, lo que resulta adecuado para estudios con material confidencial.
- Creación de catálogos de audio para aplicaciones: la exportación en WAV y FLAC junto con el historial en JSON facilita la trazabilidad de parámetros y la integración en pipelines de assets.

## Benchmarks y rendimiento

La model card no publica métricas de calidad musical (FAD, CLAP score u otras). Sí ofrece datos de latencia de generación en un Ryzen AI Max+ 395:

| Modelo y duracion | Tiempo total | Codificacion | Difusion | Decodificacion |
|---|---|---|---|---|
| turbo 30 s | ~15 s | 3,3 s | 7,7 s | 3,8 s |
| turbo 120 s | ~30 s | 3,5 s | 12,2 s | 14,5 s |
| turbo 180 s | ~41 s | no disponible | no disponible | no disponible |
| XL turbo 30 s | ~22 s | 4,7 s | 13,3 s | 3,8 s |
| XL turbo 120 s | ~46 s | 4,7 s | 26,3 s | 14,5 s |
| XL turbo 300 s | ~105 s | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- NPU XDNA2 integrada en AMD Ryzen AI 300 o Ryzen AI Max, con el driver de NPU correspondiente.
- Sistema operativo Windows 11; se ha preparado compatibilidad con Ubuntu (amdxdna + XRT) pero no se ha probado.
- Memoria del sistema: 16 GB o más. Consumo durante la generación de aproximadamente 4 GB con turbo y 7 a 8 GB con XL turbo; en reposo, unos 2 GB.
- Espacio en disco: 4,3 GB para turbo y 7,1 GB para XL turbo, más el espacio de caché e historial.
- No requiere GPU dedicada; la carga neuronal se ejecuta en la NPU y solo la tokenización, el ruido y la escritura de WAV usan la CPU.
- Opciones de motor: NPU (por defecto), CPU o DUMMY, seleccionables en la configuración.
- La opción KEEP ENC mantiene el codificador cargado en la NPU entre pistas, ahorrando alrededor de 1 segundo por canción a cambio de unos 2 GB adicionales de memoria.
- El despliegue se realiza mediante un instalador de PowerShell que instala la aplicación en `%LOCALAPPDATA%\onwx-music`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onwx-music (ACE-Step 1.5 turbo / XL turbo) | DiT 1,5 B / 4 B | Pistas de 10 a 600 s | NPU XDNA2 (AMD Ryzen AI) | Apache 2.0 | Hugging Face, instalador Windows |
| ACE-Step 1.5 oficial | No disponible en la informacion | No disponible | GPU / CPU | No disponible en la informacion | Referenciado en la model card |
| Modelos texto-a-musica con GPU dedicada | No disponible en la informacion | No disponible | GPU CUDA | No disponible en la informacion | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los prompts funcionan mejor en inglés; las frases largas en japonés suelen producir resultados alejados de la intención.
- Algunos géneros se generan con más fidelidad que otros; la model card reconoce que existen estilos problemáticos sin especificarlos.
- No incorpora el modelo de planificación "5Hz LM" del sistema oficial, por lo que no reescribe ni estructura los prompts automáticamente.
- No admite audio de referencia para fijar el timbre de la voz ni continuación de una pista anterior.
- El modo LAN no tiene autenticación; solo debe usarse en redes de confianza.
- Riesgo de resultados incoherentes en combinaciones de estilo contradictorias, aunque la interfaz avisa con el indicador CLASH.
- Dependencia de hardware muy específica (NPU XDNA2 y driver de AMD en Windows 11); el soporte en Linux no está verificado.
- No se documentan sesgos del modelo base ni evaluaciones de seguridad; la licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- El repositorio no contiene los pesos; la descarga depende de la disponibilidad de los servidores del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/onwx-music
- README en inglés: https://huggingface.co/ryugyosoft/onwx-music/blob/main/README_en.md
- Instalador para Windows: https://huggingface.co/ryugyosoft/onwx-music/resolve/main/install.ps1
