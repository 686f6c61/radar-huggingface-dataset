# saki-suzuka/Qwen4-35B-A3B-langfix

## Resumen

Qwen4-35B-A3B-langfix es un artefacto correctivo publicado por el usuario saki-suzuka sobre el modelo cuantizado `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`. No es un modelo completo, sino un conjunto de cabezas de salida (ficheros GGUF con un único tensor `output.weight` de 540 MB) y un adaptador LoRA de rango 3 que modifican exclusivamente la capa de salida del modelo base para suprimir fugas de chino simplificado, hangul y palabras en minúsculas inglesas en respuestas generadas en japones. El problema que aborda es concreto: el modelo base, pese a responder en japones, filtra caracteres no JIS y terminos en otros idiomas en contextos japoneses.

La correccion se resuelve en forma cerrada a partir de los estados ocultos, sin fine-tuning ni gradientes ni modificacion del tokenizador. El resultado es un ajuste de sesgos sobre filas especificas del vocabulario (25.208 + 6.899 filas de chino y coreano, 24.644 filas de palabras latinas en minusculas) que se aplican solo cuando el contexto es japones, dejando intactas las filas japonesas y el resto de logits de forma bit-identica.

El repositorio tiene 740 descargas y 1 like, con licencia Apache 2.0, y esta pensado para dos motores: Strata 0.1.77 o superior mediante `--native-head-gguf`, y llama.cpp mediante el LoRA. Su relevancia es practica: ofrece una via de bajo coste (123 MiB adicionales de VRAM, sin penalizacion medible de velocidad) para mejorar la coherencia idiomatica de un modelo multilingue en produccion sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen4-35B-A3B (arquitectura no detallada en la informacion disponible); el artefacto es una cabeza de salida GGUF y un LoRA de rango 3 |
| Parametros totales | No disponible (el recuento de parametros del modelo base no esta verificado en la informacion proporcionada) |
| Parametros activos | No disponible (el nombre sugiere A3B, pero no se confirma en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cabezas para IQ3_XXS (GSQ-RCO) y UD-Q4_K_XL (Unsloth); LoRA valido para cualquier cuantizacion |
| Idiomas soportados | Japones, chino, coreano, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cabeza de salida de 540 MB; LoRA de 3 MB) |

## Arquitectura y entrenamiento

El artefacto no entrena el modelo base: modifica su capa de salida. Cada cabeza GGUF contiene un unico tensor `output.weight` de 540 MB que sustituye al original, y el LoRA `langfix-r3.gguf` (rango 3, alpha = r = 3) aplica la misma correccion sobre llama.cpp. La direccion de correccion se calcula en forma cerrada a partir de los estados ocultos, sin descenso de gradiente ni cirugia del tokenizador, y se materializa como un ajuste de logits sobre filas del vocabulario.

Las filas afectadas son 25.208 + 6.899 de 248.320 (chino y coreano; 21.986 de la primera version mas 3.222 del ajuste del 2026-12-10) y 24.644 filas de palabras latinas en minusculas que casan con `^[a-z]{3,}$`. Estas filas se penalizan unicamente en contexto japones, de modo que las respuestas en chino o coreano siguen siendo posibles cuando el prompt esta en esos idiomas. Las filas japonesas y el resto de logits permanecen bit-identicos. El repositorio incluye `directions/` y `scripts/` para reconstruir la cabeza para otra cuantizacion (`scripts/make_langfix.py`, unos 2 minutos) y auditar el resultado (`scripts/lang_probe.py`).

## Capacidades

- Generacion de texto en japones, chino, coreano e ingles heredada del modelo base Qwen4-35B-A3B.
- Supresion de fugas de chino simplificado y hangul en respuestas japonesas (0/48 kanji no JIS y 0/48 hangul tras aplicar la cabeza, frente a 29/48 y 4/48 en la version stock, segun las mediciones del autor).
- Reduccion de palabras latinas en minusculas en contexto japones (de 794 a 692 en la medicion reportada), sin tocar codigo, identificadores, acronimos ni numeros.
- Preservacion del multilinguismo activo: los prompts en chino o coreano siguen recibiendo respuestas en esos idiomas.
- Compatibilidad con decodificacion especulativa (el autor menciona un drafter DFlash2 en sus pruebas de velocidad).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio para este artefacto.

## Casos de uso

