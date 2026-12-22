# OpenLLM-France/Luciole-23B-Instruct-1.1

## Resumen

Luciole-23B-Instruct-1.1 es un modelo de lenguaje causal multilingue de 23.216.467.968 parametros (aproximadamente 23,2B), desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a traves del programa France 2030. Se trata de la version afinada y alineada del modelo base Luciole-23B-Base, orientada a generacion de texto conversacional e instrucciones en frances e ingles.

El modelo se entrena en tres fases sobre Jean Zay: un ajuste supervisado (SFT) con trazas de razonamiento, un segundo SFT sin trazas de razonamiento y una fase final de alineacion de preferencias mediante Direct Preference Optimization (DPO). Los datos de post-entrenamiento cubren matematicas, ciencia, codigo, chat general, RAG y traduccion.

Su relevancia actual radica en que es una de las primeras iteraciones de post-entrenamiento del proyecto Luciole, con pesos abiertos bajo licencia Apache 2.0 y receta de entrenamiento publicada. El autor advierte que es una primera version y que se planean iteraciones con mayor proporcion de datos en frances. La ventana de contexto durante el post-entrenamiento fue de 16.384 tokens, muy inferior a los 131.000 tokens del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Nemotron, segun tags del Hub) |
| Parametros totales | 23.216.467.968 (23,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (post-entrenamiento); el modelo base soporta 131.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 23,2B parametros, etiquetado en el Hub como perteneciente a la familia Nemotron. El modelo base, Luciole-23B-Base, fue entrenado con aproximadamente un 30% de datos en frances y una ventana de contexto extendida hasta 131.000 tokens. Sobre esa base se aplica un post-entrenamiento en tres fases: SFT con trazas de razonamiento, SFT sin trazas y alineacion final con DPO. La plantilla de chat esta inspirada en la de Qwen3-1.7B e incluye un prompt de sistema por defecto que identifica al asistente como Luciole, entrenado por LINAGORA y OpenLLM France.

El post-entrenamiento se realizo casi integramente sobre datos en ingles, lo que contrasta con el modelo base. Las secuencias de entrenamiento tuvieron 16.384 tokens, de modo que la ventana larga del modelo base no se conserva tras el ajuste. Los datos de post-entrenamiento estan publicados como Luciole-PostTraining-Dataset-1.1, y la receta de entrenamiento esta disponible en el repositorio Luciole-Training de GitHub.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en frances e ingles.
- Razonamiento con trazas de pensamiento (thinking mode), entrenado en la primera fase de SFT con datos de razonamiento.
- Conversacion multi-turno mediante plantilla de chat compatible con el tokenizador de Hugging Face.
- Conocimiento en matematicas, ciencia, codigo, chat general, RAG y traduccion, segun los temas del dataset de post-entrenamiento.
- Soporte de RAG recomendado por el propio autor para compensar la limitada memorizacion del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente en frances: el modelo puede gestionar conversaciones multi-turno con un contexto de 16.384 tokens, suficiente para historiales de sesion e informacion de cuenta, y su plantilla de chat con prompt de sistema facilita la integracion en un backend de soporte.
- Generacion aumentada por recuperacion (RAG) en documentacion francesa: el autor recomienda explicitamente integrar el modelo en un pipeline de RAG para compensar su limitada capacidad de memorizacion; encaja en busqueda documental corporativa o bases de conocimiento en frances.
- Traduccion frances-ingles en flujos de contenido: el dataset de post-entrenamiento incluye traduccion y el modelo cubre ambos idiomas, por lo que puede usarse para traduccion asistida en pipelines editoriales.
- Asistente conversacional de dominio general en frances: con 23,2B parametros y licencia Apache 2.0, es adecuado para desplegar un chatbot interno sin restricciones de licencia comercial.
- Generacion de respuestas con razonamiento explicito: las trazas de razonamiento entrenadas permiten usar el modelo en tareas de analisis donde se requiere justificar el resultado, como resumenes analiticos o clasificacion argumentada.
- Investigacion en post-entrenamiento: al publicarse los pesos, el dataset y la receta en GitHub, el modelo sirve como base para experimentos de SFT y DPO en frances, por ejemplo para aumentar la proporcion de datos franceses.
- Prototipado de asistentes en entornos con requisitos de soberania de datos: al ser un proyecto frances con licencia Apache 2.0, puede desplegarse en infraestructura propia para casos con requisitos de localizacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El informe tecnico figura como "coming soon" en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 23,2B en safetensors, la inferencia en bf16 requiere del orden de 46 GB de VRAM, y en cuantizacion de 8 bits del orden de 23-24 GB; estos calculos no provienen de la model card.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: la model card documenta secciones especificas para Ollama y vLLM. Otros motores como llama.cpp o TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado datos comparativos en la informacion disponible. Como referencia estructural, el modelo base Luciole-23B-Base tiene 23,2B parametros y una ventana de contexto de 131.000 tokens, frente a los 16.384 tokens del Instruct-1.1; ambos comparten licencia Apache 2.0 y el segundo es un fine-tune del primero. No hay informacion sobre otros modelos comparables en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la model card; el autor indica que el modelo es susceptible de alucinaciones por su entrenamiento sobre grandes volumenes de texto diverso.
- Riesgo de alucinacion: explicito en la model card; se recomienda integrar el modelo en un pipeline de RAG para aumentar su base de conocimiento.
- Limitacion de idioma: el post-entrenamiento se realizo casi integramente en ingles, pese a que el modelo base se entreno con aproximadamente un 30% de datos en frances; se planean iteraciones con mayor proporcion de frances.
- Limitacion de contexto: el post-entrenamiento uso secuencias de 16.384 tokens, frente a los 131.000 del modelo base; el autor recomienda extender el entrenamiento con secuencias mas largas.
- Capacidad limitada en codigo y matematicas: el autor senala que el entrenamiento se centro en seguimiento de instrucciones y que seria necesario entrenamiento adicional para tareas especificas de generacion de codigo o resolucion de problemas matematicos.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas para uso comercial.
- Caveat para produccion: es una primera iteracion de post-entrenamiento y el autor recomienda probarla exhaustivamente en los casos de uso objetivo antes de incorporarla a pipelines industriales.
- Memorizacion limitada por el tamano del modelo (23,2B), segun el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-23B-Instruct-1.1
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-23B-Base
- Dataset de post-entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-PostTraining-Dataset-1.1
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training/tree/main/finetune
- Proyecto OpenLLM-France: https://openllm-france.fr/
- LINAGORA Labs: https://labs.linagora.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Programa France 2030: https://www.info.gouv.fr/grand-dossier/france-2030
- BPI France: https://www.bpifrance.fr/
