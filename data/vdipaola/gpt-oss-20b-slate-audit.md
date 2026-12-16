# VDiPaola/gpt-oss-20b-slate-audit

## Resumen

`gpt-oss-20b-slate-audit` es un ajuste fino (fine-tuning) de `unsloth/gpt-oss-20b-BF16` desarrollado por VDiPaola para la competición White Circle Halo, en la categoría `ft-gpt-oss`. El modelo resuelve una tarea muy concreta de auditoría de políticas: dado un conjunto de decisiones pasadas, candidatos, límites de capacidad, compromisos adquiridos y opciones de política, infiere cómo interpreta cada equipo una definición ambigua y predice qué candidatos seleccionará la institución.

El ajuste se realizó con la herramienta Halo 1.3.0 aplicando LoRA (rango 64, alpha 128) sobre las proyecciones de atención y de expertos, con los adaptadores fusionados en los pesos al guardar. El modelo devuelve un único objeto JSON en el canal final tras razonar en el canal de análisis de Harmony, lo que permite integrarlo en pipelines de auditoría automatizada con salida estructurada.

Es relevante porque demuestra un caso de uso de ajuste fino muy específico sobre un modelo abierto de 20B parámetros: mejora la puntuación media de 0,6088 a 0,9050 en un conjunto de evaluación sintético de casos museísticos, y reduce la longitud media de respuesta de 10.045 a 2.657 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base gpt-oss-20b) |
| Parametros totales | No disponible (el recuento del repo es 43,6 GB en BF16; el número exacto de parámetros no se indica en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | 12.288 tokens durante el entrenamiento; 16.384 tokens de límite en la evaluación |
| Tipos de cuantizacion | No disponible (pesos en BF16; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16` y se ajusta mediante LoRA con rango 64 y alpha 128 aplicado a las proyecciones de atención y de expertos, fusionando los adaptadores en los pesos finales. El entrenamiento empleó 9.408 casos sintéticos de museo de un total de 9.600 (se reservaron 192 para seguimiento de la pérdida), excluyendo los dominios de procurement, grants y el término museístico "verified provenance". La receta usó una época, 257 pasos, tasa de aprendizaje 0,0001 y secuencias de hasta 12.288 tokens, completándose en 497,2 segundos sobre ocho GPU B200 en Modal.

El modelo emplea el formato de canales Harmony: razona en el canal de análisis y emite un único objeto JSON en el canal final. La salida incluye las definiciones y aprobaciones de cada equipo, qué candidatos encajan con el propósito del consejo, quién resulta seleccionado, si el resultado cumple las expectativas o incumple compromisos, y una propuesta de enmienda o `null` si ninguna funciona.

## Capacidades

- Generación de texto con razonamiento estructurado en el canal de análisis de Harmony.
- Salida en JSON estricto en el canal final, apta para consumo programático.
- Inferencia de interpretaciones de política a partir de decisiones históricas.
- Predicción de selección de candidatos bajo restricciones de capacidad y compromisos.
- Detección de incumplimiento de compromisos y propuesta de enmiendas.
- Capacidad de devolver `null` cuando no existe una enmienda viable.
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de pensamiento explícito más allá del canal de análisis de Harmony.

## Casos de uso

- Auditoría de políticas internas en instituciones culturales: el modelo recibe decisiones pasadas y definiciones candidatas, y devuelve qué interpretación aplica cada equipo y qué candidatos se seleccionarían, lo que permite revisar coherencia antes de una deliberación real.
- Verificación de compromisos institucionales: dado un historial de compromisos y una nueva selección propuesta, el modelo señala si el resultado los incumple y sugiere una enmienda o `null`, útil como control previo en comités de gobierno.
- Generación de expedientes estructurados: la salida JSON permite alimentar sistemas de registro documental con definiciones, aprobaciones y selección final sin post-procesado manual.
- Simulación de escenarios de capacidad: con límites de plazas y listas de candidatos, el modelo predice selecciones y permite comparar escenarios alternativos antes de fijar una política.
- Análisis de ambigüedad terminológica: el modelo infiere cómo distintos equipos interpretan un término (por ejemplo, "artista emergente") a partir de decisiones previas, útil para detectar definiciones divergentes en documentación normativa.
- Evaluación de propuestas de enmienda: el modelo propone una enmienda o devuelve `null`, lo que sirve como borrador inicial para revisión humana en procesos de actualización de políticas.
- Integración en pipelines de revisión automatizada: al emitir JSON con campos fijos, puede conectarse a un sistema de alertas que marque selecciones que rompen compromisos.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres semillas, 100 casos por split, temperatura 0,2, top-p 0,95, límite de 16.384 tokens, puntuación de 0 a 1):

| Split | Base | Este modelo |
|---|---|---|
| Museo, términos familiares | 0,6482 | 0,9870 |
| Museo, término no visto | 0,5468 | 0,8574 |
| Procurement y grants | 0,6314 | 0,8706 |
| Media | 0,6088 | 0,9050 |

El modelo base alcanzó el límite de tokens antes de dar una respuesta puntuable en 230 de 900 respuestas; el ajustado completó las 900. La longitud media de finalización bajó de 10.045 a 2.657 tokens. En los 670 pares donde el base terminó, las puntuaciones fueron 0,8178 y 0,9103. En 300 casos nuevos evaluados tras la selección del modelo, el base obtuvo 0,6188 y este modelo 0,8893.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 43,6 GB en BF16, lo que sugiere que la inferencia en BF16 requiere del orden de 40-48 GB de VRAM, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: el autor reporta ejecución en una B200 visible para reproducir los resultados; el entrenamiento se hizo en ocho B200.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo ni cuantizaciones que la habiliten.
- Opciones de despliegue: vLLM (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.1`), transformers con el loader de Halo; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento completó 257 pasos en 497,2 segundos sobre ocho B200, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-slate-audit | No disponible (base 20B) | 16.384 tokens en evaluación | 0,9050 de media | Apache 2.0 | Hugging Face |
| unsloth/gpt-oss-20b-BF16 (base) | No disponible (base 20B) | 16.384 tokens en evaluación | 0,6088 de media | Apache 2.0 | Hugging Face |
| Otros modelos de auditoría de políticas | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente a su modelo base, con una mejora de 0,2962 puntos en la media. No se han publicado comparaciones con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El autor señala que leyó respuestas truncadas del tercer run antes de cambiar los datos de entrenamiento, lo que introduce un posible sesgo en la selección del modelo.
- El modelo devolvió `null` en 88 de 900 respuestas aunque todos los casos principales tenían solución.
- Solo se ha probado con casos sintéticos; documentos de política reales, seguimiento general de instrucciones, conocimiento, matemáticas y uso de herramientas quedan sin evaluar.
- El propio autor advierte que es un modelo de investigación y no puede sustituir la revisión legal o de gobernanza.
- El idioma soportado es únicamente inglés.
- El entrenamiento excluyó los dominios de procurement, grants y el término "verified provenance", por lo que su rendimiento en esos ámbitos puede degradarse.
- No se documentan sesgos conocidos más allá de los derivados de los datos sintéticos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción en dominios legales o de gobernanza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VDiPaola/gpt-oss-20b-slate-audit
- Dataset de entrenamiento: https://huggingface.co/datasets/VDiPaola/slate-audit-sft
- Dataset de evaluación: https://huggingface.co/datasets/VDiPaola/slate-audit-eval
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Repositorio Halo: https://github.com/whitecircle/halo
- Repositorio de trabajo: https://github.com/VJDiPaola/halo/tree/work
- Receta de entrenamiento: https://github.com/VJDiPaola/halo/blob/work/slate_audit/configs/gptoss_20b_sft.yaml
- Log de entrenamiento: https://github.com/VJDiPaola/halo/blob/work/runs/sft_v4_dev/v4-T-train.log
- Writeup del proyecto: https://slate-audit-halo.lovable.app
