# xThr45hx/Qwen3-0.6B-Tensor-NPU-int4

## Resumen

Qwen3-0.6B-Tensor-NPU-int4 es una versión cuantizada a 4 bits de Qwen3-0.6B, el modelo de lenguaje pequeño de la familia Qwen3 desarrollado por el equipo Qwen de Alibaba. La ha publicado el usuario xThr45hx como archivos `.litertlm` compilados específicamente para la TPU (NPU) de los chips Google Tensor G3, G4, G5 y G6 que equipan los Pixel 8, 9, 10 y 11, permitiendo ejecutar inferencia en el acelerador neural del teléfono sin necesidad de root.

El modelo conserva la arquitectura y el conocimiento del Qwen3-0.6B original, pero reduce los pesos a 4 bits mediante una rotación de Walsh-Hadamard seguida de cuantización GPTQ sobre escalas OCTAV, y aplica una memoria de chat (KV cache) de 8 bits con escalas por canal, algo crítico porque Qwen3 necesita una escala por canal en lugar de por capa para no duplicar la perplejidad. El resultado es un modelo de 0,6 mil millones de parámetros con 4.096 tokens de contexto que cabe en 565-727 MB según el chip destino.

Es relevante porque demuestra que es posible llevar un LLM con modo de razonamiento a la NPU de un smartphone de gama alta con pérdidas controladas de calidad (perplejidad de 31,1 a 33,8 en Wikipedia en chino con 2.048 tokens) y velocidades de 21-26 tokens por segundo en generación y 420 tokens por segundo en lectura de contexto largo. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B), cuantizado a 4 bits y compilado para NPU Tensor (TPU) |
| Parametros totales | 0,6 mil millones (según el modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (`ekv4096`) |
| Tipos de cuantizacion | Pesos int4 (rotación Walsh-Hadamard + GPTQ con escalas OCTAV); KV cache en 8 bits con escalas por canal |
| Idiomas soportados | Inglés y chino (`en`, `zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, compilado para Google Tensor G3/G4/G5/G6); también se incluye la versión sin compilar en `uncompiled/` |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. No se ha entrenado un modelo nuevo: el autor parte de los pesos originales de Qwen3-0.6B (Apache-2.0) y los transforma exclusivamente mediante cuantización y compilación, sin entrenamiento adicional.

La innovación técnica clave está en el pipeline de cuantización. Primero se aplica una rotación de Walsh-Hadamard dentro del grafo, y después GPTQ sobre escalas OCTAV; el autor señala que OCTAV por sí solo duplica la perplejidad (de 31 a 64) y que la combinación con la rotación la mantiene en 33,8. Para la memoria de chat en 8 bits, coloca las escalas en la query y en la salida de atención en lugar de la propia memoria, lo que hace la escritura 8 veces más rápida que escalar la memoria. Además, la matriz de salida se separa como un segundo programa pequeño (menos de 2 ms en G6), la atención al leer 128 tokens se divide en bloques de 16 filas en G6 y de 64 en los demás, y las normas con valores cercanos a 7.000 se dividen por su máximo para que sus cuadrados quepan en fp16 en G3/G4/G5. Los archivos incluyen los ajustes de muestreo de Qwen (temperatura 0,6, top-p 0,95, top-k 20) y activan `enable_npu_non_greedy_sampling` para que LiteRT-LM no decodifique de forma greedy.

## Capacidades

- Generación de texto en inglés y chino.
- Modo de razonamiento (thinking) funcional, a unos 22 tokens por segundo en Pixel 11.
- Lectura y comprensión de contexto largo de hasta 4.096 tokens, con recuperación de información enterrada en el texto (el autor encontró un número oculto en un texto de 2.641 tokens).
- Memoria de conversación multi-turno: recordó un nombre y el nombre del perro del primer mensaje al final de un chat de 8 preguntas.
- Generación creativa breve, como cuentos cortos (188 tokens en 25,7 tokens por segundo con 0,4 s hasta la primera palabra).
- Capacidad aritmética básica, aunque el autor advierte que puede equivocarse en cálculos.
- No se menciona soporte de tool calling, function calling ni agentes en la información disponible.
- No tiene visión ni audio: la pipeline es text-generation.

## Casos de uso

- Asistente de chat en el propio teléfono Pixel: el modelo corre en la NPU sin root y con 4.096 tokens de contexto, suficiente para conversaciones de varios turnos con memoria de corto plazo; el autor verificó que recuerda datos del primer mensaje al final de un chat de 8 preguntas.
- Autocompletado y corrección de texto en teclados personalizados: el proyecto original de este trabajo es VoidInput, un teclado chino, donde el modelo sugiere continuación de texto en local con latencia baja (0,4 s hasta la primera palabra).
- Resumen y extracción de información de documentos largos: con 420 tokens por segundo de lectura y capacidad de localizar un dato enterrado en 2.641 tokens, sirve para resumir o hacer preguntas sobre notas, correos o artículos en el dispositivo.
- Generación de cuentos y textos creativos breves sin conexión: en Edge Gallery generó un cuento en inglés de 188 tokens a 25,7 tokens por segundo, útil para apps de entretenimiento o educación sin dependencia de la nube.
- Privacidad en aplicaciones de notas y diario: al ejecutarse 100% en local en el NPU, permite procesar contenido sensible (diarios, mensajes, historial médico) sin enviarlo a un servidor.
- Prototipado de apps on-device para desarrolladores de Android: con los archivos precompilados para G3 a G6 y el SDK de Tensor, los desarrolladores pueden integrar un LLM en apps de Pixel sin gestionar infraestructura y con LiteRT-LM 0.20 o superior.
- Evaluación de NPU y benchmark de hardware: el autor publica cifras de throughput (21-23 tokens por segundo escribiendo, 420 leyendo) que sirven para comparar el rendimiento del acelerador entre chips Tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son las mediciones de rendimiento y calidad del autor en un Pixel 11 Pro XL con LiteRT-LM 0.20.1:

| Metrica | Valor |
|---|---|
| Perplejidad (Wikipedia en chino, 2.048 tokens) | 31,1 (fp) a 33,8 (int4); la memoria de chat a 8 bits suma menos del 1% |
| Generación (escritura) | 21 a 23 tokens por segundo |
| Generación en Edge Gallery 1.0.25 (cuento de 188 tokens) | 25,7 tokens por segundo, primera palabra tras 0,4 s |
| Lectura de contexto largo (2.641 tokens) | 420 tokens por segundo |
| Modo thinking | Funcional, 22 tokens por segundo |
| Recuperación de dato enterrado en texto | Encontrado |
| Memoria tras 8 preguntas | Recordó nombre y nombre del perro |
| Tiempo de la matriz de salida separada | Menos de 2 ms en G6 |

## Requisitos de hardware

- Tamaño de los archivos: 727 MB (Tensor G6, Pixel 11), 706 MB (Tensor G5, Pixel 10), 565 MB (Tensor G4, Pixel 9) y 565 MB (Tensor G3, Pixel 8).
- Hardware objetivo: solo NPU de Google Tensor G3/G4/G5/G6 en Pixel 8, 9, 10 y 11; no está pensado para GPU de escritorio ni para otros aceleradores.
- Consumer hardware: sí cabe en un smartphone Pixel de gama alta; no se reporta uso en GPU de consumo.
- Software de despliegue: LiteRT-LM 0.20 o superior con backend NPU (probado con 0.20.1) y la app Edge Gallery en la versión para Tensor (`ai_edge_gallery_app_tensor_g6.apk` o `..._g5.apk` según chip), configurando Accelerator: NPU y Max tokens: 4096.
- Latencia y throughput: 0,4 s hasta la primera palabra, 21-26 tokens por segundo generando y 420 tokens por segundo leyendo contexto, medidos en Pixel 11 Pro XL.
- Solo el archivo de G6 está probado en un dispositivo real (Pixel 11 Pro XL); G3, G4 y G5 se validaron comparando grafos en un ordenador, no en teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Plataforma | Licencia | Disponibilidad y rendimiento |
|---|---|---|---|---|---|---|
| Qwen3-0.6B-Tensor-NPU-int4 | 0,6 B | 4.096 | int4 GPTQ + Hadamard, `.litertlm` | NPU Tensor G3-G6 (Pixel 8-11) | Apache-2.0 | Publicado; 21-26 tok/s en Pixel 11; perplejidad 33,8 |
| Qwen3-0.6B (original) | 0,6 B | No disponible en la información | fp16/bf16 (safetensors) | GPU/CPU genéricos | Apache-2.0 | Base no cuantizada; no ejecuta en NPU Tensor sin este trabajo |
| Qwen3 original en formato litertlm (no NPU) | 0,6 B | No disponible | No disponible | LiteRT-LM en CPU/GPU | Apache-2.0 | No disponible en la información proporcionada |

No hay datos de benchmark de modelos comparables en la información disponible más allá del propio Qwen3-0.6B original, cuyo rendimiento no se cuantifica en la model card.

## Limitaciones y advertencias

- Es un modelo de 0,6 mil millones de parámetros: el propio autor advierte que puede cometer errores factuales (llamó al Atlántico el océano más grande) y miscalcular.
- Con decodificación greedy repite texto sin fin; hay que usar los ajustes de muestreo de Qwen (temperatura 0,6, top-p 0,95, top-k 20) y LiteRT-LM 0.20 o superior con `enable_npu_non_greedy_sampling`.
- La cuantización a 4 bits degrada la calidad: la perplejidad sube de 31,1 a 33,8 en Wikipedia en chino.
- Solo soporta inglés y chino; no se reportan otras lenguas.
- Contexto limitado a 4.096 tokens.
- Solo funciona en la NPU de chips Tensor G3 a G6; los archivos de G3, G4 y G5 no se han probado en teléfonos reales, solo comparando grafos.
- LiteRT-LM arranca siempre con la misma semilla aleatoria, así que la primera pregunta tras reiniciar puede dar la misma respuesta.
- Los archivos generados con `litert-lm-builder` 0.21 que mueven los pesos a una sección propia no cargan en LiteRT-LM 0.20.1 en la NPU; hay que usar `--weights-in-model-graph=true`.
- La compilación requiere acceso propio al SDK de Google Tensor (versión 2.3 beta), que no se distribuye con el repositorio.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen3-0.6B.
- Las cifras de rendimiento provienen de una sola ejecución del autor; no hay benchmarks reproducibles independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xThr45hx/Qwen3-0.6B-Tensor-NPU-int4
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio Edge Gallery (APKs para Tensor): https://github.com/google-ai-edge/gallery/releases
- Proyecto VoidInput (teclado chino): https://github.com/tgeng/VoidInput
