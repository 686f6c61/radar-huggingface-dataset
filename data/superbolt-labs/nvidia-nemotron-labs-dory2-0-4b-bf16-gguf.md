# superbolt-labs/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-GGUF

## Resumen

SuperBolt Dynamic GGUF es una familia de cuantizaciones GGUF de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, un modelo de generación de texto de NVIDIA Labs de 4.116.202.816 parámetros con arquitectura de transformer recurrente ("looped transformer"): 14 capas de entrada, un bloque recurrente de 24 capas que se ejecuta `k` veces y 14 capas de salida, lo que con `k=3` equivale a 100 capas virtuales. El paquete lo publica `superbolt-labs` el 22 de diciembre de 2026 y está pensado para ejecutarse con `llama.cpp` y `llama-server`.

El valor diferencial de esta publicación no es el modelo base, sino la cuantización: cada nivel mantiene en BF16 los tensores de condicionamiento global `loop_*` y las puertas `loop_adapter_gate`, protege en Q8_0/Q6_K los adaptadores por capa `loop_*`, `state_update` y las compuertas de decaimiento `ssm_alpha`/`ssm_beta`, y promueve a mayor precisión las 6 capas de atención completa (5, 13, 19, 26, 33, 42) y las proyecciones `ssm_out` del bloque recurrente (14..37). Además incluye un borrador especulativo emparejado `k=1` (`IQ4_XS`, 2,51 GiB) que permite decodificación especulativa de dos modelos en `llama-server`.

Es relevante ahora porque demuestra que un modelo recurrente de 4B puede servirse con hasta 90,1 % de aceptación especulativa y 0,00079 nats de KLD medio respecto a BF16 en un GGUF de 4,09 GiB, lo que lo hace viable en hardware de consumo y en dispositivos de banda de memoria limitada como DGX Spark GB10. El número de vueltas (`dory2.num_loops`) es configurable en tiempo de ejecución entre 1 y 4 sin volver a descargar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (looped transformer) con bloques SSM/GDP y capas de atención completa; 14 capas de entrada + 24 capas recurrentes x `k` + 14 capas de salida (100 capas virtuales con `k=3`) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No es MoE; no disponible un conteo de parámetros activos por token |
| Longitud de contexto | No disponible (las tablas de la model card reportan KV disponible en GiB: 3,1G con 8G de VRAM y 24,4G con 32G + borrador) |
| Tipos de cuantizacion | SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ4_XS, SB-Q3_K_XL; BF16 como referencia y borrador `k1` en IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (para llama.cpp); pesos originales en BF16 safetensors según el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer recurrente: las 24 capas del bloque central se repiten `k` veces (por defecto `k=3`), de modo que un modelo con 4.116.202.816 parámetros de pesos ejecuta el equivalente a 100 capas virtuales por token. La model card indica que la arquitectura combina capas de atención completa (identificadas como 5, 13, 19, 26, 33 y 42), proyecciones `ssm_out` y puertas de decaimiento `ssm_alpha`/`ssm_beta` propias de un bloque SSM/GDP, además de tensores de condicionamiento global `loop_*` y puertas `loop_adapter_gate`. La cuantización de SuperBolt Labs es sensible a esta estructura: mantiene todos esos tensores en precisiones altas porque concentran la información que depende del número de vueltas.

