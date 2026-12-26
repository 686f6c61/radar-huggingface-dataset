# PokeBench/Tandem-4B-R2-GGUF

## Resumen

Tandem-4B R2 es un ajuste fino (LoRA) en formato GGUF del modelo vision-language Hcompany/Holo-3.1-4B, publicado por PokeBench bajo licencia Apache-2.0. Su objetivo es actuar como planificador de un agente de uso de ordenador (computer-use / GUI agent) para la aplicacion Tandem, una herramienta de automatizacion local orientada a usuarios con discapacidad fisica y presupuesto limitado. El modelo recibe capturas de pantalla y la lista de controles de accesibilidad ARIA, y emite llamadas a herramientas con coordenadas normalizadas en el rango 0..1000 para operar interfaces.

Con 4.205.751.296 parametros, el modelo esta disenado para ejecutarse en GPUs de consumo de 6-8 GB de VRAM o en Macs con Apple Silicon de 8-16 GB, sin necesidad de enviar capturas de pantalla a servidores externos. En el protocolo de evaluacion Tandem (bucle de 30 turnos con llamadas a herramientas) alcanza 82/130 en MiniWoB++ y 73/117 en tareas no vistas con la cuantizacion Q4_K_M, un resultado comparable al de Claude Haiku en el mismo arnes segun los datos del autor.

