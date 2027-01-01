# zeekay/zen6-nano-9b

## Resumen
Zen 6 Nano 9B (edicion Zeekay) es una bifurcacion de investigacion personal de `zenlm/zen6-nano-9b`, publicada por Zach Kelling (zeekay) con pesos cuantizados en formato GGUF ternario. El paquete no incluye un unico archivo, sino cuatro: el modelo de lenguaje principal en cuantizacion PTQ1_0 (unos 2,0 GB), dos proyectores de vision alternativos (mmproj en BF16 y Q8_0), y un borrador especulativo DFlash2 en Q8_0 (unos 1,57 GB). El repositorio completo ocupa 5,1 GB y esta bajo licencia Apache-2.0.

El modelo base es multimodal (`image-text-to-text`) y esta orientado a casos de uso agenticos: las etiquetas del repositorio incluyen `mcp`, `tool-calling` y `agentic`. La cuantizacion es especialmente agresiva: el archivo principal almacena 202 de sus 427 tensores en PTQ1_0 (~1,75 bits por peso) y los 225 restantes en FP32, lo que explica que el archivo pese solo 2 GB pese a su tamano nominal. El borrador DFlash2 permite decodificacion especulativa para acelerar la generacion.

Su relevancia practica reside en ofrecer un modelo multimodal con soporte de tool calling ejecutable en hardware muy modesto (incluso en CPU, si el runtime soporta PTQ1_0), a cambio de exigir un entorno de ejecucion preparado para esa cuantizacion concreta y de un nivel de validacion limitado por tratarse de una edicion personal de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 1.470.621.184 (metadatos del Hub); el nombre del modelo indica 9B nominales, no disponibles de forma verificable |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (~1,75 bpp) en 202 de 427 tensores + FP32 en los 225 restantes; mmproj en BF16 o Q8_0; borrador especulativo DFlash2 en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4 archivos: LM PTQ1_0, mmproj BF16, mmproj Q8_0, drafter Q8_0) |

Distribucion de archivos del repositorio (total 5.117.656.224 bytes):

| Archivo | Rol | Tamano (bytes) |
|---|---|---:|
| `zen6-nano-9b-PTQ1_0.gguf` | Modelo de lenguaje | 1.997.487.200 |
| `zen6-nano-9b-DFlash2-Q8_0.gguf` | Borrador especulativo | 1.574.234.112 |
| `zen6-nano-9b-mmproj-BF16.gguf` | Proyector de vision | 921.705.056 |
| `zen6-nano-9b-mmproj-Q8_0.gguf` | Proyector de vision | 624.229.856 |

## Arquitectura y entrenamiento
La model card no documenta la arquitectura interna (dimensiones, capas, atencion) ni el proceso de entrenamiento del modelo base. Los metadatos disponibles indican que `zen6-nano-9b` es un transformer multimodal de tipo image-text-to-text, y que esta publicacion es un fine-tune/conversion cuantizada derivada de `zenlm/zen6-nano-9b`, no un entrenamiento desde cero.

Las innovaciones tecnicas visibles en el paquete son tres. Primera, la cuantizacion ternaria PTQ1_0 a ~1,75 bits por peso aplicada solo a una parte de los tensores (202 de 427), dejando el resto en FP32, lo que sugiere una cuantizacion selectiva orientada a preservar capas sensibles. Segunda, un esquema de decodificacion especulativa con un borrador dedicado (`DFlash2-Q8_0`), que puede acelerar la generacion cuando el runtime lo soporta. Tercera, proyectores de vision desacoplados del modelo de lenguaje, ofrecidos en dos precisiones para ajustar calidad y memoria. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en modalidad multimodal (`image-text-to-text`).
- Procesamiento de imagenes mediante proyector de vision, con dos opciones de precision (BF16 y Q8_0).
- Tool calling y function calling, segun las etiquetas del repositorio.
- Integracion con MCP (Model Context Protocol) y flujos agenticos de varios pasos, segun las etiquetas del repositorio.
- Decodificacion especulativa mediante el borrador DFlash2 incluido en el paquete.
- Capacidades multilingues: no disponibles.
- No se indican capacidades de audio, modo thinking ni otras modalidades adicionales.

