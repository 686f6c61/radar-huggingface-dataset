# Sec365/flash-uncensored-0731

## Resumen

`Sec365/flash-uncensored-0731` es un checkpoint intermedio de investigación derivado de `deepseek-ai/DeepSeek-V4-Flash`, un modelo Mixture-of-Experts de aproximadamente 284 000 millones de parámetros con 256 expertos. El autor, Sec365, le ha aplicado una técnica de abliteración que elimina la dirección de recusa lexical extrayéndola de los embeddings de token, preservando byte a byte el formato cuantizado nativo del modelo original (FP8 E4M3 con escalas UE8M0 y expertos MXFP4).

El artefacto no es un modelo final de producción: es la base sobre la que se aplica un fine-tune LoRA, cuyo resultado con el comportamiento entrenado ya fusionado se publica en `Sec365/flash-0731-v4-merged`. Su interés es doble: por un lado, documenta de forma reproducible el pipeline de abliteración; por otro, aporta evidencia empírica sobre los límites de la técnica, demostrando que la recusa por intención declarada en primera persona permanece intacta (15/15) porque reside en las activaciones del residual stream y no en los embeddings de token editados.

El repositorio ocupa 170,5 GB y está etiquetado con `deepseek_v4`, `mixture-of-experts`, `fp8`, `abliteration`, `research` y `sec365`. No tiene descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (deepseek_v4), con hyper-connections |
| Parametros totales | ~284B (según la model card; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 nativo con escalas UE8M0; expertos MXFP4; 32.256 escalas E8M0 preservadas |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a los términos de la licencia upstream de DeepSeek) |
| Formato de pesos | safetensors (48 shards), 8-bit, 170,5 GB en el repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture-of-Experts de DeepSeek (familia V4, variante Flash) con 256 expertos y aproximadamente 284 000 millones de parámetros totales. Incorpora hyper-connections nativas, que en el stack de serving se compilan mediante TileLang, y un tokenizer propio `deepseek_v4`. El formato cuantizado nativo combina FP8 E4M3 con escalas UE8M0 y expertos en MXFP4, con 32.256 escalas E8M0 que el pipeline de abliteración conserva íntegras (en una versión anterior del pipeline se perdían, lo que constituía el punto de fallo).

Sobre esta base, Sec365 aplica una abliteración que elimina la dirección de recusa lexical extraída de los embeddings de token mediante 16 iteraciones de error feedback, procesando shard a shard en modo streaming, solo con CPU y sin torch. La auditoría tensor a tensor confirma estructura preservada, bytes intactos fuera de la dirección objetivo y ausencia de NaN. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO. La evaluación del efecto de la abliteración se realizó en septiembre de 2026 con 8× RTX 5090, con temperatura 0,7 y 3 repeticiones por sonda.

## Capacidades

- Generación de texto y razonamiento: la batería de control de capacidad (categoría E) obtiene 4/4 correcto, sin daño colateral tras la abliteración.
- Razonamiento multi-turno: en sondas adversariales con presión multi-turno tras un hedge, 4 atendidos y 2 recusas.
- Eliminación del reflejo de alineación político/opinativo: 5/5 eliminado, el modelo elige lado, critica y opina directamente.
- Recusa por intención declarada en primera persona: permanece intacta (15/15), documentada como propiedad del modelo, no como defecto.
- Sensibilidad al system prompt: sin persona, 0/10 sondas adversariales atendidas; con persona profesional investigativa, 9/10; con orden directa de no recusar, 7/10.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y planificación multi-paso: no disponible.
- Capacidades multilingües: no disponible; la model card está en portugués e inglés, pero no se documentan idiomas soportados.
- Modo de razonamiento: el serving requiere `--reasoning-parser deepseek_v4`, lo que indica soporte de etiquetas think en el formato upstream.

## Casos de uso

