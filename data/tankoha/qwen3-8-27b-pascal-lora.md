# Tankoha/qwen3.8-27b-pascal-lora

## Resumen

`qwen3.8-27b-pascal-lora` es un adaptador LoRA en formato GGUF publicado por el usuario Tankoha que ensena a Qwen3.8-27B cinco dialectos de Pascal: Free Pascal en modo `objfpc`, Free Pascal en modo `delphi`, Unleashed Pascal (`{$mode unleashed}`), RemObjects Oxygene y Embarcadero Delphi (aproximado con FPC). No es un modelo independiente: debe aplicarse sobre el GGUF Q4_K_M de `qwen3.8:27b` de Ollama, con licencia Apache-2.0.

El adaptador se entrena con `tch-fpc`, un entrenador QLoRA escrito en Free Pascal sobre libtorch, y se exporta con su herramienta `qlora_export`. El repositorio ocupa 0,3 GB e incluye dos ficheros LoRA de 158 MB cada uno (rango 16, alpha 32, 208 adaptadores sobre 416 tensores, sin adaptar la cabeza draft MTP `blk.64`). El modelo base emplea bloques de atencion lineal y bloques de atencion completa, y el adaptador ataca tanto `attn_qkv`/`attn_gate`/`ssm_out` como `attn_q`, `attn_k`, `attn_v` y `attn_output`.

Es relevante para desarrolladores que necesiten asistencia de codigo en dialectos Pascal poco representados en los corpus de preentrenamiento: frente al base, la variante recomendada sube del 29 % al 51 % de tareas superadas en una evaluacion de 320 prompts con compilado y ejecucion reales. El autor recomienda usarlo como subagente bajo un modelo principal mas capaz y revisar siempre el codigo generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, rango 16, alpha 32, escala 2) sobre el modelo base Qwen3.8-27B, con bloques de atencion lineal y bloques de atencion completa |
| Parametros totales | No disponible para el adaptador (208 adaptadores, 416 tensores, 158 363 872 bytes por fichero GGUF); el tamano del modelo base no se ha verificado en la informacion disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 131 072 tokens en la configuracion de ejemplo con `llama-server`; la evaluacion se hizo a 80k y cabe con el adaptador a 128k en dos tarjetas de 16 GB |
| Tipos de cuantizacion | Base Q4_K_M (obligatorio segun el autor); tensores del adaptador A y B en fp32, evaluados fusionados en Q8_0; otras cuantizaciones del base no fueron probadas |
| Idiomas soportados | Ingles (`en`) y japones (`ja`) segun la model card; el dominio de codigo abarca los dialectos Pascal citados |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA); modelo base en GGUF Q4_K_M de Ollama |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B en su GGUF Q4_K_M de Ollama, un transformer con atencion hibrida: bloques de atencion lineal (donde se adaptan `attn_qkv`, `attn_gate` y `ssm_out`) y bloques de atencion completa (donde se adaptan `attn_q`, `attn_k`, `attn_v` y `attn_output`). La cabeza draft MTP (`blk.64`) no se adapta. El entrenamiento es QLoRA sobre el base cuantizado a Q4_K_M, con computo en bf16, rango 16, alpha 32, learning rate 1e-4, 50 pasos de calentamiento, batch efectivo de 2 y hasta 2 048 tokens por muestra durante 2 epocas, ejecutado en dos tarjetas AMD Radeon de 16 GB con ROCm. No se mencionan fases de RLHF ni DPO.

Los datos provienen de `Tankoha/pascal-dialects-sft-v1`: cada muestra fue compilada y ejecutada con el compilador de su dialecto y su salida coincidia con la esperada. La configuracion `v1.2` (4 800 muestras de entrenamiento y 255 de validacion, 2 205 actualizaciones, perdida de validacion 0,1158) parte de `v1` (5 147 y 272 muestras, perdida 0,2501 → 0,1156) eliminando las 444 muestras con fugas de memoria y 5 con errores de memoria, y anadiendo 85 muestras de clases Unleashed y `match` verificadas sin fugas. El adaptador `qwen-pascal-v12-2205` es el recomendado; `qwen-pascal-2396` corresponde a la configuracion `v1`. Las dos perdidas de validacion no son comparables porque los conjuntos de validacion difieren. Como innovacion tecnica, el pipeline de entrenamiento completo (`tch-fpc`) esta implementado en Free Pascal sobre libtorch.

