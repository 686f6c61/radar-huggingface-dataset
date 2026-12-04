# Xylolabs/phi-4-Tenstorrent-Tensix

## Resumen

phi-4-Tenstorrent-Tensix es una redistribución cuantizada de microsoft/phi-4, un modelo de lenguaje denso de 14.700 millones de parámetros desarrollado originalmente por Microsoft Research. Xylolabs publica estos pesos adaptados al formato de bloque de coma flotante (block floating point, BFP) que consumen las NPU Tensix de Tenstorrent, con dos variantes: BFP8 y BFP4, cada una en su propio directorio dentro del repositorio. El objetivo es permitir la inferencia de phi-4 sobre hardware Tenstorrent mediante las pilas tt-metal, ttnn y tt-forge, sin necesidad de convertir los pesos en tiempo de ejecución.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: la arquitectura, el entrenamiento y las capacidades son las de phi-4, mientras que el valor añadido está en la cuantización por bloques con métricas de divergencia KL publicadas frente a BF16. El repositorio ocupa 56,6 GB e incluye tanto los pesos cuantizados como scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`).

La licencia es MIT, heredada del modelo base, y el idioma declarado es únicamente inglés. La ficha se centra en lo que aporta esta distribución concreta: formatos BFP4/BFP8, pérdida de calidad medida y flujo de ejecución sobre Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (phi-4 de Microsoft), cuantizado en formato block floating point (BFP) |
| Parametros totales | 14.700 millones (heredados de microsoft/phi-4) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de phi-4) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b); el resto de tensores en bf16 |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors con metadatos de cuantizacion (`quant4.json`, `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de microsoft/phi-4, un transformer denso de 14.700 millones de parámetros. Esta distribución no reentrena el modelo: aplica cuantización post-entrenamiento con un esquema de block floating point orientado al hardware Tensix. En la variante BFP4, las proyecciones de atención y las matrices gate y up del MLP se almacenan en bfloat4_b, la proyección down del MLP en bfloat8_b y el resto de tensores permanece en bf16. En la variante BFP8, atención y MLP completos se almacenan en bfloat8_b y el resto en bf16.

