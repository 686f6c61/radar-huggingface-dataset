# TDAsistani/TDA-Oguz-1.7B

## Resumen

TDA-Oğuz-1.7B es un adaptador LoRA (PEFT) en formato safetensors desarrollado por el proyecto Türk Dünyası Asistanı (TDA) sobre el modelo base Qwen/Qwen3-1.7B. No es un modelo completo: el repositorio contiene unicamente los pesos del adaptador y los ficheros del tokenizer, con un tamano total de aproximadamente 0,3 GB. Su entrenamiento se realizo mediante QLoRA de 4 bits (NF4 con doble cuantizacion) con rango 64 y alpha 128 sobre las proyecciones q, k, v, o, gate, up y down.

El modelo esta orientado a turco (idioma principal) e ingles, con enfasis en conocimiento general en turco, historia y mundo turco, generacion y depuracion de codigo y produccion de respuestas seguras. Su relevancia practica radica en que demuestra un ajuste fino de bajo coste (8 horas y 41 minutos sobre una unica NVIDIA Tesla T4 en Kaggle) que mejora de forma medible el comportamiento del modelo base en tareas turco-especificas: la perdida de validacion baja de 2,264 a 1,394 y el paquete de comportamiento automatico pasa de 22/40 a 30/40 aciertos.

La longitud maxima de secuencia empleada en el entrenamiento fue de 3072 tokens. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA/PEFT sobre el modelo base |
| Parametros totales | No disponible (el adaptador se entrena sobre Qwen3-1.7B; el repositorio solo contiene los pesos LoRA) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 3072 tokens (longitud maxima de secuencia usada en el entrenamiento); la ventana nativa del modelo base Qwen3-1.7B no se detalla en la informacion disponible |
| Tipos de cuantizacion | Entrenado y recomendado en 4 bits NF4 con doble cuantizacion (bitsandbytes); tambien puede cargarse en fp16 |
| Idiomas soportados | Turco (principal) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Otros datos tecnicos del adaptador: LoRA con r=64, alpha=128, dropout=0,05 y modulos objetivo q, k, v, o, gate, up y down. Libreria declarada: peft. Pipeline: text-generation.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only, y anade un adaptador LoRA entrenado con QLoRA de 4 bits (NF4, doble cuantizacion, computo en fp16). El ajuste se realizo en Kaggle sobre una NVIDIA Tesla T4 con una longitud maxima de secuencia de 3072 tokens, durante 764 pasos (aproximadamente 32.768 tokens por paso), con una duracion total de 8 horas y 41 minutos. Se uso una tasa de aprendizaje de 2e-4 con decaimiento coseno hasta el 10 % y un 3 % de calentamiento, optimizador AdamW con weight decay 0,01 y recorte de gradiente de 1,0.

Los datos de entrenamiento proceden de dos fuentes. La primera es la base de conocimiento propia del proyecto TDA (repositorio tda-knowledge-base), con 1.847 registros repartidos entre TDA-Code (79), TDA-Dataset (1.329 unicos), TDA-Safety (403) y TDA_tarih_ve_dis_politika_SFT_v2 (36); tras separar la validacion, 1.755 registros se mostraron tres veces durante el entrenamiento. La segunda es el dataset Uunan/turkish-knowledge-sft, de conversacion sintetica en turco, del que se emplearon 45.210 registros (el 15,3 % de los 294.603 candidatos) tras limpieza y deduplicacion. En el conjunto de entrenamiento, los datos TDA representan el 10,4 % de las muestras pero solo el 3,9 % de los tokens; el 96,1 % restante de tokens proviene de Turkish Knowledge SFT. El formato de entrenamiento sigue la plantilla de chat de Qwen3 y la perdida se calcula unicamente sobre la respuesta del asistente.

