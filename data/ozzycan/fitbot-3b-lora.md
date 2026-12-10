# Ozzycan/FitBot-3B-lora

## Resumen

FitBot-3B-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario Ozzycan sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Se trata de un ajuste fino supervisado (SFT) mediante la librería TRL, empaquetado con PEFT 0.21.2 y distribuido en formato safetensors con un tamano de repositorio de aproximadamente 0,2 GB, lo que corresponde exclusivamente a los pesos del adaptador y no al modelo completo. El modelo se etiqueta para la tarea de generacion de texto con proposito conversacional.

La relevancia de esta publicacion es limitada y de caracter experimental: cuenta con 21 descargas y ningun "me gusta" en el momento de la consulta, y la model card es la plantilla por defecto de Hugging Face sin secciones completadas. No se documentan el conjunto de datos de entrenamiento, los hiperparametros, la licencia, los idiomas objetivo ni resultados de evaluacion. Cualquier uso en produccion requeriria una evaluacion independiente por parte del integrador.

El interes tecnico reside en su naturaleza de adaptador sobre un modelo base bien conocido (Qwen2.5-3B-Instruct), lo que permite aplicar el ajuste sobre una instancia del modelo base con un coste de almacenamiento minimo y potencialmente fusionar los pesos para su despliegue. El nombre "FitBot" sugiere una especializacion en el dominio del fitness, aunque esta orientacion no se confirma en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only (Qwen2.5-3B-Instruct) |
| Parametros totales | no disponible (adaptador; el modelo base Qwen2.5-3B-Instruct tiene 3,09 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-3B-Instruct soporta hasta 32 768 tokens nativos (hasta 131 072 con YaRN) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion GGUF/AWQ/GPTQ por separado) |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 es multilingue (chino, ingles y otros) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.21.2, TRL, Transformers |
| Tipo de ajuste | SFT (supervised fine-tuning) con LoRA |
| Tamano del repositorio | ~0,2 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La arquitectura subyacente es la del transformer decoder-only de Qwen2.5-3B-Instruct, con atencion por causalidad estandar, RoPE y capas de atencion con query/key/value projections; el adaptador introduce matrices de bajo rango en las proyecciones seleccionadas, aunque no se especifica en la model card que modulos se adaptaron ni el rango (r) o el alpha empleados. El entrenamiento se realizo con TRL en modo SFT, segun las etiquetas del repositorio, pero no se documentan el numero de tokens de entrenamiento, la composicion del dataset, el regimen de precision (fp16, bf16, fp32) ni si hubo etapas posteriores de alineamiento como DPO o RLHF.

No se declara ninguna innovacion tecnica adicional: no hay decodificacion especulativa, atencion lineal ni mecanismos hibridos propios. La unica informacion verificable sobre el procedimiento es la version de PEFT (0.21.2) y la referencia generica al calculo de emisiones de Lacoste et al. (2019) que aparece en la plantilla de la model card, sin datos de hardware, horas de computo ni proveedor.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento basico y respuesta a instrucciones, condicionado por el ajuste SFT realizado.
- Generacion de codigo y matematicas a nivel del modelo base de 3B, sin mejoras documentadas especificas.
- Soporte potencial de tool calling y function calling heredado del modelo base (Qwen2.5-Instruct incluye plantillas para ello), aunque no se verifica en el adaptador.
- Capacidades multilingues heredadas del modelo base, sin idiomas declarados en la model card.
- Especializacion probable en dominio fitness segun el nombre del modelo, no confirmada documentalmente.
- No se documentan modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Prototipado de asistentes conversacionales de fitness: el adaptador puede cargarse sobre Qwen2.5-3B-Instruct para experimentar con respuestas especializadas en rutinas de ejercicio, nutricion o seguimiento de habitos, con un coste de almacenamiento de solo 0,2 GB adicionales.
- Evaluacion de tecnicas de ajuste LoRA: util como caso de estudio para comparar el efecto de un SFT ligero sobre un modelo base conocido, midiendo deriva y calidad respecto al original.
- Despliegue en entornos con recursos limitados: al fusionar el adaptador con el modelo base de 3B, es viable la inferencia en GPUs de consumo con cuantizacion a 4 bits, adecuado para demos locales.
- Generacion de contenido de divulgacion deportiva: redaccion de planes de entrenamiento o explicaciones de ejercicios, siempre con revision humana dada la ausencia de evaluacion.
- Base para un ajuste posterior: el adaptador puede servir como punto de partida para un DPO o un ajuste adicional con datos propios del dominio, aprovechando que los pesos base permanecen intactos.
- Investigacion sobre sesgos en dominios de salud y bienestar: permite analizar como un SFT especifico modifica el tono y la precision de las recomendaciones frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo fusionado: aproximadamente 6-7 GB en fp16 para los 3,09 mil millones de parametros, y alrededor de 2-2,5 GB en cuantizacion de 4 bits.
- El adaptador por si solo ocupa unos 0,2 GB y requiere cargar el modelo base completo para su uso.
- GPU recomendadas: A100 o H100 para despliegues con concurrencia alta; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 de una sola instancia.
- Cabe en GPUs de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits (por ejemplo RTX 3060 Ti, RTX 4060 Ti) y en 12-16 GB para fp16.
- Opciones de despliegue: vLLM y TGI tras fusionar el adaptador con el modelo base; llama.cpp u Ollama requiriendo conversion previa a GGUF; transformers con PEFT para cargar el adaptador directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ozzycan/FitBot-3B-lora | Adaptador sobre 3,09B | no disponible (base: 32 768) | no disponible | safetensors (LoRA) | Hugging Face, 21 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32 768 (131 072 con YaRN) | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 131 072 | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, muy extendido |
| google/gemma-2-2b-it | 2,61B | 8 192 | Gemma Terms of Use | safetensors, GGUF | Hugging Face, muy extendido |

La comparacion directa es limitada porque FitBot-3B-lora es un adaptador y no un modelo autonomo: su rendimiento depende enteramente del modelo base y del ajuste realizado, del que no hay evaluacion publica. Frente a las alternativas, carece de licencia declarada y de documentacion de entrenamiento, lo que supone una desventaja clara para uso en produccion.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla por defecto, sin datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no disponible: no puede asumirse permiso para uso comercial; es necesario contactar con el autor o tratar el artefacto como no licenciado.
- Riesgo elevado de alucinacion y de deriva respecto al modelo base, al no existir evaluacion que cuantifique la degradacion.
- Posible especializacion en fitness no verificada, con riesgo de respuestas poco fiables en dominios sensibles como salud o nutricion.
- Idiomas soportados sin declarar; el comportamiento multilingue puede diferir del modelo base.
- Sesgos desconocidos: no se documenta filtrado de datos ni evaluacion de sesgos.
- Al ser un adaptador, requiere gestionar versiones del modelo base y de PEFT (0.21.2) para garantizar la compatibilidad de carga.
- No apto para produccion sin una evaluacion independiente y sin una licencia clara que lo respalde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ozzycan/FitBot-3B-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Calculadora de impacto de ML (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper de referencia sobre emisiones: https://arxiv.org/abs/1910.09700
