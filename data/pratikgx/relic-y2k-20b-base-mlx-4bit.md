# pratikgx/Relic-Y2K-20B-Base-MLX-4bit

## Resumen

Relic-Y2K-20B-Base-MLX-4bit es una conversion cuantizada a 4 bits del modelo Relic-Y2K-20B-Base de General Reasoning, un modelo base denso de 20.000 millones de parametros entrenado exclusivamente con texto escrito antes del 1 de enero de 2000. La conversion la firma el desarrollador pratikgx y esta pensada para ejecutar el modelo en Macs con Apple Silicon mediante MLX, reduciendo el peso en disco a unos 11,45 GB.

El modelo resuelve un caso de uso poco habitual: la generacion de texto con conocimiento y estilo limitados al siglo XX, con corte de conocimiento el 31 de diciembre de 1999. Es relevante para investigadores que estudian la evolucion del lenguaje o que necesitan un generador "cerrado" a esa epoca sin contaminacion de datos posteriores, y la version MLX 4-bit lo hace viable en memoria unificada de consumo (por ejemplo, un Mac mini con 64 GB).

Arquitectura basada en Qwen3 con un esquema de atencion mixto local/global: cuatro de cada cinco capas usan ventana deslizante de 1.024 tokens con base RoPE 10.000 y cada quinta capa atiende de forma global con base RoPE 1.000.000. La longitud de contexto declarada es de 4.096 tokens. Es un modelo base sin ajuste de instrucciones: continua texto, no conversa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 con atencion mixta local/global (4 capas de ventana deslizante de 1.024 tokens por cada capa global) |
| Parametros totales | 20.000 millones (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | 4-bit afina (MLX), group size 64, ~4,5 bits por peso, normas en bf16; existe build de 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, `mlx-lm`), libreria `mlx`, codigo personalizado (`relic_mlx.py`) |

## Arquitectura y entrenamiento

El modelo original es un transformer denso con `model_type: qwen3`, pero con una programacion de atencion no estandar: cuatro de cada cinco capas emplean atencion local con ventana deslizante de 1.024 tokens y base RoPE 10.000, mientras que cada quinta capa atiende globalmente con base RoPE 1.000.000. Entrenado por General Reasoning solo con texto anterior al 1 de enero de 2000, tiene un corte de conocimiento de 31 de diciembre de 1999 y fue entrenado sin token BOS. No se dispone de datos concretos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La conversion de pratikgx aplica cuantizacion afina de 4 bits con group size 64 mediante `mlx_lm.convert` (mlx-lm 0.32.2 / MLX 0.32.4), manteniendo las normas en bf16 y un peso efectivo de unos 4,5 bits por parametro. El checkpoint incluye `relic_mlx.py`, un parche imprescindible porque `mlx-lm` estandar ignora la programacion de atencion mixta y produce texto incorrecto sin error (en pruebas, coincidencia de solo ~60 % de siguiente token y bucles). Con el parche, frente a la referencia en transformers bf16 con prompt de 1.800 tokens, este build escoge el mismo siguiente token el 89,6 % de las veces.

## Capacidades

- Generacion de texto continuativo (modelo base: completa documentos, no sigue instrucciones).
- Estilo y conocimiento restringidos al siglo XX (corte 31 de diciembre de 1999).
- Continuacion de formatos de epoca: datelines de agencia, titulares, articulos de periodico.
- Inferencia local en Apple Silicon via MLX con memoria unificada.
- Multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible (modelo base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base).
- Capacidades especiales: atencion local/global mixta; sin modo thinking, vision ni audio.

## Casos de uso

- Generacion de texto de estilo periodistico de los anos 90: el usuario inicia con un dateline o titular ("LONDON, Dec 31 (Reuters) —") y el modelo continua con vocabulario y referencias propios de la epoca, gracias a su corte de conocimiento de 1999.
- Investigacion sobre evolucion del lenguaje: sirve como control para comparar la distribucion de generacion en textos pre-2000 frente a modelos actuales, al no contener datos posteriores.
- Simulacion de escenarios historicos: guiones o ficcion ambientada antes del 2000 que requieren detalles y estilo coherentes sin anacronismos.
- Aumento de datos para dominios historicos: generacion masiva de corpus con estilo de epoca para entrenamiento o evaluacion de modelos filologicos.
- Pruebas de deteccion de "contaminacion temporal": comparar outputs con modelos modernos para evaluar memorizacion de eventos recientes.
- Experimentacion local en Mac: desarrollo y prototipado en un Mac mini M5 Pro (64 GB) o MacBook Pro M5 Max (128 GB) sin GPU dedicada, con ~12,7 GB de pico de memoria MLX.
- Generacion de texto con ventana fija: tareas de completado en documentos de hasta 4.096 tokens (prompt mas salida).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta mediciones de velocidad y fidelidad frente a la referencia:

