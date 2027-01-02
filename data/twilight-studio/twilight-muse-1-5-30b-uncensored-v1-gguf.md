# TWilight-Studio/TWilight-Muse-1.5-30B-Uncensored-v1-GGUF

## Resumen

TWilight-Muse-1.5-30B-Uncensored-v1-GGUF es la version cuantizada a `Q4_K_M` (con matriz de importancia, imatrix) de un ajuste fino supervisado mediante LoRA sobre el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por TWilight-Studio. El ajuste se centra en conversacion en chino tradicional (variante de Taiwan), escritura creativa, generacion de codigo y uso de herramientas (escenarios de agente). Tras fusionar los pesos en BF16, el autor los convirtio a GGUF para su ejecucion con llama.cpp.

El modelo se presenta como "uncensored": el base emplea ablation direccional para eliminar comportamientos de rechazo, y el ajuste fino elimina filtros adicionales. Esto lo orienta a creacion libre, traduccion e investigacion en seguridad defensiva, con las advertencias de cumplimiento legal y supervision humana que el propio autor indica. La familia se denomina "30B", pero el numero real de parametros en las tensores del GGUF es de unos 27,85 mil millones (28B), con arquitectura densa (no MoE) y sin soporte multimodal (no incluye `mmproj`).

Su relevancia ahora radica en que ofrece un modelo de ~28B en formato GGUF ejecutable localmente con llama.cpp (arquitectura `muse-glimmer`, probada en la build b13551), con contexto configurable hasta 32K y cache KV cuantizada a q8_0, lo que permite desplegarlo en GPUs de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), arquitectura `muse-glimmer` |
| Parametros totales | 27.854.794.240 (~27,85B; el autor etiqueta la serie como "30B") |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens (configuracion de prueba del autor); el limite maximo no esta documentado |
| Tipos de cuantizacion | `Q4_K_M` (4 bits con imatrix); no se publican otras variantes en el repo |
| Idiomas soportados | Chino (tradicional, variante de Taiwan) e ingles |
| Licencia | Apache 2.0 (con la politica de uso del modelo original de Meta) |
| Formato de pesos | GGUF (unico archivo `TWilight-Muse-1.5-30B-Uncensored-v1-Q4_K_M.gguf`, 15,77 GiB) |

Datos adicionales del repo: tamano total del repositorio 16,9 GB; incluye `SHA256SUMS.txt` y `LICENSE`; SHA-256 del GGUF: `94f31e62019a733dc6004925a09ecd2a96813fec7aee588e5f7859c63688c044`; descargas y likes: 0 en el momento de la consulta; creado el 2027-01-02.

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia `muse-glimmer` (origen: meta-models/Muse-Glimmer-1.5-30B, de Meta). El flujo de construccion documentado por el autor es: partir de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (que a su vez aplica ablation direccional sobre el modelo de Meta para eliminar el comportamiento de rechazo), realizar un ajuste fino supervisado con LoRA orientado a chino tradicional, codigo, llamada a herramientas e identidad del asistente, fusionar los pesos en BF16, modificar la plantilla de chat (frase de sistema por defecto) y cuantizar a `Q4_K_M` con matriz de importancia.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset de SFT, ni si hubo etapas de RLHF o DPO en el modelo original. El autor advierte que `Q4_K_M` es una cuantizacion con perdida y que la calidad de salida puede ser inferior a la de los pesos BF16. Las configuraciones de inferencia recomendadas incluyen `reasoning_effort: low` (etiquetas think internas del modelo) y muestreo con temperature 0,1-0,3 para codigo, herramientas y preguntas factuales, y 0,6 para conversacion y creacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino tradicional (Taiwan) e ingles, con preferencia por el chino tradicional segun el prompt de sistema recomendado.
- Escritura creativa y traduccion, sin filtros de contenido (modelo "uncensored").
- Generacion y asistencia de codigo en contextos de programacion.
- Llamada a herramientas (tool calling / function calling) para escenarios de agente, con plantilla de chat compatible con `--jinja` en llama.cpp.
- Razonamiento de bajo esfuerzo por defecto: el modelo responde directamente sin desplegar una cadena de pensamiento visible larga; se evaluo con `reasoning_effort: low`.
- Interfaz compatible con servidor de API estilo OpenAI mediante `llama-server` (`endpoints_compatible` en los metadatos).
- No soporta entrada de imagenes ni video (solo pesos de texto, sin `mmproj`).

## Casos de uso

