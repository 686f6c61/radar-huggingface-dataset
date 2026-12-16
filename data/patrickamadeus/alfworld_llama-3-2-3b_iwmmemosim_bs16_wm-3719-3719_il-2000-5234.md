# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.2000.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre tareas del entorno ALFWorld (TextWorld, tareas domesticas en texto). Lo publica el usuario `patrickamadeus` como parte de un experimento de investigacion sobre modelos del mundo ("imagined experience") y memoria simulada (MemoSim), no como un modelo de proposito general.

El entrenamiento consta de dos etapas: primero una fase de "world model" (59.495 filas de transiciones estado+accion -> siguiente observacion, completada en 3.719 pasos) y despues una fase de imitation learning con 21.335 filas expertas de ALFWorld. Los pesos publicados corresponden al paso 2.000 de una agenda de 5.234 pasos en esta segunda etapa, es decir, un snapshot a mitad de entrenamiento (1,50 epocas sobre las filas expertas).

Su relevancia es acotada: sirve como artefacto reproducible de un ablation de investigacion (se incluye `resume/` con configuracion, hashes de dataset y commit de git) y como punto de partida para quien quiera reproducir o continuar el experimento. No es un modelo recomendado para uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (~3,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (heredados del modelo base, no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Etapa de entrenamiento | Paso 2.000 de 5.234 (snapshot intermedio) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3,6 mil millones de parametros. Se entrena con LlamaFactory en modo SFT, learning rate 1e-5, agenda coseno con 3 % de warmup por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso de optimizador.

El entrenamiento tiene dos etapas encadenadas. La primera, denominada `WM` (world model), usa 59.495 filas de transiciones `(estado, accion) -> siguiente observacion`, combinando transiciones expertas reales con alternativas generadas por el propio Llama-3.2-3B-Instruct mediante MemoSim r2 (descrito como Qwen3.8-27B-FP8 con memoria completa). Esta etapa se completa en 3.719 pasos (1,00 epoca). La segunda, `IL` (imitation learning), usa 21.335 filas expertas liberadas de ALFWorld (`osunlp/early-experience`, fichero `alfworld/expert_sft.jsonl`); la agenda completa es de 5.234 pasos (1,50 epocas) y los pesos publicados son el snapshot del paso 2.000. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas domesticas de ALFWorld (TextWorld): interpretar observaciones textuales y emitir acciones.
- Modelado del mundo: predecir la siguiente observacion a partir de un estado y una accion (capacidad entrenada en la etapa `WM`).
- Seguimiento de instrucciones heredado del modelo base Llama-3.2-3B-Instruct (no verificado tras el ajuste fino).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base lo soporta; el ajuste fino no lo declara).
- Soporte de agentes y razonamiento multi-paso: si, orientado a agentes de texto en el entorno ALFWorld (hasta 50 pasos por episodio en la evaluacion).
- Capacidades multilingues: no disponibles (no declaradas).
- Capacidades especiales: ninguna adicional (sin vision, audio ni modo de pensamiento).

## Casos de uso

- Reproduccion de investigacion en agentes de texto: el checkpoint permite reproducir el ablation IWM/MemoSim del repositorio `imagined-experience`, ya que `resume/` incluye configuracion exacta, hashes de dataset y commit de git.
- Evaluacion de modelos del mundo en entornos textuales: se puede usar la etapa `WM` para medir la calidad de prediccion de la siguiente observacion en transiciones de ALFWorld.
- Punto de partida para continuar el entrenamiento: al ser un snapshot del paso 2.000 de 5.234, sirve para reanudar la agenda de imitation learning si se dispone de los datos expertos.
- Agente de resolucion de tareas domesticas en simulador: con 78,9 % de exito en 128 episodios del split seen de ALFWorld, es util como baseline en experimentos de planificacion textual.
- Generacion de datos sinteticos de transiciones: el modelo puede proponer observaciones alternativas para aumentar datasets de world models, tal como se hizo en la etapa `WM` con MemoSim.
- Estudio de degradacion por ajuste fino: comparar este checkpoint con el Llama-3.2-3B-Instruct original permite medir cuanto se pierde en capacidades generales tras el SFT especializado.
- Baseline de bajo coste en benchmarks de agentes: con 3,6 B de parametros se puede ejecutar en una sola GPU consumer para iterar rapidamente antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 78,9 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos del paso 2.000 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas cache KV y activaciones; en la practica, entre 8 y 10 GB para contextos moderados.
- En cuantizacion de 8 bits: aproximadamente 3,6-4 GB de pesos; en 4 bits: aproximadamente 2-2,5 GB. No se publican cuantizaciones oficiales, pero al ser arquitectura Llama 3.2 3B son convertibles con herramientas estandar.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4090); para entrenamiento o lotes grandes, A100/H100. En consumer GPU cabe con holgura en RTX 4090 y en RTX 3090/4080.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), transformers con safetensors. No se proporcionan recetas especificas en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el repositorio ocupa 7,2 GB porque incluye pesos en safetensors; el estado del optimizador no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMmemosim) | 3,6 B | 4.096 (entrenamiento) | 78,9 % exito en ALFWorld seen (128 episodios) | llama3.2 | Hugging Face, 24 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128 K (nativo, segun documentacion de Meta; no verificado aqui) | No evaluado en ALFWorld en la informacion disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de 3B ajustados para agentes (p. ej. variantes SFT de Llama 3.2 3B) | ~3-4 B | variable | no disponible | variable | variable |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada; el unico dato de rendimiento es el 78,9 % en ALFWorld seen de este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.234): el entrenamiento no ha finalizado y el rendimiento puede mejorar o degradarse respecto al modelo final.
- Especializacion estrecha: el ajuste fino esta orientado a ALFWorld y a prediccion de transiciones; las capacidades generales de chat, codigo o matematicas pueden haberse degradado respecto al modelo base.
- Riesgo de alucinacion: como todo modelo de 3,6 B, puede generar observaciones o acciones plausibles pero incorrectas en entornos fuera de distribucion.
- Contexto limitado a 4.096 tokens en entrenamiento; no se garantiza el comportamiento del modelo base con contextos mas largos.
- Idiomas soportados no declarados; no hay evidencia de rendimiento multilingue tras el ajuste fino.
- Licencia llama3.2: restricciones de la Llama 3.2 Community License, incluida la politica de uso aceptable y requisitos de atribucion ("Built with Llama"); revisar antes de uso comercial.
- El modelo se publica sin estado del optimizador ni pipeline declarado; la infraestructura de reanudacion depende de los ficheros en `resume/` del repositorio de entrenamiento.
- El autor no proporciona datos de sesgos; al derivar de Llama 3.2, hereda los sesgos del modelo base.
- Uso en produccion no recomendado sin evaluacion adicional: el checkpoint esta pensado como artefacto de investigacion reproducible.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.2000.5234
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`, ficheros `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto: `osunlp/early-experience` (fichero `alfworld/expert_sft.jsonl`)