- Atencion al cliente en japones: el modelo puede gestionar conversaciones multi-turno sin que aparezcan caracteres chinos simplificados ni hangul en las respuestas, lo que evita correcciones manuales y mejora la percepcion de calidad en mercados japoneses.
- Documentacion tecnica y manuales en japones: al suprimir palabras latinas sueltas en minusculas y caracteres no JIS, los textos generados pasan revisiones de estilo y de codificacion (EUC-JIS-2004) con menos retoques.
- Localizacion de software para el mercado japones: util para generar cadenas de interfaz y mensajes de error en japones coherente, manteniendo intactos identificadores y codigo embebido.
- Generacion de contenido editorial en japones: articulos, resumenes y fichas donde la mezcla de idiomas es un defecto critico y se requiere consistencia idiomatica.
- Sistemas de soporte multilinguie en Asia oriental: al conservar respuestas en chino y coreano cuando el prompt lo esta, permite un unico despliegue para ja/zh/ko/en sin degradar la coherencia del japones.
- Evaluacion y control de calidad de modelos: el repositorio incluye `scripts/lang_probe.py`, que permite auditar la tasa de fuga idiomatica en ja/zh/ko como parte de un pipeline de validacion antes de produccion.
- Despliegue en hardware modesto: con solo 123 MiB adicionales de VRAM y sin coste medible de velocidad, encaja en servidores con RTX 3060 o 2x T4 para inferencia en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si reporta mediciones propias de fuga idiomatica y de velocidad:

| Build | Kanji no JIS | Hangul | Palabras latinas |
|---|---|---|---|
| IQ3_XXS stock | 29 / 48 | 4 / 48 | 794 |
| + cabeza langfix | 0 / 48 | 0 / 48 | 692 |

Mediciones en 2x Tesla T4, motor Strata 0.1.77, 24 prompts japoneses x 2 semillas, temperatura 1.0, top_p 0.95, top_k 40, 512 tokens.

| Hardware | Cabeza stock | Cabeza langfix | Prefill a 7,1K |
|---|---|---|---|
| RTX 3060 | 126,15 tok/s | 131,6 tok/s | 1.729 tok/s en ambos |
| 2x T4 | 82,85 tok/s | 83,9 tok/s | 1.038 vs 1.024 tok/s |

Comprobacion de seis prompts con el drafter DFlash2, temperatura 0, ±7% por prompt.

## Requisitos de hardware

- VRAM adicional: +123 MiB medidos en RTX 3060 (VRAM libre 7,88 -> 7,76 GiB); la cabeza sustituye a `output.weight`, no se suma encima.
- Disco: 540 MB por cuantizacion para la cabeza; 3 MB para el LoRA.
- GPU recomendadas: RTX 3060 y 2x Tesla T4 son las validadas por el autor; el modelo base requiere la VRAM correspondiente a su cuantizacion, no detallada en la informacion disponible.
- Cabe en GPU de consumo: si, la cabeza en si anade un coste marginal; el modelo base cuantizado IQ3_XXS o UD-Q4_K_XL debe caber segun su tamano, no verificado aqui.
- Despliegue: Strata 0.1.77+ con `--native-head-gguf` (o `strata launch --set native-head-gguf=...`) y llama.cpp con `--lora lora/langfix-r3.gguf -ngl 99`.
- Latencia y throughput: sin coste medible segun el autor; la cabeza se lee una vez por token, por lo que los bytes extra son una parte pequena de cada paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-langfix (este) | No disponible | No disponible | ja, zh, ko, en | Apache 2.0 | GGUF en Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (base) | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| Alternativas de correccion idiomatica equivalentes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Los ficheros `.gguf` del repositorio son cabezas de salida, no modelos completos: cargarlos como modelo fallara. Deben usarse con `--native-head-gguf` en Strata o, en llama.cpp, mediante el LoRA.
- Las etiquetas `IQ3_XXS` y `UD-Q4_K_XL` identifican la cuantizacion para la que se construyo cada cabeza; usar una cabeza con otra cuantizacion requiere reconstruirla con `scripts/make_langfix.py`.
- El LoRA debe fijarse antes del primer decode y requiere un array de escalas (`llama_adapter_lora_init` + `llama_set_adapters_lora`).
- El contador de caracteres a nivel de caracter no detecta formas simplificadas validas en JIS como `无`, segun advierte el propio autor.
- Las mediciones de fuga idiomatica son anteriores al ajuste de etiquetas del 2026-12-10.
- La correccion solo actua en contexto japones; no corrige fugas idiomaticas en otros contextos.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto del modelo base en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente puede tener condiciones propias no detalladas aqui; conviene verificar la licencia de `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` antes de produccion.
- El artefacto depende de versiones concretas de motor (Strata 0.1.77+) y de la API de adaptadores de llama.cpp, lo que puede romper la compatibilidad con versiones futuras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saki-suzuka/Qwen4-35B-A3B-langfix
- Cabeza para GSQ-RCO IQ3_XXS: https://huggingface.co/saki-suzuka/Qwen4-35B-A3B-langfix/blob/main/heads/gsq-rco-iq3_xxs/head-langfix.gguf
- Cabeza para UD-Q4_K_XL: https://huggingface.co/saki-suzuka/Qwen4-35B-A3B-langfix/blob/main/heads/ud-q4_k_xl/head-langfix.gguf
- LoRA para llama.cpp: https://huggingface.co/saki-suzuka/Qwen4-35B-A3B-langfix/blob/main/lora/langfix-r3.gguf
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
