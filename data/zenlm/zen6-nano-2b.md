# zenlm/zen6-nano-2b

## Resumen
Zen 6 Nano 2B es un modelo multimodal de tipo imagen-texto-a-texto de aproximadamente 1.880 millones de parametros, publicado por zenlm (Hanzo AI, Inc.) bajo licencia Apache-2.0. Se distribuye en formato GGUF con cuantizacion ternaria PTQ1_0 (1,75 bits por peso) para el modelo de lenguaje, acompanado de dos proyectores de vision alternativos (BF16 y Q8_0) en archivos `mmproj`.

El paquete esta disenado para despliegue en entornos con recursos muy limitados: el archivo del modelo de lenguaje ocupa solo 429 MB, y el conjunto completo de los tres archivos suma 1.465.221.184 bytes. La model card menciona soporte para MCP, tool calling y cargas de trabajo agenticas, ademas de un informe de evaluacion incluido en el repositorio.

Su relevancia actual radica en la combinacion de multimodalidad, licencia permisiva y huella de memoria minima, lo que permite ejecutar un modelo con vision y capacidades de agente en hardware de consumo o en el borde de la red, aunque la informacion publicada sobre entrenamiento, idiomas y benchmarks es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer multimodal con proyector de vision; no confirmado en la informacion) |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bpw) para el LLM; proyectores de vision en BF16 y Q8_0; 151 de 320 tensores en PTQ1_0 y 169 en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |

Detalles adicionales de los archivos:

| Archivo | Rol | Bytes |
|---|---|---|
| `zen6-nano-2b-PTQ1_0.gguf` | Modelo de lenguaje | 429.183.680 |
| `zen6-nano-2b-mmproj-BF16.gguf` | Proyector de vision | 671.372.992 |
| `zen6-nano-2b-mmproj-Q8_0.gguf` | Proyector de vision | 364.664.512 |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal con pipeline `image-text-to-text`, compuesto por un modelo de lenguaje en GGUF y un proyector de vision separado (`mmproj`). El modelo de lenguaje almacena 151 de sus 320 tensores en formato ternario PTQ1_0 (1,75 bits por peso) y los 169 restantes en FP32, una mezcla que reduce drasticamente el tamano del archivo a 429 MB a costa de exigir un runtime que soporte PTQ1_0.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se describen innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Existe un paquete hermano, `zenlm/zen6-nano-2b-mlx`, con pesos MLX de 4 bits, y la model card advierte de que la certificacion de formatos emparejados (paired-format certification) permanece sin verificar.

## Capacidades
- Generacion de texto conversacional (tag `conversational`).
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`), con dos proyectores de vision seleccionables segun precision y memoria.
- Soporte de tool calling / function calling (tags `tool-calling` y `mcp`).
- Capacidades orientadas a agentes y razonamiento multi-paso (tag `agentic`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking): no disponible en la informacion.
- Audio: no disponible.

## Casos de uso
- Agentes locales con tool calling: el modelo puede integrarse como cerebro de un agente que invoque funciones via MCP en un equipo de escritorio, gracias a su huella de 429 MB en PTQ1_0 y al soporte explicito de tool calling.
- Procesamiento de documentos con imagenes en el borde: usar el proyector Q8_0 (364 MB) para tareas de extraccion de informacion de capturas o formularios en dispositivos con poca VRAM.
- Asistente conversacional multimodal en movil o embebido: el paquete completo cabe en menos de 1,5 GB, lo que permite desplegarlo en telefonos o SBC con runtime GGUF compatible con PTQ1_0.
- Clasificacion y etiquetado de imagenes con instrucciones en lenguaje natural: el pipeline image-text-to-text permite generar descripciones o etiquetas para catalogos y moderacion de contenido.
- Automatizacion de flujos multi-paso: combinar el modo agentico con llamadas a herramientas para orquestar tareas de recuperacion y accion en pipelines internos.
- Prototipado rapido de aplicaciones multimodales: al estar bajo Apache-2.0 y en GGUF, sirve para validar ideas de producto sin coste de licencia ni infraestructura GPU dedicada.
- Evaluacion comparativa de cuantizacion ternaria: util como banco de pruebas para medir la perdida de calidad de PTQ1_0 frente a FP32 en tareas concretas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un `eval_report.json` incluido en el repositorio, pero no se reproducen cifras en el material proporcionado.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 430 MB para el LLM en PTQ1_0; anadir 365 MB con el proyector Q8_0 o 671 MB con el BF16, mas la cache KV (no disponible su tamano).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 2-4 GB de VRAM libre deberia ser suficiente.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.), aunque no hay confirmacion oficial.
- Opciones de despliegue: runtime GGUF con soporte PTQ1_0 (llama.cpp y derivados como Ollama, si su version lo soporta); el paquete MLX para Apple Silicon. vLLM y TGI no estan confirmados para PTQ1_0.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Zen 6 Nano 2B | 1,88 B | no disponible | imagen-texto | Apache-2.0 | GGUF (PTQ1_0), MLX |
| Qwen2-VL-2B | ~2 B | no disponible en esta ficha | imagen-texto | Apache-2.0 (segun publicacion del autor) | safetensors, GGUF |
| SmolVLM-256M/500M | 0,26-0,5 B | no disponible en esta ficha | imagen-texto | Apache-2.0 | safetensors |

La comparativa se ofrece solo a nivel de categoria y tamano; no se dispone de datos de rendimiento de Zen 6 Nano 2B para establecer diferencias cuantitativas.

## Limitaciones y advertencias
- La cuantizacion ternaria PTQ1_0 (1,75 bpw) implica una perdida de precision potencialmente significativa; la propia model card indica que la certificacion de formatos emparejados no esta verificada.
- El runtime debe soportar PTQ1_0 de forma explicita; herramientas que solo aceptan cuantizaciones GGUF estandar no podran cargar el archivo.
- No hay informacion publicada sobre sesgos, idiomas soportados ni calidad multilingue.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad.
- Longitud de contexto no disponible, lo que dificulta planificar cargas con conversaciones largas.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar el archivo NOTICE de atribuciones incluido en el repositorio.
- El modelo se publica con 0 likes y 3.574 descargas en el momento de la consulta; el ecosistema y la documentacion son limitados.

## Enlaces
- Hugging Face: https://huggingface.co/zenlm/zen6-nano-2b
- Paquete MLX: https://huggingface.co/zenlm/zen6-nano-2b-mlx
- Checksums: https://huggingface.co/zenlm/zen6-nano-2b/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-nano-2b/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-2b/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