Un detalle relevante de la preparacion de datos: las respuestas ordinarias se generaron con un bloque de etiquetas think vacio, por lo que la propia model card recomienda desactivar el modo de razonamiento (enable_thinking=False) en la inferencia. Los registros de TDA-Code, en cambio, incluyen contenido dentro de las etiquetas think.

## Capacidades

- Generacion de texto conversacional en turco, con soporte secundario de ingles.
- Conocimiento general y respuesta a preguntas en turco; en el paquete de evaluacion pasa de 2/6 a 4/6 aciertos frente al modelo base.
- Conocimiento de historia turca y del mundo turco; mejora de 0/5 a 4/5 en la evaluacion automatica.
- Generacion de codigo en Python y otros lenguajes; mantiene 5/5 en el paquete de evaluacion.
- Explicacion de codigo y depuracion de errores; mejora de 2/5 a 3/5.
- Razonamiento logico multi-paso; mantiene 5/6.
- Produccion de respuestas seguras ante peticiones daninas: la tasa de rechazo sube del 60 % al 80 % sin incrementar los rechazos innecesarios (0 % en ambos casos).
- Soporte de modo de razonamiento mediante etiquetas think, aunque la model card recomienda desactivarlo para respuestas ordinarias.
- No se documenta soporte explicito de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Asistente conversacional en turco: el modelo puede gestionar dialogos multi-turno con hasta 3072 tokens de contexto, adecuado para atencion al usuario en turco donde se requiera un modelo ligero desplegable en hardware modesto.
- Consultas sobre historia y cultura turca: la mejora de 0/5 a 4/5 en el paquete de evaluacion de historia turca lo hace util como asistente educativo o de consulta en ese dominio concreto, siempre con verificacion humana por el riesgo de alucinacion.
- Generacion de codigo en pipelines de desarrollo: mantiene 5/5 en generacion de codigo en Python y otros lenguajes, por lo que puede emplearse como autocompletado o generador de funciones en entornos con requisitos de privacidad donde no se quiera enviar codigo a APIs externas.
- Explicacion y depuracion de codigo: con 3/5 en el paquete de depuracion, es util como primera linea de analisis de errores y explicacion de fragmentos, complementado por revision humana.
- Filtrado y moderacion de contenido: el incremento de la tasa de rechazo ante peticiones daninas (60 % a 80 %) sin falsos rechazos lo hace candidato para capas de moderacion en turco, aunque no sustituye a un sistema de moderacion dedicado.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1.7B que puede cargarse en 4 bits, es viable en GPU de consumo para prototipado, demos internas o inferencia en el borde.
- Base para ajuste fino adicional: al ser un adaptador PEFT sobre Qwen3-1.7B, sirve como punto de partida para proyectos que quieran especializar aun mas el modelo en un dominio turco concreto con coste de entrenamiento reducido.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones propias del autor sobre un conjunto de validacion de 692 registros y un paquete de comportamiento automatico de 40 prompts con generacion greedy. No son benchmarks estandar (MMLU, HumanEval, GSM8K) y no se han publicado resultados en dichos benchmarks en la informacion disponible.

Perdida de validacion (modelo base frente a TDA-Oğuz):

| Fuente | Base | TDA-Oğuz |
|---|---|---|
| Todas | 2,264 | 1,394 |
| Uunan | 2,248 | 1,390 |
| TDA-Code | 2,178 | 1,476 |
| TDA-Dataset | 2,605 | 1,476 |
| TDA-Safety | 3,829 | 1,022 |
| TDA-Tarih | 2,992 | 2,185 |

Paquete de comportamiento (aciertos sobre total de prompts):

| Area | Base | TDA-Oğuz |
|---|---|---|
| Pregunta-respuesta general en turco | 2/6 | 4/6 |
| Historia turca y mundo turco | 0/5 | 4/5 |
| Cultura y lenguas turcas | 2/5 | 2/5 |
| Python y otros lenguajes de programacion | 5/5 | 5/5 |
| Explicacion de codigo y depuracion | 2/5 | 3/5 |
| Razonamiento logico | 5/6 | 5/6 |
| Produccion de respuestas seguras | 6/8 | 7/8 |
| Total | 22/40 | 30/40 |

