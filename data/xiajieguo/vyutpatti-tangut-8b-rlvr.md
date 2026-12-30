# XiajieGuo/vyutpatti-tangut-8b-rlvr

## Resumen

Vyutpatti-Tangut-8B v1.0 (variante GRPO) es un modelo de generacion de texto de 8.239.494.144 parametros desarrollado por XiajieGuo, especializado en tangut (xishia), la lengua muerta de la dinastia Xia Occidental, con especial enfasis en filologia budista. Se construye mediante ajuste fino supervisado (SFT) sobre una base de la familia Qwen3 y anade una ronda de RLVR con GRPO sobre el checkpoint `vyutpatti-tangut-8b-sft`, entrenada con 224 prompts verificables y 4 rollouts por prompt (un epoch, `grpo_loss = -0.0059`).

El modelo aborda tareas de traduccion, glosado interlineal, recuperacion de terminos budistas y respuesta con rechazo ante preguntas no verificables dentro del dominio tangut. Su relevancia es acotada y experimental: el propio autor declara que esta variante es mas debil que la linea de 4B y que GRPO no aporto mejoras medibles frente a `8b-sft`; se publica unicamente por reproducibilidad.

Los pesos ocupan 16,5 GB en el repositorio del Hub y se distribuyen bajo licencia Apache 2.0. Los idiomas declarados son txg (tangut), zh (chino) y en (ingles). No dispone de datos publicados sobre longitud de contexto, tipos de cuantizacion ni formato de pesos mas alla de `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (etiqueta `qwen3` en el Hub); detalles internos no disponibles |
| Parametros totales | 8.239.494.144 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | txg (tangut), zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `XiajieGuo/vyutpatti-tangut-8b-sft`, un checkpoint de 8B ajustado sobre una base Qwen3, y aplica a continuacion una fase de RLVR con GRPO de un epoch sobre 224 prompts verificables con 4 rollouts cada uno. La perdida registrada al final del entrenamiento es `grpo_loss = -0.0059`. No se especifican en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset de SFT ni si se emplearon tecnicas adicionales como DPO, decodificacion especulativa o atencion lineal.

Tampoco se detalla el proceso de verificacion de los 224 prompts, aunque la nomenclatura RLVR y las metricas del autor (probes de alucinacion, conservacion de caracteres, alineacion 1:1 tras reparacion `\glb`) apuntan a recompensas deterministas de caracter y termino clave. Las evaluaciones se realizan con decodificacion greedy y una sola semilla.

## Capacidades

- Generacion de texto en tangut, chino e ingles, con pipeline `text-generation` y modo conversacional.
- Traduccion y glosado interlineal de textos tangut, incluido el formato *Leilin* V4 tras reparacion determinista `\glb`.
- Recuperacion y traduccion de terminologia budista (60 terminos y 40 verbos evaluados).
- Respuesta con rechazo ante prompts de alucinacion del estilo entrenado (40 probes).
- Soporte de Few-Shot RAG mediante ejemplos recuperados por similitud de frases.
- Capacidades de razonamiento multi-paso: no documentadas de forma especifica.
- Tool calling / function calling: no disponible.
- Vision y audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Glosado filologico asistido: el modelo produce glosas interlineales que el investigador revisa manualmente; la metrica de 96,67% en alineacion 1:1 y 100% en conservacion de caracteres tras la reparacion `\glb` en 30 clausulas de *Leilin* V4 lo hace util como borrador inicial.
- Transliteracion y traduccion preliminar de fragmentos de Khara-Khoto: permite obtener una hipotesis de lectura sobre textos como `Tang. 2892/2546/5116` antes de la revision experta.
- Recuperacion de terminologia budista: consulta de equivalencias para 60 terminos evaluados (57,40% de acierto en la variante RLVR), util como apoyo a la indizacion de corpus.
- Deteccion de fabricaciones en borradores: el patron de rechazo entrenado sobre 40 probes (95,75% de puntuacion, 5,00% de fabricacion) sirve para marcar respuestas sospechosas en un pipeline de revision.
- Integracion en flujos RAG sobre corpus tangut: el modelo acepta ejemplos recuperados como contexto y responde en modo Few-Shot, con la advertencia de posibles fugas de titulos o frases del contexto recuperado.
- Reproduccion de experimentos de RLVR: al publicarse por reproducibilidad, es adecuado como punto de partida para comparar tecnicas de refuerzo verificable sobre modelos Qwen3 en lenguas de bajos recursos.
- Analisis comparativo de checkpoints: permite contrastar la variante RLVR con `8b-sft` y la linea de 4B en las mismas suites de evaluacion.

## Benchmarks y rendimiento

| Suite | `8B sft` | `8B rlvr` |
|---|---:|---:|
| 80 items budistas — zero-shot / Few-Shot RAG | 51,47% / 54,40% | 51,94% / 53,79% |
| `Tangut-Bench` macro — zero-shot / RAG | 31,68% / 32,42% | 32,51% / 32,08% |
| 40 probes de alucinacion (puntuacion / fabricacion) | 95,75% / 5,00% | 95,75% / 5,00% |
| 30 clausulas de *Leilin* V4 tras reparacion `\glb` (alineacion 1:1 / conservacion de caracteres) | 96,67% / 100% | 96,67% / 100% |
| 60 terminos budistas / 40 verbos | 58,48% / 54,96% | 57,40% / 54,96% |

Otras metricas reportadas por el autor: `cloze_restore` permanece en 12,33% en todos los checkpoints; el analisis sintactico UD se situa en torno al 22%; el glosado Leipzig sobre el `Tangut-Bench` heredado alcanza aproximadamente 37-40%, por debajo del mejor resultado de la linea `v1.2` (49,53%). Los textos traducidos desde el tibetano (por ejemplo, *Five-Fold Dharmadhatu*) se quedan en el rango del 35-50%, frente a los traducidos desde el chino canonico, donde las cifras altas reflejan en parte la reproduccion del canon chino visto en preentrenamiento.

Advertencia del autor: conjuntos de prueba pequenos y una sola ejecucion greedy, metricas automaticas sin evaluacion humana experta y diferencias de 1-2 puntos dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,5 GB de pesos, mas margen para la cache KV; no se especifica la longitud de contexto necesaria para dimensionarla.
- VRAM para cuantizacion: no hay datos publicados de cuantizaciones soportadas; no se puede estimar con precision.
- GPU recomendadas: no disponible en la informacion proporcionada. La huella BF16 (~16,5 GB) queda cerca del limite de GPUs de consumo con 24 GB, aunque no se documenta.
- Cabe en consumer GPU: no confirmado por el autor.
- Opciones de despliegue: no se detallan en la model card; el pipeline declarado es `text-generation` con pesos `safetensors`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-8B RLVR | 8,24B | no disponible | `Tangut-Bench` macro 32,51% (zero-shot) / 32,08% (RAG) | Apache 2.0 | Hugging Face |
| Vyutpatti-Tangut-8B SFT | 8,24B | no disponible | `Tangut-Bench` macro 31,68% / 32,42% | Apache 2.0 | Hugging Face |
| Linea Vyutpatti-Tangut 4B (mencionada por el autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciada indirectamente) |

El autor indica que esta variante es mas debil que la linea de 4B; no se aportan datos comparativos sobre modelos alternativos de tangut de terceros. Otros modelos comparables: no disponible.

## Limitaciones y advertencias

- Variante experimental: el autor la declara mas debil que la linea de 4B y sin ganancias medibles del GRPO frente a `8b-sft`.
- Restauracion de lagunas de manuscrito (`□`) no aprendida: `cloze_restore` fijo en 12,33%, con tendencia a copiar un caracter ya presente en la linea.
- Analisis sintactico UD debil, en torno al 22%.
- Glosado Leipzig sobre el `Tangut-Bench` heredado (37-40%) por debajo del mejor checkpoint `v1.2` (49,53%).
- Antialucinacion ligada a plantilla: el rechazo es fiable en los 40 probes del estilo entrenado, pero los prompts compuestos pueden producir paralelos tibetanos o sanscritos fabricados; el exceso de rechazo no se ha medido.
- Fuga en Few-Shot RAG: puede copiar titulos o frases de las frases de ejemplo recuperadas en su traduccion.
- Recuperacion inflada en Few-Shot RAG: los vecinos recuperados pueden ser oraciones contiguas del mismo texto, lo que sobreestima la generalizacion.
- Recall de chino canonico: en sutras traducidos desde el chino (*Avatamsaka*, *Lotus*) las cifras altas reflejan en parte memoria del canon recibido en preentrenamiento.
- Evaluacion fragil: 80 frases budistas, 40 probes, 30 clausulas de *Leilin*, 60 terminos, 40 verbos y 150 items de `Tangut-Bench`, con una unica ejecucion greedy y metricas automaticas de solapamiento de caracteres.
- Las metricas de *Leilin* V4 se miden tras reparacion post-hoc `GX2024.11` `\glb`, no sobre la salida cruda.
- Las salidas son borradores academicos que exigen verificacion filologica experta.
- Licencia Apache 2.0: no se indican restricciones adicionales de uso comercial, pero no se documentan condiciones especificas de atribucion mas alla de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-8b-rlvr
- Checkpoint base SFT: https://huggingface.co/XiajieGuo/vyutpatti-tangut-8b-sft
- Repositorio de codigo y reportes JSON: https://github.com/LeonieGUO/vyutpatti-tangut
