# taner11oner/Bilge-9B-Reasoning-v2-Turkish

## Resumen

Bilge-9B-Reasoning-v2-Turkish es un ajuste fino publicado por taner11oner sobre el modelo base AlperKTS/KTS-Bilge-9B-Reasoning, orientado a mejorar el razonamiento matemático y el seguimiento de instrucciones en turco. Se ha entrenado en dos fases mediante QLoRA con Unsloth y se distribuye tanto en safetensors como en GGUF (`Q4_K_M`), con YAML y Modelfile pensados para su ejecución en Ollama.

El repositorio ocupa 5,7 GB e incluye pesos, un Modelfile de referencia y resultados de evaluación en la carpeta `benchmarks/`. El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su interés principal es el ecosistema turco de modelos abiertos: oferta un modelo de razonamiento de 9B parámetros con disciplina en el formato de razonamiento y soporte para despliegue local.

Es un lanzamiento reciente (creado el 24 de diciembre de 2026) con cero descargas y cero likes en el momento de redactar esta ficha, por lo que debe tratarse como un artefacto en fase inicial y sin validación comunitaria extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3, según etiquetas del repo) |
| Parametros totales | ~9 000 millones (según el nombre del modelo; no verificado contra los pesos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4 096 tokens (valor recomendado en el Modelfile del autor; el contexto nativo del base no se declara) |
| Tipos de cuantizacion | GGUF `Q4_K_M`; safetensors en precisión original |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF; incluye `Modelfile` para Ollama |
| Modelo base | AlperKTS/KTS-Bilge-9B-Reasoning |
| Tamaño del repositorio | 5,7 GB |

## Arquitectura y entrenamiento

El modelo parte del checkpoint AlperKTS/KTS-Bilge-9B-Reasoning y se ha refinado en dos fases consecutivas con QLoRA usando la librería Unsloth. La primera fase aplica ajuste supervisado sobre el conjunto `metedb/turkish_llm_datasets` (aproximadamente 1 994 ejemplos, 1 epoch, tasa de aprendizaje 2e-4), con una reducción de loss de 2,70 a 2,21, orientada al seguimiento general de instrucciones en turco. La segunda fase entrena razonamiento matemático de cadena de pensamiento sobre `barandinho/turkish-reasoning-distilled-sft`, en concreto sobre `dapo_math_verified` (1 500 ejemplos, 1 epoch, tasa de aprendizaje 5e-5) y con un formato que emplea etiquetas `think`, con loss de 0,59 a 0,52-0,55.

No se detallan en la documentación del modelo el número total de tokens de entrenamiento del modelo base, la composición de su corpus original ni si se aplicaron etapas de RLHF o DPO. Tampoco se describen innovaciones específicas de inferencia (decodificación especulativa, atención lineal, mezcla de expertos) más allá de la plantilla de razonamiento inducida en la fase 2.

## Capacidades

- Generación de texto conversacional en turco con seguimiento de instrucciones.
- Razonamiento matemático, incluyendo problemas de nivel medio y problemas de competición tipo olimpiada, con cadena de pensamiento explícita.
- Disciplina en el formato de razonamiento mediante etiquetas `think`.
- Soporte indirecto de agentes y de razonamiento multi-paso a través del modo de cadena de pensamiento.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`) y con despliegue local en Ollama.
- Capacidad multilingüe: no declarada; el repositorio está etiquetado únicamente con turco.

## Casos de uso

- Tutoría de matemáticas en turco: el modelo puede explicar el razonamiento paso a paso usando las etiquetas `think` antes de dar la respuesta final, lo que resulta útil en aplicaciones educativas que quieren mostrar el desarrollo del problema.
- Asistencia en resolución de problemas de olimpiadas o pruebas universitarias: el ajuste sobre `dapo_math_verified` lo hace adecuado para preguntas matemáticas complejas, donde el base fallaba.
- Evaluación automática de soluciones matemáticas en turco: sirve para generar respuestas de referencia y cadenas de razonamiento en plataformas de corrección educativa.
- Prototipado local sin conexión: el archivo GGUF `Q4_K_M` y el Modelfile permiten desplegarlo con Ollama en una máquina de desarrollo, útil en entornos con requisitos de privacidad o sin acceso a internet.
- Atención al cliente formal en turco: el ajuste de la fase 1 sobre instrucciones turcas permite manejar conversaciones multi-turno dentro del límite de 4 096 tokens configurado.
- Generación de contenido técnico y formativo en turco: puede redactar explicaciones, apuntes y resúmenes didácticos con un tono de instrucción.
- Integración en pipelines de generación de problemas: dado que trabaja con plantillas explícitas de razonamiento, puede usarse como generador de pares pregunta-cadena-respuesta para construir datasets sintéticos en turco.

## Benchmarks y rendimiento

El autor publica una comparación cualitativa entre el modelo base y esta versión v2:

| Categoría | Base | Bilge-9B v2 |
|---|---|---|
| Matemáticas de nivel medio (5 preguntas) | 5/5 | 5/5 |
| Problema difícil de olimpiada (`dapo_math`, ecuación diferencial) | 0/1 (9900, incorrecto) | 1/1 (7986, correcto) |
| Disciplina del formato `think` | Parcial | 5/5 |
| Tiempo medio de respuesta (nivel medio, T4) | ~7,0 s | ~10,4 s |

Los dumps detallados de preguntas y respuestas se encuentran en la carpeta `benchmarks/` del repositorio. No hay resultados publicados de benchmarks estándar (MMLU, GSM8K, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en `Q4_K_M` ocupan aproximadamente 5,5 a 5,7 GB en disco; en GPU, con KV cache y overhead de ejecución, se espera un consumo del orden de 7-8 GB para el formato cuantizado.
- GPU recomendadas: la propia tabla del autor reporta resultados en una NVIDIA T4 (una GPU de 16 GB), lo que indica que el modelo cabe sin problema en gama profesional de 16 GB o superior (A10, L4, RTX 4080/4090).
- Compatibilidad con GPU de consumo: cabe en tarjetas con 8 GB o más usando la cuantización `Q4_K_M`; en tarjetas de 6 GB conviene usar cuantizaciones más agresivas o descarga de capas a CPU.
- Opciones de despliegue: Ollama (soporte explícito vía Modelfile), llama.cpp (al distribuirse GGUF), vLLM y TGI (al estar disponibles los safetensors), y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: el autor mide ~10,4 segundos por respuesta en nivel medio sobre T4, frente a ~7,0 segundos del base, lo que sugiere un throughput modesto en GPUs Turing y una penalización por la cadena de razonamiento adicional. No se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Reasoning-v2-Turkish | ~9B | 4 096 (recomendado) | Mejora sobre su base en matemáticas difíciles (1/1 frente a 0/1); sin benchmarks estándar | Apache 2.0 | HF + GGUF + Ollama |
| AlperKTS/KTS-Bilge-9B-Reasoning | ~9B | no disponible | Base de referencia; falló en problema de olimpiada | No consta en esta ficha | HF |
| Qwen3 8B | ~8B | variable, con modo de razonamiento | Ampliamente evaluado en benchmarks estándar | Apache 2.0 en modelos abiertos | HF + GGUF + Ollama |
| Models de razonamiento en turco de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado alternativas específicas de razonamiento en turco de este tamaño en la información disponible más allá del propio modelo base y de la familia Qwen3, de la que deriva.

## Limitaciones y advertencias

- Idiomas: el repositorio solo declara turco; el rendimiento en castellano, inglés u otros idiomas no está validado.
- Riesgo de alucinación: propio de un modelo de 9B con entrenamiento supervisado limitado (~3 500 ejemplos en total); no se han publicado evaluaciones de factibilidad o de veracidad factual.
- Contexto limitado: el Modelfile impone 4 096 tokens; conversaciones largas o documentos extensos pueden truncarse.
- Evaluación escasa: los benchmarks del autor se basan en cinco preguntas de matemáticas y una de nivel olimpiada; son insuficientes para validar el modelo en producción.
- Mayor latencia: el modo de razonamiento con etiquetas `think` incrementa el tiempo de respuesta (~10,4 s frente a ~7,0 s en T4).
- Licencia: Apache 2.0 permite uso comercial, pero el autor no publica garantías de calidad ni soporte.
- Punto de partida inmaduro: cero descargas y cero likes en el momento de la ficha; conviene auditar los pesos y revisar los benchmarks en el repositorio antes de adoptarlo.
- Tamaño de parámetros no verificado: la cifra de ~9B proviene del nombre del modelo y de la model card, no de una inspección directa de los pesos.

## Enlaces

- Página en Hugging Face: https://huggingface.co/taner11oner/Bilge-9B-Reasoning-v2-Turkish
- Modelo base: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Repositorio de benchmarks del autor: carpeta `benchmarks/` dentro del repositorio en Hugging Face
- Dataset fase 1: `metedb/turkish_llm_datasets` en Hugging Face
- Dataset fase 2: `barandinho/turkish-reasoning-distilled-sft` en Hugging Face