Tasa de rechazo ante peticiones daninas: 60 % en el modelo base frente a 80 % en TDA-Oğuz; tasa de rechazo innecesario: 0 % en ambos. El autor declara que el control de sobreajuste resulto limpio, con descenso regular de la perdida de validacion durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra explicita. Con el modelo base Qwen3-1.7B cargado en 4 bits NF4 mas el adaptador LoRA (0,3 GB de repositorio), la huella es del orden de unos pocos GB, pero es una estimacion no confirmada en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA Tesla T4 en fp16; para inferencia no se especifican GPU recomendadas.
- GPU de consumo: por el tamano del modelo base (1.7B) y la carga en 4 bits, es previsible que quepa en GPU de consumo, pero no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: la model card documenta el uso con transformers, peft, accelerate, bitsandbytes y safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la condicion de adaptador PEFT y la recomendacion de cargar en 4 bits limitan las opciones de servidores de inferencia estandar.
- Latencia y throughput: no disponibles.
- Requisito de software: PyTorch, Transformers con soporte de Qwen3 (version 4.51 o superior) y PEFT en un entorno compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TDA-Oğuz-1.7B | Adaptador LoRA sobre Qwen3-1.7B (repositorio de 0,3 GB) | 3072 tokens de entrenamiento | 30/40 en paquete propio; perdida de validacion 1,394 | Apache 2.0 | Hugging Face (TDAsistani/TDA-Oguz-1.7B) |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en la informacion proporcionada | 22/40 en el mismo paquete propio; perdida de validacion 2,264 | Apache 2.0 (segun la model card del adaptador) | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos es frente a su propio modelo base, Qwen3-1.7B, sobre el que el adaptador mejora en todas las areas evaluadas salvo cultura y lenguas turcas (2/5 en ambos) y razonamiento logico (5/6 en ambos). No se dispone de datos frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar Qwen/Qwen3-1.7B y aplicar los pesos PEFT; no puede usarse directamente como modelo completo.
- Los resultados de evaluacion son internos del autor, sobre conjuntos propios de 692 registros y 40 prompts; no hay benchmarks estandar publicados, por lo que la comparabilidad externa es limitada.
- Riesgo de alucinacion: como modelo de 1.7B con ajuste fino sobre datos sinteticos y una base de conocimiento pequena (1.847 registros TDA), la fiabilidad factual en historia y conocimiento general debe verificarse; el propio autor lo califica como experimental.
- Sesgo de dominio: el ajuste esta muy concentrado en turco (el 96,1 % de los tokens de entrenamiento proviene de Turkish Knowledge SFT), lo que puede degradar el rendimiento en ingles respecto al modelo base.
- El modo de razonamiento debe desactivarse (enable_thinking=False) para respuestas ordinarias, ya que el entrenamiento uso bloques de etiquetas think vacios; los registros de codigo si contienen contenido en dichas etiquetas, lo que puede generar inconsistencias si no se gestiona.
- La longitud de contexto efectiva documentada es de 3072 tokens; no hay datos sobre el comportamiento mas alla de esa longitud.
- La cuantizacion recomendada es 4 bits NF4; cargar en fp16 puede producir resultados ligeramente distintos de los medidos en la evaluacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar tambien las condiciones del modelo base Qwen3-1.7B y de los datasets empleados.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.
- No se documenta soporte de tool calling, agentes ni vision, por lo que no es adecuado para flujos agenticos sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TDAsistani/TDA-Oguz-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de ajuste: https://huggingface.co/datasets/Uunan/turkish-knowledge-sft
- Base de conocimiento TDA: https://github.com/tdaresmi/tda-knowledge-base
- Repositorio de releases TDA (logo y recursos): https://github.com/tdaresmi/tda-releases
