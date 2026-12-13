# tjarvis91/vfaix-vpa-options-trader

## Resumen

VFAi-X VPA / Franken-B es un checkpoint de investigacion archivado, derivado de Qwen3.5-9B mediante fusion de pesos (merge) y orientado a vision-lenguaje aplicada a contexto de mercado y graficos financieros. Lo publica Thomas D. Jarvis (JE Horizon LLC) bajo el identificador `tjarvis91/vfaix-vpa-options-trader`. El modelo combina los pesos fundacionales de Qwen con un checkpoint intermedio propio (`tjarvis91/vfai-x-3.5-9b-options`), dando lugar a un modelo de 9.409.813.744 parametros con pipeline `image-text-to-text`.

El interes tecnico es limitado pero documentado: se trata de un ejemplo de fusion de un modelo base denso de 9B con adaptaciones orientadas a clasificacion de contexto de mercado (etiquetas como `BUY`, `SELL`, `HOLD`, `NO_TRADE` o tags de regimen). El propio autor declara explicitamente que no se ha demostrado ninguna ventaja estadistica de trading con estos pesos, que el entrenamiento autonomo de trading esta en pausa permanente y que las etiquetas de salida son tokens de clasificacion experimental, no senales de inversion.

Es relevante ahora unicamente como artefacto de investigacion y como caso de estudio de gobernanza de modelos: la model card incluye auditorias de regresion, matrices de torneos de adaptadores y un manifiesto de fusion. No es un modelo recomendado para produccion ni para uso financiero real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5 (`Qwen3_5ForConditionalGeneration`), vision-lenguaje |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors en shards) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 (segun metadatos del repositorio; conservar avisos upstream de Qwen) |
| Formato de pesos | safetensors (sharded), 52,3 GB de repositorio |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5 en su variante multimodal `Qwen3_5ForConditionalGeneration`, es decir, un transformer denso con torre de vision para entrada image-text-to-text. El checkpoint se obtiene por fusion (relacion `merge` declarada en metadatos) entre el modelo base `Qwen/Qwen3.5-9B` y el checkpoint `tjarvis91/vfai-x-3.5-9b-options`, que aporta el ajuste orientado a clasificacion de contexto de mercado y etiquetas VPA.

No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La model card menciona experimentos de mayo de 2026 sobre graficos y contexto de mercado, con verificacion historica sobre cadenas de opciones reales (sin precios sinteticos de Black-Scholes) que no arrojo ventaja estadisticamente fiable. El repositorio conserva artefactos de auditoria: `franken_manifest.json`, `ADAPTER_MATRIX_TOURNAMENT_20260522.md`, `CODEX_V58_REGRESSION_AUDIT_20260522.md` y `FRANKENB_ALL_REPORTS_SHIP_AUDIT_20260522.md`. Los terminos "SHIP" o "PRODUCTION" en nombres de ficheros de mayo de 2026 corresponden a hitos internos de fusion, no a cualificacion operativa.

## Capacidades

