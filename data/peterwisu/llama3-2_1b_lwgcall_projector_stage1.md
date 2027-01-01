# peterwisu/Llama3.2_1B_LWGCall_projector_stage1

## Resumen

Llama3.2_1B_LWGCall_projector_stage1 es el conjunto de pesos de la fase 1 (alineamiento) del modelo de inyección visual por atención cruzada con compuertas por capa (LW-GC, *layer-wise gated cross-attention injection*) desarrollado por peterwisu, construido sobre meta-llama/Llama-3.2-1B-Instruct como modelo de lenguaje y google/siglip2-so400m-patch16-384 como codificador visual. El trabajo corresponde al artículo *How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms* (ICLR 2027). El objetivo es estudiar cómo deben entrar las características visuales en un LLM: en lugar de concatenar tokens de imagen en la entrada (estilo LLaVA), LW-GC inyecta las características visuales, proyectadas por conectores específicos por capa, mediante bloques de atención cruzada con compuerta de estilo Flamingo y capas *feed-forward* con compuerta antes de cada capa del transformer.

Es relevante ahora porque propone una alternativa arquitectónica a la inyección temprana de tokens visuales y publica los artefactos de la fase de alineamiento para que otros grupos reproduzcan y extiendan el estudio. Es importante advertir que este repositorio **no contiene un modelo completo**: solo incluye `mm_projector.bin` (16 conectores específicos por capa y 16 bloques de atención cruzada con compuerta), y requiere el LLM base y el codificador SigLIP2 para funcionar. El modelo de lenguaje (1B parámetros) permaneció congelado durante la fase 1, que se entrenó únicamente sobre los módulos nuevos con los 558K pares imagen-texto de LLaVA-Pretrain.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2 1B Instruct) con inyección visual LW-GC: conectores específicos por capa + bloques de atención cruzada con compuerta y capas feed-forward con compuerta antes de cada capa |
| Parametros totales | No disponible (solo se publican los pesos del proyector y los bloques LW-GC; el LLM base tiene 1B y el codificador SigLIP2 So400m no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Llama-3.2-1B-Instruct; el repositorio no la especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Llama 3.2 Community License (el codificador SigLIP2 es Apache 2.0) |
| Formato de pesos | `mm_projector.bin` (archivo binario de pesos del proyector y bloques LW-GC); el LLM base se usa en safetensors y el codificador SigLIP2 en formato Hugging Face |

## Arquitectura y entrenamiento

En LW-GC el LLM parte únicamente de texto. Las características visuales se proyectan mediante un conector específico por capa y entran en el modelo a través de un bloque de atención cruzada con compuerta de estilo Flamingo y una capa *feed-forward* con compuerta, situados antes de cada una de las 16 capas del transformer de Llama-3.2-1B-Instruct. El repositorio contiene precisamente esos 16 conectores y 16 bloques.

La fase 1 (alineamiento) se entrenó solo con los módulos nuevos, manteniendo congelados tanto el LLM (Llama-3.2-1B-Instruct) como el codificador visual (SigLIP2 So400m patch16-384). Los datos de entrenamiento fueron los 558K pares imagen-texto de LLaVA-Pretrain (`blip_laion_cc_sbu_558k.json`) con la plantilla `plain`. No se detallan en la información disponible el número de tokens, la composición completa del dataset ni el uso de RLHF o DPO en esta fase. La fase 2 (SFT) entrena conjuntamente el codificador visual, los módulos nuevos y el LLM, y parte de estos pesos.

## Capacidades

- Generación de texto e imagen-a-texto (*image-text-to-text*): el pipeline declarado es `image-text-to-text`, pero esta fase 1 no es un modelo utilizable de forma autónoma.
- Base para modelos visión-lenguaje: sirve como punto de partida para la fase 2 de SFT (LLaVA-NeXT 700K / noOCR o LLaVA-OneVision).
- Integración visual por capa: 16 conectores y 16 bloques de atención cruzada con compuerta, uno por capa del LLM.
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documentan capacidades específicas de *tool calling*, agentes, modo de razonamiento o visión adicional fuera del pipeline declarado; la model card no las menciona.

## Casos de uso

- Reproducción de la línea de investigación LW-GC: cargar `mm_projector.bin` con el LLM base y el codificador SigLIP2 para ejecutar la fase 2 de SFT y comparar paradigmas de inyección visual (IN-CT, LW-AT y LW-GC).
- Entrenamiento de un VLM de 1B con LLaVA-NeXT: usar estos pesos como inicialización del proyector y los bloques LW-GC en el script `stage2_sft.sh` con 700K o noOCR.
- Entrenamiento con datos LLaVA-OneVision: partir de estos pesos en `stage2_sft_onevision.sh` para adaptar el modelo a un conjunto de instrucciones multimodal distinto.
- Investigación comparativa de arquitecturas de inyección: evaluar si la inyección por capa con compuertas mejora frente a la concatenación de tokens visuales en modelos de escala 1B.
- Desarrollo de prototipos multimodales con requisitos de peso reducido: el modelo final resultante de la fase 2 parte de un LLM de 1B, lo que encaja en entornos con memoria limitada.
- Reproducibilidad de resultados académicos: el repositorio, el contenedor Apptainer y los checkpoints de fase 2 publicados permiten replicar el estudio de ICLR 2027.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo completo; el repositorio pesa 1,8 GB y contiene solo `mm_projector.bin`, con lo que la inferencia real exige además el LLM de 1B y el codificador SigLIP2 So400m (consulta de memoria adicional no especificada).
- GPU recomendadas: no especificadas en la información disponible; el entrenamiento de la fase 2 se ejecuta con `apptainer exec --nv`, lo que requiere GPU.
- Cabe en GPU de consumo: no disponible de forma explícita; la escala del LLM (1B) y el tamaño del proyector (1,8 GB) sugieren viabilidad en GPU de consumo, pero el codificador SigLIP2 añade memoria no cuantificada en la información proporcionada.
- Opciones de despliegue: entrenamiento mediante contenedor Apptainer (`train.sif`) y scripts `stage2_sft.sh` / `stage2_sft_onevision.sh`; no se documentan opciones de inferencia como vLLM, llama.cpp o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque de visión | Licencia | Estado del artefacto |
|---|---|---|---|---|
| Llama3.2_1B_LWGCall_projector_stage1 | LLM 1B + SigLIP2 So400m | Inyección por capa con atención cruzada con compuerta (LW-GC) | Llama 3.2 Community License | Solo proyector y bloques LW-GC (no modelo completo) |
| Llama3.2_1B_LWGCall_700K | LLM 1B + SigLIP2 So400m | LW-GC tras SFT con LLaVA-NeXT 700K | Llama 3.2 Community License | Modelo de fase 2 |
| Llama3.2_1B_LWGCall_noOCR | LLM 1B + SigLIP2 So400m | LW-GC tras SFT sin OCR | Llama 3.2 Community License | Modelo de fase 2 |
| Llama-3.2-1B-Instruct | 1B | Sin visión (solo texto) | Llama 3.2 Community License | Modelo completo de texto |

No se dispone de datos de rendimiento en la información proporcionada para comparar por benchmarks; la comparativa es estructural.

## Limitaciones y advertencias

- Este repositorio no es un modelo completo: sin el LLM base y el codificador SigLIP2 no puede ejecutarse inferencia.
- Solo está validado para inglés (`en`).
- Los pesos corresponden a la fase 1 de alineamiento; el rendimiento real depende de completar la fase 2 de SFT.
- La licencia Llama 3.2 Community License impone condiciones de uso comercial y política de uso aceptable; el codificador SigLIP2 es Apache 2.0.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables al LLM base y al dataset LLaVA-Pretrain.
- La model card indica "Paper coming soon", por lo que los detalles de evaluación del artículo pueden no estar disponibles aún.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto de investigación recién publicado.

## Enlaces

- Hugging Face: https://huggingface.co/peterwisu/Llama3.2_1B_LWGCall_projector_stage1
- Paper: https://arxiv.org/abs/2606.20077
- Project page: https://peterwisu.github.io/projects/hidden-evolution/
- Código: https://github.com/peterwisu/hidden_evo
- Colección de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- Modelo base LLM: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset de preentrenamiento: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain
