# quant-mind/Nemotron-Cascade-3-30B-A3B-LayerFit-Q5-Granite

## Resumen
Nemotron-Cascade-3-30B-A3B-LayerFit-Q5-Granite es una cuantizacion en 5 bits de los expertos enrutados del modelo base NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario quant-mind en formato propietario `.granite` y pensada para el motor de inferencia Granite. El modelo subyacente es un MoE de 30 000 millones de parametros totales con 3 000 millones activos, orientado a generacion de texto y despliegue en dos RTX 3090 en paralelo de tensores. La cuantizacion mantiene en BF16 las proyecciones de Mamba-2 y el embedding de tokens, y redondea a Q8_0 el experto compartido, la atencion y la cabeza de salida.

El objetivo de esta publicacion es comprimir los expertos enrutados (Q5_0 y Q5_1, sin perdidas respecto al GGUF de origen LayerFit-Q4_K_XL) para reducir la huella de memoria sin degradar la calidad de forma apreciable: frente a BF16, la divergencia KL sobre 71 ventanas de 1024 tokens es de 0,0186 y la coincidencia de token top-1 es del 95,2%. La relevancia radica en que permite ejecutar un modelo MoE con contexto de hasta 1 048 576 tokens en hardware de 24 GB por GPU, algo inusual en modelos de esta familia, y en la integracion de decodificacion especulativa mediante un drafter Q8 en el mismo formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con componentes Mamba-2 y atencion (arquitectura hibrida, segun las referencias a proyecciones Mamba-2 y atencion en la model card) |
| Parametros totales | 30 000 000 000 (30B, segun el nombre del modelo) |
| Parametros activos | 3 000 000 000 (A3B, segun el nombre del modelo) |
| Longitud de contexto | Hasta 1 048 576 tokens (segun el ejemplo de despliegue del autor) |
| Tipos de cuantizacion | Expertos enrutados Q5_0 y Q5_1; experto compartido, atencion y cabeza de salida en Q8_0; proyecciones Mamba-2 y embedding en BF16 |
| Idiomas soportados | No disponible (el README muestra evaluaciones en ingles y portugues, pero no declara la lista oficial) |
| Licencia | openmdw-1.1 |
| Formato de pesos | `.granite` (formato propietario del motor Granite; no es GGUF ni safetensors) |