- Generacion de texto conversacional en ingles sobre la base de Qwen3.5-9B.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`): lectura de graficos y contexto visual de mercado.
- Clasificacion de contexto de mercado mediante etiquetas experimentales (`BUY`, `SELL`, `HOLD`, `NO_TRADE`, tags VPA y de regimen).
- Razonamiento multi-turno conversacional heredado del modelo base.
- Capacidades de codigo y matematicas heredadas de Qwen3.5-9B, no evaluadas especificamente en este checkpoint.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor descarta explicitamente el uso para trading autonomo.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking con etiquetas think: no documentado en la informacion disponible.

## Casos de uso

- Investigacion academica sobre fusion de pesos: sirve como ejemplo reproducible de merge entre un modelo base denso y un checkpoint especializado, con manifiesto y auditorias incluidas en el repositorio.
- Estudio de gobernanza y documentacion de modelos: la model card es un caso practico de como declarar limitaciones, pausar lineas de investigacion y desambiguar artefactos legacy frente a productos en produccion.
- Analisis de clasificacion de regimen de mercado en laboratorio: permite reproducir los experimentos de etiquetado VPA sobre graficos, siempre como ejercicio de clasificacion y nunca como senal operativa.
- Evaluacion de robustez multimodal en dominios financieros: util para medir como un modelo de 9B interpreta capturas de graficos y contexto textual asociado, comparandolo con el base Qwen3.5-9B.
- Docencia sobre riesgos de alucinacion en finanzas: el checkpoint y su documentacion permiten ilustrar por que una etiqueta de clasificacion no equivale a recomendacion de inversion.
- Base para experimentos de vision-lenguaje en ingles con requisitos moderados: al ser un denso de 9B, se puede desplegar en una sola GPU de 24 GB con cuantizacion, aunque el repo solo publique safetensors en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas de clasificacion financiera, y declara que la inferencia no se volvio a ejecutar en la actualizacion de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada en precision completa (bf16/fp16): aproximadamente 19 GB solo para pesos, mas overhead de activaciones y torre de vision; en la practica se recomienda 24 GB o mas.
- VRAM estimada con cuantizacion de 8 bits: en torno a 10-11 GB para pesos; con 4 bits, en torno a 5-6 GB para pesos. Estas cuantizaciones no estan publicadas en el repositorio y requeririan conversion propia.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion sin restricciones; RTX 4090 (24 GB) para inferencia en bf16 ajustada; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) en bf16 con cuidado en la longitud de contexto; en GPUs de 16 GB haria falta cuantizacion.
- Opciones de despliegue: `transformers` con una build compatible con `Qwen3_5ForConditionalGeneration` (etiqueta `qwen3_5`); vLLM, TGI o llama.cpp no estan documentados para este checkpoint y requeririan verificacion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| VFAi-X VPA / Franken-B (este) | 9,41B | no disponible | imagen+texto | Apache-2.0 | Archivado, investigacion |
| Qwen/Qwen3.5-9B | 9B (aprox.) | no disponible | texto (base del merge) | Apache-2.0 (segun upstream) | Activo |
| tjarvis91/vfai-x-3.5-9b-options | no disponible | no disponible | no disponible | Apache-2.0 (segun metadatos) | Checkpoint intermedio del merge |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y estado de publicacion.

## Limitaciones y advertencias

- El autor declara que no se ha demostrado ninguna ventaja estadistica de trading; el trading autonomo y asistido por IA esta en pausa permanente hasta cumplir su barra de preparacion predeclarada.
- Las etiquetas de salida (`BUY`, `SELL`, `HOLD`, `NO_TRADE`, tags VPA) son tokens de clasificacion experimental y nunca deben interpretarse como senales de inversion ni como autorizacion para operar.
- Riesgo de alucinacion alto en un dominio financiero: el modelo puede generar justificaciones plausibles sin base empirica.
- Solo soporta ingles; no hay soporte multilingue declarado.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo con garantias.
- No se han publicado cuantizaciones; el repositorio ocupa 52,3 GB en safetensors, lo que encarece el despliegue.
- Requiere una build de `transformers` compatible con `Qwen3_5ForConditionalGeneration`; la inferencia no se verifico en la ultima actualizacion de la model card (diciembre de 2026).
- Licencia Apache-2.0 permite uso comercial segun metadatos, pero deben conservarse todos los avisos upstream de Qwen; conviene revisar terminos del modelo base antes de cualquier uso comercial.
- Estado de investigacion archivado: no hay mantenimiento, soporte tecnico ni garantias de reproducibilidad.
- Los nombres de ficheros con "SHIP" o "PRODUCTION" de mayo de 2026 no implican cualificacion operativa ni ventaja financiera verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/vfaix-vpa-options-trader
- Revision archivada: https://huggingface.co/tjarvis91/vfaix-vpa-options-trader/tree/9ed23d365cb4ffe343351960cb9bfc9b8a66ea58
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint intermedio: https://huggingface.co/tjarvis91/vfai-x-3.5-9b-options
- Manifiesto de fusion: https://huggingface.co/tjarvis91/vfaix-vpa-options-trader/blob/main/franken_manifest.json
- Matriz de torneo de adaptadores: https://huggingface.co/tjarvis91/vfaix-vpa-options-trader/blob/main/ADAPTER_MATRIX_TOURNAMENT_20260522.md
- Auditoria de regresion: https://huggingface.co/tjarvis91/vfaix-vpa-options-trader/blob/main/CODEX_V58_REGRESSION_AUDIT_20260522.md
- Auditoria de envio: https://huggingface.co/tjarvis91/vfaix-vpa-options-trader/blob/main/FRANKENB_ALL_REPORTS_SHIP_AUDIT_20260522.md
- Investigacion JE Horizon: https://jehorizon.com/research/
- Barra de preparacion para IA de trading: https://jehorizon.com/research/trading-readiness-bar/
- Repositorio GitHub de resumenes y citas: https://github.com/jarvist0254/research
- Coleccion de Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Producto Qovaryx (no relacionado con estos pesos): https://jehorizon.com/qovaryx/
- Metodologia de Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
