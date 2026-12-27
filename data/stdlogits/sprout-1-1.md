# stdlogits/sprout-1.1

## Resumen

Sprout 1.1 es una suite de modelos base de lenguaje densos de aproximadamente 900 millones de parametros, desarrollada por Standard Logits como "organismos de interpretabilidad" para investigacion en interpretabilidad mecanistica. Se trata de una actualizacion de Sprout v1 (853M) que sustituye la atencion con GQA por atencion multi-cabeza completa (8 cabezas Q y 8 KV) y anade una puerta de salida sigmoide de rango completo sin sesgo en Gated DeltaNet. La arquitectura es hibrida: 16 capas y anchura 1536, combinando 12 capas de Gated DeltaNet con 4 capas de atencion global NoPE.

La relevancia del modelo reside en su diseno experimental: dos variantes emparejadas con inicializacion identica byte a byte, mismo orden de datos de entrenamiento (DCLM, `HuggingFaceFW/dclm_100BT-shuffled`) y misma geometria de tronco, que difieren unicamente en matrices bilineales de enrutamiento QK por cabeza (`B_h`). Esto permite comparaciones controladas de alineacion de bases y circuitos internos. El contexto de entrenamiento es de 4096 tokens y el modelo se distribuye bajo licencia MIT en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 12 capas Gated DeltaNet + 4 capas MHA global NoPE; FFN SwiGLU denso (ancho 6656) |
| Parametros totales | 897.920.528 (TGA) / 903.163.408 (bTGA/bGDN); profundidad 16, d_model 1536 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoints); otros formatos no disponibles |

## Arquitectura y entrenamiento

El modelo combina 12 capas de Gated DeltaNet (GDN) con 4 capas de atencion multi-cabeza global sin codificacion posicional (NoPE) en las capas L3, L7, L11 y L15, organizadas en cuatro celdas de 4 capas. Cada capa GDN usa 16 cabezas de dimension 128, convolucion corta de anchura 4 y una puerta de salida sigmoide de rango completo sin sesgo (en la variante bGDN se anade una matriz `B_h` de 128x128). Las capas MHA emplean 8 cabezas Q y 8 KV de dimension 256, RMSNorm sobre QK y puerta de salida (en bTGA se anade `B_h` de 256x256). El FFN es SwiGLU denso con anchura oculta de 6656, y los embeddings GPT-NeoX estan destados (vocabulario de 50.304 tokens).

El entrenamiento se realizo sobre `HuggingFaceFW/dclm_100BT-shuffled` con el mismo orden de documentos en ambas variantes, hasta un horizonte de 25x equivalente a 18,66B de tokens predichos (paso 17.799, con frontera de cooldown pre-decay en el paso 13.349). La innovacion principal es el enrutamiento QK bilineal: matrices `B_h` por cabeza inicializadas a la identidad sobre la esfera Hyperball de radio raiz de d, aplicadas tras SiLU y normalizacion sobre las queries, que desacoplan los diccionarios de caracteristicas de query y key sin alterar keys, values ni estado de decodificacion. La inicializacion pareada garantiza que todos los pesos compartidos son identicos en el paso 0 y que `B_h = I` arranca con logits identicos.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste instructivo).
- Razonamiento de sentido comun y comprension lectora evaluados en tareas zero-shot (HellaSwag, PIQA, ARC, Winogrande, BoolQ, OBQA, SciQ, LAMBADA).
- Procesamiento de secuencias de hasta 4096 tokens con atencion hibrida eficiente (GDN + MHA global).
- Capacidades de interpretabilidad mecanistica: pesos disenados para alineacion de bases coordenadas, con unidades muertas del 0,0% y curtosis excesiva alta en neuronas MLP, OV y QK.
- Soporte de experimentos controlados mediante inicializacion pareada entre variantes TGA y bTGA/bGDN.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: el modelo permite analizar alineacion de bases en neuronas MLP, matrices OV y QK gracias a su diseno que favorece bases coordenadas interpretables (curtosis mediana de 36 a 337 en neuronas MLP).
- Estudios controlados de enrutamiento QK: la pareja TGA vs. bTGA/bGDN, con pesos compartidos identicos en el paso 0, permite aislar el efecto de las matrices `B_h` en el comportamiento del modelo.
- Experimentos de ablacion de arquitectura: la comparacion con Sprout 1.0 (GQA frente a MHA completa, puerta de salida de rango completo) facilita el analisis del impacto de cada componente hibrido.
- Generacion de texto en ingles para prototipado: con 900M de parametros y contexto de 4096 tokens, es adecuado para pruebas de continuacion de texto y evaluacion de perplejidad (8,18 en LAMBADA para bTGA/bGDN).
- Docencia e investigacion academica: la licencia MIT y el tamano moderado facilitan su uso en laboratorios con recursos limitados para estudiar modelos hibridos SSM-atencion.
- Evaluacion de tecnicas de analisis de circuitos: los logs de telemetria de entrenamiento y evaluacion, junto con las probabilidades exactas por documento, permiten reproducir comparaciones de atribucion.

