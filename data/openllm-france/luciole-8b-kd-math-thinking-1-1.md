# OpenLLM-France/Luciole-8B-KD-Math-Thinking-1.1

## Resumen

Luciole-8B-KD-Math-Thinking-1.1 es un modelo de lenguaje causal de 8.360.209.920 parametros (~8,36B) desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a traves del programa France 2030. Se trata de un ajuste fino con alineacion de Luciole-8B-KD-Math-Base, orientado a instrucciones con trazas de razonamiento (modo thinking) y con enfasis en matematicas, ciencia, codigo, chat general, RAG y traduccion.

El modelo se entrena en dos fases: un SFT supervisado sobre 2,6 millones de muestras con trazas de pensamiento y una fase posterior de alineacion con DPO sobre 103.000 pares de preferencia, ambas con longitud maxima de secuencia de 16.384 tokens. Los pesos se publican bajo licencia Apache 2.0 junto con la receta de entrenamiento y el dataset de post-entrenamiento, lo que lo convierte en un bloque abierto relevante para investigacion en idiomas frances e ingles y para proyectos que necesitan un modelo de ~8B con modo de razonamiento y contexto de 16K.

Su relevancia actual reside en que es la primera iteracion post-entrenada de la familia Luciole-8B-KD-Math, con un enfoque poco comun en el ecosistema abierto: publicar conjuntamente pesos, datos y receta, y priorizar el razonamiento explicito en un modelo de tamano manejable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Nemotron; etiqueta `nemotron` en el Hub) |
| Parametros totales | 8.360.209.920 (~8,36B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | 16.384 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | OpenLLM-France/Luciole-8B-KD-Math-Base |
| Dataset de post-entrenamiento | OpenLLM-France/Luciole-PostTraining-Dataset-1.1 |
| Tamano del repositorio | 16,7 GB |
| Descargas / likes | 121 / 4 |

## Arquitectura y entrenamiento

El modelo es un transformer causal de ~8,36B de parametros derivado de Luciole-8B-KD-Math-Base, que a su vez pertenece a la familia Nemotron (segun la etiqueta del Hub). No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion o si emplea atencion lineal u otras variantes; la model card no lo especifica.

El entrenamiento se realizo en el supercomputador Jean Zay de GENCI, gestionado por IDRIS, en dos fases sobre el dataset Luciole-PostTraining-Dataset-1.1:

- SFT con thinking: 2,6 millones de muestras, 4 epocas, learning rate maximo 2,0e-5 y minimo 2,0e-6, scheduler coseno, longitud maxima 16.384 tokens, batch size 2048.
- DPO con thinking: 103.000 muestras, 1 epoca, learning rate maximo 3,0e-8 y minimo 0, scheduler lineal, longitud maxima 16.384 tokens, batch size 128. El valor de beta de DPO no esta disponible en la informacion proporcionada.

Los datos de post-entrenamiento cubren matematicas, ciencia, codigo, chat general, RAG y traduccion. La model card indica que el post-entrenamiento se realizo casi enteramente sobre datos en ingles, con planes de aumentar la proporcion de frances en iteraciones futuras.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en frances e ingles.
- Modo de razonamiento explicito con trazas de pensamiento (etiquetas think) entrenado mediante SFT y DPO sobre datos con thinking.
- Razonamiento matematico y cientifico, si bien la model card advierte que se requiere entrenamiento adicional para tareas especificas de resolucion de problemas matematicos.
- Generacion de codigo, con la misma advertencia de que el foco principal ha sido el seguimiento general de instrucciones.
- Soporte de tool calling / function calling experimental: el modelo ha visto datos de llamadas a herramientas, pero tiende a rechazar en exceso las peticiones de tool calling.
- Uso en pipelines de RAG, escenario contemplado explicitamente en los datos de entrenamiento.
- Traduccion entre frances e ingles.
- Conversacion multi-turno dentro de la ventana de 16.384 tokens.

## Casos de uso

- Atencion al cliente automatizada en frances e ingles: el modelo gestiona conversaciones multi-turno con hasta 16.384 tokens de contexto, suficiente para historiales largos e integracion de documentacion recuperada.
- Asistente de razonamiento paso a paso en entornos educativos: el modo thinking con trazas de pensamiento permite mostrar el proceso de resolucion en problemas de matematicas y ciencia, aunque conviene validar la exactitud con evaluaciones propias.
- Pipelines de RAG sobre documentacion corporativa: el modelo se entreno con datos de RAG y puede combinarse con un recuperador para mitigar sus limitaciones de memoria y reducir alucinaciones.
- Traduccion frances-ingles en flujos internos: al cubrir ambos idiomas y estar entrenado parcialmente en traduccion, es util para prototipos de traduccion automatica en dominio acotado.
- Generacion asistida de codigo en prototipos: puede integrarse en herramientas de autocompletado o explicacion de codigo, pero la model card recomienda entrenamiento adicional antes de usarlo en produccion para esta tarea.
- Chatbot generalista de bajo coste: con ~8,36B de parametros y licencia Apache 2.0, es viable desplegarlo en una unica GPU para asistentes internos o demos publicas.
- Experimentacion academica en post-entrenamiento: al publicarse pesos, receta y dataset, sirve como base reproducible para estudiar SFT con thinking y DPO en modelos de ~8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de evaluacion, pero no incluye cifras concretas en el material proporcionado, y el informe tecnico figura como "coming soon".

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 16-17 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 24 GB para contexto largo.
- Cuantizacion a 8 bits: ~8-9 GB de pesos, viable en GPUs de 12-16 GB.
- Cuantizacion a 4 bits: ~4-5 GB de pesos, viable en GPUs de consumo de 8 GB o superiores.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en BF16 con contexto completo; RTX 3090/4080 o similares para cuantizacion 4-8 bits.
- Si cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion agresiva; en 24 GB (RTX 3090/4090) cabe en BF16 con contexto moderado.
- Opciones de despliegue: la model card documenta el uso con Ollama y con vLLM; al estar en safetensors y ser un transformer estandar, tambien es compatible con TGI y llama.cpp tras conversion a GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Luciole-8B-KD-Math-Thinking-1.1 | ~8,36B | 16.384 | Apache 2.0 | Modo thinking, foco fr/en, datos y receta abiertos |
| Luciole-8B-KD-Math-Base | ~8B (no confirmado) | no disponible | Apache 2.0 (heredada) | Modelo base sin post-entrenamiento de instrucciones |
| Alternativas de ~8B con modo thinking | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible, por lo que la comparativa se limita al modelo base de la misma familia.

## Limitaciones y advertencias

- Sesgos y seguridad: aunque recibio alineacion de seguridad durante la fase DPO con thinking, puede generar contenido inseguro para ciertas entradas.
- Identidad: no fue entrenado con prompts de identidad, por lo que puede responder incorrectamente sobre su nombre u origen.
- Alucinacion: al tener ~8,36B de parametros, su capacidad de memorizar informacion es limitada y puede producir respuestas falsas; se recomienda integrarlo en un pipeline de RAG.
- Idioma: el post-entrenamiento se realizo casi enteramente en ingles; el rendimiento en frances puede ser inferior al esperado y esta pendiente de mejora en futuras versiones.
- Tool calling experimental: tiende a rechazar en exceso las peticiones de llamadas a herramientas.
- Codigo y matematicas: requieren entrenamiento adicional para tareas especificas; no debe asumirse calidad de produccion en estos dominios.
- Contexto: entrenado con secuencias de 16.384 tokens; no se garantiza un comportamiento correcto mas alla de esa longitud.
- Licencia: Apache 2.0 permite uso comercial, pero la model card recomienda probar exhaustivamente el modelo en los casos de uso objetivo antes de incorporarlo a pipelines industriales.
- Proyecto en desarrollo activo: se anuncian iteraciones futuras con mayor proporcion de datos en frances.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-8B-KD-Math-Thinking-1.1
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-8B-KD-Math-Base
- Dataset de post-entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-PostTraining-Dataset-1.1
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training/tree/main/finetune
- OpenLLM-France: https://openllm-france.fr/
- LINAGORA Labs: https://labs.linagora.com/
- GENCI: https://www.genci.fr/
- IDRIS: http://www.idris.fr/docs/idris/missions
- BPI France: https://www.bpifrance.fr/
- Programa France 2030: https://www.info.gouv.fr/grand-dossier/france-2030
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto: contact@openllm-france.fr
