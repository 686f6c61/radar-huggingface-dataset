# Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen

Granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8 es una cuantización del modelo ibm-granite/granite-3.3-8b-instruct realizada por Xylolabs, orientada específicamente a la ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversión de pesos a formato block-floating-point de 8 bits (bfloat8_b) para las capas de atención y MLP, manteniendo el resto en bf16, de modo que el modelo pueda cargarse y ejecutarse de forma nativa en las NPU de Tenstorrent mediante el stack tt-metal/ttnn.

El modelo base, Granite 3.3 8B Instruct de IBM, es un transformer decoder-only denso de aproximadamente 8.370 millones de parámetros, entrenado para instrucciones, razonamiento y generación de código, con soporte de tool calling y una ventana de contexto de 128.000 tokens (según la documentación pública de IBM para la familia Granite 3.3). Esta versión cuantizada conserva la licencia Apache 2.0 del original y está empaquetada en safetensors con un tamaño de repositorio de 16,7 GB, con los pesos cuantizados en la carpeta `bfp8/` (8,871 GB empaquetados).

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de despliegue en hardware no-GPU (NPU de Tenstorrent) para un modelo de 8B; por otro, sirve de ejemplo de cuantización block-floating-point con una métrica de fidelidad publicada (KL medio de 0,00262 frente a BF16 sobre 15.840 posiciones de texto en inglés y coreano). Es un artefacto de nicho, con 167 descargas, pensado para entornos con aceleradores Tensix y no para inferencia convencional en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Granite 3.3 8B Instruct); pesos cuantizados en block-floating-point bfloat8_b para atención y MLP |
| Parametros totales | 8.372.219.904 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens según la familia Granite 3.3 de IBM (no confirmado en la model card de esta cuantización) |
| Tipos de cuantizacion | BFP8 (bfloat8_b) en capas de atención y MLP; resto en bf16. Referencia comparativa Q4_K_M en la métrica KL |
| Idiomas soportados | No disponible en la model card; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors, con `quant4.json`, `model.safetensors.index.json` y scripts `pack_tensix.py` / `verify_grid.py`; carpeta `bfp8/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Granite 3.3 8B Instruct de IBM: un transformer decoder-only denso de unos 8.370 millones de parámetros, con atención multi-cabeza estándar y capas MLP feed-forward. La model card de esta cuantización no detalla la composición del dataset de entrenamiento original ni el número de tokens, ni si hubo fases de RLHF/DPO; esa información corresponde a la documentación de IBM y no se reproduce aquí para no inventar datos.

La innovación técnica de esta ficha es el proceso de cuantización: Xylolabs convierte los pesos de atención y MLP a block-floating-point de 8 bits (bfloat8_b), un formato nativo de los tensores Tensix que agrupa bloques de valores con un exponente compartido, mientras que el resto de tensores permanece en bf16. El resultado se empaqueta en safetensors con un índice de pesos y un fichero `quant4.json` que describe el formato por capa, y se acompaña de scripts para empaquetar matrices en la NPU (`pack_tensix.py`) y verificar la reconstrucción (`verify_grid.py`). La fidelidad se mide con KL divergence media frente a BF16 sobre 15.840 posiciones de WikiText-2 y Wikipedia en coreano, con un límite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto e instrucciones en inglés principalmente, con soporte multilingüe del modelo base (no detallado en esta cuantización).
- Razonamiento multi-paso y respuesta a preguntas, heredado de Granite 3.3 8B Instruct.
- Generación de código y tareas de programación, según las capacidades del modelo base.
- Soporte de tool calling / function calling del modelo base (no verificado en esta cuantización).
- Capacidad de agentes y razonamiento multi-paso del modelo base.
- Ejecución en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn, con tensores en DRAM y layout TILE.
- Verificación de reconstrucción exacta de matrices empaquetadas (`verify_grid.py`, opción `--device`).
- No incluye visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar los pesos `bfp8/` en una NPU Wormhole o Blackhole mediante ttnn para servir un modelo de 8B en entornos donde no hay GPU disponible; el formato bfloat8_b está pensado para el motor Tensix.
- Prototipado de inferencia en hardware no-GPU: usar el script de empaquetado y verificación para validar que la cuantización BFP8 reproduce fielmente los pesos BF16 antes de integrarla en un pipeline de producción.
- Evaluación de fidelidad de cuantización: emplear la métrica KL publicada (0,00262) como referencia para comparar otras cuantizaciones del mismo modelo base (Q4_K_M, etc.) en tareas de texto en inglés y coreano.
- Asistentes conversacionales multi-turno: el modelo base soporta plantilla de chat y contexto largo (128.000 tokens según IBM), adecuado para atención al cliente o asistentes documentales, siempre que el despliegue se haga sobre Tensix o se reconvierta a otro runtime.
- Generación de código en pipelines internos: al heredar las capacidades de Granite 3.3 8B Instruct, puede integrarse en herramientas de autocompletado o revisión, con la salvedad de que esta cuantización está pensada para NPU.
- Investigación en cuantización block-floating-point: usar los scripts y el fichero `quant4.json` como base para estudiar el impacto de bfloat8_b en capas de atención y MLP frente a bf16.
- Pruebas de portabilidad de pesos: validar la conversión de safetensors bf16 a formato Tensix y la reconstrucción exacta con `ttnn.to_torch` como paso previo a otros formatos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 (BFP8) | 0,00262 |
| Cobertura de la evaluacion KL | 15.840 posiciones (WikiText-2 test y Wikipedia en coreano), texto plano y plantilla de chat |
| Limite de referencia | 1,5 veces el KL de Q4_K_M |
| Tamano empaquetado | 8,871 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de la model card se limitan a la fidelidad de cuantización (KL) y al tamaño empaquetado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente; el destino es NPU Tenstorrent Tensix (Wormhole, Blackhole), no GPU. El tamaño empaquetado es de 8,871 GB en `bfp8/`.
- GPU recomendadas: no disponible para esta cuantización; el formato bfloat8_b y el layout TILE son específicos de ttnn. Para el modelo base en GPU, se necesitaría una conversión a otro formato (por ejemplo, GGUF o safetensors bf16).
- ¿Cabe en consumer GPU? No en su formato actual; requiere hardware Tensix o reconversión de pesos.
- Opciones de despliegue: ttnn / tt-metal en NPU Tensix; los scripts `pack_tensix.py` y `verify_grid.py` facilitan el empaquetado y la verificación. Para GPU habría que usar el modelo base con vLLM, llama.cpp, Ollama o TGI tras convertir los pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8 | 8.372.219.904 | 128.000 (modelo base) | safetensors BFP8 + bf16 | Apache 2.0 | Hugging Face, 167 descargas |
| ibm-granite/granite-3.3-8b-instruct (base) | ~8.370 millones | 128.000 | safetensors bf16 | Apache 2.0 | Hugging Face, ampliamente usado |
| Cuantizaciones GGUF del mismo base (Q4_K_M, etc.) | ~8.370 millones | 128.000 | GGUF | Apache 2.0 | Hugging Face / llama.cpp |

La comparativa se limita al modelo base y a cuantizaciones GGUF del mismo; no se dispone de datos de benchmarks de tareas para comparar rendimiento entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Cuantización de nicho: los pesos están pensados para NPU Tenstorrent Tensix; no son directamente utilizables en GPU ni en CPU sin reconversión.
- Fidelidad limitada: el KL medio de 0,00262 frente a BF16 implica una degradación pequeña pero no nula; tareas sensibles a precisión (matemáticas, código) pueden verse afectadas.
- Idiomas: la evaluación KL cubre inglés y coreano; no hay garantía de comportamiento en castellano ni en otros idiomas.
- Sesgos y alucinaciones: heredados del modelo base Granite 3.3 8B Instruct; no se documentan mitigaciones específicas en esta cuantización.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de cambios (`NOTICE`) y citar el modelo base.
- Contexto: la longitud de 128.000 tokens corresponde a la documentación de IBM para la familia Granite 3.3; no está confirmada explícitamente en la model card de esta cuantización.
- Tool calling y agentes: no verificados en esta cuantización; dependen del runtime ttnn y del soporte del modelo base.
- Repositorio con 0 likes y 167 descargas: ecosistema pequeño, menor soporte comunitario y menos pruebas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: BENCHMARKS.md en el repositorio de Hugging Face (referenciado en la model card)
