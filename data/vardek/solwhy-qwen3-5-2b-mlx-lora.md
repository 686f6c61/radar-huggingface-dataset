# vardek/solwhy-qwen3.5-2b-mlx-lora

## Resumen

`vardek/solwhy-qwen3.5-2b-mlx-lora` es un adaptador LoRA de bajo rango (rank 8, 12 capas) publicado por el usuario vardek sobre el modelo base cuantizado a 4 bits `mlx-community/Qwen3.5-2B-4bit`. Su proposito concreto es clasificar fallos de transacciones de la blockchain Solana a partir de logs crudos, identificadores de programa e codigos de error en hexadecimal. El adaptador ocupa aproximadamente 16 MB y anade 4,205 millones de parametros entrenables, un 0,223 % del total del modelo base.

El interes de esta ficha no reside en el modelo base Qwen3.5-2B, sino en la receta de ajuste fino: un LoRA entrenado localmente en un Apple Silicon M1 Pro con 32 GB de RAM, sin gasto en GPU en la nube, que supera en la tarea especifica a un modelo zero-shot 4,5 veces mas grande (Qwen3.5-9B). Es un ejemplo representativo del ecosistema MLX para ajuste fino eficiente en hardware de consumo.

La relevancia practica es doble: demuestra que un adaptador de 4,2 millones de parametros puede mejorar en +27,5 puntos porcentuales a su modelo base en una tarea de dominio estrecho, y ofrece un artefacto listo para usar en diagnostico automatizado de transacciones Solana con un coste de inferencia de aproximadamente 2,3 GB de RAM y 0,47 segundos por ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8) sobre transformer Qwen3.5-2B cuantizado a 4 bits |
| Parametros totales | 2B (modelo base) + 4,205M entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso `max-seq-length` de 768) |
| Tipos de cuantizacion | 4 bits (modelo base `mlx-community/Qwen3.5-2B-4bit`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | adaptador MLX LoRA (compatible con `mlx-lm`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer Qwen3.5-2B cuantizado a 4 bits. El ajuste fino se realizo con `mlx-lm 0.32.2` y `mlx 0.32.5` usando LoRA de rank 8 sobre las 12 primeras capas, con `--mask-prompt` para no calcular perdida sobre el prompt y `--grad-checkpoint` para reducir el consumo de memoria. Se empleo el optimizador AdamW, batch size 1 con acumulacion de gradiente de 4 pasos, longitud maxima de secuencia de 768 tokens, learning rate 5e-5 y 300 iteraciones con semilla 42.

El dataset `vardek/solwhy-solana-tx-failures` se dividio de forma estratificada en 391 filas de entrenamiento, 25 de validacion y 40 de test sellado, con 14 clases de fallo. Los objetivos del asistente son etiquetas desnudas, sin envoltorio JSON, para evitar diluir la perdida en boilerplate. La convergencia fue rapida: la perdida de validacion cayo 23,3 veces (de 3,292 a 0,141) en 1.331 segundos, unos 22 minutos, en un M1 Pro de 32 GB.

## Capacidades

- Clasificacion de fallos de transacciones Solana a partir de logs crudos, program IDs y codigos de error hexadecimales.
- Asignacion de una de 14 clases de fallo predefinidas en el dataset de entrenamiento.
- Inferencia local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- Ejecucion rapida: 0,47 segundos por ejemplo en el test sellado.
- Capacidades generales del modelo base Qwen3.5-2B (generacion de texto, comprension de logs) limitadas por el ajuste fino especifico de la tarea.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Diagnostico automatizado de transacciones fallidas en Solana: el adaptador recibe el program ID, el nombre de instruccion, el codigo hexadecimal y un extracto del log, y devuelve la clase de fallo, lo que permite enrutar incidencias a equipos de soporte sin revision manual.
- Monitorizacion de dApps en produccion: integrado en un pipeline que consume logs de fallos en tiempo real, clasifica cada transaccion y genera metricas agregadas por tipo de error para detectar regresiones tras un despliegue.
- Soporte a usuarios de wallets: dado un fallo de transaccion, el modelo identifica la causa probable y permite mostrar al usuario un mensaje accionable en lugar de un codigo hexadecimal crudo.
- Analisis forense de incidentes: clasificacion masiva de lotes historicos de transacciones fallidas para reconstruir la linea temporal de un incidente y aislar el programa o instruccion implicados.
- Herramientas de desarrollo para programadores de Solana: plugin de editor o CLI que, al encontrarse con un fallo, consulta el adaptador localmente para sugerir la categoria del error durante el ciclo de desarrollo.
- Clasificacion en el borde (edge): al ocupar unos 2,3 GB de RAM y ejecutarse en un M1 Pro, permite desplegar el clasificador en portatiles de desarrolladores sin GPU dedicada ni conectividad a la nube.
- Etiquetado asistido de datasets: uso del adaptador para preetiquetar nuevos logs de fallos antes de la revision humana, reduciendo el coste de ampliar el corpus de entrenamiento.

## Benchmarks y rendimiento

Resultados sobre el test sellado de 40 filas estratificadas y 14 clases, con `enable_thinking=False` y sin fuga de las columnas `decoded_error`, `root_cause` ni `recommended_fix`:

| Modelo | Parametros | Test sellado (40) | Latencia por ejemplo | RAM |
|---|---:|---:|---:|---:|
| `mlx-community/Qwen3.5-2B-4bit` (zero-shot) | 2B | 7/40 (17,5 %) | 0,51 s | ~2,1 GB |
| `trymirai/Qwen3.5-9B-M` (zero-shot) | 9B | 15/40 (37,5 %) | 1,77 s | ~6,1 GB |
| `vardek/solwhy-qwen3.5-2b-mlx-lora` (iter 300) | 2B + 4,2M LoRA | 18/40 (45,0 %) | 0,47 s | ~2,3 GB |

El adaptador supera al modelo base en +27,5 puntos porcentuales y al modelo zero-shot de 9B en +7,5 puntos, con una latencia 3,8 veces menor que este ultimo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,3 GB con el modelo base a 4 bits y el adaptador cargado.
- GPU recomendadas: no aplica en el sentido tradicional; el adaptador esta disenado para Apple Silicon mediante MLX.
- Cabe en hardware de consumo: si, verificado en un Apple M1 Pro con 32 GB de RAM.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm generate` con `--adapter-path`); vLLM, llama.cpp, Ollama o TGI no estan soportados de forma nativa para adaptadores MLX.
- Latencia y throughput: 0,47 segundos por ejemplo en el test sellado sobre M1 Pro 32 GB; throughput agregado no disponible.
- Coste de entrenamiento: 1.331 segundos (~22 minutos) en M1 Pro 32 GB, sin gasto en GPU en la nube.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Test sellado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `vardek/solwhy-qwen3.5-2b-mlx-lora` | 2B + 4,2M LoRA | LoRA MLX especializado en fallos Solana | no disponible | 18/40 (45,0 %) | apache-2.0 | Hugging Face |
| `mlx-community/Qwen3.5-2B-4bit` | 2B | Modelo base zero-shot | no disponible | 7/40 (17,5 %) | no disponible | Hugging Face |
| `trymirai/Qwen3.5-9B-M` | 9B | Modelo mayor zero-shot | no disponible | 15/40 (37,5 %) | no disponible | Hugging Face |

La comparativa se limita a los tres modelos evaluados en la model card; no se dispone de datos de otros adaptadores especializados en fallos de Solana.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para clasificar fallos de transacciones Solana en 14 clases; fuera de ese dominio su comportamiento no esta caracterizado.
- El conjunto de test sellado es muy pequeno (40 filas), por lo que las cifras de exactitud tienen alta varianza y deben interpretarse con cautela.
- El modelo base esta cuantizado a 4 bits, lo que puede introducir perdida de calidad respecto al modelo en precision completa.
- No se han publicado datos sobre sesgos, tasas de alucinacion en generacion libre ni comportamiento multilingue.
- La licencia apache-2.0 se hereda del modelo base, pero conviene verificar las condiciones del modelo Qwen3.5-2B original antes de uso comercial.
- El adaptador solo es compatible con el ecosistema MLX; no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI sin conversion.
- El entrenamiento uso una longitud maxima de secuencia de 768 tokens; logs mas largos pueden truncarse y degradar la clasificacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vardek/solwhy-qwen3.5-2b-mlx-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/vardek/solwhy-solana-tx-failures
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-2B-4bit
- Modelo comparativo zero-shot: https://huggingface.co/trymirai/Qwen3.5-9B-M
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
