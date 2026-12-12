# netprojects/Clef-2-LayerFit-MLX-6bit

## Resumen

Clef-2-LayerFit-MLX-6bit es una cuantizacion en 6 bits del modelo Cloudflare/clef-2, un modelo de decision (no generativo) construido sobre el backbone Qwen4-35B-A3B. Lo publica NetProjects, un tercero no afiliado a Cloudflare ni al equipo de Qwen, el 12 de diciembre de 2026. El modelo recibe un estado arbitrario (texto o JSON) y un conjunto de preguntas tipadas (si/no, eleccion multiple, puntuacion) y devuelve, en un unico forward pass, una probabilidad para cada opcion permitida de cada pregunta, sin generar texto.

La relevancia practica esta en el formato de despliegue: es una build MLX pensada para Apple Silicon, con un runtime propio (`clef2_mlx`) que expone un servidor compatible con el endpoint `/v1/systemone`. La receta LayerFit mantiene en 8 bits los pesos que usa cada token (atencion, expertos compartidos, hyper-connections, embeddings) y solo comprime los expertos enrutados, redondeados con una matriz de importancia medida sobre los pesos BF16 originales. El repo pesa 48,2 GB y declara 55.964.637.075 parametros en safetensors.

El modelo base es un fine-tune de Qwen4-35B-A3B (arquitectura MoE) mas una cabeza de esquema conjunta de Cloudflare. No genera texto: la cabeza MTP se omite deliberadamente en esta build. Es una herramienta de clasificacion y decision estructurada, no un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B) + cabeza de esquema conjunta de Cloudflare |
| Parametros totales | 55.964.637.075 |
| Parametros activos | no disponible (el tag indica MoE; el modelo base es 35B-A3B, pero no se detalla en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (esta build); builds hermanas en 3, 4 y 8 bits; GGUF para llama.cpp |
| Idiomas soportados | no disponible (el set de humo incluye texto griego) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El backbone es Qwen4-35B-A3B, un transformer con mezcla de expertos. Sobre el se monta la cabeza de esquema conjunta de Cloudflare, que lee las filas de tokens de opcion de la capa de salida y produce probabilidades por opcion. La build cuantiza con la receta LayerFit: atencion, expertos compartidos, hyper-connections y embeddings permanecen en 8 bits; solo los expertos enrutados se comprimen a 6 bits y se redondean con una matriz de importancia calculada sobre los pesos BF16 de Clef-2. La cabeza conjunta se envia sin tocar en BF16 (`joint_head.safetensors`) y la capa de salida se mantiene en 8 bits. La cabeza MTP se excluye porque el modelo no genera texto.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card de Cloudflare/clef-2. La validacion de esta build es una comprobacion de fidelidad, no un benchmark: se comparo el port del codificador de prompt y la cabeza conjunta con el codigo de Cloudflare (identicos token ids y puntuaciones de opcion coincidentes) y se ejecuto un set de humo de 20 peticiones y 37 preguntas (tickets de soporte, resenas, spam, codigo, triaje, texto griego).

## Capacidades

- Clasificacion y decision estructurada: devuelve probabilidad por opcion para preguntas de tipo `noul` (si/no), `choice` (eleccion multiple) y `score` (puntuacion ordinal).
- Entrada de estado arbitraria: acepta cualquier JSON o texto como estado de entrada.
- Inferencia en un solo forward pass: no genera texto, lo que elimina latencia de decodificacion autoregresiva.
- Servidor HTTP con endpoint `/v1/systemone` mediante el runtime `clef2_mlx`.
- API Python via `ClefMLX(...).systemone(request)`.
- Solo texto: no admite imagenes ni video en esta build.
- Compatible con mlx-vlm 0.8.4; si oMLX esta instalado, usa su runtime Qwen4.
- Capacidades multilingues: no documentadas; el set de humo incluye texto griego, pero no se declaran idiomas soportados.

## Casos de uso

- Triaje de tickets de soporte: enviar el mensaje del cliente como estado y preguntas tipadas (intencion, enfado, urgencia) para enrutar automaticamente cada ticket; el ejemplo de la model card usa exactamente este escenario con un cargo duplicado.
- Moderacion de resenas y spam: clasificar resenas y comentarios con preguntas de eleccion multiple (categoria de abuso, spam si/no) sin coste de generacion de texto.
- Enrutamiento de intenciones en asistentes: usar la salida de `choice` para decidir la rama de un flujo conversacional antes de invocar un LLM generativo.
- Clasificacion de codigo: el set de humo incluye preguntas sobre codigo, por lo que encaja en tareas de etiquetado (tipo de error, lenguaje, severidad) sobre fragmentos.
- Puntuacion ordinal de riesgo: con preguntas de tipo `score` (low/medium/high/critical) para priorizar colas de revision o alertas.
- Despliegue local en Apple Silicon: prototipado y evaluacion en un MacBook Pro M5 Max sin GPU dedicada, gracias al runtime MLX y a la build de 48,2 GB.
- Extraccion de senales estructuradas para pipelines de datos: poblar campos tipados de un esquema a partir de texto libre sin generar texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una comprobacion de fidelidad de la cuantizacion frente a los pesos BF16 originales:

| Build | Tamano | Misma opcion top que BF16 | Brecha media de probabilidad |
|---|---|---|---|
| LayerFit MLX 3bit | 30,6 GB | 97,3% | 0,034 |
| LayerFit MLX 4bit | 34,9 GB | 97,3% | 0,022 |
| LayerFit MLX 6bit (esta) | 48,2 GB | 97,3% | 0,012 |
| LayerFit MLX 8bit | 61,4 GB | 100,0% | 0,008 |

Los resultados de benchmarks propios del modelo base deben consultarse en la model card de Cloudflare/clef-2.

## Requisitos de hardware

- VRAM/RAM unificada: el repo ocupa 48,2 GB, por lo que se necesita al menos esa cantidad de memoria unificada; en la practica, un Mac con 64 GB o mas.
- GPU: disenado para Apple Silicon (MLX); probado en un MacBook Pro M5 Max con MLX 0.32.5.
- GPU consumer: no aplica en el sentido habitual; requiere memoria unificada de Apple. Para CUDA existe la build GGUF en netprojects/Clef-2-GGUF.
- Despliegue: runtime `clef2_mlx` (`clef2 serve --model ... --port ...`), API Python, y GGUF para llama.cpp.
- Latencia y throughput: no disponibles; al ser un unico forward pass sin generacion, la latencia depende del tamano del estado y del numero de preguntas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Clef-2-LayerFit-MLX-6bit | 55,96B (MoE) | no disponible | safetensors MLX | Apache 2.0 | Decision model, solo Apple Silicon |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | safetensors | Apache 2.0 | Referencia original, sin cuantizar |
| Clef-2-LayerFit-MLX-8bit | 55,96B (MoE) | no disponible | safetensors MLX | Apache 2.0 | 61,4 GB, 100% coincidencia top con BF16 |
| Clef-2-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Para llama.cpp, no solo Apple Silicon |

No se dispone de datos de rendimiento comparativo con otros modelos de decision en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo probabilidades por opcion; no sirve para chat ni para redactar.
- Solo texto: sin soporte de imagenes ni video.
- La fidelidad de la cuantizacion es del 97,3% en la opcion top (6 bits), no del 100%; puede cambiar decisiones en casos limite.
- No se declaran idiomas soportados ni sesgos conocidos; el unico dato multilingue es una prueba con texto griego.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las probabilidades pueden ser poco calibradas en dominios alejados del entrenamiento.
- Licencia Apache 2.0, igual que el original; no afiliado a Cloudflare, Alibaba Group ni al equipo de Qwen.
- LayerFit es una marca registrada de NetProjects.
- Requiere hardware Apple Silicon con memoria unificada suficiente (48,2 GB de pesos); no es desplegable en GPUs consumer convencionales sin la variante GGUF.
- Los benchmarks del modelo base no se reproducen aqui; hay que consultarlos en la model card de Cloudflare.

## Enlaces

- Repo Hugging Face: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build 3 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Build 4 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Build 8 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Clef-2-GGUF
- Build de referencia LayerFit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- NetProjects: https://netprojects.com
