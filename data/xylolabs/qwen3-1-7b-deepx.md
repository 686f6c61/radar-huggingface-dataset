# Xylolabs/Qwen3-1.7B-DEEPX

## Resumen

Qwen3-1.7B-DEEPX es una compilación y cuantización a 6 bits del modelo Qwen/Qwen3-1.7B (commit `70d244cc86cc`) publicada por Xylolabs para la NPU DEEPX DX-M1, en formato de grafos DXNN y consumible con el runtime `dx-open-runtime` (`library_name: dxrt`). No es un modelo entrenado desde cero: es un artefacto de despliegue que empaqueta los grafos de ejecución, el tokenizador y los pesos cuantizados necesarios para inferencia en hardware de borde.

El reparto de cómputo es híbrido: la NPU DX-M1 ejecuta las proyecciones y la LM head, mientras que la CPU host ejecuta las embeddings, las normalizaciones, el RoPE, la atención sobre la caché KV y el muestreo. Esta división condiciona el rendimiento real, que el autor mide en 23,9 tokens/s de decodificación con 0,63 s hasta el primer token sobre una DX-M1 M.2 (PCIe 3.0 x4) y un Ryzen 5 9600X.

Su relevancia es acotada pero concreta: permite ejecutar un LLM de 1,7B parámetros en una NPU de bajo consumo con una fidelidad frente a FP32 del 90,8 % en top-1 sobre WikiText-2 y 29/33 respuestas correctas frente a las 29/33 de BF16. El contexto está limitado a 1.024 tokens en la build con prefill. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3 (modelo base Qwen/Qwen3-1.7B), compilado a grafos DXNN para NPU DEEPX DX-M1 |
| Parametros totales | 1,7 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (límite impuesto por la build con prefill) |
| Tipos de cuantizacion | W6 (6 bits) en la build principal; variantes W5.5 (`t5.5/`) y W5.0 (`t5/`); grafos de prefill en INT8 (`prefill_s16/`) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`.dxnn`) empaquetados en `pack/` y `graphs/`; tokenizador en `pack/tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer decoder-only denso de 1,7B parámetros. Xylolabs no entrena ni afina el modelo: parte del checkpoint `70d244cc86cc` de Qwen y lo convierte en grafos DXNN cuantizados a 6 bits mediante su herramienta de cuantización BFP-GPTQ (`XylolabsInc/tensix-bfp-gptq`, referenciada en los assets del README). La cuantización es de tipo GPTQ con representación de bloque en punto flotante (BFP), lo que explica las variantes de 5,0, 5,5 y 6,0 bits efectivos.

La innovación técnica relevante no está en el modelo sino en el particionado de la inferencia: la NPU DX-M1 asume las proyecciones lineales y la LM head, y el host (CPU) ejecuta embeddings, RMSNorm, RoPE, atención sobre la caché KV y muestreo. El paquete incluye grafos de decodificación (1,21 GiB en la build principal de 6 bits) y grafos de prefill INT8 opcionales (`prefill_s16/`, 1,32 GiB adicionales) que procesan el prompt en bloques de 16 tokens en lugar de token a token, lo que reduce el tiempo hasta el primer token de 4,6 s a 0,63 s. No se dispone de datos sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo RLHF o DPO; esa información corresponde a la model card de Qwen3-1.7B, no a este repositorio.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy (los benchmarks se miden con 128 tokens greedy).
- Razonamiento y diálogo conversacional heredados de Qwen3-1.7B, con etiquetas think propias de la familia Qwen3 (no verificadas en esta build).
- Ejecución en NPU de borde: el modelo está pensado para inferencia local de bajo consumo sobre DX-M1, no para servidores GPU.
- Prefill en bloque mediante grafos INT8 (`prefill_s16/`), con contexto máximo de 1.024 tokens.
- Tres perfiles de memoria intercambiables (6, 5,5 y 5,0 bits) para ajustarse a la memoria de tarjeta disponible.
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la documentación de este repositorio; dependen del modelo base y no están verificados aquí.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en una NPU DX-M1 M.2 con 1,21 GiB de grafos de decodificación y sostiene 23,9 tokens/s, suficiente para un asistente conversacional embebido con prompts de hasta 1.024 tokens.
- Clasificación y enrutado de texto en el dispositivo: con 0,63 s hasta el primer token usando los grafos de prefill INT8, se pueden procesar lotes de prompts cortos (etiquetado, extracción de intención) sin salir del hardware local.
- Generación de respuestas en kioscos o terminales sin conectividad: la inferencia es completamente local y no requiere GPU ni servicios en la nube, lo que encaja en entornos con requisitos de privacidad estrictos.
- Prototipado de pipelines de IA en borde sobre Linux: el repositorio `dx-open-suite` y el runtime `dx_open_llm` permiten integrar el modelo en aplicaciones Rust/Python con un flujo de compilación reproducible (`cargo build --release`).
- Evaluación comparativa de cuantización: las tres builds (6, 5,5 y 5,0 bits) permiten medir el compromiso entre memoria de tarjeta y fidelidad (KL de 0,044 a 0,081 en WikiText-2) en el mismo hardware.
- Resumen y reescritura de documentos cortos: con 1.024 tokens de contexto y 128 tokens de salida por defecto, es adecuado para tareas de resumen de párrafos o mensajes, no para documentos largos.
- Automatización de pruebas de regresión de modelos: los datos de fidelidad frente a FP32 (4.088 filas de WikiText-2 y 317 filas de chat) sirven como referencia para validar nuevas compilaciones DXNN.

## Benchmarks y rendimiento

Medidos por el autor sobre DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, prompt de 128 tokens, 128 tokens greedy, media de 5 ejecuciones desde 70 °C o menos. La precisión se compara contra FP32 token a token.

| Metrica | Build principal | `t5.5/` | `t5/` |
|---|---:|---:|---:|
| Decode | 23,9 tokens/s (41,8 ms) | 24,2 tokens/s (41,4 ms) | 24,1 tokens/s (41,5 ms) |
| Primer token | 0,63 s | 4,6 s | 4,6 s |
| WikiText-2 KL / top-1 | 0,044 / 90,8 % | 0,059 / 89,3 % | 0,081 / 88,0 % |
| Chat KL / top-1 | 0,033 / 95,0 % | 0,089 / 92,4 % | 0,107 / 87,7 % |
| Respuestas correctas (BF16: 29/33) | 29/33 | 26/33 | 25/33 |
| Grafos de decodificación | 1,21 GiB, 6 bits | 1,11 GiB, 5,5 bits | 1,01 GiB, 5,0 bits |

La build principal iguala a BF16 en respuestas correctas (29/33) y alcanza 30/33 si se añaden sus grafos de prefill (1,32 GiB adicionales). Las builds reducidas no son más rápidas en decodificación y arrancan más tarde porque leen el prompt token a token; el autor recomienda usarlas solo cuando falte memoria de tarjeta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU obligatoria: DEEPX DX-M1 (probado en formato M.2 sobre PCIe 3.0 x4). No hay soporte documentado para GPU ni para CPU sola.
- Memoria de tarjeta: 1,21 GiB de grafos de decodificación en la build de 6 bits; 1,11 GiB en `t5.5/`; 1,01 GiB en `t5/`. Los grafos de prefill INT8 añaden 1,32 GiB.
- Host: Linux con el driver `dxm1-open` y el runtime `dx-open-runtime` (checkout `v0.4.0`, compilado con Cargo). El benchmark usa un Ryzen 5 9600X con 6 hilos (`--threads 6`).
- Almacenamiento: el repositorio ocupa 8,7 GB.
- No cabe en GPU de consumo: el artefacto es específico de DXNN y no se distribuye en safetensors ni GGUF.
- Opciones de despliegue: binario `dx_open_llm` del runtime `dx-open-runtime`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23,9 tokens/s de decodificación (41,8 ms por token) y 0,63 s hasta el primer token con prefill habilitado; 4,6 s sin prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en este hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-DEEPX (6 bits) | 1,7B | 1.024 tokens | 23,9 tok/s; 29/33 respuestas; 90,8 % top-1 WikiText-2 | Apache 2.0 | Hugging Face, runtime `dx-open-runtime` |
| Qwen3-1.7B-DEEPX (`t5/`, 5 bits) | 1,7B | 1.024 tokens | 24,1 tok/s; 25/33 respuestas; 88,0 % top-1 | Apache 2.0 | Mismo repositorio |
| Qwen/Qwen3-1.7B (BF16) | 1,7B | No disponible en esta ficha | 29/33 respuestas (referencia del autor) | Apache 2.0 | Hugging Face |
| Otras builds DXNN para DX-M1 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (otros modelos de 1,7B cuantizados para NPU de borde) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Contexto máximo de 1.024 tokens en la build con prefill: inadecuado para documentos largos o conversaciones multi-turno extensas.
- Dependencia total del hardware DEEPX DX-M1 y del driver `dxm1-open`; no hay ruta de ejecución en GPU ni en CPU documentada.
- El reparto NPU/host deja atención, RoPE y muestreo en CPU, por lo que el rendimiento depende del procesador host y del número de hilos configurado.
- Las builds de 5,5 y 5,0 bits degradan la fidelidad de forma medible (KL de chat de 0,033 a 0,107; respuestas correctas de 29/33 a 25/33) sin ganar velocidad de decodificación.
- Riesgo de alucinación y sesgos: no evaluados en esta ficha; son los del modelo base Qwen3-1.7B y no se han medido específicamente tras la cuantización.
- Idiomas soportados no declarados en la model card; no se puede asumir cobertura multilingüe sin verificación.
- Licencia Apache 2.0 heredada de Qwen/Qwen3-1.7B; el repositorio incluye un fichero NOTICE que debe conservarse en redistribuciones.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- El repositorio tiene 24 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El tokenizador requiere `pip install 'tokenizers<1'` según las instrucciones del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-deepx/
- Suite de herramientas: https://github.com/XylolabsInc/dx-open-suite
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Herramienta de cuantización BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (incluido en el repositorio)
