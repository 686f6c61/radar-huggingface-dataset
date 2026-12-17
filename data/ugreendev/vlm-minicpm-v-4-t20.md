# UGREENDEV/VLM-MiniCPM-V-4-T20

## Resumen

VLM-MiniCPM-V-4-T20 es una conversion a formato RKNN del modelo multimodal OpenBMB/MiniCPM-V-4, publicada por UGREENDEV para su ejecucion sobre el chip NPU Rockchip RK1828. El repositorio no distribuye pesos originales en safetensors ni GGUF: contiene artefactos compilados para el runtime RKNN v1.1.0, con cuantizacion w4a16 tanto en la torre de vision como en el modelo de lenguaje.

La relevancia de esta ficha radica en que permite desplegar un modelo vision-language de la familia MiniCPM-V en hardware embebido con aceleracion NPU, algo poco habitual frente a las alternativas orientadas a GPU. El repositorio ofrece cuatro configuraciones que intercambian longitud de contexto y precision de la KVCache: desde 16k tokens con KVCache en fp16 hasta 42,5k tokens con KVCache en int4, todas con entrada de vision a 448x448 y 8 nucleos NPU asignados a cada submodelo.

El modelo base, MiniCPM-V-4, es un VLM conversacional de OpenBMB orientado a tareas image-text-to-text. Esta publicacion concreta esta pensada exclusivamente para RK1828 y no es directamente ejecutable en GPU o CPU mediante los runtimes habituales de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (torre de vision + LLM) convertido a RKNN; arquitectura interna del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 16384, 17408, 37376 o 43520 tokens segun configuracion |
| Tipos de cuantizacion | w4a16 (vision y LLM); KVCache fp16 o int4 segun configuracion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base); se aplican ademas los terminos de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del VLM OpenBMB/MiniCPM-V-4, que combina un codificador de vision con un modelo de lenguaje para tareas image-text-to-text. La model card no detalla la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos deben consultarse en la ficha de OpenBMB/MiniCPM-V-4.

La innovacion tecnica de esta publicacion es la compilacion para el NPU RK1828 mediante RKNN Toolkit v1.1.0. Cada configuracion asigna 8 nucleos NPU a la torre de vision y 8 al LLM, procesa imagenes a 448x448 y aplica cuantizacion w4a16 en ambos componentes. Las dos configuraciones de contexto extendido (37376 y 43520 tokens) recurren a KVCache en int4 para reducir el consumo de memoria, mientras que las de 16k y 17k mantienen la KVCache en fp16.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline image-text-to-text).
- Comprension de imagenes a resolucion 448x448.
- Conversacion multi-turno, segun el tag conversational del repositorio.
- Ventanas de contexto de hasta 43520 tokens en la configuracion de mayor longitud, utiles para documentos extensos o muchas imagenes en una misma sesion.
- Soporte de tool calling, agentes, modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Inspeccion visual en dispositivos embebidos: el modelo se ejecuta sobre el NPU RK1828 con cuantizacion w4a16, lo que permite clasificar o describir imagenes en equipos de borde sin GPU dedicada.
- Asistencia documental con contexto largo: la configuracion de 43520 tokens con KVCache int4 admite analizar documentos extensos o secuencias de varias imagenes en una sola conversacion.
- Sistemas de accesibilidad: descripcion de escenas o lectura de texto en imagenes integrada en dispositivos con SoC Rockchip, aprovechando la entrada de vision a 448x448.
- Control de calidad visual en linea de produccion: la inferencia local en NPU evita enviar imagenes a la nube y reduce la latencia de red en tareas de deteccion de defectos o verificacion de etiquetas.
- Automatizacion de atención al cliente con soporte visual: el tag conversational y las ventanas de 16k a 42,5k tokens permiten mantener historiales largos con imagenes adjuntas.
- Prototipado de asistentes multimodales en hardware de bajo consumo: las cuatro configuraciones permiten ajustar el compromiso entre memoria de KVCache y longitud de contexto segun el presupuesto del dispositivo.
- Verificacion de integridad en despliegue: el repositorio incluye SHA256SUMS por configuracion, lo que facilita validar los artefactos antes de instalarlos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Chip obligatorio: Rockchip RK1828; el repositorio no contempla otros chips.
- Runtime: RKNN Runtime v1.1.0 y driver compatible; verificar la version en el dispositivo con `rknn-smi -v`.
- NPU: 8 nucleos para vision y 8 para el LLM en todas las configuraciones.
- Memoria: no se especifica VRAM ni RAM; el tamano total del repositorio es de 3,0 GB, repartido entre las cuatro configuraciones.
- KVCache: fp16 en las configuraciones de 16384 y 17408 tokens; int4 en las de 37376 y 43520 tokens.
- GPU consumer: no aplica; el formato RKNN no es ejecutable en GPU NVIDIA o AMD mediante vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VLM-MiniCPM-V-4-T20 | no disponible | 16k a 42,5k tokens | RKNN | Apache 2.0 | NPU RK1828 |
| OpenBMB/MiniCPM-V-4 | no disponible en esta informacion | no disponible en esta informacion | safetensors (modelo base) | Apache 2.0 | GPU/CPU genericos |
| Alternativas VLM embebidas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otros VLM para NPU Rockchip no esta disponible en la informacion proporcionada. Frente al modelo base OpenBMB/MiniCPM-V-4, la diferencia principal es el formato: esta publicacion entrega artefactos RKNN cuantizados a w4a16 para RK1828, mientras que el modelo original se distribuye en formatos estandar para frameworks de inferencia generales.

## Limitaciones y advertencias

- Dependencia total del hardware: solo funciona en RK1828 con RKNN Runtime v1.1.0 y driver compatible; no es portable a GPU ni CPU.
- Los archivos de una configuracion deben usarse conjuntamente; mezclar directorios de configuraciones distintas puede producir fallos.
- La cuantizacion w4a16 y, en las configuraciones largas, la KVCache int4 pueden degradar la precision respecto al modelo base en fp16 o bf16.
- La resolucion de vision esta fijada en 448x448, lo que limita la lectura de texto pequeno o detalles finos en imagenes de alta resolucion.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; deben evaluarse por cuenta del integrador.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificar el modelo base.
- Licencia: el modelo base es Apache 2.0, pero se aplican ademas los terminos de licencia de RKNN Toolkit y RKNN Runtime, que deben revisarse antes de un uso comercial.
- El repositorio tiene 198 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/VLM-MiniCPM-V-4-T20
- Modelo base: https://huggingface.co/OpenBMB/MiniCPM-V-4
