# oxpuppy635/qwen3.5-2b-Nifty-lora

## Resumen

qwen3.5-2b-Nifty-lora es un adaptador LoRA de bajo rango publicado por el usuario oxpuppy635 sobre el modelo base DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING, una variante de la familia Qwen3.5 de 2.000 millones de parametros con arquitectura hibrida de atencion lineal y atencion completa (clase Qwen3_5ForConditionalGeneration). El adaptador se ha entrenado con QLoRA de 4 bits (NF4 con computo en bfloat16) sobre 4.000 conversaciones que incluyen trazas de razonamiento, con rango r=16, alpha=32 y una longitud maxima de secuencia de 8.192 tokens durante el entrenamiento.

El objetivo del adaptador es ajustar el estilo y el comportamiento conversacional del modelo base (marcado como heretic y uncensored, orientado a generacion sin filtros editoriales) hacia un perfil de respuesta bautizado como Nifty, manteniendo las capacidades de razonamiento con etiquetas think heredadas del modelo base. El resultado es un peso PEFT de apenas 15,6 millones de parametros (unos 0,2 GB de repositorio), distribuido tanto en formato safetensors para transformers + peft como en un adaptador GGUF independiente para aplicacion dinamica en llama.cpp.

La relevancia del artefacto es practica: permite reutilizar un modelo base de 2B ya ajustado y cuantizado en GGUF, aplicando el cambio de comportamiento en tiempo de ejecucion con --lora, sin necesidad de fusionar pesos ni de reentrenar el modelo completo. Es un ejemplo tipico de personalizacion ligera sobre modelos pequenos orientados a ejecucion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido lineal/full attention Qwen3_5ForConditionalGeneration |
| Parametros totales | 15.630.336 (solo el adaptador; el modelo base es de 2B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (longitud maxima de secuencia en entrenamiento; el contexto nativo del base no se especifica) |
| Tipos de cuantizacion | Entrenamiento en 4-bit QLoRA (NF4 + bfloat16); el adaptador se distribuye en safetensors y GGUF |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF (qwen3.5-2b-Nifty-lora.gguf) |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre un modelo base de la familia Qwen3.5 de 2B con arquitectura hibrida que combina capas de atencion lineal y capas de atencion completa, segun indica la model card al referirse a Qwen3_5ForConditionalGeneration como "2B hybrid linear/full attention architecture". El entrenamiento se realizo con QLoRA de 4 bits (NF4 con computo en bfloat16), rango 16, alpha 32, 3 epochs, sobre 4.000 conversaciones y con una longitud maxima de secuencia de 8.192 tokens. La perdida final de entrenamiento reportada es 1,3497.

Las 4.000 conversaciones incluyen trazas de razonamiento en las 4.000 (segun la model card, entrenado con etiquetas think mas la completacion), lo que refuerza el formato de razonamiento explicito del modelo base. No se detalla la composicion del dataset, el numero total de tokens vistos ni si hubo fases de RLHF o DPO posteriores. La innovacion practica del artefacto es la doble distribucion (PEFT y GGUF) que permite aplicar el adaptador dinamicamente en llama.cpp con --lora sobre cualquier cuantizacion GGUF del modelo base, evitando fusionar pesos.

## Capacidades

- Generacion de texto conversacional multi-turno, con el estilo ajustado por el adaptador Nifty.
- Razonamiento explicito mediante etiquetas think heredadas del modelo base (entrenado con trazas de razonamiento).
- Generacion de codigo y matematicas a nivel propio de un modelo de 2B, sin datos de benchmark publicados en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidad especial: perfil heretic/uncensored heredado del modelo base, orientado a reducir rechazos editoriales.
- Aplicacion dinamica del adaptador en llama.cpp (--lora) y en transformers + peft.

## Casos de uso

- Prototipado de asistentes conversacionales locales: el adaptador se aplica sobre un GGUF Q4_K_M del base de 2B y se ejecuta en llama.cpp con -ngl 99, lo que permite iterar el estilo de respuesta sin reentrenar el modelo completo.
- Personalizacion de tono y formato en produccion ligera: al ser un LoRA de 15,6M de parametros, se puede versionar y desplegar junto al base, cambiando el comportamiento conversacional sin duplicar el peso del modelo.
- Generacion creativa de historias y textos evocadores: la model card usa como ejemplo de prompt "Write an evocative story...", escenario adecuado para un modelo pequeno con ajuste de estilo.
- Razonamiento con trazas explicitas en entornos de investigacion: las etiquetas think permiten estudiar cadenas de razonamiento en un modelo de 2B ejecutable en hardware de consumo.
- Evaluacion de tecnicas QLoRA y de adaptadores GGUF: sirve como caso de estudio reproducible de entrenamiento QLoRA (r=16, alpha=32, 4.000 conversaciones) y de aplicacion dinamica de LoRA en llama.cpp.
- Despliegue en entornos con recursos limitados: el par base cuantizado + adaptador cabe en GPUs de consumo, lo que habilita asistentes offline en portatiles o estaciones de trabajo modestas.
- Experimentacion con modelos sin filtros editoriales en investigacion de seguridad y alineamiento: el perfil heretic/uncensored permite estudiar comportamientos de rechazo y sus efectos, siempre con las cautelas legales y eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta hiperparametros de entrenamiento y la perdida final (1,3497), que no es comparable con metricas de evaluacion estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,2 GB; el modelo base de 2B en bfloat16 requiere aproximadamente 4-5 GB, y en cuantizacion de 4 bits (Q4_K_M) alrededor de 1,5-2 GB, mas overhead de contexto.
- GPU recomendadas: cualquier GPU con 6-8 GB o mas para el base en bf16; para cuantizaciones de 4 bits basta con 4 GB. Modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son viables segun la cuantizacion y el lote.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM usando cuantizacion de 4 bits; el ejemplo de la model card usa -ngl 99 con Q4_K_M.
- Opciones de despliegue: llama.cpp (con --lora sobre GGUF), transformers + peft (PeftModel.from_pretrained), y por extension cualquier stack compatible con PEFT; Ollama, vLLM o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3.5-2b-Nifty-lora (este) | 15,6M (adaptador) sobre base 2B | 8.192 en entrenamiento | safetensors + GGUF LoRA | no disponible | Ajuste de estilo sobre base heretic/uncensored |
| Modelo base DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING | 2B | no disponible | safetensors + GGUF | no disponible | Sin el ajuste Nifty; mismas capacidades de base |
| Otros LoRA de la familia Qwen3.5-2B | variable | no disponible | safetensors / GGUF | variable | No se dispone de datos concretos en la informacion proporcionada |
| Modelos densos de 2B de proposito general | ~2B | variable | safetensors / GGUF | variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador hereda los sesgos y el perfil heretic/uncensored del modelo base, lo que puede producir respuestas sin filtros editoriales; requiere revision y salvaguardas propias en produccion.
- Riesgo de alucinacion propio de un modelo de 2B: la capacidad de razonamiento y de conocimiento factual es limitada en comparacion con modelos mayores.
- La perdida final de entrenamiento (1,3497) no garantiza calidad en tareas fuera del dominio de las 4.000 conversaciones usadas.
- No se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y al modelo base.
- El contexto de 8.192 tokens corresponde a la longitud de entrenamiento; el contexto nativo del base y el comportamiento mas alla de esa ventana no estan documentados.
- El adaptador solo funciona junto con el modelo base exacto indicado; aplicarlo sobre otro checkpoint puede degradar el comportamiento.
- No hay benchmarks publicados ni evaluaciones independientes; el numero de descargas (121) y likes (0) sugiere poca validacion comunitaria.
- El repositorio es de un autor individual (oxpuppy635) sin garantias de mantenimiento.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/oxpuppy635/qwen3.5-2b-Nifty-lora
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING
- Documentacion de PEFT: https://huggingface.co/docs/peft
- llama.cpp (aplicacion de LoRA GGUF con --lora): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la busqueda web papers, blogs, repos adicionales ni demos especificos de este adaptador.