La model card reporta la divergencia KL frente a BF16 sobre 16.280 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat. Los valores son 0,02224 para BFP4 y 0,00071 para BFP8, frente a 0,0180 de la cuantización Q4_K_M de llama.cpp y 0 para BF16. Esto sitúa a BFP8 claramente por encima de Q4_K_M en fidelidad numérica y a BFP4 en un rango comparable aunque ligeramente inferior. Los scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`, este último con opción `--device` para round-trip en hardware) permiten reproducir la conversión y comprobar la integridad de los pesos empaquetados.

## Capacidades

- Generación de texto en inglés con la calidad del modelo base phi-4.
- Razonamiento, matemáticas y código heredados de phi-4 (no se documentan degradaciones específicas más allá de la métrica KL).
- Conversación multi-turno mediante la plantilla de chat de phi-4 (`apply_chat_template`).
- Inferencia sobre NPU Tensix mediante ttnn con tipos `ttnn.bfloat4_b` y `ttnn.bfloat8_b` y layout TILE.
- Ejecución de referencia en transformers con `dtype="bfloat16"` y `device_map="auto"`.
- Compatibilidad con tt-transformers (tt-metal v0.81.1) y la opción `--use_hf_rope`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio para esta distribución.

## Casos de uso

- Despliegue de phi-4 en aceleradores Tenstorrent: el caso principal. Se descarga la carpeta `bfp8/` o `bfp4/` y se ejecuta con tt-metal y tt-transformers, aprovechando la cuantización nativa del hardware sin conversión en tiempo de ejecución.
- Evaluación de hardware Tensix en laboratorio: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar que el empaquetado BFP reproduce los valores originales, útil para ingeniería de rendimiento y validación de compiladores.
- Servicio de generación de texto con restricciones de memoria: BFP4 ocupa 11,559 GB empaquetado frente a 16,539 GB de BFP8 y 29,32 GB de BF16, lo que permite ajustar el presupuesto de DRAM según la tolerancia a la pérdida de fidelidad.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat de phi-4 y el contexto del modelo base permiten construir diálogos multi-turno sobre Tensix.
- Investigación en cuantización: la tabla de KL publicada (BFP4, BFP8, Q4_K_M, BF16) sirve como referencia para comparar esquemas de cuantización por bloques frente a cuantización por grupos tipo GGUF.
- Integración en pipelines de CI con transformers: la ruta de referencia con `AutoModelForCausalLM` permite pruebas de regresión de calidad sin hardware Tensix, usando los pesos BFP cargados como bf16.
- Docencia y reproducción de resultados: al ser MIT y con scripts incluidos, es adecuado para reproducir experimentos de cuantización en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| BFP4 | 11,559 | 0,02224 |
| BFP8 | 16,539 | 0,00071 |
| BF16 (microsoft/phi-4) | 29,32 | 0 |
| Q4_K_M (llama.cpp) | 9,059 | 0,0180 |

La KL se calcula sobre 16.280 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y en plantilla de chat.

## Requisitos de hardware

- VRAM/DRAM: BFP4 requiere 11,559 GB empaquetados; BFP8, 16,539 GB; BF16, 29,32 GB. Son cifras de pesos, sin contar caché KV ni activaciones.
- Hardware objetivo: NPU Tensix de Tenstorrent. La configuración de referencia usa tt-metal v0.81.1 y tt-transformers con `--use_hf_rope`.
- GPU consumer: no se documenta soporte oficial en GPU para estos pesos; la ruta de referencia en transformers carga los tensores como bfloat16, lo que implica un consumo cercano a los 29 GB de BF16 y no cabe en GPU consumer de 24 GB sin cuantización adicional.
- Opciones de despliegue: tt-metal/tt-transformers sobre Tensix; transformers como ruta de referencia; llama.cpp no es compatible directamente con BFP (la comparación Q4_K_M es solo de fidelidad).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phi-4-Tenstorrent-Tensix (BFP8) | 14,7B | no disponible | BFP8, KL 0,00071 | MIT | Hugging Face |
| phi-4-Tenstorrent-Tensix (BFP4) | 14,7B | no disponible | BFP4, KL 0,02224 | MIT | Hugging Face |
| microsoft/phi-4 (BF16) | 14,7B | no disponible | BF16, KL 0 | MIT | Hugging Face |
| phi-4 en Q4_K_M (llama.cpp) | 14,7B | no disponible | GGUF Q4_K_M, KL 0,0180 | MIT | llama.cpp |

La comparación con otras alternativas de 14B (por ejemplo, Qwen2.5-14B o Llama-3.1-8B) no está disponible en la información proporcionada, ya que la model card solo referencia el modelo base y la cuantización Q4_K_M.

## Limitaciones y advertencias

- Solo inglés declarado: el modelo base está orientado a inglés y esta distribución no añade idiomas; el coreano solo aparece en el conjunto de evaluación de KL.
- Pérdida de fidelidad en BFP4: KL de 0,02224, superior a Q4_K_M (0,0180) y muy por encima de BFP8 (0,00071); puede degradar tareas sensibles a la precisión numérica.
- Dependencia de hardware y software específicos: requiere tt-metal v0.81.1 y `--use_hf_rope`; versiones distintas pueden romper la ejecución.
- Riesgo de alucinación: inherente al modelo base phi-4; la cuantización no lo corrige y puede amplificarlo en BFP4.
- Restricciones de licencia: MIT permite uso comercial, pero los scripts `pack_tensix.py` y `verify_grid.py` son Apache-2.0 y las modificaciones se documentan en `NOTICE`; conviene revisarlo antes de redistribuir.
- Sin benchmarks de tareas publicados: no hay datos de MMLU, HumanEval ni GSM8K para estas variantes, por lo que la calidad downstream solo puede inferirse de la KL.
- Repositorio grande (56,6 GB): incluye todas las variantes; conviene descargar solo la carpeta necesaria con `--include`.
- No se documentan capacidades de tool calling, agentes ni multimodalidad para esta distribución.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Licencia: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix/blob/main/LICENSE
