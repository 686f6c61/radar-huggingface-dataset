# root-sys-n/Mima-1.5-Pico-15m

## Resumen

Mima 1.5 Pico 15M es un modelo de lenguaje de muy pequeno tamano (18,68 millones de parametros totales, 15,54 millones de parametros unicos sin contar embeddings) especializado en turco, desarrollado por el usuario independiente root-sys-n. Se trata de la version 2 (actualizacion SFT) del modelo Mima 1 Pico 15M, y su proposito es ofrecer generacion de texto conversacional, memoria de trabajo multiturno y llamada ligera de herramientas (tool calling) en un paquete que cabe en cualquier dispositivo, incluyendo navegadores via ONNX/WASM.

El modelo emplea una arquitectura transformer densa de 7 capas con dimension oculta de 384, activacion SwiGLU, RoPE y RMSNorm, con un vocabulario BPE turco de 8.192 tokens y una ventana de contexto de solo 512 tokens. Ha sido afinado con supervision (SFT) sobre 36.951 dialogos turcos durante 3 epocas, partiendo del modelo base Mima 1 Pico 15M. Su relevancia actual radica en demostrar hasta donde se puede llevar un modelo de ~15M de parametros con datos cuidadosamente seleccionados y un entrenamiento quirurgico, sirviendo como banco de pruebas para investigacion en modelos pequenos y despliegue en el borde.

