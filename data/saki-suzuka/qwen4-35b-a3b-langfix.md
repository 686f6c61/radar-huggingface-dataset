# saki-suzuka/Qwen4-35B-A3B-langfix

## Resumen

Qwen4-35B-A3B-langfix es un artefacto correctivo publicado por el usuario saki-suzuka sobre el modelo base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (una cuantizacion GGUF de un modelo Qwen4 de 35B parametros totales con 3B activos, presumiblemente de arquitectura MoE). No se trata de un modelo completo, sino de una edicion quirurgica de la capa de salida (output head) que suprime fugas de chino simplificado, hangul y palabras en ingles minusculas cuando el modelo genera texto en japones. El autor lo describe como una solucion en forma cerrada derivada de estados ocultos, sin fine-tuning ni gradientes.

La relevancia del artefacto es metodologica: demuestra que es posible corregir sesgos de idioma en la generacion editando unicamente los logits de la cabeza de salida, preservando el resto de la red bit a bit. Se distribuye en dos formatos: cabezas GGUF por cuantizacion para el motor Strata (via `--native-head-gguf`) y una LoRA de rango 3 compatible con cualquier cuantizacion del mismo modelo base en llama.cpp. El repositorio ocupa 4,3 GB e incluye scripts de reconstruccion y auditoria.

El modelo tiene cero descargas y cero likes en el momento de la consulta, y el autor marca explicitamente `inference: false` en la model card, lo que subraya que los ficheros GGUF del directorio raiz no son modelos ejecutables de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (heredada del modelo base Qwen4-35B-A3B; no se detalla en la model card) |
| Parametros totales | 35B nominales en el modelo base; el tensor safetensors reportado es de 751.104 parametros (corresponde a la cabeza de salida editada, no al modelo completo) |
| Parametros activos | 3B (por el sufijo A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cabezas para IQ3_XXS y UD-Q4_K_XL; LoRA de rango 3 compatible con cualquier cuantizacion del base; cabeza escrita como Q8_0 GGUF |
| Idiomas soportados | Japones (objetivo principal), chino y coreano (preservados); ingles afectado solo en contexto japones |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cabezas de salida y LoRA); tensor `output.weight` de 540 MB por cabeza |

## Arquitectura y entrenamiento

El artefacto no entrena el modelo base. Parte de los estados ocultos del Qwen4-35B-A3B y calcula, para cada idioma, una direccion `u_L = Hᵀ(H Hᵀ + λI)⁻¹ 1_L` a partir de 2.000 estados ocultos por idioma, con una proyeccion propia de 0,99 y cruzada de 0,00 ± 0,09. Las filas de la matriz de salida asociadas al chino (21.601 de 248.320) y al coreano (6.807) se desplazan en la direccion opuesta solo cuando el contexto es japones; las filas de latin minusculas (24.644, patron `^[a-z]{3,}$`) se atenuan tambien solo en contexto japones. Las filas japonesas y el resto de logits quedan bit-identicos.

El etiquetado de tokens es heuristico: hangul se etiqueta como coreano, kana como japones, CJK fuera de JIS X 0213 como chino, y un kanji raro de nivel 2 que el modelo prefiere en chino (diferencia de logit medio ZH−JA > 2) tambien se marca como chino. Los coeficientes aplicados son 45 para filas chinas, 35 para coreanas y 12 para inglesas. La actualizacion `W' = W + ΔW` se serializa como GGUF Q8_0 (Strata) o como LoRA de rango 3 con `A = [u_ja; u_zh; u_ko]`, `B` portando los coeficientes negativos y alpha = r.

## Capacidades

- Supresion de fuga de chino simplificado en salida japonesa: de 29 kanji no JIS sobre 48 respuestas a 0.
- Supresion de hangul en salida japonesa: de 4 sobre 48 a 0.
- Reduccion de palabras en latin minusculas en contexto japones: de 794 a 552.
- Preservacion del comportamiento en chino y coreano: una pregunta en chino responde en chino (263 kanji no JIS, 0 kana) y una en coreano responde en coreano (152 hangul).
- Generacion de codigo en japones intacta (por ejemplo, funciones Python reales).
- Compatibilidad con cualquier cuantizacion del mismo modelo base mediante la LoRA de rango 3.
- No anade capacidades nuevas al modelo base; es un parche de sesgo linguistico.

## Casos de uso

