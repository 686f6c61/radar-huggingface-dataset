# starbaser/Sprout-1.1-Micro-Wishlathe

## Resumen

Sprout 1.1 es una familia de modelos de lenguaje base densos e hibridos desarrollados por Standard Logits (publicados bajo el usuario `starbaser` en Hugging Face) y disenados como "organismos de interpretabilidad": su proposito principal es servir de banco de pruebas controlado para investigacion en interpretabilidad mecanica, no como asistente conversacional. La version `micro` ronda los 900 millones de parametros y se ofrece en dos variantes, TGA (`897.920.528` parametros) y bTGA/bGDN (`903.163.408` parametros), junto con escalas menores `nano` (538M) y `pico` (266M).

La arquitectura es un transformer hibrido que combina 12 capas de Gated DeltaNet (GDN) con 4 capas de atencion global multi-cabeza (MHA) sin codificacion posicional (NoPE). Frente a Sprout 1.0, sustituye la atencion GQA por MHA completa (`Q = KV`), incorpora una puerta de salida sigmoidea de rango completo en GDN y anade matrices de enrutamiento bilineal QK por cabeza (`B_h`), inicializadas en la identidad, en las variantes bTGA/bGDN.

El modelo se entrena sobre el corpus DCLM de 100.000 millones de tokens (`HuggingFaceFW/dclm_100BT-shuffled`) y se publica bajo licencia MIT. Su relevancia es metodologica: todas las variantes comparten geometria, inicializacion emparejada y orden de datos, lo que permite comparaciones causales limpias sobre el efecto de componentes arquitectonicos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 12 capas Gated DeltaNet (GDN) + 4 capas MHA globales NoPE (`L3, L7, L11, L15`) |
| Parametros totales | `897.920.528` (TGA `micro`) / `903.163.408` (bTGA/bGDN `micro`); `538.063.920` (`nano`); `265.837.136` (`pico`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | `4.096` tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se mencionan pesos en PyTorch; no se detallan formatos cuantizados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint v2); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Sprout 1.1 es un modelo denso de 16 capas organizadas en cuatro celdas de 4 capas. En `micro`, la anchura es `d_model = 1536`; en `nano`, `1152`; en `pico`, `768`. El apilamiento alterna 12 capas de Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente y convolucion de kernel 4, y 4 capas de atencion global multi-cabeza sin codificacion posicional. En `micro`, GDN usa `16` cabezas de dimension `128` con puerta sigmoidea de rango completo sin sesgo (`g_proj`), y MHA usa `8` cabezas Q y `8` cabezas KV de dimension `256` con RMSNorm sobre QK y puerta de salida; en versiones anteriores eran `2:1` GQA. Las variantes bTGA/bGDN anaden matrices bilineales de enrutamiento QK `B_h` (`256x256` en MHA y `128x128` en GDN) inicializadas a la identidad en una esfera de radio `sqrt(d)` (esfera Hyperball), tras `SiLU` y normalizacion. El FFN es SwiGLU denso (anchura oculta `6656` en `micro`) y los embeddings GPT-NeoX estan desligados en entrada y salida con vocabulario de `50.304` tokens.

El entrenamiento usa `HuggingFaceFW/dclm_100BT-shuffled` con contexto de `4.096` tokens y un horizonte de 25 veces los parametros activos no-embedding: `18,66B` tokens en `micro` (step `17.799`, pre-decay `13.349`), `10,50B` en `nano` (step `13.352`) y `4,67B` en `pico` (step `8.905`). No se menciona RLHF ni DPO: es un modelo base preentrenado. La innovacion tecnica clave es la inicializacion emparejada: todos los pesos compartidos son identicos byte a byte en el step 0, con `B_h = I`, de modo que las variantes arrancan con logits identicos y solo divergen por las matrices de enrutamiento, lo que permite atribuir diferencias de rendimiento a esos parametros.

## Capacidades

- Generacion de texto autoregresiva en ingles tras preentrenamiento (`pipeline_tag: text-generation`).
- Capacidad base de continuacion de contexto y respuesta a preguntas de opcion multiple zero-shot.
- Entrenamiento sobre un corpus web filtrado (DCLM), con competencias basicas de conocimiento general, sentido comun y comprension lectora.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Monolingue: solo ingles (`en`).
- Sin capacidades multimodales (vision, audio) ni modo de pensamiento (`think`).
- Orientado a experimentos de interpretabilidad mecanica (atribucion de componentes, comparacion de variantes).

## Casos de uso

- Auditoria de mecanismos de atencion: comparar las variantes TGA y bTGA/bGDN con inicializacion identica permite aislar el efecto de las matrices `B_h` sin confundir con diferencias de datos o semilla.
- Estudio de atencion lineal frente a atencion global: el apilado 12 GDN / 4 MHA NoPE facilita investigar como se reparte la capacidad entre componentes recurrentes y atencion exacta.
- Evaluacion de protocolos de interpretabilidad: servir como modelo control de ~900M parametros donde probar tecnicas de probing, ablation y analisis de cabezas con coste asequible.
- Investigacion sobre Gated DeltaNet: analizar la puerta de salida sigmoidea de rango completo y su impacto en el estado recurrente frente a versiones con cuello de botella de bajo rango.
- Experimentos de replicacion con escalado controlado: las escalas `pico`, `nano` y `micro` con la misma arquitectura y orden de datos permiten estudiar leyes de escalado internas.
- Generacion de texto de bajo coste en ingles para prototipos: modelo base de ~900M que puede ejecutarse en una GPU de consumo para tareas de continuacion o pruebas de inferencia.

