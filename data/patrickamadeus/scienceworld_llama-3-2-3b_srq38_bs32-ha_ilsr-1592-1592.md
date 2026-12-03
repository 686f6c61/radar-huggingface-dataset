# patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1592.1592

## Resumen

scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1592.1592 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un experimento de entrenamiento orientado a tareas de razonamiento interactivo en entornos simulados, concretamente sobre ScienceWorld, un banco de entornos textuales de resolución de tareas cientificas. El nombre del repositorio codifica hiperparametros del run (SR, query 38, batch size 32, variante hA, esquema ILSR) y el paso final del schedule (1.592 de 1.592).

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only denso con 3.606.752.256 parametros reales en safetensors, ventana de contexto de 128.000 tokens segun la familia base y licencia Llama 3.2. No se trata de un modelo nuevo ni de una arquitectura distinta, sino de pesos derivados que heredan todas las capacidades del modelo base y anaden el sesgo del ajuste sobre ScienceWorld.

Su relevancia es acotada y experimental: no hay model card descriptiva, no se han publicado benchmarks, no tiene descargas ni likes y el autor no documenta el dataset ni la metodologia mas alla de una referencia a un repositorio de GitHub (imagined-experience). Es util como artefacto de reproducibilidad para quien siga esa linea de investigacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en BF16/FP16 presumiblemente; no confirmado) |
| Idiomas soportados | no disponibles de forma explicita; hereda el multilingue del modelo base (8 idiomas oficiales de Llama 3.2: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: transformer decoder-only con atención por grupos (GQA), normalización RMSNorm, activación SwiGLU y RoPE para codificacion posicional. El modelo base fue entrenado por Meta con un corpus multilingue de aproximadamente 9 billones de tokens y posteriormente alineado con SFT y RLHF/DPO. El contexto nativo es de 128.000 tokens.

El ajuste de patrickamadeus se realizo durante 1.592 pasos con batch size 32 (segun el nombre del repo), sobre el entorno ScienceWorld, un conjunto de tareas interactivas de texto donde el agente debe ejecutar acciones para resolver problemas cientificos. El autor indica que los pesos corresponden al paso final del schedule y que el estado del optimizador no se publica; el directorio `resume/` contiene la configuracion exacta, hashes del dataset y commit de git del repositorio github.com/patrickamadeus/imagined-experience. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales. La innovacion tecnica, si existe, reside en el esquema de entrenamiento (ILSR, imagined experience) mas que en la arquitectura, pero no hay informacion publica suficiente para describirlo con rigor.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Llama 3.2 3B Instruct.
- Razonamiento multi-paso en entornos textuales interactivos, presumiblemente reforzado por el ajuste sobre ScienceWorld.
- Generacion de codigo y matematicas basicas (capacidad del modelo base, no evaluada en este checkpoint).
- Soporte de tool calling / function calling heredado del formato Instruct de Llama 3.2, aunque no verificado tras el ajuste.
- Capacidad multilingue limitada a los idiomas del modelo base; el ajuste parece centrado en ingles.
- No se documenta vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion en agentes sobre entornos textuales: el checkpoint sirve para reproducir experimentos de ScienceWorld y comparar curvas de aprendizaje dentro del proyecto imagined-experience.
- Baseline para ajustes posteriores: util como punto de partida para fine-tuning sobre otras tareas de razonamiento interactivo con Llama 3.2 3B.
- Evaluacion de olvido catastrofico: permite medir cuanto se degradan las capacidades generales del modelo base tras 1.592 pasos de ajuste especifico.
- Prototipado de agentes de resolucion de tareas cientificas en laboratorio, con contexto largo de hasta 128.000 tokens para mantener el historial de acciones.
- Generacion de trayectorias sinteticas: usar el modelo para producir secuencias de acciones que alimenten otros entrenamientos o evaluaciones.
- Docencia e investigacion academica: ejemplo reproducible de pipeline de fine-tuning con configuracion y hashes versionados en `resume/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 10-12 GB para inferencia comoda.
- VRAM estimada en cuantizacion 8 bits: en torno a 4 GB; en 4 bits (GGUF Q4_K_M): alrededor de 2,2-2,5 GB.
- GPU recomendadas: A100 40 GB, H100, L40S para servicio concurrente; RTX 4090, RTX 4080, RTX 3090 para uso individual en BF16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en cuantizacion de 8 o 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con accelerate; requiere conversion a GGUF para llama.cpp/Ollama, ya que el repo solo publica safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SRq38 (este) | 3,6 B | 128.000 | llama3.2 | repo publico, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | ampliamente adoptado, benchmarks publicos |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 (ampliable a 128K) | Apache 2.0 | muy usado, benchmarks publicos |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | ampliamente adoptado |

La comparacion de rendimiento con estos modelos no es posible porque este checkpoint no publica evaluaciones; en la practica debe tratarse como una variante especializada del primero, sin garantias de conservar las metricas del modelo base.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay informacion sobre dataset, metodologia de evaluacion ni comportamiento esperado.
- Riesgo alto de sobreajuste a ScienceWorld y de olvido catastrofico de capacidades generales tras 1.592 pasos de ajuste especifico.
- No se han publicado benchmarks; cualquier uso en produccion sin evaluacion previa es arriesgado.
- Sesgos heredados del modelo base Llama 3.2, no auditados en este checkpoint.
- Riesgo de alucinacion propio de un modelo de 3 B, agravado por el ajuste sobre un dominio concreto.
- Restricciones de licencia Llama 3.2: uso comercial permitido con condiciones (atribucion "Built with Llama", limite de 700 millones de usuarios mensuales para el licenciatario, obligacion de nombrar el modelo derivado con el prefijo "Llama" y cumplimiento de la politica de uso aceptable).
- El checkpoint corresponde al paso final de un run experimental; no hay garantia de que sea el mejor punto del entrenamiento.
- Solo se publican pesos en safetensors; no hay GGUF ni versiones cuantizadas listas para usar.
- El autor no ofrece soporte ni mantenimiento; el repo tiene 0 descargas y 0 likes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1592.1592
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo del autor: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ScienceWorld (entorno de referencia): no disponible en la informacion proporcionada.
