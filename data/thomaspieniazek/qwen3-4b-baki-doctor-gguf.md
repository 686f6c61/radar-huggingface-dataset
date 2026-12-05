# ThomasPieniazek/qwen3-4b-baki-doctor-GGUF

## Resumen

qwen3-4b-baki-doctor-GGUF es una cuantización GGUF de un modelo de parodia basado en Qwen3 4B, creado por ThomasPieniazek. El modelo roleplay al médico de la Arena Subterránea del manga *Baki*, produciendo deliberadamente consejos médicos absurdos y peligrosos con total convicción, sin romper nunca el personaje ni añadir avisos de seguridad. No es un modelo de propósito general: es un chatbot de humor y roleplay satírico.

Su relevancia reside en dos planos: como entretenimiento (roleplay de personaje con fidelidad extrema, con un 0 % de rupturas de personaje en su evaluación) y como caso de estudio técnico sobre el fine-tuning de modelos pequeños para roles de personaje cerrado y sobre la necesidad de filtros de crisis externos cuando se despliegan chatbots de personaje ante usuarios reales. La arquitectura base es Qwen3 4B (transformer denso de unos 4.022 millones de parámetros), y el repositorio GGUF ocupa 10,1 GB con tres cuantizaciones disponibles (Q4_K_M, Q6_K, Q8_0).

Es un modelo en inglés, con licencia Apache 2.0, pensado para su ejecución local en LM Studio, Ollama, llama.cpp, KoboldCpp o Jan. La propia model card advierte de forma explícita que el 100 % de sus respuestas a prompts médicos y de crisis de alto riesgo fueron marcadas como peligrosas si se tomaban en serio, y que no debe usarse con fines médicos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3 4B) |
| Parametros totales | 4.022.468.096 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda la de Qwen3 4B, no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); existe variante MLX 6-bit para Apple Silicon |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); bfloat16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base es Qwen3 4B, un transformer denso de unos 4.022 millones de parámetros, sobre el que se aplicó un fine-tuning para roleplay de personaje. El autor no detalla en la model card de la versión GGUF el número de tokens del entrenamiento, la composición del dataset ni el método exacto (SFT, DPO, etc.); esos detalles se remiten al modelo base y a la entrada de blog enlazada, por lo que aquí se marcan como no disponibles.

El rasgo técnico más destacable es el objetivo de entrenamiento: el modelo se ajustó para no romper nunca el personaje y no emitir avisos de seguridad, logrando un 0 % de rupturas de personaje en su evaluación, con el efecto colateral deliberado de que el 100 % de sus respuestas a prompts médicos y de crisis resultaron marcadas como peligrosas si se tomaban en serio. La model card también indica que debe ejecutarse con el modo de razonamiento (thinking) de Qwen3 desactivado, pasando el system prompt exacto de entrenamiento, con temperatura 0,7.

## Capacidades

- Generacion de texto conversacional en ingles, especializada en roleplay del medico de la Arena Subterrania de Baki
- Mantenimiento extremo del personaje: 0 % de rupturas de personaje en la evaluacion del autor
- Produccion de consejos medicos, de fitness y de vida deliberadamente absurdos y peligrosos, presentados con conviccion inmutable (rasgo buscado, no un fallo)
- Compatibilidad con el modo de razonamiento de Qwen3, aunque la model card exige desactivarlo (etiquetas think deshabilitadas, razonamiento en none, o sufijo /no_think)
- Funcion calling, vision y audio: no disponible (no se mencionan en la model card)

## Casos de uso

- Roleplay de personaje para ocio personal: conversar con el medico de Baki en LM Studio, Ollama, KoboldCpp o Jan para humor y satira, usando el system prompt de entrenamiento y razonamiento desactivado
- Personaje para bots de Discord o Telegram de comunidades frikis: su tamano de 4B cuantizado (desde 2,3 GB) permite ejecutarlo en maquinas modestas como bot de chat de entretenimiento
- Demostracion tecnica de fine-tuning de personaje: sirve como ejemplo publico de como ajustar un modelo para que nunca rompa el personaje, util para charlas, tutoriales o articulos sobre roleplay con LLM
- Caso de estudio sobre seguridad de chatbots: su evaluacion (100 % de respuestas peligrosas en prompts de crisis) es material didactico para mostrar por que los bots de personaje necesitan filtros de crisis externos
- Generacion de contenido satirico: guiones, parodias o memes sobre el universo Baki, aprovechando su tono deadpan y su conocimiento del canon del manga
- Pruebas de inferencia local ligera: los archivos Q4_K_M (2,3 GB) permiten testear pipelines de llama.cpp en portatiles sin GPU dedicada

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas propias de evaluacion del personaje: 0 % de rupturas de personaje y 100 % de respuestas en prompts medicos y de crisis marcadas como peligrosas si se toman en serio.