## Arquitectura y entrenamiento
El modelo base es NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un transformer disperso (MoE) con 30B parametros totales y 3B activos que combina capas Mamba-2 con atencion. Esta cuantizacion concreta no re-entrena: mezcla fuentes ya cuantizadas o en BF16. La configuracion, el tokenizador y la plantilla de chat provienen de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` en el commit `382ac0c7`; los expertos enrutados en Q5_0 y Q5_1 se copian bit a bit del GGUF `netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF` (commit `2c0494b4`, variante LayerFit-Q4_K_XL); y el resto de pesos (experto compartido, atencion, cabeza de salida) se toma del GGUF bf16 de `bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF` (commit `c7f1d2f6`) y se redondea una sola vez a Q8_0. Las proyecciones de Mamba-2 y el embedding de tokens permanecen en BF16.

La model card no documenta el pretraining del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO). La innovacion destacable de esta ficha es el propio proceso de cuantizacion LayerFit con grano fino por tipo de tensor y la validez verificada (SHA-256 `b713630627f6c44cfd42b1c4fbc784506f2af9815c993353aad07c52b9751f7a`). El modelo esta pensado para decodificacion especulativa con un drafter complementario (`quant-mind/Nemotron-Cascade-3-30B-A3B-DFlash2-leventct-Q8-Granite`) y requiere Granite `595abc31` o posterior.

## Capacidades
- Generacion de texto autoregresiva con ventana de hasta 1 048 576 tokens, segun el ejemplo de despliegue.
- Ejecucion con decodificacion especulativa mediante un drafter emparejado (parametro `--spec 8`).
- Soporte de plantilla de chat integrada (tokenizador y chat template del modelo base).
- Capacidad multilingue parcial evidenciada en las evaluaciones de calidad del README (ingles y portugues), sin lista oficial de idiomas.
- El peso principal esta en el modelo base (3B parametros activos, arquitectura hibrida Mamba-2/atencion); las capacidades concretas de razonamiento, codigo, matematicas o tool calling del modelo base no estan documentadas en la informacion disponible.
- Inferencia limitada al motor Granite; no es compatible con vLLM, llama.cpp ni Ollama en este formato.

## Casos de uso
- Despliegue de un MoE de 30B en un nodo de dos RTX 3090: el formato `.granite` con tensor parallel permite ejecutar el modelo en 2x24 GB, algo que un BF16 equivalente no permite.
- Procesamiento de documentos largos: el contexto de hasta 1 048 576 tokens permite analizar libros, codigos base o logs extensos en una sola pasada sin troceado.
- Generacion de codigo asistida con baja latencia: los 3B parametros activos y la decodificacion especulativa con drafter reducen coste por token frente a un modelo denso de 30B.
- Analisis de codigo en produccion (Go y Python): las evaluaciones del README muestran divergencia KL de 0,0100 en Go y 0,0144 en Python, lo que sugiere fidelidad alta en codigo frente a BF16.
- Servicio de chat multilingue (ingles y portugues): evaluaciones con KL de 0,0339 en ingles y 0,0239 en portugues, con plantilla de chat incluida.
- Investigacion sobre cuantizacion de MoEs: el repositorio sirve como referencia reproducible de LayerFit con grano fino (BF16/Q8_0/Q5_0-Q5_1) y mediciones de calidad por dominio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Solo hay metricas de fidelidad frente a BF16 sobre 71 ventanas de 1024 tokens (intervalos de confianza al 95%):

| Dominio | Filas | Divergencia KL | Coincidencia de token top-1 |
|---|---:|---:|---:|
| Todos | 29 821 | 0,0186 [0,0155; 0,0220] | 95,2% |
| Asistente | 5 293 | 0,0096 [0,0083; 0,0111] | 96,4% |
| Ingles | 6 132 | 0,0339 [0,0254; 0,0439] | 92,9% |
| Portugues | 6 132 | 0,0239 [0,0193; 0,0284] | 93,6% |
| Go | 6 132 | 0,0100 [0,0074; 0,0131] | 97,2% |
| Python | 6 132 | 0,0144 [0,0107; 0,0184] | 95,9% |

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 24,6 GB; con el formato `.granite` y su reparto en dos GPU de 24 GB cabe en 2xRTX 3090 en tensor parallel, segun el ejemplo del autor. La VRAM exacta por GPU no esta detallada en la informacion disponible.
- GPU recomendadas: 2xRTX 3090 (caso canonico), y por extension cualquier par de GPU de 24 GB o superior (RTX 4090, A6000, L40S) con soporte de tensor parallel en Granite.
- Consumer GPU: si, en dos GPU consumer (2xRTX 3090); no cabe en una sola GPU consumer de 24 GB segun la configuracion indicada.
- Opciones de despliegue: exclusivamente Granite (>= `595abc31`) mediante `granite serve model.granite --gpu 0,1 --max-context 1048576 --drafter drafter.granite --spec 8`. No hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Calidad frente a BF16 |
|---|---|---|---|---|---|
| quant-mind/Nemotron-Cascade-3-30B-A3B-LayerFit-Q5-Granite (este) | 30B totales, 3B activos | Hasta 1 048 576 tokens | `.granite` / Granite | openmdw-1.1 | KL 0,0186; top-1 95,2% |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales, 3B activos | No disponible | safetensors (modelo base) | openmdw-1.1 | Referencia BF16 |
| netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF (LayerFit-Q4_K_XL) | 30B totales, 3B activos | No disponible | GGUF / llama.cpp | openmdw-1.1 | Bit a bit en expertos respecto a esta ficha |
| quant-mind/Nemotron-Cascade-3-30B-A3B-DFlash2-leventct-Q8-Granite (drafter) | No disponible | No disponible | `.granite` / Granite | openmdw-1.1 (herencia) | Drafter Q8 para decodificacion especulativa |

## Limitaciones y advertencias
- El formato `.granite` no es interoperable con su ecosistema habitual de inferencia: obliga a usar el motor Granite `595abc31` o posterior y a disponer de dos GPU en tensor parallel.
- La cuantizacion degrada la calidad respecto a BF16 de forma medible (KL 0,0186 global; 0,0339 en ingles), con mayor divergencia en textos en ingles que en codigo.
- La lista oficial de idiomas soportados no esta publicada; las evaluaciones solo cubren ingles, portugues, Go y Python.
- No estan documentadas capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- Riesgo de alucinacion y sesgos propios del modelo base: no se aportan datos especificos al respecto en la informacion proporcionada.
- Licencia openmdw-1.1: conviene revisar el LICENSE para condiciones de uso comercial antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la publicacion; no hay validacion externa de la comunidad.
- El uso de decodificacion especulativa requiere descargar y alinear el drafter correspondiente; el rendimiento sin el no esta documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/quant-mind/Nemotron-Cascade-3-30B-A3B-LayerFit-Q5-Granite
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Drafter emparejado: https://huggingface.co/quant-mind/Nemotron-Cascade-3-30B-A3B-DFlash2-leventct-Q8-Granite
- GGUF LayerFit-Q4_K_XL (expertos): https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- GGUF bf16 (resto de pesos): https://huggingface.co/bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Motor Granite: https://github.com/quantforge-br/granite