## Casos de uso
- Asistentes agenticos con herramientas locales: el modelo puede exponerse tras un servidor MCP y resolver tareas de varios pasos con busqueda y ejecucion de funciones, gracias al soporte explicito de `mcp` y `tool-calling`.
- Analisis de capturas de pantalla en automatizacion de escritorio: el proyector de vision permite interpretar imagenes de UI y devolver acciones en formato de llamada a funcion, utiles para RPA.
- Atencion al cliente con entrada mixta texto-imagen: un asistente que recibe fotos de producto o documentos y responde multi-turno, desplegado en hardware sin GPU gracias al tamano de 2 GB del archivo principal.
- Prototipado de agentes en portatiles con GPU consumer: el paquete completo (modelo, proyecto y borrador) cabe en menos de 5,2 GB de almacenamiento y puede ejecutarse con llama.cpp en equipos con 8 GB de VRAM.
- Pruebas de investigacion sobre cuantizacion ternaria: el formato PTQ1_0 con mezcla FP32 permite comparar calidad frente al paquete MLX de 4 bits de `zenlm/zen6-nano-9b-mlx`.
- Extraccion de informacion de documentos escaneados en pipelines ligeros: combinando el mmproj Q8_0 (624 MB) con el LM PTQ1_0, se puede montar un flujo de lectura de facturas o tickets con memoria muy contenida.

## Benchmarks y rendimiento
El repositorio incluye un informe de evaluacion (`eval_report.json`) junto a los archivos, pero sus resultados no se detallan en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el modelo de lenguaje PTQ1_0 ocupa ~2,0 GB; con el proyector Q8_0 (~0,62 GB) la inferencia multimodal ronda los 3 GB; anadiendo el borrador DFlash2 (~1,57 GB) se llega a ~4,5-5 GB. El contexto y el KV cache requieren memoria adicional, cuyo tamano no se puede estimar sin conocer la arquitectura.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo, aunque su uso en A100/H100 desaprovecha el modelo por su tamano reducido.
- GPU consumer: si, cabe en practicamente cualquier GPU consumer moderna (incluso integradas con 8 GB compartidos) y en CPU mediante llama.cpp, siempre que el runtime soporte PTQ1_0.
- Opciones de despliegue: llama.cpp/GGUF (requisito: soporte de PTQ1_0, segun la model card); Ollama y otros runners basados en llama.cpp. No se indican pesos safetensors para vLLM ni TGI en este repositorio.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash2 puede mejorar el throughput si el runtime implementa el borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `zeekay/zen6-nano-9b` (este) | 1.470.621.184 en metadatos del Hub | no disponible | Apache-2.0 | GGUF ternario PTQ1_0 + mmproj + drafter | Edicion de investigacion de Zach Kelling; 0 descargas, 0 likes |
| `zenlm/zen6-nano-9b` (base) | no disponible | no disponible | Apache-2.0 | no disponible en esta informacion | Modelo canonico original; esta publicacion es un fine-tune/conversion |
| `zenlm/zen6-nano-9b-mlx` | no disponible | no disponible | Apache-2.0 | MLX 4 bits | Paquete separado para Apple Silicon |
| Alternativas de ~9B cuantizadas | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparables en la informacion disponible |

La comparativa con modelos externos de la misma categoria no puede completarse con datos: la informacion disponible solo cubre los paquetes de la familia zen6-nano-9b.

## Limitaciones y advertencias
- Es una "personal research fork": la model card la describe como edicion personal de investigacion, con 0 descargas y 0 likes, lo que indica un nivel de uso y validacion muy bajo.
- La model card advierte de que "paired-format certification remains unverified" (la certificacion de formatos emparejados no esta verificada).
- El runtime debe soportar explicitamente la cuantizacion PTQ1_0; los runners GGUF que no la reconozcan no podran cargar el archivo principal.
- La cuantizacion ternaria a ~1,75 bpp y la mezcla con tensores FP32 suponen un riesgo de degradacion de calidad no cuantificada en la informacion disponible; el `eval_report.json` incluido no detalla resultados.
- Existe una discrepanencia entre el nombre (9B), el tamano de los pesos (1,47 mil millones en metadatos) y la cuantizacion ternaria, que hace dificil verificar el tamano real del modelo; conviene comprobar el informe de evaluacion antes de usarlo en produccion.
- Idiomas soportados, longitud de contexto y sesgos no estan documentados: no se puede garantizar el comportamiento en castellano ni en conversaciones largas.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo pequeno y muy cuantizado, conviene validarlo en tareas criticas.
- Licencia Apache-2.0: permite uso comercial, pero se debe consultar `NOTICE` (atribuciones) en el repositorio canonico `zenlm/zen6-nano-9b`.
- Los pesos del proyector de vision y del borrador son componentes separados; un despliegue que solo cargue el `.gguf` principal renunciara a las capacidades multimodales y a la decodificacion especulativa.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/zeekay/zen6-nano-9b
- Modelo base: https://huggingface.co/zenlm/zen6-nano-9b
- Paquete MLX: https://huggingface.co/zenlm/zen6-nano-9b-mlx
- Licencia: https://huggingface.co/zenlm/zen6-nano-9b/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-9b/raw/main/NOTICE
- Checksums: https://huggingface.co/zenlm/zen6-nano-9b/raw/main/SHA256SUMS
- Autor: https://zeekay.io y https://blog.zeekay.io
- Organizacion: https://zenlm.io y https://hanzo.ai
- Fundacion: https://zoo.ngo