## Benchmarks y rendimiento

Resultados zero-shot publicados en la model card al horizonte 25x (18,7B de tokens, paso 17.799):

| Modelo | Val loss | HellaSwag | PIQA | ARC-E | ARC-C | Winogrande | BoolQ | OBQA | SciQ | LAMBADA (acc / ppl) | Media 9 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sprout 1.1 TGA | 2.675 | 51.4 | 70.8 | 55.8 | 29.4 | 57.3 | 57.3 | 32.4 | 79.8 | 54.4 / 8.29 | 54.3% |
| Sprout 1.1 bTGA/bGDN | 2.671 | 51.2 | 72.1 | 56.0 | 29.4 | 57.0 | 55.4 | 35.0 | 79.8 | 54.9 / 8.18 | 54.5% |
| Sprout 1.0 TGA (referencia) | 2.680 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 54.3% (17,5B tok) |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): en torno a 3,6 GB de pesos; en BF16/FP16, aproximadamente 1,8 GB, mas overhead de activaciones y cache KV para 4096 tokens.
- GPU recomendadas para inferencia: cualquier GPU con 4 GB o mas de VRAM en BF16; modelos como RTX 3060, RTX 4070, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: si, en todas las GPUs consumer modernas con al menos 4 GB de VRAM en BF16 (RTX 3060 en adelante) y en GPUs integradas solo con cuantizacion (no confirmada por el autor).
- Opciones de despliegue: el repo distribuido es PyTorch; no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI. La conversion a GGUF u otros formatos requeriria trabajo adicional no documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Sprout 1.1 (TGA / bTGA-bGDN) | 898M / 903M | 4096 | MIT | 54,3% / 54,5% media 9 tareas; val loss 2,675 / 2,671 | Hugging Face (repo propio) |
| Sprout 1.0 | 853M | no disponible | no disponible | 54,3% media 9 tareas (17,5B tokens); val loss 2,680 | Hugging Face (`stdlogits/sprout`) |
| Modelos hibridos comparables (p. ej. Mamba, Zamba) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion facilitada |

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo: no sigue instrucciones de forma fiable ni tiene alineacion de seguridad.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Ventana de contexto limitada a 4096 tokens, lo que restringe tareas que requieran contexto largo.
- Riesgo de alucinacion inherente a un modelo base entrenado sobre DCLM, un dataset web; los datos de sentido comun (OBQA 32,4-35,0%) y ARC-C (29,4%) son bajos, lo que refleja capacidad limitada en razonamiento complejo.
- No se han publicado sesgos especificos ni evaluaciones de seguridad; el dataset DCLM puede introducir sesgos propios de datos web.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo no esta calibrado ni validado para aplicaciones de produccion.
- No se documentan formatos de cuantizacion ni soporte para frameworks de inferencia optimizados (vLLM, llama.cpp), lo que puede complicar su despliegue en produccion.
- El modelo esta orientado a experimentos de interpretabilidad; su rendimiento en tareas downstream es modesto en comparacion con modelos mas grandes y no debe considerarse apto para tareas exigentes sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/sprout-1.1
- Version anterior: https://huggingface.co/stdlogits/sprout
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/dclm_100BT-shuffled