- Atencion al cliente en chino tradicional: el modelo puede mantener conversaciones multi-turno con hasta 32K tokens de contexto, suficiente para historiales extensos o documentacion adjunta, y responde en el registro de Taiwan que el autor recomienda en el prompt de sistema.
- Generacion de codigo en local: con temperatura 0,1-0,3 y `top_k 64`, `top_p 0,95`, puede integrarse en flujos de desarrollo que requieran un modelo de codigo en chino tradicional, ejecutado en una sola GPU de 32 GB sin dependencia de la nube.
- Agentes con tool calling: el modelo se ajusto especificamente para escenarios de llamada a herramientas; combinado con `llama-server --jinja`, expone una API compatible con OpenAI que permite conectar herramientas MCP o funciones locales. El autor exige confirmacion humana en operaciones de borrado, modificacion o parada de servicios.
- Escritura creativa sin restricciones: para autores que necesiten generar ficcion sin filtros, el modelo ofrece un tono conversacional directo y es util como base para pruebas de redaccion en chino tradicional.
- Traduccion y adaptacion zh-TW / en: al estar entrenado con enfasis en chino tradicional de Taiwan, es adecuado para localizar contenidos al registro taiwanes, no solo al chino simplificado.
- Investigacion en seguridad defensiva: analisis de jailbreaks, pruebas de robustez y estudios sobre modelos sin RLHF de rechazo con licencia Apache 2.0 y pesos abiertos en GGUF.
- Evaluacion de cuantizacion: el repositorio incluye hashes SHA-256 y una configuracion de referencia reproducible en llama.cpp (b13551), lo que facilita estudios comparativos de cuantizacion Q4_K_M frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo indica que las evaluaciones se realizaron con `reasoning_effort: low` y que la calidad de Q4_K_M puede ser inferior a BF16, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: con el GGUF `Q4_K_M` de 15,77 GiB y contexto de 32K con cache KV cuantizada a q8_0, el autor indica que la configuracion funciona en una GPU de 32 GB (prueba realizada con `-ngl 99 -c 32768 --cache-type-k q8_0 --cache-type-v q8_0 -np 1`).
- GPUs recomendadas: por encima de 24-32 GB de VRAM para 32K de contexto; el autor no enumera modelos concretos de GPU, por lo que la asignacion a A100/H100/RTX 4090 no esta documentada. Con RTX 4090 (24 GB) no hay garantia con 32K de contexto; reduce `-c` o `-ngl` segun el aviso del autor.
- Cabe en GPU consumer: parcialmente; con cuantizacion q8_0 en cache KV y contexto reducido podria ajustarse a GPUs de 24 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), con `--jinja` para plantilla de chat y `--chat-template-kwargs '{"reasoning_effort":"low"}'`. No se mencionan vLLM, Ollama ni TGI en la documentacion del repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay modelos equivalentes documentados en la informacion proporcionada. La unica comparacion posible es con su底座 directo:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TWilight-Muse-1.5-30B-Uncensored-v1-GGUF (este) | ~27,85B densos | hasta 32K (config. de prueba) | GGUF Q4_K_M | Apache 2.0 + politica de uso de Meta | Hugging Face, biblioteca gguf |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base directo) | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face (referenciado) |
| meta-models/Muse-Glimmer-1.5-30B (original) | No disponible en la informacion | No disponible | No disponible | Politica de uso de Muse Glimmer | Hugging Face (referenciado) |

No se dispone de datos de rendimiento comparativo (benchmarks) entre ellos.

## Limitaciones y advertencias

- Alucinacion de entorno: sin herramientas o archivos reales conectados, el modelo puede inventar rutas, cuentas de usuario, puertos o resultados de ejecucion plausibles; el autor lo advierte explicitamente.
- Riesgo en el uso como agente: cualquier accion de borrado, modificacion o detencion de servicios debe contar con confirmacion humana; el prompt de sistema reduce pero no garantiza el cumplimiento.
- Modelo sin censura ("uncensored"): el usuario asume la responsabilidad legal y de cumplimiento de los contenidos generados; la etiqueta `not-for-all-audiences` figura en el repo.
- Cuantizacion con perdida: `Q4_K_M` puede degradar la calidad frente al BF16; no se publican mediciones del impacto.
- Cobertura idiomatica limitada: los metadatos solo declaran zh (tradicional) e ingles; el rendimiento en espanol u otras lenguas no esta documentado.
- Razonamiento de bajo esfuerzo: el modelo tiende a responder directamente sin cadena de pensamiento extensa; las tareas que requieran razonamiento profundo deberian evaluarse antes de produccion.
- Sin multimodalidad: no admite imagenes ni video (falta `mmproj`).
- Licencia: Apache 2.0 en el repo, pero el modelo original de Meta tiene una politica de uso (Muse Glimmer Usage Policy) que debe consultarse y cumplirse; el autor remite a ella.
- Version de llama.cpp requerida: solo versiones que soporten la arquitectura `muse-glimmer` (probado en b13551); las builds antiguas no cargaran el modelo.
- Contexto: la configuracion de 32K es la probada por el autor, no necesariamente el maximo del modelo; reducir `-c` o `-ngl` en GPUs con menos VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TWilight-Studio/TWilight-Muse-1.5-30B-Uncensored-v1-GGUF
- Modelo base directo: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Politica de uso del original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- llama.cpp (implementacion de inferencia): https://github.com/ggml-org/llama.cpp

Nota: los resultados de busqueda web obtenidos no contienen informacion tecnica sobre este modelo; solo hacen referencia a la saga cinematografica Twilight, por lo que se descartan como fuentes relevantes. No se han encontrado papers, blogs ni demos adicionales.
