# oxpuppy635/gemma4-26b-Penny-lora

## Resumen

gemma4-26b-Penny-lora es un adaptador LoRA de bajo rango (r=16, alpha=32) publicado por el usuario oxpuppy635 sobre el modelo base OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2, una variante "heretic" y sin censura del Gemma 4 de 26B en arquitectura MoE con 4B de parametros activos (26B-A4B). El adaptador no es un modelo completo: pesa 18.585.600 parametros entrenables y se distribuye tanto en formato PEFT/safetensors como en un unico fichero GGUF LoRA pensado para aplicarse en tiempo de ejecucion con llama.cpp mediante el flag --lora.

El objetivo del autor es ajustar el comportamiento del modelo base hacia un estilo conversacional y de razonamiento concreto (denominado "Penny"), manteniendo intactos los pesos del modelo subyacente. El entrenamiento se realizo con QLoRA de 4 bits (NF4 con computo en bfloat16, incluidos los expertos MoE 3D cuantizados en NF4), sobre 4000 conversaciones con trazas de razonamiento en las etiquetas think, durante 3 epocas y con una longitud maxima de secuencia de 2048 tokens, alcanzando una perdida final de entrenamiento de 1,2432.

Es relevante ahora porque demuestra el flujo tipico de personalizacion ligera sobre modelos MoE grandes: un adaptador de apenas 0,3 GB de repositorio permite reorientar el comportamiento de un modelo de 26B sin reentrenar ni redistribuir los pesos base, y el soporte de GGUF LoRA lo hace desplegable en llama.cpp sobre cualquier cuantizacion del modelo original. Su adopcion es todavia muy baja (159 descargas, 0 likes) y la documentacion sobre licencia e idiomas es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Gemma4ForConditionalGeneration (26B-A4B) |
| Parametros totales | 18.585.600 (parametros del adaptador LoRA; el modelo base tiene 26B en arquitectura MoE) |
| Parametros activos | 4B en el modelo base (arquitectura A4B); el adaptador no define parametros activos propios |
| Longitud de contexto | 2048 tokens (longitud maxima de secuencia usada en entrenamiento); el contexto nativo del modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con computo en bfloat16 durante el entrenamiento; el adaptador se distribuye en safetensors y GGUF y se aplica sobre cuantizaciones GGUF del modelo base (por ejemplo Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF (gemma4-26b-Penny-lora.gguf) |

## Arquitectura y entrenamiento

El adaptador se construye sobre un modelo base de tipo Gemma4ForConditionalGeneration con arquitectura MoE de 26B parametros totales y 4B activos. La tecnica de ajuste es LoRA con rango 16 y alpha 32, entrenada en regimen QLoRA de 4 bits: los pesos base se cuantizan en NF4 con acumulacion y computo en bfloat16, incluyendo los expertos MoE tridimensionales en NF4. El dataset de entrenamiento consta de 4000 conversaciones, todas ellas con trazas de razonamiento (4000 de 4000), entrenadas con las etiquetas think seguidas de la completacion. Se realizaron 3 epocas con una longitud maxima de secuencia de 2048 tokens, alcanzando una perdida final de 1,2432.

No se detalla en la informacion disponible la composicion del dataset, el numero total de tokens procesados, ni si se aplicaron fases de RLHF o DPO posteriores al ajuste supervisado. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). El modelo base incorpora cuantizacion consciente del entrenamiento (QAT) segun su nombre, y el adaptador hereda ese punto de partida cuantizado.

## Capacidades

- Generacion de texto conversacional multi-turno sobre el modelo base Gemma 4.
- Razonamiento explicito mediante trazas en etiquetas think, ya que el adaptador fue entrenado especificamente con ese formato.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, no verificadas de forma independiente para este adaptador.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este adaptador.
- Soporte de agentes y razonamiento multi-paso: plausible por herencia del modelo base, sin datos especificos.
- Capacidades multilingues: no disponibles; no se documentan idiomas.
- Capacidad de vision: el modelo base es de tipo Gemma4ForConditionalGeneration, lo que sugiere soporte multimodal, pero no se confirma en la model card del adaptador.
- Modo "uncensored"/"heretic" heredado del modelo base, orientado a reducir rechazos.
- Aplicacion dinamica en tiempo de ejecucion sobre cualquier GGUF del modelo base mediante llama.cpp --lora.