## Benchmarks y rendimiento

Evaluacion zero-shot del autor (`acc_norm` cuando aplica, `acc` en otro caso; se incluye `ppl` de LAMBADA en el horizonte 25x).

| Modelo | Tokens (step) | Val loss | HellaSwag | PIQA | ARC-E | ARC-C | Winogrande | BoolQ | OBQA | SciQ | LAMBADA (acc / ppl) | Media 9 tareas |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sprout 1.1 TGA (`micro`) | 18,7B (17.799) | 2,675 | 51,4 | 70,8 | 55,8 | 29,4 | 57,3 | 57,3 | 32,4 | 79,8 | 54,4 / 8,29 | 54,3 % |
| Sprout 1.1 bTGA/bGDN (`micro`) | 18,7B (17.799) | 2,671 | 51,2 | 72,1 | 56,0 | 29,4 | 57,0 | 55,4 | 35,0 | 79,8 | 54,9 / 8,18 | 54,5 % |
| Sprout 1.1 bTGA/bGDN (`nano`) | 10,5B (13.352) | 2,798 | 44,2 | 68,6 | 52,1 | 26,7 | 54,4 | 60,2 | 31,8 | 77,7 | 48,0 / 11,45 | 51,5 % |
| Sprout 1.1 bTGA/bGDN (`pico`) | 4,67B (8.905) | 2,995 | 35,9 | 65,0 | 45,0 | 24,1 | 51,1 | 53,2 | 29,6 | 72,1 | 41,3 / 18,95 | 46,4 % |

Como referencia, Sprout 1.0 TGA `micro` a 25x (`17,5B` tokens) obtuvo val loss `2,680` y media de 9 tareas del `54,3 %`. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia por tamano, un modelo denso de ~900M parametros en `fp16`/`bf16` ocupa aproximadamente 1,8 GB solo en pesos; el repo pesa 43,7 GB, lo que sugiere checkpoints multiples y no un unico modelo de inferencia.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con >=4 GB de VRAM podria alojar una variante `micro` en `bf16`; las escalas `nano` y `pico` son aun mas pequenas.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060/4060/4090) para `micro` en `bf16`, aunque el autor no lo confirma.
- Opciones de despliegue: no se indica soporte para vLLM, llama.cpp, Ollama ni TGI; los tags mencionan PyTorch y `text-generation`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sprout 1.1 TGA `micro` | 897.920.528 | 4.096 | Hibrido GDN + MHA NoPE | MIT | Hugging Face |
| Sprout 1.1 bTGA/bGDN `micro` | 903.163.408 | 4.096 | Hibrido GDN + MHA NoPE + `B_h` | MIT | Hugging Face |
| Sprout 1.1 bTGA/bGDN `nano` | 538.063.920 | 4.096 | Igual que `micro` a menor anchura | MIT | Hugging Face |
| Sprout 1.1 bTGA/bGDN `pico` | 265.837.136 | 4.096 | Igual que `micro` a menor anchura | MIT | Hugging Face |
| Sprout 1.0 TGA `micro` | 853M (referencia citada) | No disponible | Hibrido con GQA 2:1 | No disponible | Hugging Face (`stdlogits/sprout`) |

Alternativas de terceros de ~900M (por ejemplo Pythia, OLMo o Qwen de tamano similar): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no esta ajustado por instrucciones ni alineado (sin RLHF/DPO), por lo que no debe usarse directamente como asistente conversacional.
- Monolingue en ingles; no se garantiza comportamiento en castellano ni otros idiomas.
- Ventana de contexto de solo `4.096` tokens, adecuada para investigacion pero limitada para aplicaciones de contexto largo.
- Riesgo de alucinacion propio de un modelo base de ~900M con preentrenamiento limitado (18,66B tokens en `micro`).
- Rendimiento modesto en tareas de razonamiento: media de 9 tareas del `54,5 %` en `micro` y `46,4 %` en `pico`.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; la informacion de la card esta truncada (la seccion de interpretabilidad aparece cortada).
- No hay datos de cuantizacion ni despliegue en motores de inferencia optimizados, lo que puede dificultar su puesta en produccion.
- El proposito declarado es de investigacion en interpretabilidad, no de aplicaciones en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/starbaser/Sprout-1.1-Micro-Wishlathe
- Modelo predecesor citado: https://huggingface.co/stdlogits/sprout
- Dataset de entrenamiento: HuggingFaceFW/dclm_100BT-shuffled (https://huggingface.co/datasets/HuggingFaceFW/dclm_100BT-shuffled)
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web proporcionada (los resultados obtenidos no son relevantes al modelo).