## Capacidades

- Generacion de codigo en cinco dialectos Pascal: Free Pascal `objfpc`, Free Pascal modo `delphi`, Unleashed Pascal (`{$mode unleashed}`), RemObjects Oxygene y Embarcadero Delphi (aproximado con FPC).
- Razonamiento con modo thinking activable (`--jinja` necesario para tool calls); la evaluacion cubre ambas configuraciones, con thinking activado y desactivado.
- Tool calling y function calling: 20/20 en la prueba de tool calls con thinking activado tanto en base como en los dos adaptadores.
- Capacidad de vision heredada del base mediante el proyector multimodal opcional (`--mmproj`), aunque el adaptador no modifica esa parte.
- Soporte de contexto largo: hasta 131 072 tokens en el ejemplo de despliegue y 128k en dos tarjetas de 16 GB.
- Decodificacion especulativa con la cabeza MTP del base (`--spec-type draft-mtp --spec-draft-n-max 4`), no adaptada por el LoRA.
- Multilingue limitado a ingles y japones segun la model card.

## Casos de uso

- Subagente de escritura de Pascal: el autor lo usa como subagente de Hermes Agent bajo un modelo principal mas fuerte que planifica, revisa el codigo y reenvia los fallos; encaja porque el adaptador eleva la tasa de acierto del 29 % al 51 % en una pasada.
- Migracion entre dialectos Pascal: reescribir codigo de Delphi a Free Pascal `objfpc` o a Oxygene usando el contexto de 128k para procesar unidades completas; la evaluacion muestra mejoras especialmente fuertes en Oxygene (de 3 a 46 aciertos con thinking).
- Generacion de codigo Free Pascal para tooling interno: el adaptador produce unidades compilables con FPC, que puede verificarse con el compilador y con `-gh` para detectar fugas de memoria antes de integrar.
- Soporte de codigo legado en atencion al cliente tecnica: explicar y parchear fragmentos de Delphi o Free Pascal en conversaciones multi-turno gracias a la ventana de 128k y al soporte de japones e ingles.
- Automatizacion de pruebas sobre codigo Pascal generado: integrar el modelo en un bucle de compilacion y ejecucion (compilar, ejecutar, comparar salida, reenviar el error) como paso previo a la revision humana.
- Generacion asistida de tareas de programacion en Unleashed Pascal: el adaptador incorpora muestras de clases Unleashed y `match` verificadas sin fugas, utiles para prototipos de ese dialecto.
- Procesamiento multimodal en contexto Pascal: con el proyector de vision del base puede describir diagramas o capturas junto a codigo, aunque esa combinacion no se ha evaluado especificamente con el adaptador.

## Benchmarks y rendimiento

Evaluacion propia del autor: 320 prompts (80 por dialecto), separados de los datos de entrenamiento, con compilacion y ejecucion de las respuestas; dos semillas por prompt, con thinking activado y desactivado. Los adaptadores se evaluaron fusionados en el base (Q8_0 para los tensores adaptados) en Ollama con contexto de 80k.

| Dialecto | On, base | On, 2396 | On, v12-2205 | Off, base | Off, 2396 | Off, v12-2205 |
|---|---|---|---|---|---|---|
| objfpc | 34 | 38 | 34 | 24 | 29 | 31 |
| FPC `delphi` | 35 | 37 | 39 | 20 | 34 | 28 |
| Unleashed | 22 | 46 | 45 | 16 | 41 | 39 |
| Oxygene | 3 | 39 | 46 | 0 | 39 | 34 |
| **Total / 320** | **94 (29 %)** | **160 (50 %)** | **164 (51 %)** | **60 (19 %)** | **143 (45 %)** | **132 (41 %)** |
| Delphi (aproximacion, / 80) | 27 | 42 | 42 | 23 | 41 | 35 |
| Prueba de tool call / 20 | 20 | 20 | 20 | 20 | 19 | 20 |

