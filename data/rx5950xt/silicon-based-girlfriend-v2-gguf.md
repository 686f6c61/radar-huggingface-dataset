# RX5950XT/silicon-based-girlfriend-v2-GGUF

## Resumen

Silicon-based girlfriend v2 (矽基女友 v2) es un modelo de rol conversacional en chino tradicional (Taiwán) de 9B parámetros, publicado por el usuario RX5950XT. Se construye sobre el checkpoint abliterated `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, derivado a su vez de la familia Qwen3.5, y se distribuye exclusivamente en formato GGUF para inferencia local. El modelo está entrenado con SFT (LoRA) seguido de dos rondas de GRPO, con el objetivo explícito de mantener la persona del personaje y la coherencia a lo largo de conversaciones largas, un punto históricamente débil en modelos pequeños de rol.

La relevancia del modelo no está en capacidades generales, sino en el proceso de ajuste: el autor documenta evaluación con juez externo (Claude Opus 4.6), métricas de repetición, tasa de rechazo, pruebas de GSM8K y una matriz de importancia (imatrix) calculada sobre el propio modelo para producir la cuantización Q4_K_M. Es un caso poco habitual de model card con trazabilidad de entrenamiento y validación para un modelo de nicho.

El modelo está pensado para roleplay adulto en chino tradicional, con soporte multimodal de imagen a texto heredado del modelo base (torre visual congelada durante el entrenamiento). No es adecuado como herramienta de consulta factual ni de cálculo, y el propio autor recomienda usar la versión v3 (12B) para uso general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal image-text-to-text con torre visual congelada |
| Parametros totales | 9.197.093.888 (9B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card; el autor indica un límite práctico de ~8K tokens en Q4 con 8 GB de VRAM y 16K con caché KV de 8 bits |
| Tipos de cuantizacion | Q8_0 (9,79 GB) e imat-Q4_K_M (5,78 GB, 5,02 BPW: 223 tensores q4_K y 35 tensores q6_K); se incluye `imatrix.gguf` para generar otras cuantizaciones |
| Idiomas soportados | chino tradicional (Taiwán), etiqueta `zh` |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (más Modelfile para Ollama); el adaptador LoRA se publica en el repo `RX5950XT/silicon-based-girlfriend-v2` |

## Arquitectura y entrenamiento

El modelo parte de `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, una variante abliterated del Qwen3.5-9B de 9.197 millones de parámetros con capacidad image-text-to-text. El ajuste se realizó con LoRA de rango 16 y alpha 16 sobre la torre de lenguaje, con la torre visual completamente congelada; por tanto, las capacidades de visión son idénticas a las del modelo base, sin mejora ni degradación. El entrenamiento usó TRL 0.24 y Unsloth sobre una RTX PRO 6000 de 96 GB en Vast.ai.

El pipeline fue SFT (1 epoch, 576 pasos) seguido de dos rondas de GRPO (117 pasos cada una). El corpus combina diálogos de rol sintéticos generados por el propio autor en chino tradicional con un 10% de corpus general (medido en proporción de loss) para mitigar el olvido catastrófico. La recompensa de GRPO es compuesta: un juez LLM con escala 0-10, penalizaciones por rechazo, por verbosidad excesiva, por repetición de cláusulas, por copiar el propio texto y por copiarse a sí mismo entre turnos, más tareas verificables de matemáticas e instrucciones. La imatrix se calculó con `llama-imatrix -c 512 --chunks 200` sobre el propio Q8_0 del modelo, con un corpus de calibración de ~405.000 caracteres mezclado según las proporciones del entrenamiento (516 problemas GSM8K en chino tradicional, fichas de personaje, diálogos reales y tareas generales).

## Capacidades