No se han publicado en la información disponible los detalles del corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicó RLHF, DPO u otro ajuste por preferencias. Sí está documentado el proceso de cuantización: cuantizaciones *loop-aware* con `imatrix` (matriz de重要性 de importancia para calibración), verificadas mediante KLD sobre cinco dominios disjuntos (`agentic_coding`, `math_reasoning`, `tool_use`, `deep_long_context` y `broad_chat`) frente a la referencia BF16 de 7,68 GiB con `k=3`. La documentación también describe compatibilidad con decodificación especulativa: se empareja un GGUF objetivo `k=3` con un borrador `k=1` (`dory2.num_loops=1`) mediante `--spec-type draft-simple --spec-draft-n-max 4`, con una tasa de aceptación que llega al 90,1 % en el nivel Q8_0.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento matemático y de código: la evaluación KLD cubre los dominios `math_reasoning` y `agentic_coding`.
- Uso de herramientas y agentes: dominio `tool_use` incluido en la evaluación de calibración; no se documenta un formato de function calling concreto.
- Contexto largo: dominio `deep_long_context` incluido en la evaluación; la longitud máxima no está publicada.
- Razonamiento multi-paso mediante el número de pasos recurrentes: `k` configurable entre 1 y 4 con `--override-kv dory2.num_loops=int:1|2|3|4`.
- Decodificación especulativa integrada con un borrador `k=1` emparejado, con aceptación de hasta el 90,1 %.
- Capacidades multilingües: no disponibles; la model card no lista idiomas.
- No se documenta visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Inferencia local en GPU de consumo: con 2,52 GiB (SB-IQ4_XS) o 2,81 GiB (SB-Q4_K_XL) y una KV de 4,4-4,7 GiB en 8G de VRAM, el modelo cabe en tarjetas de 8-12 GB y ofrece entre 136 y 146 tok/s en RTX 5090.
- Servicio en dispositivos de banda limitada (DGX Spark GB10, 273 GB/s): el par `SB-Q8_0` + borrador `k=1` sube de 28,7 a 38,5 tok/s con 90,1 % de aceptación y 0,00079 nats de KLD, lo que permite servir casi sin pérdida en un nodo con poca VRAM.
- Agentes de código en pipelines de CI/CD: el dominio `agentic_coding` está evaluado y el prefill llega a 5.400-5.939 tok/s en RTX 5090 (pp2048), adecuado para tareas cortas repetidas con contexto grande.
- Asistentes de conversación con presupuesto de memoria fijo: la ventana de KV disponible (24,4-26,1 GiB con 32G de VRAM y borrador) permite sesiones largas sin cuantizar la caché, algo útil en atención al cliente multi-turno.
- Evaluación e investigación de transformers recurrentes: los niveles Q8_0 y Q6_K_XL replican BF16 con KLD de 0,00079 y 0,00205 nats, sirviendo de referencia barata para estudiar el efecto del número de vueltas (`k=1..4`) sin reentrenar.
- Prototipado de decodificación especulativa: el par objetivo `k=3` / borrador `k=1` es un banco de pruebas reproducible para medir aceptación y rollback del estado recurrente en `llama-server`.
- Despliegue en hardware Apple Silicon o CPU con llama.cpp: al ser GGUF con niveles desde Q3_K_XL (2,36 GiB), cabe en equipos con 8 GB de memoria unificada para tareas de razonamiento ligeras.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni similares; en su lugar reporta calidad de cuantización (KLD medio y coincidencia Top-1 % frente a BF16) y rendimiento medido en RTX 5090 y DGX Spark GB10.

| GGUF | Tamano | KLD medio | Top-1 % | RTX 5090 nativo (tok/s) | RTX 5090 espec. (tok/s) | DGX Spark mejor (tok/s) | Aceptacion k=1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| SB-Q8_0 | 4,09 GiB | 0,00079 | 98,82 % | 114,4 | 62,9 | 38,5 (28,7 base) | 90,1 % |
| SB-Q6_K_XL | 3,42 GiB | 0,00205 | 98,37 % | 124,1 | 56,8 | 34,8 (32,1 base) | 77,4 % |
| SB-Q5_K_XL | 3,11 GiB | 0,00432 | 97,74 % | 130,5 | 55,5 | 36,8 (34,7 base) | 79,8 % |
| SB-Q4_K_XL | 2,81 GiB | 0,01153 | 95,82 % | 136,3 | 60,1 | 37,0 (37,0 base) | 78,8 % |
| SB-IQ4_XS | 2,52 GiB | 0,01864 | 95,44 % | 145,7 | 74,1 | 42,6 (42,6 base) | 82,1 % |
| SB-Q3_K_XL | 2,36 GiB | 0,03980 | 93,20 % | 136,3 | 64,9 | 40,3 (40,3 base) | 75,8 % |

Prefill medido en RTX 5090 (pp2048): entre 5.526 y 5.939 tok/s según el nivel. La referencia BF16 utilizada es `NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16.gguf` (7,68 GiB, `k=3`). La evaluación KLD es sobre cinco dominios disjuntos con 8G y 32G de VRAM más borrador.

## Requisitos de hardware

