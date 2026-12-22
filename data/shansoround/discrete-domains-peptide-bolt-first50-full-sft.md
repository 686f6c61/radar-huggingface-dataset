# shansoround/discrete-domains-peptide-bolt-first50-full-sft

## Resumen

`shansoround/discrete-domains-peptide-bolt-first50-full-sft` es un checkpoint de ajuste fino completo (full SFT) de Qwen3.5-9B, publicado por el usuario shansoround en Hugging Face. Se trata de un modelo multimodal image-text-to-text de la familia Qwen3.5, con 9.409.813.744 parametros, entrenado en modo texto sobre 500 ejemplos correspondientes a las primeras 50 tareas del conjunto de evaluacion BOLT, orientado a dominios discretos de peptidos.

El modelo no es un adaptador LoRA, sino un checkpoint completo con los pesos de vision originales retenidos sin supervision de imagen. Se entreno durante cinco epocas con AdamW fusionado a una tasa de aprendizaje de 1e-5, batch efectivo de 16, decaimiento coseno con 20 pasos de calentamiento, precision BF16 y perdida restringida al asistente. El autor lo describe explicitamente como un inicializador de optimizacion experimental y advierte de que esta contaminado por el benchmark: las tareas de entrenamiento provienen de la cohorte de evaluacion, por lo que su rendimiento en esas mismas tareas no constituye una medida de generalizacion.

Su relevancia es limitada y acotada al ambito de investigacion en optimizacion secuencial y adaptacion de modelos sobre dominios discretos. No es un modelo de proposito general ni cuenta con evaluaciones publicadas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), ajustado en modo texto |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 con capacidad image-text-to-text. El ajuste fino se realizo sobre texto exclusivamente: los pesos de vision originales se conservan sin supervision de imagen, y los tensores auxiliares MTP no utilizados se omiten porque la arquitectura de generacion condicional de Transformers no los soporta.

El entrenamiento consistio en un full SFT de parametros completos con 500 ejemplos de las primeras 50 tareas de BOLT, durante cinco epocas. Hiperparametros: AdamW fusionado a 1e-5, batch por dispositivo de 4 en 4 GPU, acumulacion 1 (batch efectivo 16), decaimiento coseno con 20 pasos de calentamiento, BF16, sin recorte de gradiente, perdida solo en el turno del asistente, sin empaquetado, con checkpointing de activaciones y offloading. Se emplearon los valores por defecto de AdamW en PyTorch: weight decay 0.01, betas 0.9/0.999, epsilon 1e-8. La receta upstream de BOLT se incluye como `bolt_upstream_recipe.yaml` con su SHA256 en `training_summary.json`. Qwen3.5-9B sustituye al Qwen2.5-7B de la receta publicada; no existe una configuracion local especifica para peptidos, por lo que se reutilizan los hiperparametros de consulta publicados.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantillas nativas de Qwen3.5.
- Ajuste especifico sobre tareas de dominio discreto de peptidos (primeras 50 tareas del conjunto BOLT).
- Capacidad multimodal image-text-to-text heredada de la arquitectura base, aunque los pesos de vision no recibieron supervision durante el ajuste.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en optimizacion secuencial: el modelo sirve como inicializador experimental para estudiar como la adaptacion sucesiva sobre tareas de un benchmark afecta al comportamiento del modelo en tareas posteriores.
- Experimentos de contaminacion de benchmarks: permite analizar de forma controlada el efecto de entrenar sobre la propia cohorte de evaluacion y medir la brecha entre rendimiento en tareas vistas y generalizacion real.
- Estudio de recetas de full SFT: al incluir la receta upstream de BOLT y el resumen de entrenamiento con hashes, es util para reproducir y comparar hiperparametros de ajuste completo frente a LoRA.
- Analisis de dominios discretos de peptidos: el ajuste sobre 500 ejemplos de tareas de peptidos permite explorar el comportamiento del modelo en ese dominio concreto, siempre con validacion externa.
- Punto de partida para ajustes posteriores: al ser un checkpoint completo con licencia Apache 2.0, puede reutilizarse como base para nuevos ajustes supervisados en tareas relacionadas.
- Evaluacion de la retencion de capacidades multimodales: al conservar los pesos de vision sin supervision, permite estudiar si el ajuste solo de texto degrada las capacidades image-text-to-text del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo esta contaminado por el benchmark y que las comprobaciones de perdida de entrenamiento y recarga de checkpoint solo acreditan la finalizacion funcional del entrenamiento, no el rendimiento de optimizacion en tareas no vistas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- VRAM estimada con cuantizacion de 8 bits: en torno a 10 GB; con 4 bits, en torno a 5-6 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para BF16; GPUs consumer de 12-16 GB solo con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 en BF16 con margen ajustado, y en tarjetas de 12-16 GB con cuantizacion.
- Opciones de despliegue: Transformers (biblioteca declarada), vLLM y TGI para servidores; llama.cpp/Ollama solo si se generan conversiones GGUF, no publicadas.
- Latencia y throughput estimados: no disponible.
- Entrenamiento: el autor uso 4 GPU con batch por dispositivo de 4 y checkpointing de activaciones con offloading, lo que indica requisitos de memoria elevados para reentrenar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shansoround/discrete-domains-peptide-bolt-first50-full-sft | 9,41 B | no disponible | sin benchmarks publicados (contaminado) | Apache 2.0 | Hugging Face, 42 descargas |
| Qwen/Qwen3.5-9B (modelo base) | ~9 B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Qwen2.5-7B (base de la receta BOLT original) | ~7,6 B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Contaminacion de benchmark: las tareas de entrenamiento provienen de la cohorte de evaluacion, por lo que el rendimiento en esas tareas no es una medida valida de generalizacion.
- Modelo experimental: el autor lo define como inicializador de optimizacion experimental, no como modelo listo para produccion.
- Sin evaluaciones publicadas: no hay benchmarks, ni datos de contexto, ni de idiomas, ni de cuantizaciones disponibles.
- Capacidades de vision no supervisadas: los pesos de vision se conservan sin entrenamiento, por lo que el comportamiento multimodal tras el ajuste no esta caracterizado.
- Tensores MTP omitidos: los tensores auxiliares no soportados por la arquitectura de generacion condicional de Transformers no estan incluidos, lo que puede afectar a despliegues que los esperen.
- Licencia Apache 2.0: permite uso comercial, pero la contaminacion del benchmark y la ausencia de evaluaciones desaconsejan su uso en produccion sin validacion propia.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al derivar de Qwen3.5-9B hereda las limitaciones del modelo base, no documentadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/shansoround/discrete-domains-peptide-bolt-first50-full-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Receta upstream de BOLT incluida en el repo: `bolt_upstream_recipe.yaml`
- Resumen de entrenamiento incluido en el repo: `training_summary.json`
