# Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix` es una cuantización de los pesos de `ibm-granite/granite-3.3-8b-instruct` (IBM Granite 3.3, 8.000 millones de parámetros, transformer denso) preparada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo no cambia la arquitectura ni el entrenamiento del original: lo que aporta es un formato de pesos empaquetado en tiles Tensix con cuantización en bloque de punto flotante (`bfloat8_b`) aplicada a las capas de atención y MLP, manteniendo el resto en bf16.

El problema que resuelve es de despliegue: cargar un modelo de 8B en hardware Tensix requiere pesos en el layout nativo de TT-NN (`tensix_pack.json`, `quant4.json`) y, en la práctica, una cuantización que reduzca el ancho de banda de memoria sin degradar la distribución de salida. El autor reporta una divergencia media de KL de 0,00262 frente a BF16 sobre 15.840 posiciones de texto en inglés y coreano, un valor muy bajo que sugiere fidelidad numérica alta respecto al modelo original.

Es relevante ahora porque Tenstorrent está empujando hardware de inferencia alternativo a GPU (TT-QuietBox 2 con Blackhole p300c) y este repositorio ofrece un punto de partida funcional con un modelo Apache 2.0 ampliamente conocido, con métricas de rendimiento publicadas (4.133 tok/s de prefill, 26,6 tok/s de decode, 65,2 W de consumo) y herramientas abiertas (`tensix-runner`, `tensix-bfp-gptq`). El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Granite 3.3 8B Instruct) |
| Parametros totales | 8.000 millones (aproximado, según modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point `bfloat8_b` (atención y MLP); resto en bf16; empaquetado en tiles Tensix |
| Idiomas soportados | No disponible en la información proporcionada (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); conversión a BF16 mediante `tensix_bfp.packed` |
| Tamano del repositorio | 9,3 GB (carpeta `bfp8-packed/`: 9,277 GB) |
| Modelo base | `ibm-granite/granite-3.3-8b-instruct` |
| Pipeline | text-generation |
| Descargas / likes | 95 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `ibm-granite/granite-3.3-8b-instruct`: un transformer denso de 8.000 millones de parámetros entrenado por IBM. Este repositorio no modifica ni reentrena el modelo; aplica una cuantización post-entrenamiento (estilo GPTQ, según el nombre del repositorio `tensix-bfp-gptq`) en la que las proyecciones de atención y MLP se almacenan en `bfloat8_b` en bloques, mientras que el resto de pesos permanece en bf16. Los pesos resultantes se serializan en el layout de tiles que espera TT-NN en las NPU Tensix (Wormhole y Blackhole).

La innovación técnica destacable es el formato de empaquetado nativo para Tensix: los archivos `tensix_pack.json` y `quant4.json` contienen los bytes de tile que TT-NN consume directamente, evitando conversiones en tiempo de carga. Los valores empaquetados son idénticos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0). La fidelidad se mide con KL media frente a BF16 sobre 15.840 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat, con un límite de 1,5 veces la referencia Q4_K_M; el valor obtenido es 0,00262.

## Capacidades

- Generación de texto en inglés y otros idiomas (el modelo base Granite 3.3 es multilingüe; los idiomas exactos no están listados en esta ficha).
- Razonamiento, código y matemáticas heredados de Granite 3.3 8B Instruct.
- Instrucciones y conversación multi-turno mediante plantilla de chat (la evaluación KL incluye posiciones con plantilla de chat).
- Modo instructivo (el sufijo `-instruct` del modelo base implica ajuste por instrucciones; no se detalla el método de alineamiento en la información disponible).
- Inferencia en NPU Tensix (Wormhole y Blackhole) mediante `tensix-runner`.
- Desempaquetado a BF16 para uso en otras plataformas mediante `tensix-bfp-gptq`.
- No se documentan en esta ficha capacidades de tool calling, agentes, visión ni audio; deben consultarse en la model card del modelo base.

## Casos de uso

