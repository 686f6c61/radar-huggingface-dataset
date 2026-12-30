# tjarvis91/vfaix-vpa-options-trader

## Resumen
VFAi-X VPA / Franken-B es un checkpoint de investigacion archivado, derivado de Qwen/Qwen3.5-9B y fusionado con tjarvis91/vfai-x-3.5-9b-options. Lo publica Thomas D. Jarvis (JE Horizon LLC) bajo el identificador tjarvis91/vfaix-vpa-options-trader y corresponde a experimentos de mayo de 2026 sobre clasificacion de contexto de mercado y graficos financieros. El pipeline declarado es image-text-to-text, lo que lo situa como modelo de vision-lenguaje orientado a clasificacion de etiquetas (BUY, SELL, HOLD, NO_TRADE y etiquetas de regimen) mas que a generacion abierta.

El modelo tiene 9.409.813.744 parametros y una ventana de contexto que no se especifica en la informacion disponible. Su interes actual es documental y de auditoria: el propio autor lo marca como "frozen" tras comprobar, con cadenas historicas reales y sin precios sinteticos Black-Scholes, que no demuestra una ventaja estadisticamente fiable en trading. Las etiquetas de salida son tokens de clasificacion experimentales y nunca una senal de trading validada.

La relevancia practica es limitada para produccion: se trata de un merged de pesos de terceros con licencia Apache-2.0, requiere una build de `transformers` compatible con `Qwen3_5ForConditionalGeneration` y su tarjeta advierte de que no se ejecuto inferencia en la actualizacion de diciembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje derivada de Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`, pipeline image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fragmentados en shards) |

## Arquitectura y entrenamiento
El checkpoint es una fusion (relacion `merge`) de Qwen/Qwen3.5-9B con tjarvis91/vfai-x-3.5-9b-options, con arquitectura de vision-lenguaje de la familia Qwen3.5 en la que se define la clase `Qwen3_5ForConditionalGeneration`. La tarjeta no detalla numero de capas, dimensiones, mecanismo de atencion ni composicion del dataset, y no aporta datos sobre tokens de entrenamiento, RLHF o DPO.

El autor indica que los pesos provienen de experimentos de mayo de 2026 sobre graficos y contexto de mercado, con artefactos de auditoria archivados junto al modelo (`franken_manifest.json`, `ADAPTER_MATRIX_TOURNAMENT_20260522.md`, `CODEX_V58_REGRESSION_AUDIT_20260522.md`, `FRANKENB_ALL_REPORTS_SHIP_AUDIT_20260522.md`). La validacion declarada se hizo sobre cadenas de opciones historicas reales, no sobre precios sinteticos de Black-Scholes, y el resultado fue la ausencia de ventaja estadisticamente fiable.

## Capacidades
- Clasificacion de contexto de mercado a partir de imagenes de graficos e texto asociado (image-text-to-text).
- Generacion de etiquetas discretas de clasificacion: `BUY`, `SELL`, `HOLD`, `NO_TRADE` y etiquetas de regimen VPA.
- Conversacion en ingles (tag `conversational`), con entrada de imagen y texto.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: checkpoint de investigacion archivado; las etiquetas son clasificacion experimental, no senales.

## Casos de uso
- Auditoria y reproduccion de investigacion: cargar el checkpoint con `transformers` (clase `Qwen3_5ForConditionalGeneration`) para reproducir los experimentos de clasificacion de contexto de mercado de mayo de 2026 junto a los artefactos de auditoria archivados.
- Analisis comparativo de fusiones de pesos: usarlo como caso de estudio de merge entre un modelo base de 9.4B y adaptadores/derivados sobre tareas financieras, comparando etiquetas frente al Qwen3.5-9B original.
- Prototipado de clasificacion visual de graficos: alimentar capturas de velas o paneles de indicadores y obtener etiquetas de regimen para construir datasets etiquetados de investigacion, sin uso de ejecucion de ordenes.
- Docencia y divulgacion sobre limites de la IA financiera: el propio autor documenta que la clasificacion no equivale a senal, por lo que sirve como ejemplo de evaluacion rigurosa y de fijacion de criterios previos ("trading readiness bar").
- Evaluacion de requisitos de despliegue: medir coste de VRAM y latencia de un modelo de 9.4B multimodal en infraestructura propia para dimensionar despliegues futuros de modelos de vision-lenguaje.
- Extraccion de etiquetas estructuradas en pipelines internos de analisis: procesar lotes de graficos e informacion de mercado para generar metadatos etiquetados que alimenten estudios retrospectivos, siempre con revision humana.
- Referencia de gobernanza de artefactos: usar los manifiestos y audits de auditoria incluidos como plantilla de trazabilidad para proyectos de modelos experimentales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion para cuantizaciones concretas; por tamano de pesos (9.409.813.744 parametros) se puede estimar que en FP16 ronda los 18-19 GB solo de pesos, sin contar cache KV ni el modulo de vision, pero es una estimacion, no un dato publicado.
- GPU recomendadas: no disponible en la informacion.
- Plausibilidad en GPU de consumo: no disponible en la informacion (el repositorio ocupa 52.3 GB, lo que sugiere multiples formatos y shards, no un unico checkpoint FP16).
- Opciones de despliegue: `transformers` con una build que soporte `Qwen3_5ForConditionalGeneration` (`qwen3_5`); no se menciona conversion a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible; la tarjeta declara explicitamente que la inferencia no se volvio a ejecutar en la actualizacion de diciembre de 2026.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tjarvis91/vfaix-vpa-options-trader | 9.409.813.744 | no disponible | Vision-lenguaje, clasificacion de contexto de mercado (archivado) | apache-2.0 | Hugging Face, 168 descargas, 4 likes |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Modelo base de la familia Qwen3.5 | no disponible en la informacion | Hugging Face (modelo base) |
| tjarvis91/vfai-x-3.5-9b-options | no disponible | no disponible | Derivado financiero usado como base del merge | no disponible en la informacion | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre el checkpoint y sus bases, ni de referencias adicionales en la informacion proporcionada.

## Limitaciones y advertencias
- Checkpoint archivado y congelado ("frozen"): el autor detiene explicitamente el desarrollo de trading autonomo y asistido por IA hasta cumplir todas las puertas de su "trading readiness bar".
- Las etiquetas (`BUY`, `SELL`, `HOLD`, `NO_TRADE`, regimen VPA) son tokens de clasificacion experimental; no constituyen senal validada, retorno esperado positivo ni autorizacion para operar.
- La verificacion con cadenas de opciones historicas reales no encontro ventaja estadisticamente fiable; no se deben usar precios sinteticos Black-Scholes para validar resultados.
- Los nombres de fichero de mayo de 2026 con palabras como "SHIP" o "PRODUCTION" corresponden a hitos internos de fusion, no a calificacion operativa.
- El idioma declarado es unicamente ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no se evalua con benchmarks publicados en la informacion; el modelo se publica sin cifras de rendimiento.
- Licencia Apache-2.0 segun metadatos del repositorio, con obligacion de conservar los avisos de Qwen aguas arriba.
- Requiere una version de `transformers` que soporte `qwen3_5`; no se garantiza compatibilidad con versiones anteriores.
- Riesgo de sesgo y calidad de datos de entrenamiento: no se describe composicion de dataset ni proceso de alineacion.
- La aplicacion Qovaryx 3.1.22.0 (ETF rebalancer determinista, sin IA) es independiente de estos pesos y no debe confundirse con el modelo.

## Enlaces
- Hugging Face: https://huggingface.co/tjarvis91/vfaix-vpa-options-trader
- Revision archivada: https://huggingface.co/tjarvis91/vfaix-vpa-options-trader/tree/9ed23d365cb4ffe343351960cb9bfc9b8a66ea58
- Trading readiness bar: https://jehorizon.com/research/trading-readiness-bar/
- Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodologia Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Estado y registro de autoridad: https://jehorizon.com/status/
- Investigacion JE Horizon: https://jehorizon.com/research/
- Repositorio GitHub de resumenes y citas: https://github.com/jarvist0254/research
- Coleccion de Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Informacion de empresa: https://jehorizon.com/llms.txt
- Discord comunitario: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
- Pool Forge (multi-GPU VRAM pooling): https://jehorizon.com/poolforge/
- Perfil del autor: https://jehorizon.com
