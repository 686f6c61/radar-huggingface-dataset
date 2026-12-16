# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4000.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4000.5234` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`, orientado a tareas de agente en el entorno ALFWorld (tareas domesticas de TextWorld). No es un modelo de proposito general nuevo, sino un checkpoint experimental de investigacion dentro del proyecto `imagined-experience`, cuyo objetivo es entrenar un modelo de mundo (world model) para predecir la siguiente observacion a partir de un estado y una accion, y despues aplicar aprendizaje por imitacion sobre trayectorias expertas.

El entrenamiento se estructura en dos etapas: primero 59.495 filas de world model (transiciones experto con la observacion real siguiente, mas alternativas generadas por el propio Llama-3.2-3B-Instruct sin memoria), durante 3.719 pasos (1 epoca); despues 21.335 filas expertas de ALFWorld (`osunlp/early-experience`, `alfworld/expert_sft.jsonl`), de las cuales el checkpoint publicado corresponde al paso 4.000 de una agenda de 5.234 pasos (3 epocas). El resultado reportado es una tasa de exito de 71,1 en 128 episodios del split *seen* de ALFWorld.

Su relevancia es acotada: se trata de un artefacto de investigacion con 27 descargas y 0 likes, cuyo interes principal es la reproducibilidad del pipeline de entrenamiento (configuracion, hashes de dataset y commit de git incluidos en `resume/`) mas que su uso como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune completo de `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (max length usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | no disponibles (heredados del modelo base, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: transformer decoder-only denso con 3.606.752.256 parametros. El ajuste es completo (no LoRA ni adaptador), realizado con LlamaFactory SFT, learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW 8-bit, longitud maxima 4.096 tokens y semilla 0.

El pipeline tiene dos etapas encadenadas. La etapa 1 (`WM.3719.3719`) entrena un world model con 59.495 filas de pares (estado, accion) -> siguiente observacion, combinando transiciones expertas con la observacion real siguiente y alternativas propuestas por Llama-3.2-3B-Instruct ejecutando el mismo simulador sin memoria (`MEMOSIM_MEMORY=none`). Se completa 1 epoca en 3.719 pasos. La etapa 2 (`IL.4000.5234`) parte de los pesos de la etapa 1 y aplica imitacion sobre 21.335 filas expertas (`osunlp/early-experience`, `alfworld/expert_sft.jsonl`), con 3 epocas planificadas en 5.234 pasos; el checkpoint publicado es una instantanea en el paso 4.000, es decir, a mitad de la agenda. El lote efectivo es de 16 filas por paso, donde un paso equivale a una actualizacion del optimizador.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas domesticas de ALFWorld (TextWorld).
- Prediccion de transiciones de entorno (world model): dado un estado y una accion, estimar la siguiente observacion.
- Ejecucion de politicas de agente de un solo turno por paso en el simulador, con horizonte de hasta 50 pasos.
- Aprendizaje por imitacion de trayectorias expertas del benchmark ALFWorld.
- Capacidades generales heredadas de Llama-3.2-3B-Instruct (generacion, codigo, matematicas basicas, tool calling), aunque no han sido evaluadas ni verificadas tras el fine-tune.
- Capacidades multilingues: no disponibles (no declaradas).
- No se declara soporte de vision, audio, modo thinking ni etiquetas think.

## Casos de uso

- Investigacion en world models para agentes: el modelo sirve para estudiar si predecir la siguiente observacion antes de actuar mejora la politica resultante, comparando la rama `IWMnomem` con otras ramas del proyecto `imagined-experience`.
- Reproduccion de experimentos de ALFWorld: el repo incluye `resume/` con configuracion exacta, hashes de dataset y commit de git, lo que permite replicar el entrenamiento paso a paso.
- Evaluacion de politicas de agente en entornos TextWorld: con 71,1 de exito en 128 episodios del split *seen* (50 pasos, temperatura 0,4), es util como linea base para comparar metodos de planificacion o memoria.
- Analisis de ablaciones de memoria: la rama `IWMnomem` (sin memoria en el simulador) permite medir el impacto de eliminar el estado de memoria en la generacion de transiciones sinteticas.
- Estudio de sobreajuste en SFT de dos etapas: al ser un checkpoint intermedio (paso 4.000 de 5.234), permite analizar la curva de rendimiento entre la etapa de world model y la de imitacion.
- Docencia y formacion en pipelines de fine-tune completo: ejemplo real de LlamaFactory SFT con bf16, paged AdamW 8-bit y schedule coseno documentado con semilla y configuracion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split *seen*) | Tasa de exito | 71,1 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en el paso 4.000 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para contexto de 4.096 tokens.
- En cuantizacion de 8 bits: aproximadamente 3,6-4 GB de pesos; en 4 bits: aproximadamente 1,8-2 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluacion a gran escala; RTX 4090 (24 GB) para inferencia en bf16 con holgura.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en bf16, y en tarjetas de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (formato safetensors nativo).
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_IWMnomem...`) | 3,6 B | 4.096 | 71,1 (128 episodios, *seen*) | llama3.2 | Hugging Face, 27 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,6 B | 128.000 | no disponible en ALFWorld | llama3.2 | Hugging Face, ampliamente disponible |
| Otros fine-tunes de ALFWorld sobre Llama-3.2-3B | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa con alternativas especificas de ALFWorld no esta disponible en la informacion proporcionada; el unico punto de referencia claro es el modelo base, cuya tasa de exito en ALFWorld no se reporta.

## Limitaciones y advertencias

- Modelo de investigacion con 27 descargas y 0 likes; no hay evidencia de validacion externa ni de uso en produccion.
- El checkpoint es una instantanea intermedia (paso 4.000 de 5.234 de la etapa 2), no el modelo final de la agenda de entrenamiento.
- La evaluacion se limita a 128 episodios del split *seen* de ALFWorld; no hay datos sobre el split *unseen* ni sobre generalizacion fuera de TextWorld.
- El entrenamiento se hizo con longitud maxima de 4.096 tokens, muy por debajo del contexto nativo de Llama 3.2 (128.000 tokens); el comportamiento con contextos largos no esta verificado.
- Idiomas soportados no declarados; el fine-tune se realizo sobre datos en ingles de ALFWorld, por lo que el rendimiento multilingue puede degradarse respecto al modelo base.
- Licencia `llama3.2`: impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Llama; no es una licencia permisiva tipo Apache 2.0.
- Riesgo de alucinacion en la prediccion de observaciones del world model: las transiciones sinteticas se generaron con el propio modelo sin memoria, lo que puede introducir sesgos y errores sistematicos en el entrenamiento.
- El pipeline depende de un simulador externo (ALFWorld/TextWorld) y de un formato de prompt especifico; fuera de ese entorno el modelo puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de filas expertas: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
