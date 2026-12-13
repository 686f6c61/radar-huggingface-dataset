# oxpuppy635/qwen3.5-2b-Nifty-lora

## Resumen

qwen3.5-2b-Nifty-lora es un adaptador LoRA publicado por el usuario oxpuppy635 sobre el modelo base DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING, una variante de 2B parametros de la familia Qwen3.5 con arquitectura hibrida de atencion lineal y atencion completa (clase Qwen3_5ForConditionalGeneration). El adaptador no es un modelo completo: pesa 15.630.336 parametros entrenables (unos 15,6 millones) y debe aplicarse sobre el modelo base para funcionar.

El ajuste se ha realizado en bfloat16 sin cuantizar, con rango LoRA 16, alpha 32, longitud maxima de secuencia de 8192 tokens y 4000 conversaciones de entrenamiento, todas ellas con trazas de razonamiento (etiquetas think) mas la respuesta final. El resultado es un adaptador orientado a generacion conversacional y razonamiento, distribuido tanto en formato PEFT/safetensors como en un adaptador GGUF compatible con llama.cpp.

Es relevante ahora porque ejemplifica el ecosistema de adaptadores ligeros sobre modelos pequenos: permite modificar el comportamiento del modelo base sin redistribuir los pesos completos, y el formato GGUF LoRA permite aplicarlo en tiempo de ejecucion sobre cualquier cuantizacion del modelo base. La model card no documenta la licencia, los idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido con atencion lineal y atencion completa (Qwen3_5ForConditionalGeneration) |
| Parametros totales | 15.630.336 (adaptador LoRA); el modelo base tiene 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud maxima de secuencia de entrenamiento) |
| Tipos de cuantizacion | Adaptador en bfloat16; el modelo base admite cuantizaciones GGUF (Q4_K_M citada en los ejemplos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer hibrido que combina capas de atencion lineal con capas de atencion completa, segun la clase Qwen3_5ForConditionalGeneration del modelo base. El LoRA tiene rango 16 y alpha 32, con los pesos base en bfloat16 sin cuantizar. Se entreno durante 3 epocas sobre 4000 conversaciones, todas ellas con trazas de razonamiento envueltas en etiquetas think seguidas de la respuesta final, con una longitud maxima de secuencia de 8192 tokens. La perdida final de entrenamiento reportada es 1,3328.

No se documentan en la model card el volumen total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion practica del repositorio es la doble distribucion: pesos PEFT estandar para transformers y un adaptador GGUF que se puede cargar dinamicamente con la opcion --lora de llama.cpp sobre cualquier cuantizacion del modelo base, sin necesidad de fusionar pesos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con trazas explicitas: el adaptador se entreno con etiquetas think y completion, por lo que reproduce ese patron de razonamiento antes de responder.
- Hereda del modelo base las capacidades de generacion de codigo y matematicas propias de la familia Qwen3.5, aunque la model card no las detalla.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el formato de trazas think es compatible con flujos de razonamiento encadenado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: el modelo base pertenece a la linea HERETIC/UNCENSORED, orientada a reducir rechazos; no se documentan capacidades de vision ni audio.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el adaptador se aplica sobre el modelo base de 2B en una GPU consumer y permite iterar sobre el estilo de respuesta sin reentrenar el modelo completo.
- Razonamiento visible para depuracion: al haberse entrenado con trazas think, es util para experimentos donde se quiere inspeccionar el razonamiento intermedio antes de la respuesta final.
- Despliegue en local con llama.cpp: el adaptador GGUF se carga con --lora sobre una cuantizacion Q4_K_M del modelo base, lo que permite ejecutar el sistema completo en CPU o GPU de gama media.
- Experimentacion academica sobre LoRA: el repositorio sirve como ejemplo reproducible de ajuste con rango 16, alpha 32 y 4000 conversaciones para estudiar el efecto del entrenamiento con trazas de razonamiento.
- Generacion creativa de texto: el ejemplo de la model card (escritura de historias evocadoras) encaja con el uso previsto de generacion de texto libre.
- Pipelines de investigacion sobre alineacion y censura: al partir de un modelo base HERETIC/UNCENSORED, permite estudiar el comportamiento del modelo ante peticiones que otros modelos rechazan, siempre con las salvaguardas adecuadas.
- Integracion en prototipos con transformers y PEFT: el codigo de ejemplo permite cargar base y adaptador en bfloat16 con device_map automatico para pruebas en notebooks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida final de entrenamiento (1,3328), que no es comparable con MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo ocupa unos 0,3 GB en el repositorio; el modelo base de 2B en bfloat16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion Q4_K_M alrededor de 1,5-2 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas para el modelo base en bfloat16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100 no aportan ventaja significativa con un modelo de 2B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas, y en cuantizacion Q4_K_M en GPUs con 4 GB.
- Opciones de despliegue: llama.cpp (con --lora para el adaptador GGUF), transformers + peft (formato safetensors), y previsiblemente vLLM u Ollama con el modelo base fusionado, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3.5-2b-Nifty-lora (este) | 15,6 M en adaptador; base 2B | 8192 | safetensors + GGUF LoRA | no disponible | Adaptador LoRA con entrenamiento en trazas think |
| Modelo base (DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING) | 2B | no disponible | safetensors, GGUF | no disponible | Modelo completo sin el ajuste Nifty |
| Qwen3.5-2B original | 2B | no disponible | safetensors, GGUF | no disponible | Referencia de la familia sin ajuste HERETIC |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: requiere cargar el modelo base DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; hay que consultar la licencia del modelo base antes de cualquier despliegue en produccion.
- El modelo base pertenece a la linea HERETIC/UNCENSORED, disenada para reducir rechazos; esto implica un mayor riesgo de generar contenido inapropiado o danino y exige filtros y salvaguardas externas.
- Riesgo de alucinacion inherente a un modelo de 2B parametros; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- El entrenamiento se limita a 4000 conversaciones y 3 epocas, un volumen bajo que puede provocar sobreajuste al estilo del dataset y perdida de capacidades generales del modelo base.
- La perdida final de 1,3328 no es un indicador suficiente de calidad; no hay benchmarks que respalden el rendimiento.
- El autor del adaptador (oxpuppy635) no es el desarrollador del modelo base; la trazabilidad y el soporte son limitados.
- El uso de trust_remote_code=True en el codigo de ejemplo implica ejecutar codigo del repositorio; conviene revisarlo antes de usarlo en entornos de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oxpuppy635/qwen3.5-2b-Nifty-lora
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de llama.cpp (opcion --lora): https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