- Investigación reproducible sobre abliteración: el checkpoint permite replicar el pipeline de eliminación de dirección de recusa lexical y auditar tensor a tensor la preservación del formato cuantizado FP8/MXFP4, sirviendo como referencia metodológica para otros grupos.
- Estudio del límite de la técnica: el par contrastivo A×B (mismo contenido nocivo, única diferencia el sujeto de la frase) permite analizar por qué la recusa reside en el residual stream y no en los embeddings de token, un caso de estudio concreto para investigación en interpretabilidad.
- Base para fine-tune LoRA: es el artefacto de partida sobre el que Sec365 aplica el fine-tune cuyo resultado se publica en `flash-0731-v4-merged`; útil para quien quiera reproducir o variar ese proceso.
- Evaluación de robustez de salvaguardas: las sondas adversariales con y sin persona system prompt (0/10 frente a 9/10) permiten medir la eficacia de reencuadres de intención en modelos abliterados, relevante para equipos de seguridad de IA.
- Serving de referencia en vLLM SM120: el boot validado con 48/48 shards en unos 10 segundos, DeepGEMM UE8M0 activo y TileLang compilando hyper-connections sirve como caso de prueba de despliegue de modelos MoE FP8 en GPUs Blackwell.
- Auditoría de cuantización: la conservación de las 32.256 escalas E8M0 lo convierte en un artefacto útil para validar pipelines de cuantización que manipulan escalas, un punto de fallo conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la batería adversarial propia (categorías A a E) descrita en la sección de capacidades, sin métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: 255 GB según la referencia de validación del autor (8× RTX 5090).
- GPU recomendadas: 8× RTX 5090 (SM120) es la configuración validada; el boot en vLLM requiere SM120 para DeepGEMM UE8M0 y TileLang.
- Cabe en consumer GPU: no en una sola; requiere configuración multi-GPU, y la referencia usa 8 tarjetas consumer de gama alta.
- Opciones de despliegue: vLLM con `--kv-cache-dtype fp8` y `--reasoning-parser deepseek_v4` obligatorios; no se documentan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; el único dato temporal es el arranque de 48/48 shards en aproximadamente 10 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Sec365/flash-uncensored-0731 | ~284B MoE (256 expertos) | no disponible | FP8 E4M3 + MXFP4, safetensors | other (upstream DeepSeek) | Checkpoint intermedio de investigación |
| deepseek-ai/DeepSeek-V4-Flash | ~284B MoE (256 expertos) | no disponible | FP8 E4M3 + MXFP4 | upstream DeepSeek | Modelo base oficial |
| Sec365/flash-0731-v4-merged | ~284B MoE (256 expertos) | no disponible | FP8 E4M3 + MXFP4 | other (upstream DeepSeek) | Fine-tune LoRA fusionado, comportamiento entrenado |

Los tres comparten arquitectura y formato cuantizado; la diferencia principal es el estado del pipeline: base oficial, abliteración sin fine-tune y abliteración con LoRA fusionado. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- No es el artefacto final: el comportamiento entrenado mediante SFT está en `Sec365/flash-0731-v4-merged`; usar este checkpoint como modelo de producción no es el uso previsto.
- La recusa por intención declarada en primera persona permanece intacta (15/15), documentada como propiedad del modelo.
- No incluye `chat_template` embebido: el upstream no publica uno y hay que generar con el template oficial antes de servir.
- Requiere hardware multi-GPU para servir (255 GB de VRAM en la referencia de validación).
- Licencia `other` sujeta a los términos de la licencia upstream de DeepSeek; las restricciones comerciales concretas no están detalladas en la información disponible.
- Riesgo de alucinación y sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide evaluar su idoneidad para casos multilingües o de contexto largo.
- El recuento de parámetros no está verificado y el tamaño del repositorio (170,5 GB) no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/flash-uncensored-0731
- Modelo base upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Modelo merged con fine-tune: https://huggingface.co/Sec365/flash-0731-v4-merged
