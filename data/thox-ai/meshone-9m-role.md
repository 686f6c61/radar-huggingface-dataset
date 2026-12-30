# Thox-ai/MeshOne-9M-role

## Resumen

MeshOne-9M-role es un modelo de generacion de texto de 8,9 millones de parametros desarrollado por Thox-ai, derivado mediante un fine-tune de Thox-ai/ThoxMicro-1bit-9M. Se trata de un modelo ternario BitNet b1.58 pensado para ejecutarse en dispositivos de borde de la propia compania (ThoxAir, ThoxMini, ThoxClip y ThoxKey) como "voz de nodo" de su ecosistema MeshOne cuando no hay un equipo THOX disponible.

Su proposito no es responder preguntas ni razonar: es una identidad conversacional ligera que se nombra a si misma, reconoce por tipo las peticiones de accion y declara de forma explicita que no puede ejecutarlas cuando esta sin conexion, ademas de rechazar preguntas que no puede conocer. Por diseno no almacena hechos de empresa y no es un modelo de question answering.

Es relevante por su enfoque extremo de eficiencia: el artefacto principal para dispositivo (TERN1) ocupa 4,42 MB y la exportacion Q8_0 en GGUF para llama.cpp/Ollama pesa unos 10 MB, con un pico de RAM medido de 213 a 412 MB segun el contexto. El modelo esta publicado como modelo de investigacion (estado PUBLISHED, RESEARCH MODEL) con licencia Apache 2.0 y soporte unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BitNet b1.58, transformer ternario (pesos ternarios, biblioteca `tern1`) |
| Parametros totales | 8.917.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 (ThoxAir) y 32.768 (ThoxMini, ThoxClip, ThoxKey) en Ollama |
| Tipos de cuantizacion | Q8_0 (GGUF); artefacto nativo TERN1 ternario |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | TERN1 (4.420.028 B) y GGUF Q8_0 (9.771.136 B); tokenizador `thoxtok.bin` (161.641 B) y `manifest.json` |

## Arquitectura y entrenamiento

El modelo parte de ThoxMicro-1bit-9M, una arquitectura BitNet b1.58 con 8.917.248 parametros cuyos pesos son ternarios (valores -1, 0 y +1). Sobre esa base se ha realizado un fine-tune de rol ("node voice") con un corpus especifico de MeshOne, y el resultado se ha exportado al formato propietario TERN1 para el runtime de nodo MeshOne. El proceso de exportacion a GGUF (`training/node-voice/tern1_to_gguf.py` en el repositorio `ttracx/meshone`) dequantiza los tensores TERN1 (trit multiplicado por la escala del tensor; embedding int8 multiplicado por su escala de fila), permuta las matrices q y k al orden de rotacion de llama.cpp y escribe Q8_0 reutilizando los metadatos GGUF y el tokenizador de la linea ThoxMicro-1bit-9M, con tokenizador byte a byte identico.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset del fine-tune, ni sobre el uso de RLHF o DPO. Si se documentan detalles de inferencia: plantilla de prompt con marcadores `<|user|>` y `<|thox|>`, parada en el siguiente marcador `<|` y decodificacion greedy. El modelo no tiene modo de razonamiento (no thinking mode) y la model card indica que la variante publicada en Ollama no declara la capacidad de herramientas (tool calls no soportados).

## Capacidades

- Generacion de texto en ingles con rol de identidad: se nombra a si mismo como MeshOne.
- Reconocimiento de peticiones de accion por tipo y respuesta explicita de que no puede ejecutarlas cuando esta sin conexion.
- Rechazo explicito de preguntas que no puede conocer y que no estan en su dominio.
- Conversacion de un solo turno orientada a plantilla `<|user|>` / `<|thox|>` con decodificacion greedy.
- Ejecucion en dispositivo (on-device / edge) mediante TERN1 en hardware THOX y mediante GGUF Q8_0 en Ollama y llama.cpp.
- No soporta tool calling ni function calling nativo (declarado como "not supported").
- No es un modelo de razonamiento matematico ni de question answering (puntuaciones de 0,0 % en GSM8K, MATH L1-4 y ARC-Challenge).
- Soporte multilingue limitado al ingles.
- Sin capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Voz de nodo en un dispositivo MeshOne sin conexion: el modelo responde con su identidad y declara que no puede ejecutar acciones cuando no hay un equipo THOX disponible, lo que permite dar una respuesta coherente y honesta en el borde en lugar de silencio o error.
- Confirmacion de identidad en asistentes locales: util en dispositivos de borde (ThoxAir, ThoxMini, ThoxClip, ThoxKey) donde se necesita una capa conversacional minima con pico de RAM de 213 a 412 MB.
- Filtro de peticiones de accion en el pipeline del nodo: el modelo clasifica por tipo las solicitudes de accion y las rechaza o deriva, funcionando como eslabon de enrutado en un sistema local-first.
- Pruebas de integracion de runtimes TERN1 y de exportacion TERN1 a GGUF: sirve como modelo de verificacion para validar la paridad entre el artefacto de dispositivo y la build de llama.cpp/Ollama.
- Prototipado de asistentes embebidos con requisitos de memoria extremos: con 10 MB en Q8_0 y decodificacion greedy, es viable en placas SoC como Allwinner A733 o en entornos con muy poca RAM.
- Demostraciones academicas de redes ternarias BitNet b1.58 en hardware modesto: permite medir comportamiento de pesos ternarios y cuantizacion Q8_0 en un modelo de 8,9 M de parametros.
- Evaluacion comparativa de fine-tunes de rol frente a la base ThoxMicro-1bit-9M: la propia model card documenta la comparacion de longitud mediana de respuesta (57 a 25 tokens en GSM8K, 46 a 25 en MATH, 32 a 28 en ARC).

