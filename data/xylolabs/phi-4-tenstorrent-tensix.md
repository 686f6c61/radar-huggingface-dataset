# Xylolabs/phi-4-Tenstorrent-Tensix

## Resumen

Phi-4-Tenstorrent-Tensix es una distribucion cuantizada del modelo microsoft/phi-4, publicada por Xylolabs, especificamente empaquetada para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs). No es un modelo nuevo: los pesos subyacentes son los de phi-4, un transformer denso de 14.700 millones de parametros desarrollado por Microsoft Research, y el trabajo de Xylolabs consiste en aplicar cuantizacion de tipo block-floating-point (BFP4 y BFP8) y empaquetar los tensores en el formato de tiles que consumen las NPUs Tensix a traves de tt-metal y ttnn.

El repositorio ofrece cuatro carpetas: dos versiones en formato "grid" (bfp4 y bfp8) y dos versiones "packed" con los mismos valores almacenados como bytes de tile Tensix, que se cargan con la herramienta tensix-runner. La cuantizacion BFP4 reduce el peso empaquetado a unos 11,56 GB, mientras que BFP8 ocupa unos 16,54 GB, frente a los aproximadamente 29 GB de los pesos en BF16 del modelo base.

Su relevancia es de nicho pero clara: permite desplegar phi-4 en hardware Tenstorrent (como las tarjetas Grayskull o Wormhole) sin depender de GPUs NVIDIA, con una degradacion medida en terminos de divergencia KL respecto a BF16. La licencia MIT del modelo base se mantiene, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), base microsoft/phi-4 |
| Parametros totales | 14.700 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (dato del base: 16.384 tokens, no confirmado aqui) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y gate/up del MLP, bfloat8_b en down del MLP, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16); block-floating-point |
| Idiomas soportados | en (ingles; el modelo base soporta mas, pero la card declara solo en) |
| Licencia | MIT (pesos); scripts pack_tensix.py y verify_grid.py bajo Apache-2.0 |
| Formato de pesos | safetensors (carpetas grid) y tiles Tensix empaquetados (carpetas packed) |

## Arquitectura y entrenamiento

El modelo subyacente es phi-4, un transformer decoder-only denso de 14.700 millones de parametros entrenado por Microsoft Research con una mezcla de datos web filtrados, datos sinteticos de razonamiento y codigo, y un proceso de post-entrenamiento que incluye SFT y DPO. Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento de tipo block-floating-point, donde bloques de valores comparten un exponente comun y cada elemento conserva una mantisa corta (4 u 8 bits). Esta tecnica es especialmente adecuada para las NPUs Tensix, cuyo datapath nativo opera con formatos bfloat4_b y bfloat8_b en layout de tiles.

La innovacion del repositorio esta en el empaquetado: las carpetas *-packed almacenan los mismos valores que las carpetas grid pero como bytes de tile Tensix, listos para cargar con tensix-runner (requiere la revision e4361257 o posterior). La verificacion tensor a tensor confirma identidad de valores salvo el signo del cero (-0.0 se carga como +0.0), por lo que las metricas de precision de las carpetas grid aplican tambien a las packed. La integracion con tt-transformers exige tt-metal v0.81.1 y el flag --use_hf_rope.

## Capacidades

