# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix

## Resumen
Qwen2.5-14B-Instruct-Tenstorrent-Tensix es una version cuantizada del modelo Qwen2.5-14B-Instruct de Alibaba Qwen, publicada por Xylolabs y optimizada para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs). El modelo conserva la arquitectura transformer decoder-only del original, con 14,7 mil millones de parametros, y se distribuye en dos variantes de cuantizacion de bloque en coma flotante (block floating point): BFP4 y BFP8, empaquetadas para el stack tt-metal/ttnn/tt-forge.

El objetivo del artefacto es permitir desplegar un modelo de 14B en hardware Tenstorrent con una perdida de fidelidad medida y acotada frente a BF16. La variante BFP8 mantiene una divergencia muy baja (KL media de 0,00248 sobre 16.104 posiciones de texto en ingles y coreano), mientras que la BFP4 reduce el tamano empaquetado a 13,756 GB con una KL media de 0,10044. Es relevante para equipos que trabajan con NPUs de Tenstorrent y necesitan un LLM instructivo de tamano medio con tool calling y contexto largo.

El modelo hereda las capacidades del Qwen2.5-14B-Instruct original: generacion de texto, razonamiento, codigo, matematicas y soporte de function calling, con una ventana de contexto de 32.768 tokens y generacion de hasta 8.192 tokens. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point para Tensix |
| Parametros totales | 14,7 mil millones (modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado del base); generacion de hasta 8.192 tokens |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) sobre capas seleccionadas; resto en BF16 |
| Idiomas soportados | Ingles (etiqueta declarada); el base soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, model.safetensors.index.json) |
| Tamano del repo | 56,0 GB |
| Tamano empaquetado BFP4 | 13,756 GB |
| Tamano empaquetado BFP8 | 17,154 GB |
| Hardware objetivo | Tenstorrent Tensix (tt-metal v0.81.1, ttnn, tt-forge) |

## Arquitectura y entrenamiento
El modelo base Qwen2.5-14B-Instruct es un transformer decoder-only denso con 14,7 mil millones de parametros, entrenado por el equipo Qwen sobre un corpus multilingue de gran escala (hasta 18 billones de tokens segun la documentacion del base) e instruido mediante ajuste supervisado y optimizacion por preferencias. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo block floating point (BFP) mediante la herramienta tensix-bfp-gptq de Xylolabs, que asigna formatos bfloat4_b o bfloat8_b a subconjuntos de matrices segun su sensibilidad.

En la variante BFP4, las matrices gate y up del MLP usan bfloat4_b, mientras que la atencion y la proyeccion down del MLP usan bfloat8_b; el resto de pesos permanece en BF16. En la variante BFP8, atencion y MLP completos usan bfloat8_b y el resto queda en BF16. El repo incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip sobre dispositivo Tensix, con soporte de layouts TILE y memoria DRAM en ttnn. La integracion con tt-transformers requiere tt-metal v0.81.1 y el flag `--use_hf_rope`.

## Capacidades
- Generacion de texto instructivo multi-turno con plantilla de chat de Qwen.
- Razonamiento y resolucion de problemas de matematicas y logica.
- Generacion y explicacion de codigo en multiples lenguajes.
- Soporte de tool calling y function calling (heredado del base Qwen2.5-Instruct).
- Capacidad para flujos de agente y razonamiento multi-paso.
- Comprension y generacion multilingue (el base cubre decenas de idiomas; la etiqueta de este repo declara solo ingles).
- Relleno de contexto largo hasta 32.768 tokens.
- Cuantizacion selectiva con perdida de fidelidad medible frente a BF16.
- Ejecucion sobre NPU Tensix mediante ttnn y tt-forge, ademas de inferencia estandar con transformers.