- Inferencia de bajo consumo en TT-QuietBox 2: el modelo decodifica a 26,6 tok/s con 65,2 W de potencia en Blackhole p300c, lo que lo hace adecuado para despliegues donde la eficiencia energética por token es el criterio principal.
- Servicio de chat en local con NPU Tensix: la carpeta `bfp8-packed/` se carga directamente con `tensix-runner` y responde a prompts con plantilla de chat, útil para asistentes internos sin GPU.
- Evaluación de hardware Tenstorrent: sirve como carga de referencia reproducible (prefill pp512 de 4.133 tok/s, TTFT de 123,9 ms con prompt de 512 tokens) para comparar configuraciones de Wormhole y Blackhole.
- Investigación en cuantización de punto flotante en bloque: el par de repositorios `tensix-bfp-gptq` y `tensix-runner` permite reproducir el pipeline GPTQ→BFP8 y medir KL frente a BF16.
- Prototipado de pipelines de generación de texto en entornos con restricciones de memoria: al ocupar 9,277 GB empaquetado, cabe en configuraciones de NPU con memoria moderada.
- Conversión y portabilidad: el desempaquetado a BF16 permite reutilizar los pesos en frameworks estándar (por ejemplo, para verificación con `transformers`, ya que el decode greedy-32 coincide con `transformers` según el autor).
- Benchmarking de latencia con contexto largo: el autor reporta decode a profundidad 4096 de 26,3 tok/s, útil para validar el comportamiento del KV cache en Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decode trazado sin MTP, `tensix-runner` `f46e7e1` sobre TT-NN 0.83.0):

| Metrica | Valor |
|---|---|
| Prefill pp512 | 4.133 tok/s |
| Primer token con prompt de 512 tokens | 123,9 ms |
| Decode tg128 | 26,6 tok/s |
| Decode a profundidad 4096 | 26,3 tok/s |
| Potencia durante decode | 65,2 W |
| KL media frente a BF16 (15.840 posiciones, inglés y coreano) | 0,00262 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite a `BENCHMARKS.md` del repositorio para condiciones completas y comparativas con otros formatos.

## Requisitos de hardware

- VRAM/memoria: la carpeta `bfp8-packed/` ocupa 9,277 GB; el repositorio completo, 9,3 GB. La memoria efectiva de la NPU debe cubrir pesos más KV cache y buffers de TT-NN.
- GPU/NPU recomendadas: Tenstorrent Blackhole (p300c, TT-QuietBox 2) y Wormhole, según la model card.
- Compatibilidad con GPU de consumo: no aplica en su formato empaquetado; requiere desempaquetado a BF16 (unos 16 GB en BF16 para un modelo de 8B) para ejecutarse en GPU estándar, dato no confirmado en la información disponible.
- Despliegue: `tensix-runner` (versión `e4361257` o superior) para ejecución directa; `tensix-bfp-gptq` para desempaquetar a BF16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: TTFT de 123,9 ms con 512 tokens de prompt; decode de 26,6 tok/s a batch 1; 65,2 W de consumo en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs granite-3.3-8b-instruct-Tenstorrent-Tensix | 8B | No disponible | Tiles Tensix BFP8 | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| ibm-granite/granite-3.3-8b-instruct | 8B | No disponible | Safetensors BF16 | Apache 2.0 | GPU/CPU genéricos |
| Referencia Q4_K_M del autor | 8B (base) | No disponible | GGUF Q4_K_M | Apache 2.0 (base) | CPU/GPU con llama.cpp |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la model card; no se dispone de datos de otros modelos cuantizados para Tensix en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: heredados del modelo base Granite 3.3 8B Instruct; no se documentan análisis de sesgo específicos en esta ficha.
- Alucinación: riesgo propio de un modelo de 8B sin datos de evaluación de calidad publicados en esta información.
- Contexto e idiomas: la longitud de contexto y la lista de idiomas no están disponibles en la información proporcionada; la evaluación KL solo cubre inglés y coreano.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse los términos del modelo base y el archivo `NOTICE` con los cambios realizados.
- Restricción de plataforma: los pesos empaquetados solo cargan en NPU Tensix mediante `tensix-runner` `e4361257`+; para otras plataformas hay que desempaquetar a BF16.
- Dependencia de versiones: el rendimiento reportado se midió con `tensix-runner` `f46e7e1` y TT-NN 0.83.0; versiones distintas pueden variar.
- Precisión numérica: la cuantización `bfloat8_b` introduce una divergencia KL media de 0,00262 frente a BF16; aceptable según el límite del autor, pero no es equivalente bit a bit.
- Signo del cero: -0.0 se carga como +0.0 en el formato empaquetado.
- Proyecto comunitario: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Adopción baja: 95 descargas y 0 likes en el momento de la consulta; ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: `BENCHMARKS.md` en el repositorio de Hugging Face
