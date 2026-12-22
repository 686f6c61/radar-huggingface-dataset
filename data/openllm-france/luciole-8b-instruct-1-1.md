# OpenLLM-France/Luciole-8B-Instruct-1.1

## Resumen

Luciole-8B-Instruct-1.1 es la version post-entrenada y alineada de Luciole-8B-Base, un modelo de lenguaje causal multilingue de codigo abierto desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a traves del programa France 2030. El modelo cuenta con 8.075.686.912 parametros y se distribuye bajo licencia Apache 2.0, con soporte declarado para frances e ingles.

La relevancia de este modelo radica en su enfoque: es un modelo europeo de 8B parametros pensado para servir como bloque de construccion abierto para proyectos de investigacion y desarrollo en frances e ingles. El post-entrenamiento se realizo en tres fases sobre el supercomputador Jean Zay: SFT con trazas de razonamiento, SFT sin trazas y alineacion final mediante DPO. La arquitectura declarada en los metadatos es `nemotron_h`, con pesos en formato safetensors y codigo personalizado.

El modelo se presenta como una primera iteracion de una linea activa de desarrollo; el propio autor advierte de que el post-entrenamiento se hizo casi integramente con datos en ingles y que la ventana de contexto efectiva es de 16.384 tokens, muy inferior a los 131.000 tokens del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer causal, segun metadatos del Hub) |
| Parametros totales | 8.075.686.912 (aproximadamente 8,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (ventana de entrenamiento del post-entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se detallan cuantizaciones oficiales) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (codigo personalizado, `custom_code`) |

## Arquitectura y entrenamiento

Luciole-8B-Instruct-1.1 deriva de Luciole-8B-Base, un modelo de lenguaje causal multilingue de 8,1B parametros. Los metadatos del Hub etiquetan la arquitectura como `nemotron_h`, lo que implica un transformer causal con implementacion de codigo personalizado; no se proporcionan en la informacion disponible detalles sobre atencion, capas o innovaciones internas especificas.

El post-entrenamiento se ejecuto en tres fases: (i) SFT sobre datos de instrucciones con trazas de razonamiento (etiquetas think), (ii) SFT sobre datos de instrucciones sin trazas de razonamiento, y (iii) alineacion de preferencias mediante Direct Preference Optimization (DPO). Los datos de post-entrenamiento cubren matematicas, ciencia, programacion, conversacion general, RAG y traduccion, y estan publicados como `OpenLLM-France/Luciole-PostTraining-Dataset-1.1`. La plantilla de chat esta inspirada en la de Qwen3-1.7B, con un prompt de sistema por defecto que identifica al asistente como Luciole, entrenado por LINAGORA y OpenLLM France. El modelo se entreno con secuencias de 16.384 tokens, mientras que el modelo base tenia una ventana extendida a 131.000 tokens.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat tipo Qwen3 y prompt de sistema por defecto.
- Razonamiento con modo de trazas de pensamiento (etiquetas think), adquirido en la primera fase de SFT.
- Instrucciones generales: el foco principal del post-entrenamiento es el seguimiento de instrucciones.
- Conocimiento en matematicas, ciencia, programacion, RAG y traduccion, segun la composicion declarada de los datos de entrenamiento.
- Capacidades multilingues limitadas a frances e ingles; el post-entrenamiento se realizo casi integramente en ingles.
- Integracion con pipelines de recuperacion aumentada (RAG), recomendada explicitamente por el autor.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en frances e ingles: el modelo puede gestionar conversaciones multi-turno con un contexto de 16.384 tokens, suficiente para historiales de sesion y documentacion de soporte de tamano medio; su plantilla de chat con prompt de sistema permite fijar el rol y las politicas de la empresa.
- Asistente de documentacion con RAG: dado que el autor recomienda integrarlo en un pipeline de recuperacion aumentada por su limitada capacidad de memorizacion a 8B, encaja como generador de respuestas sobre una base documental indexada, en escenarios internos de empresa.
- Traduccion asistida frances-ingles: los datos de post-entrenamiento incluyen traduccion y el modelo declara ambos idiomas, por lo que puede usarse como componente de traduccion en flujos de contenido o atencion multilingue, con revision humana.
- Generacion de respuestas con razonamiento explicito: el modo con trazas de pensamiento permite obtener cadenas de razonamiento para tareas de matematicas y ciencia, util en entornos educativos o de analisis donde se requiere justificar la respuesta.
- Prototipado de asistentes conversacionales en investigacion: al publicarse pesos, receta de entrenamiento y dataset de post-entrenamiento bajo Apache 2.0, sirve como base reproducible para experimentos academicos sobre alineacion y SFT en frances.
- Despliegue en infraestructura propia con Ollama o vLLM: la model card documenta ambos metodos de uso, lo que facilita su integracion en entornos on-premise donde no se quiere depender de APIs externas.
- Clasificacion y resumen de textos en flujos internos: con 16K de contexto puede procesar articulos, informes o hilos de correo para generar resumenes o extraer informacion, siempre con validacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion, pero no se han proporcionado cifras concretas (MMLU, HumanEval, GSM8K u otros) en el material facilitado. El informe tecnico figura como "coming soon".

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 16 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 24 GB.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de pesos, viable en GPUs de 12-16 GB.
- Cuantizacion a 4 bits: aproximadamente 4-5 GB de pesos, viable en GPUs consumer de 8 GB o superiores, con margen para contexto.
- GPUs recomendadas: A100 40/80 GB o H100 para produccion con lotes grandes y contexto completo de 16K; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 en fp16 con contexto reducido, y en GPUs de 8-12 GB con cuantizacion 4-8 bits.
- Opciones de despliegue: la model card documenta Ollama y vLLM; al ser un transformer causal en safetensors con codigo personalizado, tambien es compatible con TGI y con llama.cpp/GGUF si se generan conversiones, aunque no se detallan cuantizaciones oficiales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Luciole-8B-Instruct-1.1 | 8,1B | 16.384 | fr, en | Apache 2.0 | Post-entrenamiento casi todo en ingles; base con 131K de contexto |
| Qwen3-1.7B | 1,7B | no disponible en la informacion | multilingue | no disponible en la informacion | Plantilla de chat de referencia usada por Luciole |
| Llama 3.1 8B Instruct | 8B | 128K (segun documentacion publica del modelo) | multilingue | licencia comunitaria Llama | Alternativa de mismo tamano, no europea |
| Mistral 7B Instruct | 7,3B | 32K (segun documentacion publica del modelo) | en, fr y otros | Apache 2.0 | Alternativa europea de tamano similar con foco en frances |

Nota: los datos de Qwen3-1.7B, Llama 3.1 8B y Mistral 7B proceden de conocimiento general y no de la informacion proporcionada en esta busqueda; se incluyen solo como referencia orientativa de categoria.

## Limitaciones y advertencias

- El post-entrenamiento se realizo casi integramente con datos en ingles, pese a que el modelo base se entreno con aproximadamente un 30% de datos en frances; el rendimiento en frances puede ser inferior al esperado y el autor planea iteraciones con mayor proporcion de frances.
- Ventana de contexto efectiva de 16.384 tokens, muy inferior a los 131.000 tokens del modelo base; tareas que requieran contextos largos necesitaran reentrenamiento o extension.
- Susceptible a alucinaciones: el autor lo advierte explicitamente y recomienda integrarlo en pipelines RAG para compensar su limitada capacidad de memorizacion a 8B parametros.
- El foco del entrenamiento es el seguimiento de instrucciones; el autor indica que seria necesario entrenamiento adicional para generacion de codigo y resolucion de problemas matematicos.
- Es una primera iteracion de post-entrenamiento; el autor recomienda probar exhaustivamente el modelo en los casos de uso objetivo antes de incorporarlo a pipelines industriales.
- No se declara soporte de tool calling ni de agentes; no asumir estas capacidades en produccion sin validacion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- No se han publicado resultados de benchmarks ni informe tecnico, por lo que la evaluacion comparativa queda pendiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-8B-Instruct-1.1
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-8B-Base
- Dataset de post-entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-PostTraining-Dataset-1.1
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training/tree/main/finetune
- Consorcio OpenLLM-France: https://openllm-france.fr/
- LINAGORA Labs: https://labs.linagora.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto: contact@openllm-france.fr
