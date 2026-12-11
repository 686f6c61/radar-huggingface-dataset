# ronke21/rlcl-Qwen2.5-3B-Instruct-igbo-s125

## Resumen

rlcl-Qwen2.5-3B-Instruct-igbo-s125 es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct de Alibaba, publicado por el usuario ronke21 en Hugging Face. El nombre del repositorio sugiere un experimento de aprendizaje continuo o ajuste con regularizacion para evitar el olvido catastrofico (forgetting) sobre el idioma igbo, con un factor o semilla denotado como "s125". La etiqueta "lora-merged" indica que se aplico un adaptador LoRA y posteriormente se fusiono con los pesos base, generando un checkpoint completo de 3.085.938.688 parametros.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con licencia Apache 2.0 en su version original, aunque la licencia de este derivado no se especifica en la informacion disponible. El repositorio tiene acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es principalmente de investigacion: se trata de un checkpoint experimental de bajo numero de descargas (2) y sin likes, orientado a estudiar tecnicas de retencion de conocimiento multilingue durante el ajuste fino. No dispone de model card detallada, benchmarks publicados ni documentacion sobre el dataset de entrenamiento, por lo que su uso en produccion requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 (~3,09 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en este derivado (el base Qwen2.5-3B-Instruct soporta 32.768 tokens nativos, extensible a 131.072) |
| Tipos de cuantizacion | no disponible en el repo (el base admite GPTQ, AWQ y GGUF de la comunidad) |
| Idiomas soportados | no disponibles declarados; el nombre indica ajuste sobre igbo |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atencion por causalidad, RoPE, normalizacion RMSNorm y activacion SwiGLU, entrenado por Alibaba con un corpus multilingue amplio (18 billones de tokens en la familia Qwen2.5) y posteriormente alineado mediante instrucciones y preferencias humanas. Este derivado conserva esa arquitectura sin cambios estructurales.

Sobre el base se aplico, segun las etiquetas del repositorio, un ajuste con LoRA que fue fusionado en los pesos finales ("lora-merged"). El sufijo "rlcl" y "forgetting" apuntan a una metodologia de aprendizaje continuo con regularizacion para mitigar el olvido catastrofico, y "igbo" indica el idioma objetivo del ajuste. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros, ni si hubo etapas de RLHF o DPO adicionales. El tamano del repositorio (6,2 GB) es coherente con un checkpoint completo en precision bf16/fp16 de ~3,09 mil millones de parametros.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste de instrucciones de Qwen2.5-3B-Instruct.
- Razonamiento basico, matematicas elementales y generacion de codigo en lenguajes populares, en la medida en que el ajuste sobre igbo no haya degradado estas capacidades.
- Comprension y generacion en igbo, presumiblemente mejorada respecto al base, aunque sin evaluacion publicada que lo confirme.
- Soporte de tool calling y function calling heredado del formato Qwen2.5-Instruct (formato ChatML con etiquetas propias de herramientas).
- Capacidad multilingue parcial: el base cubre mas de 29 idiomas, pero el ajuste puede haber desplazado el equilibrio hacia el igbo.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en este derivado.

## Casos de uso

- Investigacion sobre olvido catastrofico: comparar el rendimiento del modelo en tareas generales (MMLU, GSM8K) frente al base Qwen2.5-3B-Instruct para medir cuanto conocimiento se retiene tras el ajuste en igbo.
- Procesamiento de lenguaje igbo: transcripcion, resumen y traduccion de textos en igbo en entornos de bajo recursos, donde los modelos multilingues grandes suelen tener cobertura limitada.
- Generacion de contenido educativo en igbo: redaccion de materiales didacticos, preguntas de comprension y explicaciones adaptadas a hablantes nativos.
- Chatbot de atencion al cliente en igbo: conversaciones multi-turno con contexto de hasta 32.000 tokens (heredado del base) para gestionar historiales largos.
- Etiquetado y clasificacion de textos en igbo: extraccion de entidades, analisis de sentimiento y categorizacion de documentos en pipelines de datos.
- Experimentos de ajuste eficiente: servir como punto de partida para nuevos LoRA sobre el mismo dominio idiomatico, aprovechando que los pesos ya estan fusionados y listos para reentrenar.
- Despliegue en hardware modesto: al tener ~3,09 mil millones de parametros, puede ejecutarse en GPUs de consumo para prototipos y demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,2 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: ~3,5 GB de pesos; en 4 bits: ~2 GB de pesos, con overhead adicional.
- GPU recomendadas: NVIDIA A100 40 GB, H100 80 GB o L40S para servicio concurrente; RTX 4090 (24 GB) para inferencia comoda en fp16.
- Cabe en GPUs de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en fp16; en 4 bits cabe en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers (libreria declarada), vLLM, Text Generation Inference (TGI, etiqueta endpoints_compatible), llama.cpp y Ollama si se generan pesos GGUF a partir del checkpoint safetensors.
- Latencia y throughput: no disponibles; al ser un modelo de ~3B, se espera un throughput alto en A100/H100 y decenas de tokens por segundo en GPUs de consumo, pero no hay mediciones publicadas para este derivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-3B-Instruct-igbo-s125 | ~3,09 B | no disponible (base: 32.768) | no disponible | Gated en Hugging Face | Ajuste experimental en igbo, sin benchmarks |
| Qwen/Qwen2.5-3B-Instruct | ~3,09 B | 32.768 (extensible a 131.072) | Apache 2.0 | Publico | Base del anterior, con benchmarks publicados por Alibaba |
| meta-llama/Llama-3.2-3B-Instruct | ~3,21 B | 131.072 | Llama 3.2 Community License | Gated en Hugging Face | Alternativa generalista de tamano similar |
| google/gemma-2-2b-it | ~2,6 B | 8.192 | Gemma Terms of Use | Publico | Alternativa mas pequena, sin cobertura especifica de igbo |

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, hiperparametros ni evaluacion, lo que impide verificar la calidad del ajuste.
- Riesgo de olvido catastrofico: aunque la metodologia "rlcl" busca mitigarlo, no hay evidencia publicada de que las capacidades generales del base se conserven.
- Riesgo de alucinacion: como todo modelo de ~3B, especialmente tras un ajuste sobre un corpus pequeno, puede generar contenido plausible pero incorrecto, sobre todo en igbo.
- Sesgos desconocidos: sin documentacion sobre la composicion del dataset de ajuste, no es posible evaluar sesgos linguisticos, culturales o de genero.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base es Apache 2.0, pero el derivado no declara terminos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la reproducibilidad.
- Idiomas no declarados formalmente: la cobertura multilingue es una inferencia del nombre y del modelo base, no un dato verificado.
- Sin benchmarks: no hay metricas que permitan comparar su rendimiento con alternativas; cualquier uso en produccion exige una evaluacion propia.
- Fecha de creacion futura (2026-11-27) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-igbo-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper tecnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