- Generacion de texto en ingles con calidad cercana a phi-4 en BF16 (divergencia KL de 0,00071 en BFP8 y 0,02224 en BFP4 sobre 16.280 posiciones de WikiText-2 y Wikipedia en coreano).
- Razonamiento matematico y logico heredado de phi-4 (el base destaca en GSM8K y MATH, aunque no se aportan cifras en esta card).
- Generacion de codigo, con soporte del modelo base para tareas de programacion.
- Plantilla de chat integrada (apply_chat_template) para conversaciones multi-turno.
- Capacidad multilingue limitada segun la card (declara solo en), aunque la evaluacion KL incluye texto en coreano.
- Inferencia sobre NPUs Tenstorrent Tensix mediante tt-metal, ttnn y tt-transformers.
- Carga en GPUs estandar mediante transformers con dtype bfloat16 (las carpetas grid son compatibles con AutoModelForCausalLM).
- No se documenta tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: equipos con NPUs Grayskull o Wormhole pueden servir phi-4 en produccion sin GPUs NVIDIA, usando las carpetas packed y tensix-runner para minimizar el coste de carga.
- Inferencia de bajo consumo energetico en el borde: la cuantizacion BFP4 reduce el peso a 11,56 GB y el ancho de banda de memoria necesario, lo que encaja en servidores con NPUs de baja potencia.
- Evaluacion comparativa de precision de cuantizacion: las metricas KL publicadas (0,02224 vs 0,00071) permiten a un equipo decidir entre BFP4 y BFP8 segun el presupuesto de calidad y memoria.
- Prototipado en GPUs convencionales: las carpetas grid se cargan con transformers en bfloat16, de modo que un desarrollador puede validar prompts y plantillas de chat antes de migrar a Tensix.
- Generacion de texto en ingles para asistentes tecnicos: phi-4 rinde bien en tareas de razonamiento y explicacion, y la plantilla de chat permite conversaciones multi-turno.
- Investigacion en formatos block-floating-point: el repositorio sirve como referencia reproducible de cuantizacion BFP4/BFP8 con verificacion tensor a tensor y scripts de empaquetado.
- Pipelines de evaluacion de hardware: el script verify_grid.py y el round-trip con --device permiten validar la integridad de pesos en un cluster Tensix antes de desplegar.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la divergencia KL respecto a BF16, medida sobre 16.280 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (grid) | 11,559 | 0,02224 |
| BFP4 (packed) | 11,563 | 0,02224 |
| BFP8 (grid) | 16,539 | 0,00071 |
| BFP8 (packed) | 16,544 | 0,00071 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia en GPU: las carpetas grid en bfloat16 requieren aproximadamente 29 GB (14,7B parametros a 2 bytes), por lo que caben en una A100 40 GB, H100 o RTX 4090 24 GB solo con cuantizacion adicional o descarga parcial; en BFP8 el peso empaquetado es de 16,5 GB y en BFP4 de 11,6 GB, aunque la carga en transformers se hace en bfloat16.
- Hardware objetivo: NPUs Tenstorrent Tensix (Grayskull, Wormhole) con tt-metal v0.81.1 y tt-transformers.
- GPU consumer: una RTX 4090 de 24 GB no aloja el modelo en bfloat16 completo; seria necesario cuantizar a 8 o 4 bits con otras herramientas o usar offloading.
- Opciones de despliegue: tensix-runner (revision e4361257 o posterior) para las carpetas packed; tt-transformers sobre tt-metal para inferencia en Tensix; transformers con device_map="auto" para las carpetas grid en GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada. La card menciona un demo de rendimiento batch-1 en tt-transformers, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phi-4-Tenstorrent-Tensix (este) | 14,7B | no disponible | BFP4 / BFP8 para Tensix | MIT | Hugging Face, 151 descargas |
| microsoft/phi-4 (base) | 14,7B | 16.384 (segun el base) | BF16 | MIT | Hugging Face |
| phi-4 cuantizado GGUF (comunidad) | 14,7B | 16.384 | Q4_K_M, Q8_0, etc. | MIT | Hugging Face, llama.cpp |
| Modelos ~14B para NPUs alternativas | variable | variable | variable | variable | no disponible |

La comparativa se limita al modelo base y a cuantizaciones GGUF genericas, ya que no se dispone de datos de rendimiento de tareas para este repositorio ni de alternativas especificas para NPUs Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta garantizado, aunque la evaluacion KL incluye coreano.
- La cuantizacion BFP4 introduce una divergencia KL de 0,02224, aproximadamente 31 veces mayor que BFP8; para tareas sensibles a la precision conviene usar BFP8.
- El modelo base phi-4 puede alucinar, especialmente en dominios especializados; la cuantizacion no corrige este comportamiento.
- Las carpetas packed requieren tensix-runner e4361257 o posterior y no son cargables con transformers directamente.
- tt-transformers exige tt-metal v0.81.1 y el flag --use_hf_rope; versiones distintas pueden no funcionar.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de cambios en NOTICE; los scripts pack_tensix.py y verify_grid.py son Apache-2.0.
- No se documentan sesgos especificos en la informacion proporcionada; los sesgos del base phi-4 aplican sin cambios.
- El repositorio tiene 0 likes y 151 descargas, lo que indica una adopcion temprana y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramienta tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
