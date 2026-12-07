# utter-project/EuroLLM1.5-9B-Base

## Resumen

EuroLLM1.5-9B-Base es un modelo de lenguaje de gran tamano desarrollado por el proyecto utter-project, una iniciativa europea centrada en la construccion de modelos fundacionales multilingues con cobertura amplia de las lenguas oficiales de la Union Europea y otros idiomas de relevancia global. Con 9.152.319.488 parametros (aproximadamente 9,15 mil millones), se posiciona en la franja de modelos de clase 8-9B, un punto de equilibrio habitual entre capacidad y coste de inferencia.

El modelo se distribuye como modelo base (no instruido ni alineado), lo que significa que esta pensado para servir como punto de partida para fine-tuning posterior, evaluacion de capacidades crudas o investigacion sobre representaciones multilingues. Su rasgo diferencial es la cobertura de 35 idiomas declarados en la model card, con enfasis en lenguas europeas de menor representacion en corpus como el gallego, el irlandes, el maltes, el esloveno o el estonio, ademas de incluir chino, ruso, coreano, japones, arabe e hindi.

La relevancia actual del modelo radica en la creacion de una alternativa con licencia Apache 2.0 y pesos abiertos para el desarrollo de aplicaciones multilingues en Europa, sin las restricciones de uso comercial de otras familias de modelos. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun el tag `llama`) |
| Parametros totales | 9.152.319.488 (9,15B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos originales en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | 35: en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tamano del repo 18,3 GB |

## Arquitectura y entrenamiento

La model card identifica el modelo con el tag `llama`, lo que indica una arquitectura transformer decoder-only con las convenciones habituales de la familia Llama (atención causal, normalizacion RMSNorm, activaciones SwiGLU y embeddings rotatorios RoPE). El numero de parametros (9,15B) es coherente con variantes densas de esa familia, aunque no se especifica en la informacion disponible la configuracion exacta de capas, dimension oculta ni numero de cabezas de atencion.

No se han publicado en la informacion proporcionada detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset, la mezcla de idiomas ni si se aplicaron fases de RLHF, DPO o SFT. Al tratarse de un modelo base, es esperable que no haya pasado por alineamiento instructivo, pero este extremo no se confirma en los datos disponibles. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o variantes de atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en 35 idiomas, con especial cobertura de lenguas europeas de recursos limitados (ga, mt, gl, sl, sk, et, lv, lt, hr).
- Capacidad de continuacion y completado de texto, propia de un modelo base sin instrucciones.
- Razonamiento y conocimiento general derivados del preentrenamiento (sin garantia de alineamiento instructivo).
- Generacion de codigo y matematicas: no confirmada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible (modelo base, sin entrenamiento instructivo declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: si, con 35 idiomas declarados, incluyendo cruces entre lenguas europeas y asiaticas/arabe/hindi.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Fine-tuning supervisado para tareas downstream en lenguas europeas de bajos recursos: el modelo sirve como base para SFT o LoRA en gallego, irlandes, maltes o esloveno, donde escasean modelos abiertos con cobertura nativa.
- Traduccion automatica multilingue: al cubrir 35 idiomas, puede adaptarse mediante fine-tuning para pares de traduccion dentro de la UE, incluyendo lenguas con poca representacion en corpus publicos.
- Investigacion sobre representaciones multilingues: util para estudiar transferencia entre lenguas, alineamiento de espacios de embedding o sesgos linguisticos en modelos de escala 9B.
- Generacion de texto para dominios especializados: partiendo del modelo base, se puede ajustar con corpus juridicos, administrativos o cientificos en varios idiomas para tareas de redaccion asistida.
- Base para modelos instructivos: el modelo puede servir de punto de partida para pipelines de alineamiento (SFT + DPO) que produzcan variantes instructivas con licencia Apache 2.0.
- Evaluacion comparativa de modelos abiertos: util como referencia de la familia 9B densa en benchmarks multilingues, dado su tamano manejable y licencia permisiva.
- Despliegue en infraestructura europea: la licencia Apache 2.0 facilita el uso en entornos con requisitos de soberania de datos y sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18-19 GB solo para pesos, mas overhead de activaciones y cache KV (tipicamente 20-24 GB en total segun longitud de contexto).
- VRAM estimada en cuantizacion 8 bits: alrededor de 9-10 GB para pesos.
- VRAM estimada en cuantizacion 4 bits: alrededor de 5-6 GB para pesos, con perdida de calidad no cuantificada en la informacion disponible.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para fp16 sin cuantizar; RTX 4090 (24 GB) suficiente para fp16 ajustado o 8 bits; RTX 3090/4080 con cuantizacion 4-8 bits.
- Cabe en GPU de consumo: si, con cuantizacion (RTX 3090, 4080, 4090), y en fp16 en GPUs de 24 GB con contexto moderado.
- Opciones de despliegue: transformers, text-generation-inference (TGI, segun tags), vLLM, llama.cpp y Ollama (previa conversion a GGUF, no confirmada en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| EuroLLM1.5-9B-Base | 9,15B | No disponible | 35 | Apache 2.0 | Gated en HF |
| Llama 3.1 8B Base | 8B | 128K (declarado) | Principalmente ingles y multilingue limitado | Llama 3.1 Community License | Abierto con condiciones |
| Mistral 7B Base | 7,3B | 32K (segun version) | Multilingue (mayor peso en ingles/frances) | Apache 2.0 | Abierto |
| Gemma 2 9B Base | 9B | 8K | Multilingue | Gemma Terms of Use | Abierto con condiciones |

La comparativa se limita a datos publicos de cada familia; no se dispone de resultados de benchmarks de EuroLLM1.5-9B-Base para contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Modelo base sin alineamiento instructivo: no esta disenado para seguir instrucciones ni para conversacion directa sin fine-tuning previo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin RLHF no hay mitigacion especifica.
- Sesgos potenciales derivados de los corpus de entrenamiento, cuya composicion no se detalla en la informacion disponible; cabe esperar sesgos linguisticos y culturales segun la sobrerrepresentacion de ciertos idiomas.
- Longitud de contexto no documentada: limita la planificacion de aplicaciones con ventanas largas.
- Idiomas de bajos recursos: aunque declarados, la calidad efectiva por idioma no esta cuantificada.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que anade friccion a pipelines automatizados.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar las condiciones de acceso del repositorio por si anaden clausulas adicionales.
- No se confirma soporte de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/utter-project/EuroLLM1.5-9B-Base
- Paper referenciado en tags: arxiv:2602.05879 (no verificado en la informacion disponible)
