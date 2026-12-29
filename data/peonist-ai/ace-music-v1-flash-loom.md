# peonist-ai/ace-music-v1-flash-loom

## Resumen

ACE Music V1 Flash Loom es un paquete de despliegue del modelo de generación de música a partir de texto ACE Music V1 Flash, desarrollado originalmente por TimeDomain, Inc. y empaquetado por peonist-ai para ejecutarse sin PyTorch en hardware AMD Strix Halo (gfx1151) mediante el runtime halogen (Loom). Genera audio musical estéreo a 48 kHz, tanto instrumental como con letra cantada, a partir de un prompt de estilo y, opcionalmente, letra con etiquetas de sección.

El paquete no entrena un modelo nuevo: reutiliza los pesos del modelo base (revisión `24af681c6be59f85cca8213a898de2e0b854ea04`) sin cambios bajo `weights/` y solo modifica el decodificador de audio (`parameter/decoder_f16.safetensors`), convirtiendo sus pesos de convolución y matrices a 16 bits y reorganizando el layout de memoria de las convoluciones mediante `prepare_weights.py`. El repositorio ocupa 10,2 GB.

Su relevancia es de infraestructura: muestra un camino de inferencia de música generativa sobre aceleradores de AMD sin pila de PyTorch, con cifras medidas de latencia en el propio dispositivo, lo que interesa a quien despliega modelos de audio en hardware consumer o de gama integrada en lugar de GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el paquete incluye un decodificador de audio basado en convoluciones y un DiT bidireccional de 2B citado en las mediciones, mas un componente LM de planificacion y un SpecDecoder |
| Parametros totales | No disponible (se menciona un DiT bidireccional de 2B; total del pipeline no indicado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (ventana de grano = 256 frames citada en las mediciones del DiT) |
| Tipos de cuantizacion | Pesos del decodificador convertidos a 16 bits (f16); el resto de cuantizaciones no disponible |
| Idiomas soportados | No disponibles; la API admite codigo de idioma vocal, con valores por defecto `"en"` / `"zxx"` |
| Licencia | ACE Music v1 Flash Community License Agreement (`license: other`, `license_name: ace-music-v1-flash-community-license`) |
| Formato de pesos | safetensors (`weights/`, `parameter/decoder_f16.safetensors`) |

## Arquitectura y entrenamiento

Los datos disponibles describen un pipeline de varias etapas: un modulo LM que planifica atributos musicales (duración, BPM, compás, tonalidad, letra), un DiT bidireccional de 2B que opera sobre ventanas de 256 frames con 16 pasos NFE (AB3), un decodificador de audio convolucional que convierte la representacion latente en audio estéreo a 48 kHz (procesando fragmentos de 5,12 s) y un SpecDecoder. El paquete Loom solo altera el decodificador: pesos de convolucion y matrices pasados a 16 bits y convoluciones en otro layout de memoria.

No se especifica en la informacion proporcionada la arquitectura exacta del codificador de texto, el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. El modelo base fue entrenado por TimeDomain, Inc. (https://acemusic.ai); este repositorio es un reempaquetado de inferencia, no un entrenamiento nuevo.

## Capacidades

- Generacion de musica estéreo a 48 kHz a partir de un prompt de estilo en texto libre.
- Generacion instrumental (`"[Instrumental]"`) o con letra cantada etiquetada por secciones.
- Control de atributos musicales: duración en segundos, BPM, compás (`"4/4"`, `"3/4"`), tonalidad (`"D major"`, `"A minor"`) y codigo de idioma vocal.
- Planificacion automatica de duración, BPM, compás y tonalidad por el modulo LM cuando no se especifican.
- Salida en WAV o PCM, con soporte de streaming PCM (`"stream": true`).
- Control de muestreo del LM: `temperature`, `top_k`, `top_p`, `penalty`, `window`, `repeat_limit`; pasos del DiT (`steps`, por defecto 16).
- Reproducibilidad mediante semilla RNG Threefry de 64 bits.
- Exposicion mediante API compatible con `/v1/audio/speech`.
- No disponible: tool calling, function calling, capacidades de agente, vision, audio a texto o razonamiento conversacional.

## Casos de uso

- Generacion de pistas instrumentales para librerias musicales: un prompt de estilo con `"lyrics": "[Instrumental]"` produce un WAV a 48 kHz directamente utilizable en montaje, sin pasos de conversion ni PyTorch.
- Produccion de maquetas con voz guiada por letra: se envia letra con etiquetas de sección y el idioma vocal deseado (`language`), obteniendo una mezcla estéreo referencial para compositores.
- Prototipado de bandas sonoras con control formal: fijando `bpm`, `keyscale` y `timesignature` se obtiene una pieza ajustada a una tonalidad y tempo concretos para sincronizar con metraje.
- Streaming de audio en aplicaciones interactivas: la salida PCM con `"stream": true` permite empezar a reproducir antes de completar la pista, util para interfaces que generan musica bajo demanda.
- Despliegue en hardware AMD Strix Halo: el runtime halogen-flash-server 0.25.0 ejecuta el pipeline sobre gfx1151 sin PyTorch, lo que encaja en equipos portatiles o nodos de borde con GPU integrada AMD.
- Generacion reproducible por lotes: fijando `seed` de 64 bits se obtienen renders repetibles, adecuado para pruebas de regresion de una pipeline musical.
- Experimentacion en investigacion de modelos de audio: el paquete permite comparar el decodificador modificado a 16 bits frente a la referencia FP32 (cosine 0,99997 y 0,99985 reportados) sin levantar el stack completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas de calidad musical como FAD o CLAP score). Las unicas cifras publicadas son de latencia y fidelidad numerica medidas en AMD Strix Halo (gfx1151):

| Componente / medicion | Resultado | Nota |
|---|---|---|
| SpecDecoder | ~338 ms por fragmento estéreo de 5,12 s (~15,1x tiempo real) | Cosine 0,99997 frente a FP32 |
| DiT bidireccional 2B (256 frames, 16 NFE AB3) | ~1,97 s en caliente | Cosine 0,99985 frente a referencia PyTorch |
| Generacion completa en streaming | ~1,23–1,48x tiempo real de pared | Pista de 25 s en ~37 s; pista de 158 s en ~194 s |

## Requisitos de hardware

- Hardware obligatorio: maquina AMD Strix Halo (gfx1151). No se documenta soporte para NVIDIA, Apple u otras GPU.
- Runtime: imagen `ghcr.io/peonist-ai/halogen-flash-server:0.25.0` o posterior (versiones anteriores no pueden abrir el paquete). No requiere PyTorch ni paso de conversion.
- Memoria: el repositorio ocupa 10,2 GB; no se indica la VRAM o memoria unificada minima ni el pico de memoria en ejecucion.
- Ejecucion con Podman y acceso a `/dev/kfd` y `/dev/dri` (`--group-add keep-groups`, `--security-opt seccomp=unconfined`), servidor en `127.0.0.1:8731`.
- Latencia y throughput: alrededor de 1,23–1,48x tiempo real de extremo a extremo en streaming; el DiT de 2B tarda ~1,97 s por ventana de 256 frames con 16 pasos.
- Capacidad en GPU consumer: no disponible; la unica configuracion respaldada es Strix Halo con halogen.
- Alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete; solo se documenta halogen-flash-server.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / salida | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACE Music V1 Flash Loom (este paquete) | Paquete de inferencia de text-to-music | DiT de 2B citado; total no disponible | No disponible; audio estéreo 48 kHz por fragmentos de 5,12 s | Latencia en Strix Halo: ~1,23–1,48x tiempo real | ACE Music v1 Flash Community License | Hugging Face: peonist-ai/ace-music-v1-flash-loom |
| ACE Music V1 Flash (upstream, TimeDomain) | Modelo base text-to-music | No disponible | No disponible | No disponible | ACE Music v1 Flash Community License | Hugging Face: ACE-Music/ACE-Music-V1-Flash |
| Otras alternativas de text-to-music | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es con el modelo base del que deriva: pesos identicos salvo el decodificador, que aqui va convertido a 16 bits y con las convoluciones en otro layout para ejecutarse en halogen.

## Limitaciones y advertencias

- Licencia restrictiva: ofrecer un servicio cuyo proposito principal sea generar musica exige una licencia separada de TimeDomain, igual que el uso comercial por encima de 500.000 USD de ingresos anuales.
- Obligacion de atribucion: cualquier producto que use el modelo debe mostrar un enlace a https://acemusic.ai.
- Politica de uso aceptable integrada en la licencia; debe leerse antes de cualquier despliegue.
- Dependencia de hardware muy especifica: solo AMD Strix Halo (gfx1151) con halogen-flash-server 0.25.0 o superior; no hay ruta documentada en NVIDIA, Apple Silicon ni CPU.
- El decodificador esta modificado a la baja (16 bits y cambio de layout de convoluciones); la fidelidad frente a FP32 es alta pero no exacta (cosine 0,99997).
- No se documentan sesgos, tasa de alucinacion musical, calidad subjetiva de las piezas ni metricas de evaluacion de audio.
- Idiomas soportados no disponibles; la API fija por defecto `"en"` y `"zxx"` para el idioma vocal, y no se detalla la calidad en otros idiomas.
- El repositorio tiene 0 descargas y 0 likes y se publico el 26 de diciembre de 2026; es un empaquetado reciente y poco validado por la comunidad.
- El paquete no fija `pipeline` en los metadatos de Hugging Face, por lo que las herramientas que dependen de ese campo no lo reconoceran como modelo de audio.

## Enlaces

- Repositorio del paquete: https://huggingface.co/peonist-ai/ace-music-v1-flash-loom
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Codigo del programa de inferencia (textiles, Apache-2.0): https://github.com/peonist-ai/textiles/tree/main/programs/wenis/ace-music-v1-flash
- Imagen del servidor: ghcr.io/peonist-ai/halogen-flash-server:0.25.0
- Sitio del autor del modelo base: https://acemusic.ai