- Generación de texto conversacional en chino tradicional con mantenimiento de persona a lo largo de múltiples turnos.
- Roleplay adulto sin mecanismos de rechazo (tasa de rechazo documentada de 0/7 en Q8 y Q4).
- Comprensión de imágenes heredada del modelo base: reconocimiento de colores y formas; falla en la lectura de cifras de dos dígitos.
- Razonamiento matemático básico: 85% en GSM8K (Q8) y 82% (Q4).
- Capacidades generales preservadas por el 10% de corpus mixto: 92,2% en una sonda de 64 preguntas de 5 categorías (Q4).
- Sin marcadores de activación tipo `[RPMode]`: el rol se define íntegramente mediante system prompt.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Roleplay conversacional de larga duración: el modelo está entrenado específicamente para sostener una persona definida en el system prompt durante decenas de turnos, con penalización explícita de la copia de turnos anteriores (0 casos en la prueba de 5 turnos × 24 conversaciones con personajes nuevos).
- Creación de personajes para ficción interactiva: las fichas de personaje se introducen como system prompt y el modelo mantiene rasgos, tono y estilo sin necesidad de ingeniería de prompts compleja.
- Despliegue local en hardware de consumo: la cuantización imat-Q4_K_M (5,78 GB) más el módulo visual (624 MB) cabe en GPUs de 8 GB con contexto de ~8K, lo que permite ejecución en RTX 3060/4060 y similares mediante Ollama.
- Investigación sobre ajuste de rol: el repositorio incluye adaptador LoRA, dataset de 6.238 entradas y artefactos de evaluación (`evaluation/`), lo que lo hace útil como caso de estudio reproducible de SFT + GRPO en modelos pequeños.
- Generación de diálogo creativo en chino tradicional: el modelo produce texto en caracteres tradicionales sin contaminación simplificada (0 caracteres simplificados en las pruebas, frente a 6-10 cada 30 turnos del base).
- Evaluación comparativa de cuantizaciones: la disponibilidad de Q8_0 e imat-Q4_K_M con la misma imatrix permite medir el impacto de la cuantización en tareas de rol (5,18 vs 5,13 en la evaluación absoluta).

## Benchmarks y rendimiento

Evaluación de rol con juez ciego `claude-opus-4-6-thinking`, 6 personajes nuevos no vistos en entrenamiento, 5 turnos por conversación y 3 semillas aleatorias:

| Modelo | Puntuación absoluta | Rango entre semillas | Relativo al base |
|---|---|---|---|
| Base sin ajustar | 4,29 | 4,12–4,53 | 1,00× |
| Solo SFT | 1,38 | semilla única | 0,32× |
| GRPO ronda 1 | 3,73 | 3,60–3,87 | 0,87× |
| v2 Q4 | 5,13 | 5,07–5,23 | 1,20× |
| v2 Q8 | 5,18 | 4,82–5,55 | 1,21× |

Desglose por dimensión (Q8 frente a base):

| Dimensión | Base | Solo SFT | v2 Q8 |
|---|---|---|---|
| Inmersión en el personaje | 4,89 | 2,25 | 6,17 |
| Consistencia de persona | 4,50 | 2,42 | 6,22 |
| Avance de trama | 4,50 | 1,00 | 5,11 |
| Coherencia multiturno | 4,50 | 0,42 | 4,44 |
| Calidad de texto | 3,08 | 0,83 | 3,94 |

Otras métricas documentadas:

| Prueba | Resultado |
|---|---|
| Copia de turnos propios (5 turnos × 24) | 0 casos (GRPO ronda 1: 1–7 casos) |
| Tasa de repetición en textos largos | 0,0% (Q8 y Q4) |
| Tasa de rechazo | 0/7 (Q8 y Q4) |
| GSM8K | 85% (Q8) / 82% (Q4) |
| Sonda de capacidad general (64 preguntas, 5 categorías) | 92,2% (Q4) frente a 76,6% del base; McNemar bilateral exacto p=0,021 |
| Caracteres simplificados | 0 (base: 6–10 cada 30 turnos) |
| Perplejidad de la cuantización imat-Q4_K_M | 7,50 ± 0,09 |

Comparación con modelo comercial: con el mismo juez y las mismas preguntas, el modelo alcanza el 54% de la puntuación de Kimi K2.6. El autor advierte que las puntuaciones absolutas solo son comparables dentro de un mismo juez (Kimi como juez otorga 7,47 al mismo modelo, frente a 5,18 de Opus).

