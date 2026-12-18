# PeerReveal/PeerReveal-Generator-PeerJ

## Resumen

PeerReveal Generator (PeerJ) es un modelo de generacion de texto derivado de Qwen3.5-9B, desarrollado por el grupo PeerReveal (LeiLiLab) y afinado mediante GRPO (Group Relative Policy Optimization) para redactar revisiones por pares de articulos enviados a la revista PeerJ. Su particularidad es que el entrenamiento es adversarial: el modelo aprende a producir revisiones que un panel de detectores de texto generado por IA encuentra dificiles de identificar como sinteticas. Se trata de la iteracion 23 de ese proceso.

El modelo esta pensado como generador de datos de entrenamiento adversarial dentro del proyecto PeerReveal, cuyo objetivo es mejorar la generalizacion de los detectores de revisiones generadas por IA. No es un asistente generalista ni un modelo para uso productivo en revision cientifica real; su publicacion es exclusivamente para investigacion sobre deteccion de texto IA en contextos de revision por pares.

Al estar construido sobre Qwen3.5-9B, hereda la arquitectura, la ventana de contexto y el tokenizador del modelo base, y sus pesos se distribuyen en formato Hugging Face (safetensors) listos para cargarse con Transformers, vLLM o SGLang. El repositorio ocupa 19,3 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B) |
| Parametros totales | 9B (segun el nombre del modelo base; recuento no verificado en la ficha) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en precision completa en formato Hugging Face) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parametros, y se afina con GRPO, una variante de aprendizaje por refuerzo con recompensas relativas dentro de un grupo de muestras. El bucle de entrenamiento es adversarial: el generador produce revisiones de articulos PeerJ y un panel de detectores de texto IA las evalua, de modo que la recompensa favorece las revisiones que los detectores clasifican erroneamente como humanas. La version publicada corresponde a la iteracion 23 de ese proceso.

El objetivo declarado del proyecto es que los detectores entrenados sobre estas revisiones aprendan a generalizar mejor frente a texto generado por IA. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del corpus de articulos PeerJ utilizados ni los hiperparametros de GRPO. Los pesos se distribuyen en formato Hugging Face y son compatibles con Transformers, vLLM y SGLang sin modificaciones respecto al modelo base.

## Capacidades

- Generacion de texto en ingles orientada a la redaccion de revisiones por pares de articulos cientificos enviados a PeerJ.
- Produccion de revisiones adversariales disenadas para evadir detectores de texto generado por IA (caracteristica central del entrenamiento).
- Razonamiento y redaccion tecnica heredados de Qwen3.5-9B.
- Compatibilidad con el ecosistema de inferencia de Qwen3.5-9B (Transformers, vLLM, SGLang).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Soporte multilingue limitado al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Generacion de datos adversariales para entrenar detectores de texto IA: el modelo produce revisiones que los detectores actuales no identifican como sinteticas, y esas revisiones se incorporan al conjunto de entrenamiento del detector para mejorar su generalizacion, tal como describe el paper del proyecto.
- Evaluacion de robustez de detectores existentes: sirve como generador de referencia para medir la tasa de falsos negativos de un detector de revisiones IA sobre un dominio concreto (PeerJ) y una iteracion concreta del ataque.
- Investigacion academica sobre deteccion de texto generado: permite reproducir el bucle adversarial del proyecto PeerReveal y comparar iteraciones del generador.
- Analisis de sesgos de detectores: al generar revisiones controladas sobre articulos PeerJ, se pueden estudiar que caracteristicas estilisticas empujan a un detector a clasificar como humano o como IA.
- Estudio de dinamicas de aprendizaje por refuerzo: el modelo es un caso documentado de GRPO aplicado a una tarea de evasion adversarial con recompensa basada en un panel de clasificadores.
- Benchmarking de pipelines de inferencia: al ser compatible con vLLM y SGLang y heredar el tamano de Qwen3.5-9B, puede usarse para validar despliegues de modelos de 9B en esos motores.
- No debe utilizarse para redactar revisiones por pares reales: el propio autor lo prohibe explicitamente en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de evasion de detectores para esta iteracion concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia estructural, un modelo de 9B en precision completa (fp16/bf16) requiere del orden de 18-20 GB de VRAM solo para pesos, mas memoria para el contexto; en cuantizacion de 8 bits rondaria 9-10 GB y en 4 bits unos 5-6 GB, pero estos valores son estimaciones genericas y no cifras publicadas para este modelo.
- GPU recomendadas: no disponibles. Por tamano, cabria en A100 40/80 GB, H100, L40S y, con cuantizacion, en RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: previsiblemente si con cuantizacion de 8 o 4 bits en GPUs de 24 GB, aunque no hay datos oficiales.
- Opciones de despliegue: Transformers, vLLM y SGLang, segun indica la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PeerReveal Generator (PeerJ) | 9B (base Qwen3.5-9B) | No disponible | Generacion adversarial de revisiones por pares | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen3.5-9B | 9B | No disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face |
| Modelos genericos de revision cientifica basados en LLM | No disponible | No disponible | Asistencia a la revision por pares | Variable | No disponible |

No se dispone de datos de rendimiento ni de modelos comparables especificos de generacion adversarial de revisiones por pares en la informacion proporcionada. La comparativa mas directa es con su modelo base Qwen3.5-9B, del que hereda arquitectura y tamano pero del que difiere por el afinado GRPO orientado a evasion de detectores.

## Limitaciones y advertencias

- Uso restringido a investigacion: la model card prohibe explicitamente emplear el modelo para escribir revisiones por pares reales.
- Sesgo de dominio: entrenado sobre articulos de la revista PeerJ, por lo que su comportamiento fuera de ese dominio no esta caracterizado.
- Idioma: solo ingles segun la etiqueta del repositorio.
- Riesgo de alucinacion: no se documenta, pero al ser un modelo generativo de 9B orientado a redaccion cientifica, la generacion de referencias o afirmaciones inexactas es un riesgo plausible no evaluado en la informacion disponible.
- Objetivo adversarial: el modelo esta optimizado para evadir detectores, lo que lo hace inadecuado como herramienta de evaluacion neutral y potencialmente util para usos fraudulentos si se emplea fuera del marco de investigacion previsto.
- Sin metricas publicadas: no hay benchmarks ni tasas de evasion reportadas para esta iteracion, lo que impide verificar su eficacia real.
- Repositorio recien creado con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- Recuento de parametros no verificado: el tamano de 9B se infiere del nombre del modelo base y no de un recuento confirmado en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PeerReveal/PeerReveal-Generator-PeerJ
- Paper (arXiv): https://arxiv.org/abs/2611.33555
- Repositorio de codigo y configuracion: https://github.com/LeiLiLab/PeerReveal-AI-Text-Detection
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
