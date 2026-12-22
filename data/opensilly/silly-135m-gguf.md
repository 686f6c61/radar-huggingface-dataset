# OpenSilly/Silly-135M-GGUF

## Resumen

Silly-135M-GGUF es un modelo de generacion de texto en formato GGUF publicado por OpenSilly, una organizacion que se presenta como dedicada a la "Artificial General Silliness". El modelo no incorpora entrenamiento adicional: es una cuantizacion de HuggingFaceTB/SmolLM2-135M-Instruct (Apache-2.0) en la que solo se han modificado los metadatos del GGUF (`general.name`) y la plantilla de chat por defecto, cuyo system prompt se ha cambiado a "Your name is Silly from OpenSilly.com". Los pesos subyacentes son, por tanto, los de SmolLM2-135M-Instruct, sujetos a las perdidas propias de la cuantizacion.

Con 134.515.008 parametros y variantes que van de 77,6 MB (Q4_0) a 144,8 MB (Q8_0), el modelo esta pensado para ejecutarse en navegador mediante wllama/llama.cpp y para un uso exclusivamente de entretenimiento y comedia. Su relevancia es limitada desde el punto de vista tecnico: no aporta innovaciones de arquitectura ni de entrenamiento, y su interes radica en ser un ejemplo de empaquetado ligero de un modelo pequeno para inferencia local en cliente. La model card incluye una tabla de "benchmarks" declarada explicitamente como parodia y no cientifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct; detalles de capas y dimensiones no disponibles en la informacion proporcionada) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (105,5 MB), Q2_K (88,2 MB), Q4_0 puro (77,6 MB), Q8_0 (144,8 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / wllama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros desarrollado por Hugging Face. La model card de Silly-135M indica de forma explicita que no se realizo entrenamiento ni fine-tuning adicional: los parametros aprendidos son los del modelo base, con las modificaciones derivadas de la cuantizacion. Los unicos cambios declarados son de metadatos del GGUF (`general.name` pasa a "Silly-135M (OpenSilly.com)") y la sustitucion del system prompt por defecto en `tokenizer.chat_template` por "Your name is Silly from OpenSilly.com".

No se documentan en la informacion disponible datos sobre el corpus de entrenamiento original de SmolLM2-135M-Instruct, el numero de tokens, ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica propia de este modelo: no hay decodificacion especulativa, atencion lineal ni mecanismos hibricos declarados. El valor diferencial del repositorio es exclusivamente el empaquetado en GGUF con cuatro niveles de cuantizacion y una plantilla de chat orientada a un personaje comico.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas frecuentemente incorrectas o absurdas por diseno.
- Conversacion multiturno mediante la plantilla de chat heredada de SmolLM2-135M-Instruct (`-cnv` en llama.cpp).
- Ejecucion en navegador mediante wllama y en local con llama.cpp, gracias al formato GGUF y al tamano reducido.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declara modo de razonamiento (thinking) ni capacidades de vision o audio.
- Capacidad multilingue limitada al ingles segun los metadatos (`language: en`).
- Comportamiento de personaje: el system prompt por defecto le asigna la identidad "Silly from OpenSilly.com".

## Casos de uso

- Demo de inferencia en navegador: el modelo cabe en menos de 150 MB y puede cargarse con wllama en una pagina web para mostrar generacion de texto en cliente sin backend, lo que encaja con el caso de uso declarado por el autor en opensilly.com.
- Chatbot de entretenimiento y comedia: el system prompt y la temperatura recomendada (0,85 con top_p 0,9) estan orientados a producir respuestas divertidas por su incoherencia, adecuadas para demos ludicas y no para asistencia real.
- Pruebas de integracion de pipelines GGUF: sirve como modelo minimo para validar que un entorno llama.cpp, Ollama o wllama carga correctamente un GGUF con plantilla de chat personalizada antes de desplegar modelos mayores.
- Educacion sobre cuantizacion: las cuatro variantes (Q2_K, Q4_0, Q4_K_M, Q8_0) permiten comparar en un mismo modelo el efecto del nivel de cuantizacion sobre el tamano en disco y la calidad de las respuestas.
- Prototipado de interfaces conversacionales: util para desarrollar y depurar la UI de un chat (streaming, historial, plantilla) con un modelo de bajos requisitos antes de conectar un modelo de produccion.
- Test de carga de memoria en dispositivos muy limitados: con 77,6 MB en Q4_0 puede ejecutarse en moviles, Raspberry Pi o navegadores con poca RAM para medir latencia y consumo en entornos restringidos.
- Ejemplo de derivacion de modelos: el repositorio documenta el proceso de cambiar metadatos y plantilla sobre un modelo base Apache-2.0, lo que puede servir como referencia para publicar derivaciones similares.

## Benchmarks y rendimiento

La model card incluye una tabla de "benchmarks" que el propio autor califica como "completely unscientific parody benchmark table". Los valores son satiricos y no deben interpretarse como mediciones reales. Se reproducen a continuacion solo como referencia de lo publicado, con la advertencia de que no son datos fiables:

| Benchmark (parodia) | Valor declarado para Silly-135M |
|---|---|
| SWE-bench Verified | 0,0% |
| MMLU-Pro | 2,4% |
| AIME26 | 1,0% |
| GPQA Diamond | 0,7% |
| Acknowledging Uncertainty | 0,0% |
| Inventing Historical Events | 100,0% |
| Job Replacement Risk | 0,0% |

No se han publicado resultados de benchmarks reales en la informacion disponible. Para evaluar el modelo subyacente, habria que consultar la documentacion de HuggingFaceTB/SmolLM2-135M-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; el archivo mas grande (Q8_0) ocupa 144,8 MB y el mas pequeno (Q4_0) 77,6 MB, a los que se suma la memoria del contexto y del runtime de llama.cpp.
- GPU recomendadas: no se requieren GPU; el modelo esta pensado para CPU y para ejecucion en navegador. Cualquier GPU consumer (por ejemplo, una RTX 4090) lo ejecutaria con holgura, pero no aporta ventaja practica.
- Cabe en cualquier GPU consumer, en CPU de escritorio, en moviles y en navegadores mediante wllama.
- Opciones de despliegue: llama.cpp (`llama-cli -m silly-135m-q4_k_m.gguf -cnv`), wllama para navegador, y cualquier runtime compatible con GGUF (Ollama, llama-cpp-python). No se menciona soporte especifico de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados por el autor: temperature 0,85, top_p 0,9, top_k 40, repeat_penalty 1,15, repeat_last_n 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Silly-135M-GGUF | 134,5 M | No disponible | Apache-2.0 | GGUF (Q2_K a Q8_0) | Cuantizacion de SmolLM2-135M-Instruct sin reentrenamiento; uso de entretenimiento |
| SmolLM2-135M-Instruct | 135 M | No disponible en la informacion proporcionada | Apache-2.0 | Safetensors, GGUF (comunidad) | Modelo base original de Hugging Face; mismo rendimiento real que Silly |
| SmolLM2-360M-Instruct | 360 M | No disponible en la informacion proporcionada | Apache-2.0 | Safetensors, GGUF | Misma familia, mayor capacidad; alternativa si se necesita algo mas de calidad |
| Qwen2.5-0.5B-Instruct | 0,5 B | No disponible en la informacion proporcionada | Apache-2.0 | Safetensors, GGUF | Alternativa multilingue de mayor tamano para comparar en el mismo rango de despliegue local |

La comparativa relevante es con el propio modelo base: Silly-135M no mejora las capacidades de SmolLM2-135M-Instruct, solo cambia identidad y empaquetado. Frente a SmolLM2-360M-Instruct o Qwen2.5-0.5B-Instruct, Silly es mas pequeno pero tambien menos capaz; su ventaja es el tamano minimo para demos en navegador.

## Limitaciones y advertencias

- El modelo esta declarado como "entertainment only": el autor prohibe explicitamente su uso para consejo medico, legal, financiero o de seguridad.
- Riesgo de alucinacion muy alto: la propia model card reconoce que inventa hechos, se equivoca y no reconoce incertidumbre; los ejemplos publicados incluyen errores historicos y geograficos graves.
- Capacidad de razonamiento, codigo y matematicas practicamente nula segun los datos (aunque parodicos) de la model card.
- Idiomas: solo ingles declarado en los metadatos.
- Longitud de contexto: no disponible en la informacion proporcionada; al derivar de un modelo de 135 M, no debe asumirse un contexto largo.
- La cuantizacion Q2_K y Q4_0 introduce perdidas adicionales de calidad respecto al modelo base en safetensors.
- Licencia Apache-2.0: permite uso comercial, pero la idoneidad tecnica del modelo para produccion es muy limitada.
- No hay evidencia de evaluaciones de seguridad, sesgos o red-teaming en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSilly/Silly-135M-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Demo en navegador: https://opensilly.com
- X / Twitter: https://x.com/opensillycom
