# OpenLLM-France/Luciole-1B-Instruct-1.1

## Resumen

Luciole-1B-Instruct-1.1 es un modelo de lenguaje causal multilingue (frances e ingles) de 1.319 millones de parametros, desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a traves del programa France 2030. Se trata de la version ajustada y alineada del modelo base Luciole-1B-Base, orientada a generacion de texto conversacional e instrucciones.

El modelo resuelve el problema de disponer de un bloque de construccion open source de tamano reducido, entrenable y desplegable en hardware modesto, con un pipeline de post-entrenamiento documentado y reproducible. Su relevancia radica en que publica pesos, receta de entrenamiento y dataset de post-entrenamiento bajo licencia Apache 2.0, lo que facilita la investigación y el desarrollo de modelos soberanos en frances.

La arquitectura es un transformer causal tipo Nemotron con 1.319.309.312 parametros totales. El post-entrenamiento se realizo en Jean Zay en tres fases (SFT con trazas de razonamiento, SFT sin trazas y alineacion con DPO), sobre secuencias de 16.384 tokens. Es la primera iteracion de una familia en desarrollo activo, con futuras versiones previstas con mayor proporcion de datos en frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Nemotron) |
| Parametros totales | 1.319.309.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (entrenamiento de post-entrenamiento); el modelo base extendio la ventana a 131.000 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/vLLM) |
| Idiomas soportados | frances (fr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Luciole-1B-Instruct-1.1 es un transformer causal denso de 1.319 millones de parametros, derivado de Luciole-1B-Base. El modelo base fue entrenado con aproximadamente un 30% de datos en frances y su ventana de contexto se extendio hasta 131.000 tokens; sin embargo, el post-entrenamiento de esta version instruct se realizo sobre secuencias de 16.384 tokens, por lo que la longitud de contexto efectiva para inferencia queda limitada a ese valor.

El post-entrenamiento se ejecuto en el supercomputador Jean Zay en tres fases consecutivas: (i) SFT sobre datos de instrucciones con trazas de razonamiento (etiquetas think), (ii) SFT sobre datos de instrucciones sin trazas de razonamiento y (iii) alineacion final de preferencias mediante Direct Preference Optimization (DPO). Los datos cubren matematicas, ciencia, codigo, conversacion general, RAG y traduccion, y se publican en el dataset Luciole-PostTraining-Dataset-1.1. La plantilla de chat esta inspirada en Qwen3-1.7B e incluye un system prompt por defecto que identifica al asistente como Luciole, entrenado por LINAGORA y OpenLLM France. El repositorio de entrenamiento esta disponible en GitHub (Luciole-Training).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat basada en tokens `im_start`/`im_end`.
- Seguimiento de instrucciones (instruction following), foco principal del post-entrenamiento.
- Razonamiento con modo de trazas de pensamiento (etiquetas think), adquirido en la primera fase de SFT.
- Capacidades basicas de matematicas, ciencia y codigo, aunque el autor advierte que se requiere entrenamiento adicional para tareas especificas de generacion de codigo o resolucion matematica.
- Traduccion y tareas de recuperacion aumentada (RAG) dentro del mix de datos de entrenamiento.
- Capacidades multilingues limitadas a frances e ingles.
- No se documenta soporte de tool calling / function calling ni de agentes multi-paso en la informacion disponible.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Asistente conversacional en frances para atencion al cliente: el modelo gestiona dialogos multi-turno con contexto de hasta 16.384 tokens y una plantilla de chat estable, adecuado para bots de soporte de dominio acotado.
- Generacion aumentada por recuperacion (RAG): el autor recomienda explicitamente integrar el modelo en un pipeline RAG para compensar su limitada capacidad de memorizacion; encaja en buscadores documentales o bases de conocimiento internas.
- Traduccion frances-ingles en flujos de contenido: el mix de entrenamiento incluye traduccion y el modelo cubre ambos idiomas, util para preprocesado o publicacion bilingue.
- Prototipado e investigacion de post-entrenamiento: al publicarse pesos, receta y dataset, sirve como banco de pruebas reproducible para experimentos de SFT y DPO sobre modelos de ~1B.
- Despliegue en hardware de consumo: con 1.319 millones de parametros cabe en GPU consumer y en CPU, lo que permite demos locales con Ollama o llama.cpp.
- Filtrado y clasificacion de texto asistida por instrucciones: tareas de resumen, reescritura o extraccion en frances e ingles dentro de pipelines ligeros.
- Educacion y asistencia en linea: respuestas conversacionales con modo de razonamiento para explicaciones paso a paso, con la cautela de validar posibles alucinaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el informe tecnico esta "coming soon" y no incluye tablas de evaluacion (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,4 GB de pesos; en 4 bits, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para FP16; A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6-8 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: la model card documenta Ollama y vLLM; tambien es compatible con llama.cpp, Hugging Face Transformers y TGI por el formato safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Luciole-1B-Instruct-1.1 | 1,319B | 16.384 tokens (post-entrenamiento) | fr, en | Apache 2.0 | Post-entrenamiento con SFT + DPO; foco en frances |
| Qwen3-1.7B | 1,7B (aprox.) | no disponible | multilingue | no disponible | Referencia de plantilla de chat usada por Luciole |
| Luciole-1B-Base | 1,319B | 131.000 tokens | fr, en | Apache 2.0 | Modelo base sin alinear; contexto extendido |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El post-entrenamiento se realizo casi exclusivamente con datos en ingles, pese a que el modelo base uso un 30% de frances; el rendimiento en frances puede ser inferior al esperado y futuras iteraciones lo abordaran.
- Susceptible a alucinaciones: puede producir respuestas falsas por el entrenamiento sobre grandes volumenes de texto diverso.
- Capacidad de memorizacion limitada por su tamano; el autor recomienda RAG para ampliar la base de conocimiento.
- Contexto efectivo reducido a 16.384 tokens en esta version instruct, frente a los 131.000 del modelo base.
- Entrenamiento centrado en instruction following; se requiere entrenamiento adicional para generacion de codigo y resolucion matematica especificas.
- Primera iteracion de una familia en desarrollo activo; el autor recomienda probar exhaustivamente antes de incorporarlo a pipelines industriales.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del dataset de post-entrenamiento asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Base
- Dataset de post-entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-PostTraining-Dataset-1.1
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training/tree/main/finetune
- Proyecto OpenLLM-France: https://openllm-france.fr/
- LINAGORA Labs: https://labs.linagora.com/
- Modelo de referencia de plantilla de chat (Qwen3-1.7B): https://huggingface.co/Qwen/Qwen3-1.7B/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto: contact@openllm-france.fr