| Metrica | Mac mini M5 Pro (64 GB) | MacBook Pro M5 Max (128 GB) |
|---|---|---|
| Escritura (tok/s) | 22,65 / 22,36 / 22,24 | 34,86 / 34,58 / 34,07 |
| Lectura de prompt (tok/s) | 614 / 577 / 567 | 582 / 740 / 806 |
| Time to first token | 0,83 / 3,55 / 6,32 s | 0,88 / 2,77 / 4,45 s |
| Pico de memoria MLX | 12,08 / 12,70 / 12,71 GB | 12,08 / 12,70 / 12,71 GB |

Valores correspondientes a prompts de 512 / 2K / 3,5K tokens, temperatura 0, 256 tokens generados, mediana de 3 ejecuciones tras 1 calentamiento. Fidelidad frente a bf16 referencia: 89,6 % de coincidencia de siguiente token en prompt de 1.800 tokens; la continuacion greedy de 48 tokens arranca igual y luego diverge manteniendose coherente.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~12,7 GB de pico MLX medidos en inferencia; el repo pesa 11,5 GB en disco.
- No cabe en GPUs de consumo con menos de ~16 GB de VRAM; esta version es especifica para Apple Silicon (MLX), no para CUDA.
- Equipos probados: Mac mini M5 Pro con 64 GB y MacBook Pro M5 Max con 128 GB.
- Despliegue: `mlx-lm` + `relic_mlx.py` (obligatorio el parche). No hay conversion oficial a GGUF, vLLM ni TGI en la informacion disponible.
- Latencia/throughput: 22–35 tok/s de generacion y 0,83–6,32 s de time to first token segun prompt y equipo (tabla anterior).
- Alternativa de mayor fidelidad: build MLX 8-bit del mismo autor; para long context, Relic-Y2K-20B-Pheno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión | Licencia | Plataforma |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Base-MLX-4bit | 20B densos | 4.096 | 4-bit MLX (~4,5 bpw) | Apache 2.0 | Apple Silicon (MLX) |
| Relic-Y2K-20B-Base-MLX-8bit | 20B densos | 4.096 | 8-bit MLX | Apache 2.0 | Apple Silicon (MLX) |
| Relic-Y2K-20B-Base (General Reasoning) | 20B densos | 4.096 | bf16 | Apache 2.0 | Transformers (`modeling_relic.py`) |
| Relic-Y2K-20B-Chat | 20B densos | no disponible | no disponible | no disponible | no disponible |

Rendimiento comparado: no disponible. Solo se conoce que el 4-bit coincide al 89,6 % en siguiente token con la referencia bf16 y que el 8-bit es la opcion mas fiel.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversacion; no usar como asistente sin ajuste (existe Relic-Y2K-20B-Chat).
- Corte de conocimiento fijo en 31 de diciembre de 1999; cualquier consulta sobre eventos posteriores producira contenido inexacto o inventado.
- Contexto limitado a 4.096 tokens; prompts mas largos invalidan el uso.
- No anadir token BOS: el modelo se entreno sin el y el tokenizador no lo inserta por defecto.
- `mlx-lm` estandar produce salida incorrecta sin el parche `relic_mlx.py` (sin lanzar error), con coincidencia de ~60 % y bucles; requerimiento obligatorio en produccion.
- Fidelidad no total frente a bf16: la continuacion diverge tras los primeros tokens, aunque permanece coherente; usar 8-bit si se necesita maxima fidelidad.
- Riesgo de alucinacion inherente a un modelo base de lenguaje; no validado en benchmarks publicos.
- Idiomas soportados no especificados; el ejemplo de la model card esta en ingles.
- Restriccion de plataforma: solo MLX/Apple Silicon en esta conversion; no hay pesos GGUF ni opciones CUDA en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la conversion no ofrece garantias; el modelo base pertenece a General Reasoning.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/pratikgx/Relic-Y2K-20B-Base-MLX-4bit
- Build 8-bit: https://huggingface.co/pratikgx/Relic-Y2K-20B-Base-MLX-8bit
- Modelo base original: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Base
- Variante chat: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Variante long context: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Pheno
- Anuncio de General Reasoning: https://gr.inc/releases/relic
- Web de General Reasoning: https://gr.inc
- Dataset de benchmarks: https://hf.co/datasets/pratikgx/relic-y2k-20b-mac-benchmarks
- Nota de campo: https://github.com/pratikgx/local-ai-field-notes/blob/main/notes/2026-12-31-relic-y2k-20b-m5-pro-m5-max.md
- Perfil del autor: https://x.com/pratikg
