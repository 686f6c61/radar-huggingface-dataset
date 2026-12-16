# reaperdoesntknow/Discovery

## Resumen

DiscoverLM-70M-Base es un modelo de lenguaje causal de 70 millones de parametros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face bajo el identificador `reaperdoesntknow/Discovery`. Su principal singularidad es la arquitectura Mixture-of-Attentions (MoA), que sustituye la puntuacion de atencion clasica por producto escalar (Q·Kᵀ) por una distancia de Mahalanobis negativa al cuadrado bajo una metrica diagonal aprendida, con un regularizador que impone la desigualdad triangular sobre triples aleatorios durante el entrenamiento.

El modelo se distribuye con licencia CC, soporta unicamente ingles, emplea un vocabulario personalizado de 48.000 tokens y esta pensado para generacion de texto. Su relevancia radica en que propone una alternativa geometricamente fundamentada a la atencion estandar, con mecanismos adicionales como BlackHoleRoPE (codificacion posicional rotatoria con perturbaciones de fase aprendidas), un router top-2 sobre cuatro caminos de atencion paralelos y un HyperFFN de tres ramas.

El entrenamiento se realizo mediante SFT sobre tres datasets publicos: Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), UltraData-Math (matematicas) y alpaca-cleaned (seguimiento de instrucciones general). El repositorio ocupa 0,3 GB y los metadatos del Hub reportan 70.569.408 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Attentions (MoA) causal LM, 4 bloques MoA + HyperFFN |
| Parametros totales | 70.569.408 (69,1M segun desglose del autor) |
| Parametros activos | No es MoE denso; router top-2 sobre 4 caminos de atencion y top-2 sobre 3 ramas de FFN |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | cc |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro bloques MoA. Cada bloque combina cuatro caminos paralelos por token: convolucion depthwise local, atencion metrica multi-cabeza completa (64 cabezas, espacio de cabeza de 8 dimensiones con escalado diagonal propio, origen de bola aprendible y radio adaptativo para poda dispersa), mezcla de canales con compuertas y atencion metrica multi-query (64 consultas). Un router aprendido selecciona los dos caminos principales por posicion, y unas compuertas de caracteristicas escalan la salida de cada camino antes de la mezcla. Los pares fuera de la bola se enmascaran antes del softmax.

BlackHoleRoPE aplica rotaciones unitarias a Q y K con perturbaciones de fase aprendidas desde una base de Fourier compacta, y limita la energia de las amplitudes de V a un rango [0,5, 2,0] con modulacion opcional por estado de discrepancia. El HyperFFN tiene tres ramas (SwiGLU, convolucion causal depthwise separable y cuello de botella low-rank con compuertas) enrutadas top-2 por token. La cabeza LM ejecuta su propia mezcla de atenciones (32 cabezas, head_dim=16) antes de proyectar a logits mediante una transformacion SwiGLU, con pesos atados al embedding de entrada.

El desglose de parametros del autor es: embedding de tokens (atado) 24,6M (35,5%), bloques MoA x4 28,9M (41,8%), HyperFFN compartido 4,2M (6,1%), cabeza LM MoA 10,8M (15,6%) y RoPE + normalizaciones 0,6M (0,9%). El entrenamiento se realizo con TRL mediante SFT sobre los tres datasets citados; no se especifican el numero de tokens, la composicion exacta ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto causal en ingles con vocabulario de 48.000 tokens.
- Razonamiento multi-paso y resolucion de problemas matematicos, segun los datasets de entrenamiento (Opus-4.6-Reasoning y UltraData-Math).
- Seguimiento de instrucciones generales (alpaca-cleaned).
- Soporte de formato de chat mediante tokens especiales: `system`, `user`, `assistant`, `think`, `reasoning`, `bos`, `eos` y `pad`.
- Modo de razonamiento interno mediante etiquetas think integradas en el tokenizador.
- Atencion dispersa por poda de bola y enrutamiento top-k, con mezcla de cuatro tipos de camino por token.
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Experimentacion academica en atencion geometrica: el modelo sirve como banco de pruebas para validar si la desigualdad triangular regularizada en atencion mejora la coherencia en tareas de razonamiento, al ser un modelo pequeno y reproducible en una sola GPU.
- Generacion de texto en ingles de baja latencia en entornos con recursos limitados: con 70M de parametros cabe en GPUs de consumo y permite desplegar inferencia local para completado de texto o prototipos.
- Investigacion sobre codificacion posicional: BlackHoleRoPE permite comparar el efecto de perturbaciones de fase aprendidas frente a RoPE estandar en tareas de contexto medio.
- Estudio de enrutamiento disperso: el router top-2 sobre cuatro caminos de atencion y tres ramas de FFN es un caso concreto para analizar eficiencia y especializacion de caminos por token.
- Fine-tuning rapido para dominios concretos en ingles: su tamano reducido permite iterar SFT sobre datasets pequenos en horas con una unica GPU.
- Evaluacion de formatos de chat estructurados: los tokens especiales de sistema, usuario, asistente y razonamiento permiten probar plantillas de prompt y cadenas de razonamiento en un modelo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 0,15 GB de pesos (70M parametros); en int8, unos 0,07 GB; en int4, unos 0,04 GB. El consumo real dependera del contexto y del overhead de la implementacion.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; cabe holgadamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada en el Hub). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la arquitectura MoA personalizada probablemente requiera codigo propio (`MoA.MoAMetricLM`) y no sea compatible con motores genericos sin adaptacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M-Base | 70,6M | No disponible | MoA (atencion metrica) | cc | Hugging Face |
| GPT-2 small | 124M | 1024 | Transformer decoder | MIT | Hugging Face |
| Pythia-70M | 70M | 2048 | Transformer decoder | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 | Transformer decoder | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano similar; no hay datos de rendimiento publicados para DiscoverLM-70M-Base que permitan contrastar calidad frente a estas alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Al ser un modelo de 70M parametros entrenado con SFT sobre datasets relativamente pequenos, el riesgo de alucinacion y de respuestas incoherentes es alto en produccion.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a modelos estandar del mismo tamano.
- La licencia "cc" no especifica la variante (CC-BY, CC-BY-NC, etc.); conviene verificar las restricciones de uso comercial antes de desplegarlo.
- La arquitectura MoA personalizada requiere cargar codigo propio (`MoA.MoAMetricLM`, `MoAMetricConfig`); no es compatible de forma directa con motores de inferencia estandar como vLLM o llama.cpp.
- La longitud de contexto no esta documentada, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- El modelo no documenta soporte de tool calling ni function calling, por lo que no es adecuado para pipelines de agentes sin adaptacion.
- El numero de descargas (1481) y likes (0) indica un proyecto de investigacion incipiente, sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Discovery
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
