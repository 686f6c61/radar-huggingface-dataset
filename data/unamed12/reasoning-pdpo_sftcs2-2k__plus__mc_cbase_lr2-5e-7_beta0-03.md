# unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2.5e-7_beta0.03

## Resumen

`unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2.5e-7_beta0.03` es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. El nombre del repositorio indica una receta de entrenamiento que combina SFT sobre un conjunto de aproximadamente 2.200 ejemplos de razonamiento (`sftcs2.2k`) con una fase de optimizacion tipo P-DPO (preference optimization con parametro `beta=0.03`) y una tasa de aprendizaje de `2.5e-7`, ademas de un componente adicional denotado como `mc_cbase`.

El modelo conserva la arquitectura y el tamano del Qwen3-1.7B original: 1.720.574.976 parametros en pesos completos segun los metadatos del Hub, lo que lo situa en la categoria de modelos pequenos de razonamiento desplegables en GPU de consumo. Su relevancia es limitada y experimental: se trata de un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta, acceso restringido (gated) y licencia `other`, por lo que debe tratarse como un artefacto de estudio mas que como un modelo listo para produccion.

La informacion publicada es escasa: no hay model card descriptiva, no se declaran idiomas soportados ni resultados de benchmarks, y el unico dato estructural disponible es el modelo base y el recuento de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-1.7B declara contexto nativo de 32.768 tokens, ampliable; dato no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors en precision completa; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones en Hugging Face) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 con atencion causal estandar. Al tratarse de un ajuste fino completo (`full` en los tags), todos los parametros del modelo base fueron actualizados durante el entrenamiento, no solo adaptadores LoRA. El pipeline de entrenamiento se declara mediante los tags `llama-factory` y `generated_from_trainer`, lo que indica que se uso LLaMA-Factory como framework de fine-tuning.

La receta inferida del nombre del repositorio combina SFT sobre un dataset de razonamiento de unos 2.200 ejemplos con una etapa de optimizacion de preferencias (P-DPO) con `beta=0.03` y learning rate `2.5e-7`. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, si hubo RLHF adicional, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Tampoco se documenta el significado exacto del sufijo `mc_cbase`.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento de tipo cadena de pensamiento, presumiblemente con etiquetas think heredadas de Qwen3, aunque no se documenta explicitamente en la informacion disponible.
- Generacion de codigo y matematicas: capacidad heredada del modelo base, no verificada para este checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking explicito): no disponible.

## Casos de uso

- Evaluacion de recetas de alineacion: el checkpoint sirve para reproducir y comparar el efecto de combinar SFT con P-DPO (`beta=0.03`) sobre un modelo base pequeno, midiendo cambios en calidad de razonamiento frente al Qwen3-1.7B original.
- Investigacion academica sobre preference optimization: permite estudiar como un learning rate muy bajo (`2.5e-7`) y un beta reducido afectan a la deriva del modelo respecto al base en tareas de razonamiento.
- Prototipado de asistentes conversacionales en local: al tener 1,7B parametros, puede ejecutarse en una GPU de consumo para experimentar con respuestas conversacionales antes de escalar a modelos mayores.
- Generacion de codigo en entornos de laboratorio: el modelo base Qwen3-1.7B tiene capacidad de codigo aceptable; este checkpoint puede usarse para pruebas comparativas de generacion de funciones y scripts en pipelines de investigacion.
- Destilacion y generacion de datos sinteticos: un modelo de 1,7B ajustado con datos de razonamiento puede emplearse para producir trazas de razonamiento que alimenten el entrenamiento de modelos mas pequenos.
- Benchmarking interno de infraestructura: util para validar despliegues con vLLM o TGI en hardware modesto y medir latencia y throughput antes de pasar a checkpoints mayores.

## Benchmarks y rendimiento

El model-index declarado por el autor contiene una entrada con la lista de resultados vacia (`"results": []`). Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5 GB solo para pesos (1,72B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque este checkpoint no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); A100/H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en BF16; en 4-6 GB con cuantizacion aplicada por el usuario.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp y Ollama son viables tras convertir los pesos, aunque no se publican GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (reasoning-pdpo_sftcs2.2k+mc) | 1,72B | no disponible | other (gated) | Hugging Face, acceso restringido | Fine-tuning de investigacion con 0 descargas |
| Qwen/Qwen3-1.7B | 1,72B | 32.768 tokens (nativo, ampliable) | Apache 2.0 (segun el modelo base) | Hugging Face, abierto | Modelo base oficial, con benchmarks publicados |
| Qwen/Qwen3-4B | ~4B | 32.768 tokens (nativo, ampliable) | Apache 2.0 | Hugging Face, abierto | Misma familia, mayor capacidad |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, abierto | Alternativa de tamano similar con contexto mucho mayor |

La comparativa se limita a datos del modelo base y alternativas conocidas; no existen resultados de benchmarks de este checkpoint que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3-1.7B hereda los sesgos del modelo base, no evaluados en este checkpoint.
- Riesgo de alucinacion: no evaluado; el ajuste con solo ~2.200 ejemplos de SFT y una fase P-DPO puede degradar la calibracion del modelo base.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; el contexto no se especifica en la informacion disponible.
- Restricciones de licencia: licencia `other` y acceso restringido (gated); es obligatorio aceptar condiciones en Hugging Face y revisar los terminos antes de cualquier uso comercial. No se garantiza uso comercial libre.
- Caveat para produccion: checkpoint experimental con 0 descargas, 0 likes, sin model card descriptiva, sin benchmarks y con nombres de hiperparametros en el identificador; no se recomienda su uso en produccion sin una evaluacion exhaustiva propia.
- El repositorio ocupa 24,1 GB, muy por encima del tamano de pesos esperado para 1,72B parametros, lo que sugiere la presencia de checkpoints intermedios u otros artefactos de entrenamiento; conviene revisar el contenido antes de descargar.
- El significado de `mc_cbase` y de la receta exacta de P-DPO no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2.5e-7_beta0.03
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- LLaMA-Factory (framework de entrenamiento declarado): https://github.com/hiyouga/LLaMA-Factory