Comparaciones estadisticas: frente al base con thinking activado, `2396` pasa 93 prompts de fallo a acierto y 27 al contrario, y `v12-2205` 102 y 32 (sign test p < 0,0001 en ambos casos). Entre `v12-2205` y `2396` las diferencias no son significativas (con thinking: 48 arriba, 44 abajo, p = 0,76; sin thinking: 44 arriba, 55 abajo, p = 0,32). Regresion en Python (HumanEval, 164 tareas × 2 semillas, thinking activado): base 326/328, `2396` 322/328 (0 subidas, 4 bajadas, p = 0,125), `v12-2205` 320/328 (0 subidas, 6 bajadas). La configuracion main/subagente con revision y reintentos no ha sido evaluada.

## Requisitos de hardware

- Entrenamiento: dos tarjetas AMD Radeon de 16 GB con ROCm, QLoRA sobre el base Q4_K_M con computo bf16.
- Inferencia con adaptador: cabe a 128k de contexto con las 66 capas en GPU en dos tarjetas de 16 GB; el base pesa 16 810 714 464 bytes (unos 16,8 GB) y el adaptador 158 363 872 bytes (unos 0,16 GB).
- GPU no especificadas por el autor; no consta compatibilidad verificada con RTX 4090, A100 o H100.
- Despliegue: `llama-server` de llama.cpp con `--lora`, `--mmproj` opcional, `-ngl 99 -c 131072 --jinja --spec-type draft-mtp --spec-draft-n-max 4`. Ollama 0.40.13 ya no permite crear modelos con adaptadores LoRA, por lo que debe usarse llama.cpp o un frontend equivalente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en Pascal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `qwen3.8-27b-pascal-lora` (v12-2205) | Adaptador LoRA GGUF | No disponible (adaptador de 158 MB) | 128k | 164/320 con thinking; 132/320 sin thinking | Apache-2.0 | Hugging Face, 198 descargas, 1 like |
| `qwen3.8-27b-pascal-lora` (2396) | Adaptador LoRA GGUF | No disponible (adaptador de 158 MB) | 80k evaluado | 160/320 con thinking; 143/320 sin thinking | Apache-2.0 | Hugging Face |
| Qwen3.8-27B base (Q4_K_M de Ollama) | Modelo completo | Tamano del base no verificado | 80k evaluado | 94/320 con thinking; 60/320 sin thinking | Apache-2.0 | Ollama |
| Otros modelos de codigo Pascal | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La mejora del adaptador frente al base es de +22 puntos porcentuales con thinking activado y +22 sin thinking (la variante 2396), con una perdida de 6 de 328 tareas en HumanEval.

## Limitaciones y advertencias

- Solo esta probado con el GGUF Q4_K_M de `qwen3.8:27b` de Ollama; otras cuantizaciones del base pueden funcionar pero no han sido validadas.
- La cabeza draft MTP (`blk.64`) no esta adaptada, por lo que la decodificacion especulativa sigue usando la del base.
- Acierta aproximadamente la mitad de las tareas en una pasada (51 % con thinking): el autor recomienda no usar el codigo sin compilarlo, ejecutarlo y revisarlo, y comprobar fugas en Free Pascal con `-gh`.
- Los dos adaptadores tienen un rendimiento practicamente equivalente (diferencias no significativas); `v12-2205` se recomienda por no presentar fugas de memoria en sus respuestas Unleashed correctas (2396 tenia 8).
- Ligera regresion en HumanEval (de 326/328 a 320/328 con thinking), de significacion marginal (p = 0,125).
- Idiomas declarados: solo ingles y japones; el rendimiento fuera de esos idiomas no esta documentado.
- La evaluacion mide respuestas unicas; el flujo main/subagente con reintentos y revision no ha sido evaluado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; sesgos conocidos no documentados.
- Requiere `llama-server` con `--jinja` para tool calls; Ollama 0.40.13 no permite crear modelos con LoRA.
- Repositorio con escasa traccion (198 descargas, 1 like) y creado en diciembre de 2026: soporte y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Tankoha/qwen3.8-27b-pascal-lora
- Dataset: https://huggingface.co/datasets/Tankoha/pascal-dialects-sft-v1
- Entrenador `tch-fpc`: https://github.com/tankoha/tch-fpc
- Modelo base en Ollama: `qwen3.8:27b` (texto `sha256-f5f1dd8920d417aac2718b0bda3403da274301efdd6760b4f0f4b864ff2ad57d`, proyector de vision `sha256-ac3714bfdddeca31351f2752bf1a63f266f4df87c0b68c895e44945ca704448e`)
