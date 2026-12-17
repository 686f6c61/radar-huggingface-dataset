# Rajesh15phulwaria/adam-gpt

## Resumen

ADAM (Artificially Designed Autonomous Mind) es un modelo de lenguaje experimental de tipo GPT construido desde cero en PyTorch por el usuario Rajesh15phulwaria. Se entrena sobre el corpus Tiny Shakespeare con el objetivo de aprender patrones de tokens y generar texto con estilo shakesperiano. El proyecto explora la implementacion de arquitecturas Transformer, tokenizacion byte-level BPE y modelado autorregresivo del lenguaje.

El modelo tiene aproximadamente 2,70 millones de parametros, con una dimension de embedding de 128, 8 cabezas de atencion y 12 capas Transformer. Su vocabulario es de 1.256 tokens, generado mediante un tokenizador BPE byte-level con 1.000 fusiones. La longitud de contexto no esta especificada en la informacion disponible.

Es relevante como pieza educativa y de experimentacion: permite estudiar de forma completa el ciclo de vida de un LLM a escala reducida (tokenizacion, arquitectura, entrenamiento autorregresivo e inferencia) sin requerir infraestructura de gran escala. No esta pensado para uso en produccion ni para tareas de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo GPT (decoder-only) |
| Parametros totales | ~2,70 M (2.698.000) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre corpus en ingles, Tiny Shakespeare) |
| Licencia | CC-BY-3.0 |
| Formato de pesos | checkpoint de PyTorch (state dict) |

## Arquitectura y entrenamiento

ADAM es un Transformer decoder-only estilo GPT con 12 bloques, 8 cabezas de atencion, dimension de embedding de 128, dimension de cabeza de 16, dimension oculta de la capa feed-forward de 512 y dropout de 0,1. El tokenizador es un BPE byte-level propio: codificacion UTF-8, vocabulario base de 256 valores de byte, 1.000 fusiones BPE con frecuencia minima de 2, y vocabulario final de 1.256 tokens. La inferencia requiere usar exactamente el mismo vocabulario y reglas de fusion que en entrenamiento.

El entrenamiento es autorregresivo con objetivo de prediccion del siguiente token sobre el corpus Tiny Shakespeare. No se mencionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF o DPO. El modelo aprende patrones estadisticos del corpus, no recupera informacion de una base de datos. El autor indica que el trabajo futuro puede explorar metodos de codificacion posicional, optimizaciones de atencion y mejoras de entrenamiento.

## Capacidades

- Generacion de texto autorregresiva, un token cada vez, con muestreo.
- Aprendizaje de patrones de tokens y estilo literario del corpus Tiny Shakespeare.
- Tokenizacion byte-level BPE para procesar texto de forma mas eficiente que a nivel de caracter.
- Implementacion didactica de atencion multi-cabeza y bloques Transformer.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues no disponibles; el corpus de entrenamiento es en ingles.

## Casos de uso

- Educacion en arquitecturas Transformer: el modelo sirve como referencia completa y reproducible para estudiar atencion multi-cabeza, embeddings y bloques feed-forward en un tamano manejable.
- Experimentacion con tokenizacion BPE: permite analizar como 1.000 fusiones sobre 256 bytes afectan a la segmentacion de texto y a la generacion.
- Generacion de texto con estilo shakesperiano: util para demos academicas de generacion autorregresiva sobre un dominio literario concreto.
- Pruebas de inferencia y decodificacion: sirve para comparar estrategias de muestreo (temperatura, top-k, top-p) en un modelo pequeno y rapido.
- Estudio de sobreajuste y generalizacion: al entrenarse sobre un corpus limitado, es un caso practico para medir memorizacion frente a generalizacion.
- Prototipado de pipelines de entrenamiento desde cero: util para validar scripts de tokenizacion, carga de datos y bucles de entrenamiento antes de escalar a modelos mayores.
- Analisis de coste computacional: con ~2,70 M de parametros, permite medir throughput y latencia en hardware consumer sin grandes inversiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~2,70 M de parametros en precision completa (fp32) el checkpoint ocupa del orden de 10-11 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB de VRAM; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en GPU integradas.
- Opciones de despliegue: el modelo se distribuye como checkpoint de PyTorch y requiere la implementacion original con la misma configuracion (12 bloques, 8 cabezas, embedding 128, vocabulario 1.256). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ADAM GPT | ~2,70 M | no disponible | CC-BY-3.0 | Hugging Face (checkpoint PyTorch) |
| GPT-2 small | 124 M | 1.024 tokens | MIT (segun publicacion original) | Hugging Face |
| nanoGPT (referencia de Karpathy) | configurable (p. ej. ~10-124 M) | configurable | MIT | GitHub / Hugging Face |

La comparativa se ofrece a nivel de categoria (modelos GPT pequenos de caracter educativo); no hay datos de rendimiento de ADAM que permitan una comparacion cuantitativa con GPT-2 small ni con nanoGPT.

## Limitaciones y advertencias

- El texto generado puede ser incoherente, gramaticalmente incorrecto o repetitivo.
- No esta disenado para respuesta a preguntas factuales ni para conversacion de proposito general.
- Los patrones aprendidos reflejan principalmente el corpus de entrenamiento (Tiny Shakespeare).
- Su rendimiento no debe compararse directamente con modelos preentrenados grandes sin tener en cuenta diferencias de datos, computo y evaluacion.
- La inferencia exige usar exactamente el mismo vocabulario BPE y reglas de fusion, y una arquitectura identica a la del checkpoint.
- Licencia CC-BY-3.0: permite uso comercial con atribucion, pero conviene revisar las condiciones de atribucion en produccion.
- No hay informacion sobre sesgos, longitud de contexto soportada ni evaluaciones sistematicas.

## Enlaces

- Hugging Face: https://huggingface.co/Rajesh15phulwaria/adam-gpt
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