- VRAM de pesos: 2,36 GiB en SB-Q3_K_XL hasta 4,09 GiB en SB-Q8_0; 7,68 GiB para la referencia BF16 completa.
- KV disponible según la model card: de 3,1 GiB (Q8_0 con 8G de VRAM) a 4,8 GiB (Q3_K_XL con 8G); con 32G de VRAM y borrador, de 24,4 a 26,1 GiB.
- GPU medidas: RTX 5090 (1,79 TB/s) y DGX Spark GB10 (273 GB/s). No hay medidas publicadas para A100, H100, RTX 4090 ni otras.
- Cabe en GPU de consumo: sí, los niveles Q3_K_XL a IQ4_XS caben holgadamente en tarjetas de 8 GB; Q8_0 y BF16 requieren 12-16 GB para dejar margen de KV.
- Opciones de despliegue: `llama.cpp` y `llama-server` (biblioteca declarada del repo), con borrador especulativo mediante `--spec-type draft-simple --spec-draft-n-max 4`; no se documentan vLLM, Ollama ni TGI.
- Latencia y rendimiento: en RTX 5090 el modo nativo `k=3` es el más rápido (114-146 tok/s) porque el modelo ya está limitado por lanzamiento; el modo especulativo con dos modelos cae a 55-86 tok/s por el coste de rollback del estado recurrente. En DGX Spark GB10, en cambio, el especulativo recupera hasta +34 % en Q8_0.
- Ajuste de precisión: los niveles `_XL` y el IQ4_XS priorizan coeficientes concretos; usar `--override-kv dory2.num_loops=int:N` cambia el coste sin redescargar.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de otros autores (ni de MMLU de la familia Nemotron). Se ofrece, como referencia interna, la comparación entre niveles de cuantización de este mismo modelo:

| Variante | Tamano | KLD medio | Tok/s RTX 5090 (nativo) | Tok/s DGX Spark | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| BF16 (referencia) | 7,68 GiB | 0 | No medida | No medida | openmdw-1.1 | Hugging Face (`nvidia/...`) |
| SB-Q8_0 | 4,09 GiB | 0,00079 | 114,4 | 38,5 | openmdw-1.1 | GGUF disponible |
| SB-Q4_K_XL | 2,81 GiB | 0,01153 | 136,3 | 37,0 | openmdw-1.1 | GGUF disponible |
| SB-IQ4_XS | 2,52 GiB | 0,01864 | 145,7 | 42,6 | openmdw-1.1 | GGUF disponible |

Alternativas de otros fabricantes (Qwen, Llama, Mistral o Gemma de 3-4B): no disponibles en la información.

## Limitaciones y advertencias

- Idiomas soportados no publicados: no hay evidencia en la model card sobre calidad en castellano u otros idiomas; la calibración KLD solo cubre cinco dominios en inglés-específicos (nombres de los dominios en inglés).
- Sesgos: no se documentan análisis de sesgo, toxicidad ni evaluación de seguridad.
- Riesgo de alucinación: no hay tasas publicadas; los modelos de 4B con razonamiento recurrente pueden degradar la coherencia si se fuerza `k` alto sin reentrenamiento.
- La decodificación especulativa con dos modelos puede ser más lenta que el modo nativo en GPU de gran ancho de banda (RTX 5090) por el rollback del estado recurrente; solo aporta en equipos limitados por memoria (GB10).
- Licencia: `openmdw-1.1`; hay que revisar las condiciones de uso comercial y de redistribución del texto completo enlazado, ya que el Hub la etiqueta como `other`.
- El número de vueltas (`k=1..4`) cambia la calidad y la latencia; la documentación recomienda `k=3` por defecto y no garantiza resultados equivalentes con otros valores.
- La cuantización es sensible a la estructura de loop y SSM: no se reproduce el mismo esquema fuera de `llama.cpp`; otras herramientas pueden aplicar matrices de cuantización distintas y perder precisión.
- El repo pesa 28,7 GB porque agrupa todos los niveles y el borrador; conviene descargar solo el archivo GGUF elegido y, si se usa especulación, el borrador `k1` de 2,51 GiB.
- No se publican detalles de entrenamiento ni de datos; no es posible auditar sesgos del corpus.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Colección SuperBolt Labs Dory 2.0 4B: https://huggingface.co/collections/superbolt-labs/nvidia-nemotron-labs-dory20-4b-6b2afc74a8f48b1cb26d6a37
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Assets gráficos de la model card: `https://huggingface.co/superbolt-labs/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-GGUF/resolve/main/assets/` (overview, quality_frontier y speed_dual_hw en variante clara y oscura)