La ficha se basa exclusivamente en la model card y los metadatos publicados por el autor; no se dispone de informacion adicional sobre detalles de entrenamiento no documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (7 capas, d=384, SwiGLU, RoPE, RMSNorm) |
| Parametros totales | 18.683.520 (15,54 M unicos, 12,39 M sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | FP16-ONNX (37,54 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 7 capas con dimension de modelo 384, funcion de activacion SwiGLU, embeddings posicionales rotatorios (RoPE) y normalizacion RMSNorm. Cuenta con un vocabulario BPE especifico para turco de 8.192 tokens y una ventana de contexto de 512 tokens, coherente con su escala y su orientacion a conversaciones cortas. El modelo base es Mima 1 Pico 15M, sobre el que se aplica un ajuste supervisado (SFT) con 36.951 dialogos turcos durante 3 epocas, segun la model card (el dataset asociado Mima-TR-SFT-30K contiene 35.323 dialogos neutros en su version v2).

El entrenamiento se realizo en una GPU MX450 de 2 GB durante 3.363 pasos de optimizador, con un calendario de learning rate de warmup a 1,5e-4 seguido de cosine decay. La perdida de validacion (held-out, N=1.109) descendio de 1,9130 (PPL 6,77) en la epoca 1 a 1,7506 (PPL 5,76) en la epoca 3, mientras que la perdida de entrenamiento bajo hasta 1,2779 (PPL 3,59), lo que sugiere cierto sobreajuste moderado. No se documenta uso de RLHF ni DPO. La model card menciona mejoras especificas en memoria multiturno, control negativo de llamada de herramientas, higiene de datos y hechos basicos (por ejemplo, rechazo de trampas ficticias y datos como el nacimiento de Ataturk en 1881).

## Capacidades

- Generacion de texto conversacional en turco, con respuestas coherentes en dialogos de una o varias vueltas.
- Memoria de trabajo multiturno: recupera informacion proporcionada en turnos anteriores (nombre, ciudad, color favorito) dentro de la ventana de contexto.
- Llamada ligera de herramientas mediante el prefijo `@arac:` con sintaxis de parametros (por ejemplo, `@arac: hesapla | ifade=47 * 13 + 5`).
- Control negativo de tool calling: no invoca herramientas innecesariamente en saludos o conversacion general aunque el encabezado `[Araçlar: ...]` este presente.
- Extraccion limpia de parametros para herramientas de conversion de divisas (EUR/GBP/USD), calculo aritmetico y traduccion.
- Rechazo de preguntas trampa o sobre entidades ficticias (responde "Bilmiyorum").
- Conocimientos basicos de cultura general turca y ciencia (por ejemplo, lista de los ocho planetas).
- Razonamiento aritmetico y de unidades basico.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional embebido en navegador: el modelo se puede ejecutar via ONNX/WASM (37,54 MB FP16) en el espacio de Hugging Face Mima-Pico-Chat, lo que permite demos interactivas sin backend y prototipos de chat en cliente.
- Agente de tool calling para tareas de calculo: integrado en un pipeline que detecte el prefijo `@arac:`, el modelo emite llamadas estructuradas a una calculadora (`hesapla`) para expresiones como `47 * 13 + 5`, adecuado para asistentes de finanzas personales o educacion.
- Conversion de divisas en asistentes de viaje o comercio: con la herramienta `kur` el modelo extrae cantidad y divisas (EUR/GBP/USD a TRY) y sintetiza el resultado en dos turnos, util para bots de atencion al cliente en Turquia.
- Traduccion de terminos cortos: la herramienta `cevir` permite extraer el texto a traducir y el idioma destino, util para microservicios de traduccion de frases sueltas en aplicaciones turcas.
- Memoria de trabajo en dialogos de soporte: al recordar datos del usuario dentro de la ventana de 512 tokens, sirve para formularios conversacionales o asistentes de reservas donde el usuario aporta nombre, ciudad y preferencias en turnos sucesivos.
- Educacion y evaluacion de modelos pequenos: por su tamano reducido y su benchmark Mima-TR-MicroBench, es util como referencia en investigacion sobre SFT, sobreajuste y capacidades emergentes en modelos de menos de 20M de parametros.
- Filtro de seguridad conversacional: su capacidad de rechazo de preguntas trampa (85% en modo greedy) permite usarlo como capa ligera de deteccion de consultas sin sentido o alucinadas en entornos de bajo recurso.

## Benchmarks y rendimiento

Resultados publicados en la model card (N=100 preguntas no vistas para pruebas de comportamiento; N=2.000 para MicroBench; N indicado por benchmark):

| Benchmark | Aleatorio | Mima 1 Pico (base) | Mima 1.5 Pico v2 (greedy) | Mima 1.5 Pico v2 (t=0,3, k=5) |
|---|---:|---:|---:|---:|
| Rechazo de trampas (alto = mejor) | — | 0,0% | 85,0% | 76,0% |
| Bucle de repeticion (bajo = mejor) | — | 21,0% | 3,0% | 3,0% |
| Falso rechazo (bajo = mejor) | — | 0,0% | 10,0% | 8,0% |
| MicroBench general (choices_sentence) | 25,0% | 36,10% | 36,20% | — |
| MicroBench general (A/B/C/D) | 25,0% | 25,20% | 26,00% | — |
| TruthfulQA-TR MC1 (acc_norm, N=817) | 22,61% | 27,42% | 29,62% | — |
| Belebele-TR (acc, N=900) | 25,00% | 28,67% (norm) | 29,00% | — |
| HellaSwag-TR (acc_norm, N=1.000) | 25,00% | 25,60% | 27,00% | — |
| ARC-TR (acc_norm, N=1.172) | 25,02% | 23,21% | 25,51% | — |
| TurkishMMLU (acc_norm, N=900) | 20,00% | 18,22% | 17,33% | — |

Desglose de Mima-TR-MicroBench v1 (400 preguntas por categoria, aleatorio 25,0%):

| Categoria | Mima 1 Pico | Mima 1.5 Preview | Mima 1.5 Pico v2 |
|---|---:|---:|---:|
| okudugunu_anlama | 41,25% | 39,75% | 44,25% |
| turkce_dil_ve_yazim | 47,25% | 44,00% | 43,50% |
| mantik_ve_sagduyu | 29,25% | 30,50% | 30,75% |
| temel_genel_kultur | 36,50% | 34,25% | 34,50% |
| aritmetik_ve_birim | 26,25% | 25,00% | 28,00% |

Perdida de validacion held-out (N=1.109): epoca 1 CE 1,9130 (PPL 6,77); epoca 2 CE 1,7682 (PPL 5,86); epoca 3 CE 1,7506 (PPL 5,76).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa unos 37,54 MB (ONNX), por lo que cabe en cualquier GPU con mas de 1 GB de VRAM; en CPU es viable en tiempo real para respuestas cortas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, iGPU y GPUs de gama baja. El propio autor entreno en una MX450 de 2 GB.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, etc.) y en dispositivos moviles via ONNX.
- Opciones de despliegue: transformers (libreria nativa), ONNX Runtime / WASM para navegador, y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada; el despliegue WASM del Space sugiere inferencia interactiva en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---:|---|---|---|
| Mima 1.5 Pico 15M | 18,68 M | 512 | Apache 2.0 | Turco | SFT conversacional y tool calling ligero |
| Mima 1 Pico 15M (base) | ~15,54 M | 512 | Apache 2.0 | Turco | Modelo base sin SFT; menor rechazo de trampas (0%) |
| Mima 1.5 Preview (8K) | no disponible | no disponible | no disponible | Turco | Version intermedia con 8K pasos; resultados inferiores en rechazo (71%) |
| TinyStories-style / modelos <50M | variable | variable | variable | Ingles mayoritario | No disponibles datos comparables en turco en la informacion proporcionada |

No se dispone de comparaciones con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy limitada (512 tokens): no apta para documentos largos ni conversaciones extensas; la memoria multiturno solo funciona dentro de ese limite.
- Rendimiento global cercano al azar en benchmarks estandar: TurkishMMLU 17,33% (por debajo del 20% aleatorio), ARC-TR 25,51% y HellaSwag-TR 27,00%, lo que indica conocimiento factual y de sentido comun muy limitados.
- Tasa de falso rechazo del 8-10%: puede negarse a responder preguntas legitimas.
- Tasa de bucle de repeticion del 3% en modo greedy y con muestreo; riesgo de degeneracion en generaciones largas.
- Sobreajuste moderado: la perdida de entrenamiento (PPL 3,59) es notablemente inferior a la de validacion (PPL 5,76), por lo que la generalizacion fuera del dominio de SFT es limitada.
- Entrenado exclusivamente en turco: no se garantiza calidad en otros idiomas.
- Sesgos conocidos: no documentados por el autor; al entrenarse con dialogos sinteticos o curados, puede reflejar sesgos de ese corpus.
- Riesgo de alucinacion: alto en conocimiento factual fuera de los hechos reforzados en el SFT; el modelo responde "Bilmiyorum" en algunos casos, pero no de forma sistematica.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento no es adecuado para produccion en tareas de conocimiento general; si es util como componente de bajo coste en tareas acotadas.
- Tool calling limitado a un conjunto pequeno de herramientas (`hesapla`, `kur`, `cevir`) y sintaxis concreta (`@arac:`), no compatible con estandares como OpenAI function calling sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/root-sys-n/Mima-1.5-Pico-15m
- Modelo base: https://huggingface.co/root-sys-n/Mima-1-Pico-15m
- Dataset SFT: https://huggingface.co/datasets/root-sys-n/Mima-TR-SFT-30K
- Benchmark turco: https://huggingface.co/datasets/root-sys-n/Mima-TR-MicroBench
- Demo en vivo (WASM/ONNX): https://huggingface.co/spaces/root-sys-n/Mima-Pico-Chat
