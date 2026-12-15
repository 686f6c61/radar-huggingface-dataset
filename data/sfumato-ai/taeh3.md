# sfumato-ai/TAEH3

## Resumen

TAEH3 es un paquete de pesos cuantizados en INT8 del decodificador de `taehv` (`taeh3.safetensors`), una VAE de previsualizacion (preview VAE) desarrollada por `madebyollin` para generar vistas previas de video por paso en tiempo real. El repositorio `sfumato-ai/TAEH3` lo publica como un unico fichero `taeh3_decoder_int8.safetensors` de 9,90 MB (9,44 MiB), derivado del original FP16 de 22,70 MB, lo que supone una reduccion del 56,4 %.

No se trata de un modelo de lenguaje ni de un modelo generativo de proposito general: es un artefacto de inferencia especializado que se integra en la herramienta `tela` (de `sfumato-ai`) para decodificar latentes a imagenes de previsualizacion durante la generacion de video. La relevancia actual reside en que reduce el peso en disco y en memoria de la VAE de previsualizacion sin penalizacion medible de calidad (similitud coseno minima de 0,999805 en las 35 capas convolucionales), facilitando su uso en pipelines con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE convolucional decoder-only (preview VAE `taehv` / `taeh3`) |
| Parametros totales | no disponible (peso del fichero: 9,90 MB en INT8; 22,70 MB el original en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | INT8 simetrico por canal de salida (per-channel), escalas en F32; sesgos en F16 |
| Idiomas soportados | no aplica (modelo de imagen/video) |
| Licencia | MIT |
| Formato de pesos | safetensors (`taeh3_decoder_int8.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un decodificador convolucional de una VAE de previsualizacion (`taehv`, variante `taeh3`), no un transformer. El original `taeh3.safetensors` en FP16 ocupa 22,70 MB e incluye pesos de `encoder.*` y `decoder.*`. En esta version se han eliminado los pesos del encoder (2,96 MB, no usados en previsualizacion en vivo) y se han cuantizado las 35 tensores convolucionales `decoder.*.weight` de F16 a INT8 simetrico por canal de salida, anadiendo una escala F32 `<key>_scale` por tensor. Los sesgos se mantienen en F16.

La dequantizacion se realiza al cargar en aproximadamente 3 ms, sin VRAM ni latencia adicional en tiempo de ejecucion segun la model card. No se dispone de informacion sobre el dataset de entrenamiento original de `taehv` en la documentacion proporcionada. La integridad del fichero esta verificada con SHA-256 (`47d3537c5185220f9b47f779ab83ef0b5ac38ab0e65aa782aaf83bb46bb826ab`), y se indica tambien el SHA-256 del `taeh3.safetensors` de origen (`4fd022bfcab08772fe0536b17ea1a3bbb5625be11e397868d1c5d891863d4c13`).

## Capacidades

- Decodificacion de latentes a imagenes de previsualizacion para generacion de video por pasos.
- Generacion de vistas previas en vivo (`--preview auto` / `--preview vae` en `tela`).
- Carga automatica por parte de `tela` en la primera ejecucion, con soporte de modo offline (`--offline` / `TELA_OFFLINE=1`) y fallback a previsualizacion lineal rapida.
- Deteccion automatica de ficheros `vae_approx/taeh3.safetensors` existentes de ComfyUI sin descarga.
- Cuantizacion INT8 con dequantizacion en carga (~3 ms) sin VRAM ni latencia extra.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Previsualizacion en vivo durante generacion de video: `tela` usa este decodificador para mostrar fotogramas de previsualizacion en cada paso de difusion, permitiendo evaluar la evolucion del muestreo sin esperar al resultado final.
- Flujos de trabajo en ComfyUI: si el usuario ya tiene `vae_approx/taeh3.safetensors`, `tela` lo detecta automaticamente y evita la descarga, integrándose en pipelines existentes de generacion de video.
- Entornos con almacenamiento o ancho de banda limitados: el fichero de 9,90 MB frente a los 22,70 MB del original reduce el coste de distribucion y descarga en despliegues automatizados.
- Ejecucion en modo offline: en entornos sin acceso a red, `tela` respeta `--offline` / `TELA_OFFLINE=1` y recurre a la previsualizacion lineal si el fichero no esta disponible localmente.
- Integracion en pipelines de CI/CD de generacion de video: al ser un unico safetensors con SHA-256 verificable, puede incluirse en artefactos reproducibles y validarse por hash.
- Prototipado de interfaces de generacion de video: permite mostrar retroalimentacion visual por paso con un coste minimo de memoria y sin latencia adicional perceptible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la similitud coseno minima de 0,999805 entre la salida del decodificador cuantizado y el original FP16 en las 35 capas convolucionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero pesa 9,90 MB en disco y la dequantizacion se hace en carga sin VRAM adicional en tiempo de ejecucion segun la model card.
- GPU recomendadas: no disponible; al ser un decodificador convolucional pequeno, es apto para GPUs consumer, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: si, por el tamano reducido del artefacto (9,90 MB), aunque no se detallan modelos concretos.
- Opciones de despliegue: `tela` (integracion nativa con `--preview auto` / `--preview vae`), ComfyUI (deteccion de `vae_approx/taeh3.safetensors`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: dequantizacion en carga de ~3 ms; sin latencia ni VRAM extra en runtime segun la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sfumato-ai/TAEH3` | Preview VAE decoder INT8 | 9,90 MB | MIT | Hugging Face (`sfumato-ai/TAEH3`) |
| `madebyollin/taehv` (`taeh3.safetensors`) | Preview VAE FP16 (encoder + decoder) | 22,70 MB | MIT | GitHub (`madebyollin/taehv`) |
| Previsualizacion lineal rapida de `tela` | Fallback interno | no disponible | MIT (segun `tela`) | Integrado en `tela` |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de previsualizacion, no un modelo generativo completo: no produce video final ni texto.
- El encoder ha sido eliminado; no sirve para tareas que requieran codificar imagenes a latentes.
- La cuantizacion INT8 introduce una perdida minima de fidelidad (similitud coseno minima de 0,999805), aceptable para previsualizacion pero no verificada para usos de alta precision.
- Depende de la integracion con `tela` o ComfyUI; fuera de esos entornos requiere implementar la dequantizacion per-channel manualmente.
- No se especifican sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a un decodificador de vision.
- La licencia MIT permite uso comercial, pero se mantiene la atribucion y el aviso de copyright original de `madebyollin/taehv`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion ni soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/sfumato-ai/TAEH3
- Repositorio upstream `taehv`: https://github.com/madebyollin/taehv
- Repositorio `tela`: https://github.com/sfumato-ai/tela
