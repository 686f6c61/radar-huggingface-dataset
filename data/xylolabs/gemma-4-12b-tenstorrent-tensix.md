# Xylolabs/gemma-4-12B-Tenstorrent-Tensix

## Resumen

Gemma 4 12B para Tenstorrent Tensix es una distribución cuantizada del modelo base google/gemma-4-12B, publicada por Xylolabs, orientada específicamente a la ejecución sobre aceleradores NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge). El modelo original es un transformer de 12.000 millones de parámetros desarrollado por el equipo Gemma de Google, presentado en el informe técnico arXiv:2607.02770, y esta variante mantiene el pipeline any-to-any del modelo base.

El problema que resuelve es la brecha entre los pesos en bf16 y el hardware Tensix, que trabaja de forma nativa con formatos de bloque en coma flotante (block floating point). Xylolabs aplica una cuantización GPTQ con formatos bfloat4_b (BFP4) y bfloat8_b (BFP8) sobre las capas de atención y MLP, dejando el resto en bf16, y empaqueta los pesos en el layout TILE que espera ttnn.

Es relevante ahora porque permite desplegar un modelo de 12B en NPUs de Tenstorrent con un tamaño empaquetado de 8,1 GB (BFP4) o 13,6 GB (BFP8), frente a los 47,8 GB del repositorio completo, con una degradación medida en KL respecto a bf16 de 0,07334 y 0,00201 respectivamente sobre 8.184 posiciones de texto en inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12B); pesos cuantizados para NPU Tensix |
| Parametros totales | 12 000 millones (según el identificador del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible en la model card (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para ttnn (TILE_LAYOUT, DRAM_MEMORY_CONFIG) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 12B parámetros del equipo Gemma (Google), documentado en el informe técnico Gemma 4 Technical Report (arXiv:2607.02770). Esta distribución no reentrena el modelo: aplica una cuantización post-entrenamiento de tipo GPTQ con formatos de bloque en coma flotante propios del hardware Tensix, implementada en el repositorio tensix-bfp-gptq v0.1.0.

La innovación técnica está en el esquema de cuantización por capas: cada matriz de atención y MLP recibe un formato (bfloat4_b o bfloat8_b) registrado en el fichero quant4.json, y el resto de pesos permanece en bf16. Los scripts pack_tensix.py y verify_grid.py permiten empaquetar cada matriz en el layout TILE de ttnn y verificar que el round-trip a través de DRAM reproduce exactamente los valores empaquetados. La evaluación de calidad usa divergencia KL frente a bf16 sobre 8.184 posiciones de WikiText-2 (test) y Wikipedia en coreano, con un límite de KL media fijado en 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto autoregresiva: el modelo es la versión preentrenada, continúa texto y no incluye plantilla de chat.
- Pipeline any-to-any heredado del modelo base, aunque la model card solo documenta y ejemplifica generación de texto.
- Cuantización selectiva por capa que preserva las capas no críticas en bf16 para limitar la pérdida de calidad.
- Ejecución nativa en NPU Tensix mediante ttnn, con empaquetado en DRAM y verificación de integridad de pesos.
- Soporte de dos perfiles de precisión (BFP4 y BFP8) con distinto equilibrio tamaño/calidad.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Despliegue en hardware Tenstorrent: usar el perfil BFP8 (13,6 GB empaquetados) para servir generación de texto en NPUs Tensix con una degradación mínima frente a bf16 (KL media 0,00201), adecuado cuando la fidelidad es prioritaria.
- Inferencia de bajo consumo en edge con NPU: el perfil BFP4 (8,1 GB) reduce el espacio en DRAM y permite ejecutar un modelo de 12B en aceleradores Tensix con recursos limitados, aceptando una KL media de 0,07334.
- Investigación en cuantización de bloque: el repositorio incluye quant4.json con el formato asignado a cada matriz, lo que permite estudiar qué capas toleran BFP4 y cuáles requieren BFP8.
- Validación de pipelines de empaquetado: los scripts pack_tensix.py y verify_grid.py sirven para comprobar la integridad del round-trip de pesos a través de DRAM antes de desplegar en producción.
- Generación de texto en lote sobre NPU: al ser un modelo preentrenado sin plantilla de chat, encaja en tareas de continuación de texto, resumen o extracción sobre corpus, no en diálogo conversacional.
- Benchmarking de hardware Tensix: sirve como carga de referencia de 12B para medir throughput y latencia de tt-metal/ttnn en distintas configuraciones de NPU.

## Benchmarks y rendimiento

| Perfil | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atención y MLP; resto bf16 | 8,146 | 0,07334 |
| Xylolabs BFP8 | bfloat8_b en atención y MLP; resto bf16 | 13,596 | 0,00201 |

La KL se calcula sobre 8.184 posiciones de WikiText-2 (test) y Wikipedia en coreano, con un límite de KL media de 1,5 veces la referencia Q4_K_M. La model card remite a BENCHMARKS.md para la comparación completa con rivales. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, con la pila tt-metal, ttnn y tt-forge.
- VRAM/DRAM estimada: 8,1 GB para el perfil BFP4 y 13,6 GB para el perfil BFP8, según el tamaño empaquetado declarado.
- GPU consumer: no aplica de forma nativa; la model card solo documenta ejecución en Tensix. El ejemplo de código usa transformers con device_map="auto" y dtype bfloat16, lo que requiere memoria suficiente para los pesos en bf16 (el repositorio completo ocupa 47,8 GB).
- Opciones de despliegue: ttnn (empaquetado manual con pack_tensix.py) y transformers para el ejemplo de generación de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-Tenstorrent-Tensix (BFP4/BFP8) | 12B | no disponible | safetensors para ttnn | Apache 2.0 | Hugging Face, 136 descargas |
| google/gemma-4-12B (base) | 12B | no disponible | safetensors bf16 | Apache 2.0 (según la card de esta distribución) | Hugging Face |
| Referencia Q4_K_M citada en la card | no disponible | no disponible | cuantización de 4 bits tipo GGUF | no disponible | no disponible |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es la versión preentrenada: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no es adecuada para diálogo directo sin un post-entrenamiento adicional.
- La cuantización introduce degradación medible: KL media de 0,07334 en BFP4 frente a 0,00201 en BFP8; el perfil BFP4 es más agresivo y puede afectar tareas sensibles a la precisión.
- La evaluación de calidad solo cubre inglés y coreano sobre 8.184 posiciones; no hay datos para castellano ni para otras lenguas.
- Dependencia fuerte del hardware: los pesos están empaquetados para Tensix y requieren ttnn y el layout TILE; no son directamente utilizables en GPUs convencionales sin reconversión.
- Riesgo de alucinación inherente a un modelo preentrenado de 12B sin alineamiento adicional documentado en esta distribución.
- La licencia Apache 2.0 se declara siguiendo la card del modelo base; conviene verificar las condiciones del modelo original de Google antes de uso comercial.
- No se documentan sesgos conocidos, longitud de contexto ni idiomas soportados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio de código tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Informe técnico Gemma 4: https://arxiv.org/abs/2607.02770
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix/blob/main/LICENSE