La relevancia actual reside en que demuestra un ajuste fino realizado integramente con un modelo profesor tambien Apache-2.0 (Hcompany/Holo4-35B-A3B) ejecutado en local, sin datos de modelos propietarios, y con el tower de vision congelado al 100% para mantener compatibilidad bit a bit con el proyector original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3.5 (tag `qwen3_5`) con capas GatedDeltaNet (`linear_attn`) y `self_attn` + `mlp`; tower de vision congelado |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 24.576 tokens en la configuracion de benchmark (`-c 24576`); el ejemplo de despliegue usa 16.384 (`-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (2,6 GB) y Q8_0 (4,2 GB), mas proyector de vision `mmproj` en 642 MB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Hcompany/Holo-3.1-4B, un vision-language model etiquetado como `qwen3_5` cuya arquitectura incluye capas de atencion lineal GatedDeltaNet (`linear_attn`) junto con capas `self_attn` y `mlp` convencionales. El ajuste fino se aplico unicamente sobre el modulo de lenguaje en precision bf16, mediante LoRA con rango r=32 y alpha=64 que cubre tanto las capas `linear_attn` como las de `self_attn` y `mlp`. El componente `model.visual` (tower de vision) se mantuvo completamente congelado, de modo que el proyector `holo31-4b-mmproj.gguf` de 642 MB sigue siendo compatible bit a bit con el original.

Los datos de entrenamiento son 560 episodios HTML de sala limpia verificados por autoevaluacion, que produjeron 2.995 ejemplos a nivel de paso equilibrados sobre 92 paginas unicas y 50 habilidades de interfaz de las W3C ARIA Authoring Practices. Un episodio se conservaba solo si `window.TASK.done()` empezaba en `false`, seguia en `false` tras una comprobacion de inactividad de 1,2 s y permanecia en `true` durante 5 sondeos consecutivos. El modelo profesor fue Hcompany/Holo4-35B-A3B ejecutado localmente (tambien Apache-2.0); el autor declara cero contaminacion de modelos frontera (sin salidas, paginas, objetivos ni trayectorias de Claude, OpenAI o Gemini) y cero contaminacion de benchmarks (las 130 tareas de MiniWoB++ y las 23 paginas de validacion en sala limpia quedaron estrictamente fuera del entrenamiento). El entrenamiento consistio en una epoca coseno con ventana deslizante de 3 capturas de pantalla identica a la de inferencia, eliminando el contenido previo de las etiquetas think (`preserve_thinking=false`), con una `val_loss` que bajo de forma monotona de 0,4639 a 0,1975.

## Capacidades

- Generacion de texto y razonamiento orientados a la planificacion de acciones de agente de interfaz.
- Comprension de imagenes: procesamiento de capturas de pantalla mediante el proyector de vision `mmproj`.
- Soporte nativo de tool calling / function calling bajo el protocolo de Tandem.
- Coordenadas normalizadas 0..1000 (`norm1000`) para localizar elementos en pantalla.
- Interpretacion de listas de controles de accesibilidad (`#control` ARIA) como entrada textual complementaria a la imagen.
- Razonamiento multi-paso de hasta 30 turnos de llamada a herramienta en el bucle de evaluacion.
- Modo de razonamiento explicito mediante etiquetas think (`enable_thinking=true`, `--reasoning-format deepseek`), con descarte del razonamiento previo al paso siguiente.
- Capacidades multilingues: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatizacion de escritorio accesible: el modelo actua como planificador de Tandem recibiendo capturas y el arbol ARIA para emitir clics y escritura sobre controles identificados, lo que permite a usuarios con discapacidad fisica operar aplicaciones sin raton mediante comandos en lenguaje natural y ejecucion 100% local.
- Agente de navegador en equipos de 6-8 GB de VRAM: con la cuantizacion Q4_K_M ocupa ~4-4,7 GB, por lo que cabe en GTX 1660, RTX 2060 o portatiles con RTX 3050, ideal para prototipado de agentes GUI en hardware economico.
- Procesos repetitivos sobre aplicaciones web internas: el bucle de hasta 30 llamadas a herramienta permite completar formularios y flujos multi-paso en intranet sin enviar capturas a terceros, requisito habitual en entornos con datos sensibles.
- Evaluacion y benchmarking de agentes computer-use: el modelo sirve como linea base reproducible Apache-2.0 en el arnes Tandem (MiniWoB++, tareas no vistas y validacion en sala limpia), util para comparar nuevas tecnicas de prompting o ajuste fino.
- Despliegue offline en Mac con Apple Silicon: con 8 GB de RAM (Q4_K_M) o 16 GB (Q8_0) se puede servir con `llama-server` y consumirse via API compatible con OpenAI en `http://127.0.0.1:8000/v1`, util para demos sin red.
- Investigacion sobre destilacion local: el modelo documenta un proceso de destilacion desde un profesor de 35B-A3B ejecutado en local sobre datos sinteticos de sala limpia, replicable como caso de estudio de pipelines de entrenamiento sin modelos propietarios.
- Integracion en pipelines de agentes multi-turno con contexto largo: los 16.384-24.576 tokens de ventana permiten mantener el historial de pasos y varias capturas de pantalla simultaneas en tareas GUI prolongadas.

## Benchmarks y rendimiento

Resultados publicados por el autor bajo el protocolo Tandem `new12` (bucle de 30 turnos con llamada a herramienta, `norm1000` y lista `#control`, `enable_thinking=true`, `preserve_thinking=false` en servidores locales):

| Modelo | Licencia | Disco | VRAM | MiniWoB++ (130) | No vistas (117) | Mediana de paso | Timeouts >=60 s | Validacion sala limpia (46 / 41 no malas) | McNemar exacto vs base |
|---|---|---|---|---|---|---|---|---|---|
| Tandem-4B R2 (Q4_K_M) | Apache-2.0 | 2,6 GB + 642 MB mmproj | ~4-4,7 GB (GPU 6 GB) | 82 / 130 | 73 / 117 | 5,7 s | 8 | 9 / 46 (22,0%) | +16 (`p = 0,0052`) |
| Tandem-4B R2 (Q8_0) | Apache-2.0 | 4,2 GB + 642 MB mmproj | ~6,4 GB (GPU 8 GB) | 78 / 130 | 70 / 117 | 4,3 s | 10 | 12 / 46 (29,3%, #1) | +12 (`p = 0,0501`) |
| Holo-3.1-4B sin ajustar (Q8_0) | Apache-2.0 | 4,2 GB + 642 MB mmproj | ~6,4 GB | 66 / 130 | 59 / 117 | 4,8 s | 23 | 6 / 46 (14,6%) | linea base |
| Claude Haiku (plan de pago, `haiku-state`) | Propietaria | Nube ($) | Nube | 84 / 130 | 75 / 117 | 5,0 s | 11 | No disponible | `p = 0,8555`, empate frente a R2 Q4_K_M |
| Profesor Holo4-35B-A3B (Q4) | Apache-2.0 | 21,3 GB | ~22 GB (GPU 24 GB) | 92 / 130 | 84 / 117 | 6,1 s | 9 | 10 / 46 (24,4%) | No disponible |

Nota del autor: la medicion Q4_K_M se ejecuto compartiendo una RTX 3090 con un modelo de 19 GB (4.808 MiB dedicados con `-np 2 -c 24576`; ~3,9 GB con `-np 1`); la latencia en ejecucion aislada es menor.

## Requisitos de hardware

- VRAM estimada: ~4-4,7 GB para Q4_K_M (medida con GPU de 6 GB) y ~6,4 GB para Q8_0 (medida con GPU de 8 GB), incluyendo el proyector de vision de 642 MB.
- GPUs recomendadas segun el autor: GTX 1660, RTX 2060 y RTX 3050 de portatil para Q4_K_M; RTX 3090 como referencia usada en las pruebas; no se recomienda para el modelo (seria para el profesor) H100/A100, no disponibles en la informacion.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB (Q4_K_M) y 8 GB (Q8_0); en Apple Silicon de 8 GB (Q4_K_M) y 16 GB (Q8_0).
- Opciones de despliegue: `llama-server` de llama.cpp con `--mmproj`, `-ngl 999`, `-fa on`, `--jinja`, `--reasoning-format deepseek`, `-c 16384`, `-np 1`; tambien se menciona descarga con `hf download` y consumo desde Tandem como proveedor `openai-compatible`. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: mediana de paso de 4,3 s con Q8_0 y 5,7 s con Q4_K_M en las condiciones de benchmark descritas; throughput en tokens/s: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MiniWoB++ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tandem-4B R2 (Q4_K_M / Q8_0) | 4,2 B | hasta 24.576 tokens (config. de benchmark) | 82/130 y 78/130 | Apache-2.0 | GGUF en Hugging Face |
| Hcompany/Holo-3.1-4B (sin ajustar) | 4,2 B | No disponible | 66/130 | Apache-2.0 | Base en Hugging Face |
| Hcompany/Holo4-35B-A3B (profesor) | No disponible (MoE, ~35B) | No disponible | 92/130 | Apache-2.0 | Hugging Face, ~21,3 GB en Q4 |
| Claude Haiku (`haiku-state`) | No disponible | No disponible | 84/130 | Propietaria | Servicio en nube de pago |

La comparativa muestra que el ajuste Tandem-4B R2 mejora al modelo base en +16 tareas (Q4_K_M) y +12 (Q8_0) con significacion estadistica marginal o clara, y se sitúa al nivel de Claude Haiku en MiniWoB++ (`p = 0,8555`), aunque por debajo del profesor de 35B-A3B.

## Limitaciones y advertencias

- El modelo no ha publicado datos sobre sesgos; al entrenarse solo con episodios HTML de sala limpia y habilidades ARIA, su comportamiento fuera de ese dominio (por ejemplo, aplicaciones nativas no web o idiomas distintos) no esta verificado.
- Riesgo de alucinacion de coordenadas y acciones: en el arnes de 30 turnos se registran 8 timeouts >=60 s (Q4_K_M) y 10 (Q8_0), y la validacion en sala limpia se queda en 9/46 (Q4_K_M) y 12/46 (Q8_0), lo que indica problemas de generalizacion.
- La cuantizacion Q4_K_M rinde mejor que Q8_0 en MiniWoB++ y tareas no vistas (82 frente a 78 y 73 frente a 70), mientras Q8_0 es mas rapida y superior en validacion en sala limpia; la eleccion depende del caso de uso.
- No se especifican idiomas soportados; el modelo ha sido ajustado con datos en ingles presumiblemente, aunque no se documenta explicitamente, por lo que el soporte real en castellano no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se publica con 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.
- La reproduccion del benchmark requiere el arnes Tandem (`openai-compatible`, activacion de tool calls, `temperature=0.8`, `chat_template_kwargs={"preserve_thinking": false}`) y puede variar con otras configuraciones de servidor.
- El calculo de "VRAM ~4-4,7 GB" se realizo en una RTX 3090 compartida con otro modelo; en otras arquitecturas la huella puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PokeBench/Tandem-4B-R2-GGUF
- Repositorio de Tandem: https://github.com/VibeCodyH/tandem
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-4B
- Modelo profesor (referenciado en la model card): https://huggingface.co/Hcompany/Holo4-35B-A3B
- Documentacion de llama.cpp (no enlazada en la model card; requerida para `llama-server`): no disponible en la busqueda
- Paper tecnico: no disponible
- Blog o demo: no disponible