## Benchmarks y rendimiento

Los datos siguientes provienen de una ejecucion unica de la evaluacion estandar THOX el 2026-12-11, sobre el modelo publicado en Ollama 0.40.13, 150 items por conjunto, sin modo de pensamiento, semilla por item y system prompt plano. Con 150 items el margen es de aproximadamente +-4 puntos, por lo que numeros cercanos deben tratarse como empates.

| Test | Base (ThoxMicro-1bit-9M) | MeshOne-9M-role |
|---|---|---|
| GSM8K accuracy | 0,0 % | 0,0 % |
| MATH L1-4 accuracy | 0,0 % | 0,0 % |
| ARC-Challenge accuracy | 0,0 % | 0,0 % |
| GSM8K median reply tokens | 57 | 25 |
| MATH median reply tokens | 46 | 25 |
| ARC median reply tokens | 32 | 28 |
| Tool calls (native / exact) | no disponible | not supported |

El modelo Q8_0 de 10 MB obtiene 0,0 % en GSM8K, MATH L1-4 y ARC-C, y no soporta tool calls. La model card indica que no se probo el tool calling porque el modelo en Ollama no declara la capacidad de herramientas.

## Requisitos de hardware

- VRAM/RAM para inferencia: pico de RAM medido de 213 MB en ThoxAir (contexto 8.192) y de 412 MB en ThoxMini, ThoxClip y ThoxKey (contexto 32.768), con el archivo Q8_0 de 10 MB.
- GPU recomendadas: no se especifican GPU dedicadas; el objetivo son dispositivos de borde con SoC Allwinner A733 (4 GB, 12 GB) y acompanamiento de XIAO ESP32-S3 Sense en ThoxAir y ThoxClip.
- Compatibilidad con GPU de consumo: si, por el tamano del modelo (8,9 M de parametros, 10 MB en Q8_0) cabe en cualquier GPU de consumo y tambien en CPU; no hay mediciones especificas de latencia o throughput en GPU.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/meshone-9m-role`), llama.cpp mediante el GGUF Q8_0, y runtime propietario TERN1 (`thoxtern.c` de ttracx/thoxmicro, compilado con `gcc -O2 -o thoxtern thoxtern.c -lm`) para el artefacto de dispositivo.
- Latencia y throughput: no disponibles; la model card indica que tokens por segundo y memoria en la placa MeshOne no se han medido todavia (flasheado el 2026-12-01).
- Requiere decodificacion greedy y parada en el marcador `<|`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|---|
| MeshOne-9M-role | 8.917.248 | 8.192-32.768 | BitNet b1.58 ternario | Apache 2.0 | GSM8K 0,0 %, MATH 0,0 %, ARC-C 0,0 %, sin tool calls | GGUF Q8_0 y TERN1 en HF; Ollama |
| Thox-ai/ThoxMicro-1bit-9M (base) | no disponible en la informacion (se infiere misma familia de 9 M) | no disponible | BitNet b1.58 ternario | no disponible | GSM8K 0,0 %, MATH 0,0 %, ARC-C 0,0 % | HF |
| Thox-ai/ThoxKey-9M-role | no disponible | no disponible | BitNet b1.58 ternario | no disponible | no disponible (la model card solo indica que su TERN1 coincide con su Q8_0 publicado) | HF |
| Alternativas de la misma categoria (LLM de ~10 M de parametros) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado de investigacion: la model card lo marca como PUBLISHED, RESEARCH MODEL, un proof-of-concept de dispositivo THOX; no esta pensado para produccion.
- Rendimiento nulo en tareas de razonamiento: 0,0 % en GSM8K, MATH L1-4 y ARC-Challenge; no debe usarse para matematicas, QA factual ni razonamiento multi-paso.
- No soporta tool calling ni function calling nativo, por lo que no puede integrarse en pipelines de agentes que requieran invocar herramientas.
- No almacena hechos de empresa por diseno y no es un modelo de question answering; las respuestas fuera de su rol deben tratarse como rechazos, no como informacion fiable.
- Idiomas: solo ingles; en castellano u otros idiomas no hay soporte declarado.
- Riesgo de alucinacion: aunque se le entrena para declinar preguntas que no conoce, el tamano de 8,9 M y la ausencia de benchmarks conversacionales publicados no permiten descartar respuestas inventadas, especialmente fuera de la plantilla prevista.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las mediciones y el runtime propietario TERN1 son especificos de THOX y no hay garantia de soporte ni de compatibilidad fuera de su stack.
- Requisitos de inferencia estrictos: decodificacion greedy, parada en el marcador `<|` y plantilla concreta; desviarse de ellas degrada el comportamiento.
- Sin mediciones en hardware final: tokens por segundo y memoria en la placa MeshOne no estan medidos; el rendimiento en GPU o CPU dedicada tampoco esta documentado.
- Sesgos conocidos: no se documentan analisis de sesgo, seguridad o toxicidad para este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/MeshOne-9M-role
- Modelo base: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M
- Modelo relacionado: https://huggingface.co/Thox-ai/ThoxKey-9M-role
- Repositorio del runtime TERN1 y scripts de conversion: `ttracx/thoxmicro` (`runtime/tern1-linux/thoxtern.c`) y `ttracx/meshone` (`training/node-voice/tern1_to_gguf.py`)
- Imagenes de la model card: `https://huggingface.co/Thox-ai/MeshOne-9M-role/resolve/main/assets/meshone-9m-role-badges.png`, `meshone-9m-role-stack.png`, `devices.png`, `meshone-9m-role-accuracy.png`, `meshone-9m-role-tokens.png`
- Ejecucion en Ollama: `ollama run Thox-ai/meshone-9m-role`