- Atencion al cliente en japones: despliegue del modelo base con la cabeza langfix para evitar que respuestas en japones intercalen caracteres chinos simplificados o hangul, un problema frecuente en modelos multilingues con mezcla de scripts CJK.
- Generacion de documentacion tecnica en japones: la reduccion de palabras en latin minusculas en contexto japones ayuda a mantener registro linguistico coherente en manuales y guias, sin tocar identificadores de codigo.
- Localizacion de contenido editorial: pipelines que generan texto japones de forma masiva pueden usar la LoRA sobre cualquier cuantizacion para estandarizar la salida sin reentrenar el modelo.
- Chatbot multilingue con deteccion de idioma: al preservar respuestas en chino y coreano cuando la pregunta es en esos idiomas, el parche permite un asistente que responde en el idioma del usuario sin fugas cruzadas.
- Investigacion sobre edicion de modelos: el metodo de direcciones en forma cerrada sirve como referencia reproducible para estudiar sesgos de script en cabezas de salida, con scripts de auditoria incluidos (`run_audit.py`, `lang_probe.py`).
- Generacion de codigo asistida en japones: mantiene la produccion de codigo real (por ejemplo, quicksort en Python) mientras limpia el texto explicativo en japones de caracteres no JIS.
- Despliegue en llama.cpp sobre hardware modesto: la LoRA de rango 3 se aplica con `--lora` sobre cualquier GGUF del base, lo que permite integrarla en entornos ya existentes sin cambiar de motor.

## Benchmarks y rendimiento

| Build | Kanji no JIS | Hangul | Palabras latin |
|---|---|---|---|
| IQ3_XXS stock | 29 / 48 | 4 / 48 | 794 |
| + cabeza (sin termino ingles) | 0 / 48 | 0 / 48 | 692 |
| + cabeza (final: c 45/35, c3 12) | 0 / 48 | 0 / 48 | 552 |

Medido sobre 2× Tesla T4 con el motor Strata 0.1.77, 24 prompts en japones × 2 semillas, temperatura 1,0, top_p 0,95, top_k 40, 512 tokens. Prueba de idioma: JA→JA (156 kana), ZH→ZH (263 kanji no JIS, 0 kana), KO→KO (152 hangul; 12 kana en una respuesta). En el prompt de Momotaro a temperatura 0,7 con seis semillas no aparece ningun token etiquetado como chino. Benchmark de 12 preguntas en japones: 11/12, mismo falso negativo que el modelo stock. Con UD-Q4_K_XL y su cabeza: 0/24 kanji no JIS, 0/24 hangul, 202 palabras latin; JA y ZH limpios, KO conserva algunas palabras japonesas o chinas.

## Requisitos de hardware

- VRAM estimada para el modelo base: no disponible en la model card; el base es un 35B-A3B, por lo que en IQ3_XXS rondaria los 15-18 GB y en Q4_K_XL los 20-24 GB (estimacion orientativa, no confirmada por el autor).
- La cabeza de salida anade 540 MB (Q8_0) sobre el modelo base.
- La LoRA de rango 3 es despreciable en memoria (rango 3 sobre `output.weight`).
- GPU: el autor valida en 2× Tesla T4; cualquier GPU con VRAM suficiente para el GGUF del base sirve.
- Cabe en GPU de consumo (RTX 4090, 24 GB) en cuantizaciones IQ3_XXS o UD-Q4_K_XL, sujeto al tamano real del base.
- Despliegue: motor Strata con `--native-head-gguf` o `strata launch --set native-head-gguf=...`; llama.cpp con `llama-cli -m <modelo> --lora lora/langfix-r3.gguf -ngl 99`.
- La LoRA debe aplicarse antes del primer decode y requiere array de scales (`llama_adapter_lora_init` + `llama_set_adapters_lora`, alpha = r = 1).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-langfix | 35B / 3B activos (base) | no disponible | Parche de cabeza de salida | Apache 2.0 | Hugging Face, 0 descargas |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos | no disponible | Modelo base cuantizado | no disponible | Hugging Face |
| Modelo Qwen4-35B-A3B original | 35B / 3B activos | no disponible | Modelo base sin parche | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los GGUF del directorio raiz son cabezas de salida, no modelos: no se pueden cargar de forma autonoma. El widget de compatibilidad de hardware de Hugging Face los etiqueta erroneamente como IQ3_XXS o UD-Q4_K_XL.
- La correccion solo actua en contexto japones; no mejora la calidad general ni otros sesgos del modelo base.
- El etiquetado de tokens es heuristico y puede clasificar mal kanji compartidos entre japones y chino; el autor reconoce que la prueba a nivel de caracter necesita una auditoria a nivel de token.
- El coreano conserva algunas palabras japonesas o chinas en la variante UD-Q4_K_XL.
- El artefacto tiene cero descargas y cero likes, y fue creado y actualizado el mismo dia (2026-12-08): no hay validacion independiente.
- El modelo base es una cuantizacion de terceros (ISTA-DASLab) cuyo origen y licencia no se detallan; conviene verificar antes de uso comercial.
- Strata no puede cargar adaptadores LoRA directamente: requiere hornear la LoRA en una cabeza con `bake_lora.py`.
- No hay datos de contexto, composicion del dataset de entrenamiento ni benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/saki-suzuka/Qwen4-35B-A3B-langfix
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Scripts incluidos en el repo: `scripts/make_langfix.py`, `scripts/apply_head.py`, `scripts/run_audit.py`, `scripts/lang_probe.py`, `scripts/bake_lora.py`
- Direcciones y etiquetas: `directions/U3.npy`, `directions/tokenlang.npy`