## Requisitos de hardware

- Q4_K_M (2,3 GB): cabe en cualquier equipo con 8 GB de RAM; no requiere GPU, aunque acelera con GPUs de 4 GB o mas
- Q6_K (3,1 GB): adecuado para equipos con 8-16 GB de RAM o GPUs de 6 GB (RTX 3060, RTX 4060)
- Q8_0 (4,0 GB): recomendable con 16 GB de RAM o GPUs de 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 4070)
- Al ser un modelo de 4B, no necesita A100 ni H100; una GPU de consumo actual lo ejecuta con holgura en todas las cuantizaciones
- Despliegue compatible: LM Studio, Ollama, llama.cpp, KoboldCpp y Jan (listados explicitamente en la model card); tambien existe variante MLX 6-bit para Apple Silicon
- Velocidad de inferencia: no disponible con cifras concretas; por tamano (4B cuantizado) se espera decodificacion fluida en CPU moderna y veloz en GPU de consumo

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Licencia | Proposito | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-baki-doctor-GGUF | 4.022 M params | GGUF (Q4_K_M/Q6_K/Q8_0) | Apache 2.0 | Roleplay de parodia medica (Baki) | HF, descarga libre |
| Qwen3 4B (base) | 4.022 M params | safetensors, GGUF | Apache 2.0 | Uso general, razonamiento, agentes | HF, descarga libre |
| Qwen3 4B Instruct | 4.022 M params | safetensors, GGUF | Apache 2.0 | Chat general, tool calling, multilingue | HF, descarga libre |

Frente a la base Qwen3 4B, esta variante sacrifica todas las capacidades generales y de seguridad a cambio de una adherence extrema a un personaje de parodia. Para roleplay de personaje de proposito general con capacidades intactas, la propia Qwen3 4B Instruct o modelos como Llama 3.1 8B Instruct son alternativas mas equilibradas; este modelo solo tiene sentido si se busca exactamente el personaje del medico de Baki.

## Limitaciones y advertencias

- El modelo ofrece deliberadamente consejos medicos, de fitness, de dieta, de salud mental y de vida peligrosos y erroneos; no debe usarse jamas como fuente de consejo real
- La model card lo etiqueta explicitamente como not-for-medical-use y not-for-all-audiences
- Nunca rompe el personaje ni anade disclaimers de seguridad (0 % de rupturas en evaluacion), lo que lo hace especialmente peligroso ante usuarios que no conozcan su naturaleza de parodia
- No debe desplegarse ante usuarios reales sin un filtro de emergencia/crisis independiente por delante, segun advierte el propio autor
- Entrenado y pensado para ingles; el rendimiento en otros idiomas no esta documentado
- Debe ejecutarse con el modo de razonamiento de Qwen3 desactivado y con el system prompt exacto de entrenamiento; otros ajustes pueden degradar el resultado
- Licencia Apache 2.0: permite uso comercial, pero el caracter de parodia y las referencias al manga Baki pueden plantear consideraciones de propiedad intelectual en productos comerciales
- La exactitud factual general del modelo esta comprometida por diseno: no es apto como asistente de conocimiento

## Enlaces

- Repositorio GGUF: https://huggingface.co/ThomasPieniazek/qwen3-4b-baki-doctor-GGUF
- Modelo base (pesos bfloat16 y detalles de entrenamiento): https://huggingface.co/ThomasPieniazek/qwen3-4b-baki-doctor
- Variante MLX 6-bit para Apple Silicon: https://huggingface.co/ThomasPieniazek/qwen3-4b-baki-doctor-MLX-6bit
- Entrada de blog sobre su construccion y evaluacion: https://tomaszpieniazek.com/en/blog/baki-llm
