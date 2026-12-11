# svdhub/ReadyArt_Serenity-27B_LoRA

## Resumen

ReadyArt_Serenity-27B_LoRA es un adaptador LoRA extraído mediante descomposición en valores singulares (SVD) del modelo ReadyArt/Serenity-27B, que a su vez es un ajuste fino de Qwen/Qwen3.8-27B. Lo publica el usuario svdhub en Hugging Face bajo licencia Apache 2.0 y está orientado explícitamente a roleplay conversacional para adultos (etiquetas nsfw, adult-content, erp, unaligned, mature, explicit). El repositorio ocupa 1,3 GB y contiene únicamente los pesos del adaptador en formato safetensors, no el modelo completo.

El interés técnico del artefacto reside en el método de extracción: aplicar SVD a rango 128 sobre un ajuste fino completo permite destilar el comportamiento del modelo original en un adaptador mucho más pequeño, que puede cargarse sobre el modelo base Qwen3.8-27B mediante PEFT. Esto reduce el coste de almacenamiento y distribución frente a redistribuir los pesos completos del finetune, aunque exige disponer del modelo base para su uso.

La información publicada es muy escasa: no hay model card detallada, ni datos de entrenamiento, ni benchmarks, ni idiomas declarados. La ficha siguiente refleja únicamente lo que puede deducirse del repositorio y de la relación declarada con el modelo base, marcando como "no disponible" todo aquello que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3.8-27B; extraído por SVD a rango 128 |
| Parametros totales | No disponible (el adaptador ocupa 1,3 GB en safetensors; el modelo base Qwen3.8-27B no se distribuye en este repo) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B, no documentada en este repo) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 128 obtenido mediante SVD a partir del finetune ReadyArt/Serenity-27B, que a su vez parte de Qwen/Qwen3.8-27B. La técnica de extracción por SVD aproxima la diferencia de pesos entre el modelo base y el finetune con dos matrices de bajo rango, de modo que al cargar el adaptador sobre Qwen3.8-27B se reproduce (de forma aproximada) el comportamiento del finetune original. El repositorio no documenta el proceso de entrenamiento del finetune original: se desconoce el volumen de datos, la composición del dataset, si hubo RLHF, DPO u otras etapas de alineamiento, y qué hiperparámetros se usaron.

Tampoco se especifica la arquitectura interna del modelo base más allá de su pertenencia a la familia Qwen3.8, ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). La única información técnica verificable es el método de extracción (SVD, rango 128) y la relación declarada `base_model_relation: finetune`.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a roleplay y diálogo instructivo según las etiquetas del repositorio.
- Roleplay para adultos y contenido explícito (etiquetas nsfw, adult-content, erp, explicit, mature).
- Comportamiento descrito por el autor como "unaligned", es decir, sin las restricciones de alineamiento habituales del modelo base.
- Capacidades heredadas del modelo base Qwen3.8-27B (razonamiento, código, matemáticas, multilingüismo): no documentadas en este repositorio, por lo que no pueden confirmarse.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multimodales (visión, audio): no disponibles en la documentación.

## Casos de uso

- Roleplay conversacional para adultos: el adaptador se carga sobre Qwen3.8-27B con PEFT y se usa para mantener personajes y narrativas multi-turno; su orientación explícita a erp y mature lo hace adecuado para plataformas de ficción interactiva para adultos con verificación de edad.
- Prototipado de personajes con personalidad: al ser un adaptador de 1,3 GB, permite experimentar con variantes de estilo conversacional sin duplicar los pesos completos del modelo base en cada iteración.
- Investigación sobre alineamiento y comportamiento "unaligned": útil para estudiar diferencias de comportamiento entre el modelo base alineado y un finetune sin restricciones, comparando respuestas sobre el mismo prompt.
- Evaluación de técnicas de extracción SVD: sirve como caso práctico para medir cuánta fidelidad se conserva al comprimir un finetune completo en un LoRA de rango 128, comparando salidas del adaptador frente al finetune original.
- Despliegue con intercambio de adaptadores en un mismo servidor: con vLLM o TGI es posible servir Qwen3.8-27B una sola vez y cargar este LoRA dinámicamente para sesiones de roleplay, reservando otros adaptadores para tareas distintas.
- Generación de ficción interactiva y narrativa ramificada: el modelo puede sostener tramas largas y coherentes con personajes consistentes, aprovechando la ventana de contexto del modelo base (no documentada aquí).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador por sí solo ocupa 1,3 GB en disco, pero la inferencia requiere cargar el modelo base Qwen3.8-27B completo.
- VRAM estimada para el modelo base en FP16: aproximadamente 54 GB solo para pesos, más overhead de KV cache; en cuantización de 8 bits, en torno a 27-30 GB; en 4 bits, en torno a 14-16 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB o dos RTX 4090 para 8 bits; una RTX 4090 (24 GB) o RTX 3090 para cuantización de 4 bits.
- No cabe en GPUs de consumo con menos de 16-24 GB de VRAM salvo cuantización agresiva.
- Opciones de despliegue: PEFT + Transformers para carga del adaptador, vLLM con soporte de LoRA para servir múltiples adaptadores, TGI con adaptadores, y llama.cpp/Ollama solo si se fusiona previamente el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ReadyArt_Serenity-27B_LoRA (este) | Adaptador LoRA rango 128 sobre 27B | No disponible | Apache 2.0 | safetensors (PEFT) | Extraído por SVD del finetune ReadyArt/Serenity-27B |
| ReadyArt/Serenity-27B | 27B (modelo completo) | No disponible | No disponible | No disponible | Finetune original del que se extrae este LoRA |
| Qwen/Qwen3.8-27B | 27B | No disponible | No disponible | No disponible | Modelo base de la familia Qwen3.8 |
| Alternativas de roleplay LoRA sobre Qwen | Variable | Variable | Variable | safetensors | No disponible comparación cuantitativa sin benchmarks publicados |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está etiquetado como nsfw, explicit y not-for-all-audiences; no debe desplegarse en entornos accesibles a menores sin verificación de edad y filtros adecuados.
- Comportamiento "unaligned": al carecer de las restricciones de alineamiento del modelo base, es más probable que genere contenido ofensivo, ilegal o dañino; requiere moderación adicional en producción.
- Riesgo de alucinación: inherente a los modelos generativos de esta familia; no hay evaluaciones publicadas que lo cuantifiquen.
- Fidelidad de la extracción SVD: al ser una aproximación de rango 128, el comportamiento puede diferir del finetune original ReadyArt/Serenity-27B; no hay métricas de divergencia publicadas.
- Dependencia del modelo base: el adaptador no es utilizable de forma autónoma; requiere Qwen3.8-27B, cuyas condiciones de uso y disponibilidad deben verificarse por separado.
- Idiomas y contexto no documentados: no puede garantizarse un rendimiento multilingüe ni un contexto concreto más allá de lo que soporte el modelo base.
- Licencia Apache 2.0 declarada, pero el uso comercial del contenido generado para adultos puede estar sujeto a normativa local y a las condiciones del modelo base; conviene revisarlas antes de producción.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/svdhub/ReadyArt_Serenity-27B_LoRA
- Finetune original: https://hf.co/ReadyArt/Serenity-27B
- Modelo base: https://hf.co/Qwen/Qwen3.8-27B
