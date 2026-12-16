# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el benchmark ALFWorld (tareas domésticas de TextWorld), publicado por el usuario patrickamadeus dentro del repositorio de investigación `imagined-experience`. El modelo corresponde al paso 500 de 5.234 de la segunda etapa de entrenamiento (etapa de imitación con filas expertas), tras haber completado íntegramente una primera etapa de modelado del mundo (world model) sobre 59.495 filas.

El interés de este checkpoint es metodológico: documenta un experimento de ablación (brazo `IWMnomem`) en el que se entrena primero al modelo para predecir la siguiente observación dado un estado y una acción, y después se le ajusta con transiciones expertas de ALFWorld. El autor reporta una tasa de éxito de 72,7 sobre 128 episodios del split visto de ALFWorld, aunque se trata de un snapshot a mitad de schedule, no de un modelo final.

Es un modelo de 3.606.752.256 parámetros en formato safetensors, con el contexto nativo de la familia Llama 3.2 (hasta 128k tokens en el modelo base, aunque el entrenamiento se realizó con longitud máxima de 4.096 tokens). No está pensado como modelo de propósito general, sino como artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usó max length 4.096 tokens (el modelo base Llama 3.2 3B soporta hasta 128k) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible en la model card (heredados del modelo base Llama 3.2, multilingüe oficial: inglés, alemán, francés, italiano, portugués, hindi, español, tailandés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 7,2 GB) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only estándar de Llama 3.2 3B, sin modificaciones estructurales. El ajuste es un full fine-tune realizado con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas encadenadas:

- **Etapa 1 (`WM.3719.3719`)**: 3.719 pasos completos (1,00 época) sobre 59.495 filas de world model, con la tarea `(estado, acción) -> siguiente observación`. Las filas combinan transiciones expertas con la observación real siguiente y alternativas generadas por Llama-3.2-3B-Instruct con el mismo simulador sin memoria (`MEMOSIM_MEMORY=none`). Batch efectivo de 16 filas por paso.
- **Etapa 2 (`IL.500.5234`)**: ajuste de imitación sobre 21.335 filas expertas de ALFWorld (`osunlp/early-experience`, `alfworld/expert_sft.jsonl`). El checkpoint publicado es el paso 500 de un schedule de 5.234 pasos (0,37 épocas), inicializado desde la etapa 1.

El nombre del repositorio codifica benchmark, modelo, brazo de ablación, batch y estado de cada etapa (`LABEL.paso.pasos`; números iguales indican etapa finalizada). El estado del optimizador no se publica; la carpeta `resume/` contiene configuración exacta, hashes del dataset y commit de git.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas domésticas de ALFWorld (TextWorld): manipulación de objetos, navegación entre habitaciones, acciones de inventario.
- Modelado del mundo: predicción de la siguiente observación dado un estado y una acción (capacidad entrenada explícitamente en la etapa 1).
- Ejecución de políticas de agente multi-paso: el autor evalúa con 50 pasos por episodio, temperatura 0.4.
- Capacidades heredadas del modelo base Llama 3.2 3B-Instruct: instrucciones, código, matemáticas básicas y tool calling (no verificadas específicamente tras el fine-tune).
- Capacidades multilingües: no documentadas en la model card; se asumen las del modelo base.
- No se documenta soporte de visión, audio, modo thinking ni function calling específico tras el ajuste.

## Casos de uso

- **Investigación en agentes basados en modelos de lenguaje**: el checkpoint sirve como punto de comparación en ablaciones sobre modelado del mundo previo al ajuste de imitación; permite reproducir el brazo `IWMnomem` con la configuración exacta en `resume/`.
- **Evaluación de políticas en ALFWorld**: el modelo puede desplegarse como agente en el entorno ALFWorld para medir tasa de éxito con el protocolo del autor (128 episodios del split visto, semillas 1000+, 50 pasos, temperatura 0.4), donde reporta 72,7.
- **Simulación de transiciones para planificación**: gracias a la etapa de world model, el modelo puede predecir la siguiente observación dado un estado y una acción, útil para búsqueda en árbol o rollouts sintéticos en entornos TextWorld.
- **Generación de datos sintéticos de transiciones**: el modelo puede proponer observaciones alternativas para aumentar datasets de entrenamiento de agentes, replicando el procedimiento usado en la etapa 1.
- **Estudio de olvido catastrófico y transferencia**: al ser un full fine-tune de un modelo instruct pequeño, permite analizar cuánto del comportamiento instruct general se conserva tras el ajuste en un dominio estrecho.
- **Prototipado de agentes domésticos en entornos textuales**: para desarrolladores que quieran un agente de bajo coste (3B parámetros) que opere sobre entornos tipo TextWorld antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| ALFWorld (split visto) | Tasa de exito | 72,7 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0.4, checkpoint paso 500 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos, más KV cache; en la práctica unos 8-10 GB para contexto moderado (4.096 tokens).
- En cuantización de 8 bits: aproximadamente 3,6-4 GB de pesos; en 4 bits: aproximadamente 2-2,5 GB (no se publican cuantizaciones oficiales, habría que generarlas).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para bf16 (RTX 3060 Ti/3070/4060 Ti 16GB, RTX 4080, RTX 4090); A100/H100 para evaluación a gran escala o batches grandes.
- Cabe en GPU de consumo: sí, en GPUs de 8-12 GB con bf16 y contexto moderado; en 4-8 GB si se cuantiza.
- Opciones de despliegue: vLLM, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión), TGI. El formato publicado es safetensors, compatible directamente con transformers y vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMnomem) | 3,6B | No disponible (entrenado a 4.096) | ALFWorld visto: 72,7 | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | No evaluado en ALFWorld en la información disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de osunlp/early-experience | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.234 en la etapa 2, 0,37 épocas), no un modelo final; el rendimiento puede mejorar o degradarse en pasos posteriores.
- El único resultado reportado es en el split visto de ALFWorld con 128 episodios; no hay evaluación en split no visto ni en otros benchmarks, por lo que la generalización es desconocida.
- El ajuste es específico de dominio (tareas domésticas de TextWorld); es previsible degradación de capacidades generales del modelo instruct base (código, matemáticas, conversación abierta), aunque no se cuantifica.
- Riesgo de alucinación en observaciones predichas por el world model: las transiciones generadas pueden no ser fieles al simulador.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (atribución, límite de 700 millones de usuarios mensuales, política de uso aceptable); requiere revisión legal antes de producción.
- No se publican cuantizaciones ni versiones GGUF; el despliegue en entornos con llama.cpp u Ollama requiere conversión manual.
- No hay información sobre sesgos, idiomas efectivamente soportados tras el fine-tune ni evaluación de seguridad.
- El estado del optimizador no está en el repo, por lo que la reanudación exacta del entrenamiento depende de la configuración en `resume/` y no del checkpoint en sí.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.500.5234
- Repositorio de investigación: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience (archivo `alfworld/expert_sft.jsonl`)
- Referencia de evaluación: verl-agent (protocolo de validación con semillas 1000+)