## Casos de uso

- Prototipado de personajes conversacionales: el adaptador "Penny" permite dar un estilo y una voz concretos a un asistente sin reentrenar el modelo base, aplicando el LoRA en llama.cpp con --lora sobre un GGUF Q4_K_M y una ventana de 2048 tokens.
- Experimentacion con razonamiento explicito: al haberse entrenado con trazas en etiquetas think, sirve para estudiar como un adaptador ligero modifica la estructura del razonamiento del modelo base en tareas de logica o matematicas.
- Investigacion sobre alineacion y censura: al partir de una variante "uncensored/heretic", es util para comparar el comportamiento del modelo base frente al ajustado en pruebas de rechazo y seguridad.
- Despliegue en hardware de consumo: el adaptador de 0,3 GB se suma a un GGUF cuantizado del modelo base y puede ejecutarse con llama.cpp en GPUs consumer, lo que facilita probar variantes sin infraestructura dedicada.
- Fine-tuning iterativo de bajo coste: sirve como plantilla de referencia para QLoRA 4-bit sobre arquitecturas MoE con expertos cuantizados en NF4, documentando hiperparametros concretos (r=16, alpha=32, 3 epocas).
- Evaluacion comparativa de adaptadores: al distribuirse en PEFT y GGUF, permite medir el impacto de un LoRA pequeno sobre las metricas del modelo base en pipelines de evaluacion automatizada.
- Generacion creativa de narrativa: el ejemplo de la model card ("Write an evocative story...") apunta a escritura creativa y relatos, donde el ajuste de estilo del adaptador resulta mas visible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida final de entrenamiento (1,2432) tras 3 epocas, que no es comparable con metricas de evaluacion estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0,3 GB (repositorio completo), por lo que su carga adicional en VRAM es marginal.
- El requisito real lo marca el modelo base de 26B en arquitectura MoE con 4B activos: en cuantizacion Q4_K_M se estima un uso de VRAM en torno a 16-18 GB, aunque esta cifra no se confirma en la informacion disponible.
- GPU recomendadas: para el modelo base cuantizado, tarjetas con 24 GB o mas (RTX 3090, RTX 4090, A100, H100); con cuantizaciones mas agresivas podria caber en GPUs de 16 GB, sin datos confirmados.
- Cabe en GPU consumer de gama alta (RTX 4090 de 24 GB) usando GGUF Q4_K_M; en GPUs de 12-16 GB requeriria cuantizaciones mas bajas o descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (con --lora y -ngl 99), Ollama si se empaqueta el GGUF con el adaptador, y transformers + peft para la version safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-26b-Penny-lora (este) | 18,6M en adaptador; base 26B-A4B | 2048 en entrenamiento | Sin benchmarks publicados | no disponible | Hugging Face (159 descargas) |
| Modelo base OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2 | 26B-A4B | no disponible | no disponible | no disponible | Hugging Face |
| Adaptadores LoRA genericos sobre Gemma | variable | variable | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2 para funcionar.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; hay que verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- La ventana de entrenamiento es de solo 2048 tokens, lo que puede degradar el rendimiento en conversaciones o documentos mas largos que ese limite.
- El caracter "uncensored/heretic" del modelo base implica mayor riesgo de generar contenido inapropiado, sesgado o danino; requiere filtros y moderacion adicionales en produccion.
- Riesgo de alucinacion inherente al modelo base, agravado por la falta de evaluacion independiente del adaptador.
- El adaptador se entreno con solo 4000 conversaciones y 3 epocas, con perdida final de 1,2432; puede sobreajustar al estilo del dataset y reducir la diversidad de respuestas.
- Adopcion muy baja (159 descargas, 0 likes) y sin validacion de la comunidad; tratar como experimental.
- No hay datos de benchmarks que permitan estimar su calidad frente al modelo base sin adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/oxpuppy635/gemma4-26b-Penny-lora
- Modelo base: https://huggingface.co/OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