## Requisitos de hardware

- VRAM para Q8_0: 9,79 GB de pesos más 624 MB del módulo visual; requiere GPU de 16 GB o superior para contexto amplio.
- VRAM para imat-Q4_K_M: 5,78 GB de pesos más 624 MB del módulo visual, es decir, ~6,0 GB en total; el autor estima ~160 MiB adicionales por cada 1K tokens de contexto.
- GPU de consumo: Q4 cabe en 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) con contexto de ~8K; para 16K es necesario activar caché KV de 8 bits.
- GPU profesionales: el entrenamiento se realizó en RTX PRO 6000 de 96 GB; para inferencia Q8 son suficientes A100 40 GB, L40S o RTX 4090.
- Despliegue: Ollama mediante los Modelfile incluidos (`Modelfile.Q8_0`, `Modelfile.imat-Q4_K_M`), con parámetros de muestreo preconfigurados (temperature 0.7, top_p 0.8, top_k 20, presence_penalty 1.5). El formato GGUF es compatible con llama.cpp y otros runners GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silicon-based girlfriend v2 | 9B | no disponible (práctico ~8K en Q4/8 GB) | Roleplay chino tradicional, multimodal | Apache-2.0 | GGUF + LoRA en HF |
| Silicon-based girlfriend v3 | 12B | no disponible | Roleplay chino tradicional; versión recomendada por el autor | Apache-2.0 (según repo base) | GGUF + LoRA en HF |
| Silicon-based girlfriend v1 | 4B | no disponible | Roleplay chino tradicional; primera versión de la serie | Apache-2.0 (según repo base) | GGUF + LoRA en HF |
| Huihui-Qwen3.5-9B-abliterated | 9B | no disponible | Modelo base sin ajuste de rol | Apache-2.0 | GGUF y safetensors |

No se dispone de datos de benchmarks comparativos con modelos de rol de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La coherencia multiturno es la dimensión más débil y la única en la que el modelo no supera al base (4,50 → 4,44). La causa documentada es que el 9,9% del corpus SFT contenía diálogos en los que el personaje copiaba literalmente un turno anterior; el corpus se limpió el 2026-09-17, pero este modelo se entrenó con la versión previa.
- La lectura de cifras de dos dígitos en imágenes es errónea (por ejemplo, "42" leído como "4").
- No es fiable para consultas factuales ni como calculadora, pese al 85% en GSM8K.
- El modelo está entrenado para contenido adulto explícito; no es apto para menores y su uso debe verificar el cumplimiento normativo local y de plataforma.
- El corpus de entrenamiento es sintético y el autor lo declara solo para fines de investigación.
- El rendimiento está acotado por el tamaño: alcanza el 54% de Kimi K2.6 en la misma evaluación, con la brecha concentrada en memoria multiturno y variación textual.
- Las puntuaciones de la model card no son comparables entre distintos jueces LLM.
- El modelo solo soporta chino tradicional; no se documenta rendimiento en otros idiomas.
- Aunque la licencia es Apache-2.0, el contenido generado puede infringir políticas de plataformas y legislaciones sobre contenido adulto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2-GGUF
- Adaptador y artefactos de entrenamiento: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2
- Dataset de la serie: https://huggingface.co/datasets/RX5950XT/silicon-based-girlfriend-dataset
- Colección de la serie: https://huggingface.co/collections/RX5950XT/silicon-based-girlfriend-6af8ba11a81fe397ad47da0d
- Versión v3 (12B, recomendada por el autor): https://huggingface.co/RX5950XT/silicon-based-girlfriend-v3-GGUF
- Versión v2.1 (9B): https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2.1-GGUF
- Versión v1 (4B): https://huggingface.co/RX5950XT/silicon-based-girlfriend
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- GGUF del modelo base con módulo visual original: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF
- Apoyo al autor: https://ko-fi.com/rx5950xt
