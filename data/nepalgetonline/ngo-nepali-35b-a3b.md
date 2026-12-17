# nepalgetonline/ngo-nepali-35b-a3b

## Resumen

`ngo-nepali-35b-a3b` es un adaptador LoRA de rango 64 publicado por Nepal Get Online sobre el modelo base `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El adaptador afina el modelo base para cuatro tareas concretas del mercado nepali: nepali formal de negocios en escritura devanagari con el registro respetuoso `तपाईं`, presupuestos exactos en rupias nepalesas (NPR) a partir de una hoja de tarifas con rechazo explicito cuando un item no figura en ella, salida estricta de JSON crudo y Python de herramienta, y correccion ortografica segun el *Brihat Shabdakosh* de la Nepal Academy.

El modelo se publica bajo licencia Apache-2.0, la misma que el modelo base, con fecha de publicacion del 17 de diciembre de 2026. Es relevante porque cubre un nicho poco atendido (nepali empresarial con control estricto de formato y aritmetica) mediante un adaptador pequeno de 847 MiB que no modifica los pesos del modelo base, de modo que el conocimiento general se conserva. El repositorio incluye ademas una fusion del adaptador en el modelo base cuantizado a 6 bits en formato MLX para Apple Silicon, de unos 46 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal y atencion estandar; adaptador PEFT LoRA sobre `Qwen/Qwen4-35B-A3B` |
| Parametros totales | 35B en el modelo base; 222.099.968 parametros entrenables en el adaptador (0,9264 %) |
| Parametros activos | Aproximadamente 3B por token (modelo base MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits en formato MLX (`mlx-6bit/`); no se distribuye build GGUF |
| Idiomas soportados | Nepali (`ne`) y ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) y MLX 6 bits |

## Arquitectura y entrenamiento

El adaptador se aplica unicamente a los 19 tipos de modulo lineal del backbone compartido (proyecciones de atencion, proyecciones de atencion lineal, experto compartido y proyecciones de gating), lo que suma 604 modulos y 222.099.968 parametros entrenables. Quedan congelados los 256 expertos enrutados por capa, los bloques de vision, las cabezas de prediccion multi-token y la tabla de embeddings de n-gramas de 20B, lo que preserva la capacidad general del modelo base. El rango del LoRA es 64 con alpha 128.

El entrenamiento consta de dos etapas. La primera es un ajuste supervisado (SFT) con 512 filas equilibradas en seis familias de tareas, perdida solo sobre el turno del asistente, tasa de aprendizaje 5e-5, 2 epocas y perdida final de entrenamiento de 0,3528. La segunda es un DPO anclado en paridad con 238 pares de preferencia filtrados por verificadores y 21 fallos reales extraidos del modelo base, tasa de aprendizaje 5e-6, beta 0,1 y 2 epocas. Los datos provienen de pares de instruccion propios de Nepal Get Online y de pares sinteticos filtrados por verificadores (ortografia Brihat Shabdakosh con 123.371 entradas, honorificos y estilo de la casa, aritmetica exacta de hoja de tarifas y JSON estricto con Python en sandbox). Se excluyeron explicitamente corpus GPL/LGPL, Wikipedia traducida CC-BY-SA, conjuntos CC-BY-NC y datos privados de clientes.

## Capacidades

- Generacion de texto en nepali formal de negocios en devanagari con registro respetuoso `तपाईं`.
- Presupuestos exactos en NPR a partir de una hoja de tarifas, con rechazo limpio (`status = "not_in_rate_sheet"`) cuando un item no aparece.
- Salida de JSON crudo estricto y de Python de herramienta en sandbox.
- Correccion ortografica conforme al *Brihat Shabdakosh* de la Nepal Academy.
- Generacion de texto general en ingles y nepali heredada del modelo base.
- Capacidades de vision heredadas del modelo base, aunque los bloques de vision permanecen congelados durante el ajuste.
- No se documenta soporte explicito de tool calling, agentes o modo de razonamiento en la informacion disponible.

## Casos de uso

- Presupuestos comerciales automatizados: el modelo calcula totales exactos en NPR a partir de una hoja de tarifas y devuelve JSON crudo, lo que permite integrarlo directamente en un backend de facturacion sin postprocesado.
- Atencion al cliente en nepali: genera respuestas formales con el registro respetuoso `तपाईं`, adecuado para comunicaciones B2B con clientes nepaleses.
- Validacion de rechazo en catalogos: cuando un producto no existe en la hoja de tarifas, el modelo devuelve un estado de rechazo explicito en lugar de inventar un precio, lo que reduce el riesgo de cotizaciones erroneas.
- Generacion de micro-copias y textos breves de marketing en nepali con cumplimiento de glosario y honorificos.
- Conversion de nepali romanizado a nepali formal en devanagari con honorificos, util para normalizar mensajes de entrada de usuarios.
- Generacion de scripts Python pequenos para tareas de automatizacion empresarial, con salida validada en sandbox.
- Correccion ortografica y de estilo de documentos nepaleses segun el *Brihat Shabdakosh*.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre conjuntos retenidos excluidos del entrenamiento, con verificadores deterministas y sin juez LLM. Base = `Qwen/Qwen4-35B-A3B` sin adaptador, mismas prompts. Hardware de entrenamiento y evaluacion: una NVIDIA RTX PRO 6000 Blackwell (95 GB).

| Benchmark | n | Base | Este modelo |
|---|---:|---:|---:|
| Presupuesto B2B en NPR y rechazo, JSON crudo | 20 | 0,0 % | 100,0 % |
| JSON estricto y Python en sandbox | 20 | 75,0 % | 90,0 % |
| Presupuesto + codigo combinado | 40 | 37,5 % | 95,0 % |
| Canario general de ingles y codigo | 30 | 83,33 % | 100,0 % |
| `nepali-business-bench-250`: precision de honorificos (`तपाईं`) | 250 | 90,14 % | 98,59 % |
| mismo: cumplimiento de glosario | 250 | 65,14 % | 75,23 % |
| mismo: tasa de acierto en *Brihat Shabdakosh* (1.951 palabras) | 250 | 93,50 % | 96,67 % |
| mismo: salida limpia | 250 | 99,20 % | 99,60 % |
| mismo: coincidencia exacta | 250 | 6,80 % | 9,60 % |

Advertencias del propio autor: el 0 % del modelo base en presupuestos es un fallo de formato (envolvia el JSON en texto extra), no de aritmetica; la afirmacion de "0 regresiones" aplica solo al canario general de 30 tareas, ya que en el conjunto de 40 tareas de presupuesto + codigo una tarea (`code-py-02`) que el base superaba ahora falla; los conjuntos de 20, 20 y 30 items son pequenos y propios. Ademas, `chrF++` en el conjunto de 250 filas bajo de 60,77 a 55,22 y el cumplimiento de glosario en modo `glossary_translate` bajo de 70,18 % a 66,67 %. La pureza de escritura se mantuvo en 99,57 %.

## Requisitos de hardware

- El adaptador ocupa 847 MiB, pero requiere cargar el modelo base `Qwen/Qwen4-35B-A3B` completo para la inferencia.
- La fusion MLX a 6 bits ocupa aproximadamente 46 GB, orientada a Apple Silicon con memoria unificada suficiente.
- Entrenamiento y evaluacion realizados en una NVIDIA RTX PRO 6000 Blackwell de 95 GB.
- No se distribuye build GGUF ni `llama.cpp`; un primer intento de conversion LoRA a GGUF no cargo contra el GGUF de Unsloth del modelo base por desajuste de nombres de tensor.
- Opciones de despliegue documentadas: Transformers 5.27.1 con PEFT 0.22.0, tiktoken y xgrammar para el adaptador; MLX para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `ngo-nepali-35b-a3b` | 35B totales / ~3B activos + LoRA de 222M | No disponible | Apache-2.0 | Ajuste especifico para nepali empresarial, JSON estricto y aritmetica NPR |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / ~3B activos | No disponible | Apache-2.0 | Modelo base sin adaptador; 0 % en presupuesto JSON crudo, 90,14 % en honorificos |
| `mlx-community/Qwen4-35B-A3B-6bit` | 35B totales / ~3B activos | No disponible | Apache-2.0 | Version cuantizada a 6 bits del base para Apple Silicon, sin ajuste nepali |

No se dispone de informacion sobre otros modelos comparables de nepali empresarial en la informacion proporcionada.

## Limitaciones y advertencias

- Los conjuntos de evaluacion son pequenos (20, 20 y 30 items) y propios del autor; los resultados indican direccion, no tasas precisas.
- Se produjo una regresion en la tarea `code-py-02` del conjunto combinado de presupuesto y codigo.
- `chrF++` empeoro de 60,77 a 55,22 en el conjunto de 250 filas porque el modelo ajustado escribe nepali formal mas extenso que la referencia casual.
- El cumplimiento de glosario en modo `glossary_translate` bajo de 70,18 % a 66,67 %.
- La coincidencia exacta en `nepali-business-bench-250` es baja (9,60 %), lo que limita su uso en tareas que exijan reproduccion literal.
- El tokenizador es codigo personalizado y requiere `trust_remote_code=True`.
- No hay build GGUF ni soporte verificado en `llama.cpp`.
- El alcance linguistico se limita a nepali y ingles; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion en precios fuera de la hoja de tarifas mitigado por el entrenamiento, pero no eliminado; conviene validar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluacion: https://huggingface.co/datasets/nepalgetonline/nepali-business-bench-250
- Base MLX 6 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit
- Sitio del autor: https://nepalgetonline.com