## Casos de uso
- Despliegue en infraestructura Tenstorrent: equipos con NPUs Tensix pueden servir el modelo con la variante BFP8 para obtener calidad casi BF16 (KL 0,00248) reduciendo el peso empaquetado a 17,154 GB, lo que encaja en memoria DRAM de la tarjeta.
- Atencion al cliente automatizada: la ventana de 32.768 tokens permite mantener conversaciones multi-turno con historial e instrucciones de sistema extensas, y el soporte de tool calling habilita consultas a CRM o bases de conocimiento.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o asistentes de IDE; su soporte de function calling permite invocar herramientas de compilacion, tests o linters.
- Analisis de documentos largos: resumen y extraccion de informacion sobre contratos, informes o articulos que quepan en el contexto de 32K tokens.
- Agentes multi-paso: orquestacion de tareas con llamadas a APIs y razonamiento encadenado, aprovechando la plantilla de chat y el modo instructivo.
- Prototipado en hardware de bajo consumo: la variante BFP4 (13,756 GB) permite experimentar con un LLM de 14B en entornos Tensix con menor huella de memoria, aceptando una perdida de fidelidad mayor (KL 0,10044).
- Evaluacion comparativa de cuantizaciones: el par BFP4/BFP8 sirve para medir el impacto de la precision en tareas concretas antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento
La model card publica unicamente metricas de fidelidad de cuantizacion (divergencia KL frente a BF16) sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP gate/up bfloat4_b; atencion y MLP down bfloat8_b; resto bf16 | 13,756 | 0,10044 |
| Xylolabs BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 17,154 | 0,00248 |

## Requisitos de hardware
- VRAM/memoria: la variante BFP8 ocupa 17,154 GB empaquetada y la BFP4 13,756 GB; el repo completo pesa 56,0 GB. Se requiere memoria DRAM suficiente en la NPU Tensix para alojar los pesos y la cache KV.
- GPU/NPU recomendadas: aceleradores Tenstorrent Tensix con tt-metal v0.81.1; tambien es posible la inferencia estandar con `transformers` en GPU con suficiente memoria (BF16 del base ~28 GB, mas cache).
- Consumer GPU: la variante BFP4/BFP8 esta pensada para Tensix, no para GPU de consumo; en GPU convencional habria que usar el modelo base o cuantizaciones GGUF/AWQ externas.
- Opciones de despliegue: tt-transformers sobre tt-metal (comando `pytest models/tt_transformers/demo/simple_text_demo.py` con `--use_hf_rope`), `transformers` con `device_map="auto"`, y scripts propios `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card incluye un test de rendimiento batch-1 pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct-Tenstorrent-Tensix | 14,7B | 32.768 | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (168 descargas) |
| Qwen/Qwen2.5-14B-Instruct | 14,7B | 32.768 | BF16 nativo | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 | BF16, GGUF, AWQ | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 131.072 | BF16, GGUF, AWQ | Llama 3.1 Community | Hugging Face |

La comparativa de rendimiento en tareas no esta disponible en la informacion proporcionada; solo se conocen las metricas KL de cuantizacion frente a BF16 para este artefacto.

## Limitaciones y advertencias
- La cuantizacion BFP4 introduce una divergencia notable (KL 0,10044) que puede degradar tareas sensibles; BFP8 es la opcion recomendada para produccion.
- La etiqueta de idioma del repo declara solo ingles, aunque el base es multilingue; el soporte real de otros idiomas no esta verificado en esta version.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-14B-Instruct, no mitigado por la cuantizacion.
- Sesgos heredados del corpus de entrenamiento del base; no se documentan evaluaciones de sesgo especificas para esta version.
- Dependencia estricta de tt-metal v0.81.1 y del flag `--use_hf_rope`; versiones distintas pueden no ser compatibles.
- El modelo esta optimizado para Tensix; su uso en GPU convencional requiere el base o cuantizaciones alternativas.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo NOTICE por los cambios respecto al base.
- No se publican benchmarks de tareas ni cifras de latencia/throughput, lo que dificulta estimar el rendimiento en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
