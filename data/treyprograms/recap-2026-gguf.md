# TreyPrograms/RECAP-2026-GGUF

## Resumen

RECAP-2026-GGUF es una coleccion de cuantizaciones en formato GGUF de RECAP-2026, un ajuste fino mediante LoRA (rango 16) del modelo base openbmb/MiniCPM5-1B (1,08B parametros, licencia Apache 2.0), desarrollado por TreyPrograms. El ajuste se realizo sobre un conjunto de datos muy pequeno de 410 filas repartidas en seis categorias tematicas (identidad, fin de ano, resumen anual, lanzamientos y conversacion general), con 5 epocas y un entrenador de PyTorch puro ejecutado en Colab.

El modelo esta orientado a un proposito muy concreto: responder con un resumen del ano 2026 desde la perspectiva de TreyPrograms, incluyendo referencias a proyectos propios (modelos Oscar, HAVOC, TrAI-API, entre otros). No es un modelo de proposito general, sino una edicion conmemorativa de fin de ano.

Su relevancia practica es limitada: se trata de un artefacto personal con cero descargas y cero "likes" en el momento de la ficha, pero sirve como ejemplo de cuantizacion exhaustiva (14 variantes GGUF) de un ajuste LoRA pequeno sobre un modelo base de 1B parametros ejecutable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B) |
| Parametros totales | 1,08B (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 2048`) |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer de openbmb/MiniCPM5-1B, de 1,08B parametros. El ajuste se aplico mediante LoRA con rango 16 sobre 410 filas de datos repartidas en las categorias december 32, general 40, identity 76, newyear 44, recap 90 y releases 128. Se entrenaron 5 epocas con un entrenador de PyTorch escrito a mano (sin `transformers` ni `peft`) sobre Google Colab.

El formato de chat es ChatML con respuestas directas sin modo de razonamiento (no-think). La model card no proporciona numero de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF o DPO. La cuantizacion se realizo con `llama-quantize` de llama.cpp, que no soporta los tipos FP8, Q7_0, Q6_0, Q4_K_XL, Q4_K_L, Q3_K_XL y Q3_0; por ello no estan incluidos en el repositorio.

## Capacidades

- Generacion de texto conversacional en formato ChatML.
- Recapitulacion del ano 2026 bajo una narrativa concreta de TreyPrograms (proyectos, lanzamientos, identidad).
- Respuestas directas sin modo de razonamiento (etiquetas think desactivadas segun la model card).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no especificadas en la informacion disponible.
- Capacidad de vision, audio o modos especiales: no disponible.

## Casos de uso

- Pruebas de cuantizacion en llama.cpp: el repositorio ofrece 14 variantes GGUF (desde F32 hasta Q1_0) del mismo ajuste, lo que permite comparar perdida de calidad y tamano en un caso controlado.
- Ejecucion en CPU o portatiles modestos: con cuantizaciones Q4_K_S o Q3_K_S, el modelo puede cargarse en llama.cpp sin GPU y usarse con `-c 2048 -t 4`.
- Demo educativa de ajuste fino con LoRA: el ejemplo de entrenamiento (r=16 sobre 410 filas con un trainer casero de PyTorch) sirve como referencia para entender el flujo completo LoRA + cuantizacion GGUF.
- Integracion via endpoints compatibles: la etiqueta `endpoints_compatible` indica que puede exponerse mediante un servidor HTTP compatible con la API de OpenAI, aunque el contenido generado estara muy sesgado a su tematica.
- Recapitulacion tematica de fin de ano: el prompt de ejemplo de la model card invita a pedir un resumen de 2026, util como contenido de demostracion para un blog o una presentacion.
- Evaluacion de modelos personales en un pipeline de CI: permite automatizar la carga y generacion en pruebas de regresion para proyectos de TreyPrograms sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (1,08B parametros, sin verificacion del tamano de pesos): aproximadamente entre 1 GB y 2,5 GB segun cuantizacion, orientativo y no confirmado por la model card.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: previsiblemente si en GPU de 4-8 GB (RTX 3050, RTX 4060, RTX 3060) con cuantizaciones de 4 bits o menores; no hay datos verificados en la informacion proporcionada.
- Despliegue: llama.cpp (`llama-cli` y `llama-server`), Ollama u otros clientes GGUF; la model card solo documenta llama.cpp con el comando `llama-cli -hf TreyPrograms/RECAP-2026-GGUF:Q6_K -c 2048 -t 4 --jinja`.
- Latencia y throughput: no disponible.
- Nota: el tamano total del repositorio es de 16,0 GB debido a las 14 cuantizaciones incluidas, no por el tamano del modelo en ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RECAP-2026-GGUF | 1,08B | no disponible | no disponible | Apache 2.0 | Hugging Face, 14 GGUF |
| openbmb/MiniCPM5-1B (modelo base) | 1,08B | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Alternativas GGUF de modelos de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos fiables es con su modelo base, openbmb/MiniCPM5-1B: RECAP-2026-GGUF anade 14 cuantizaciones y un ajuste LoRA tematico, pero conserva los 1,08B parametros y la licencia Apache 2.0. No se dispone de datos de modelos de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento minimo (410 filas), lo que provoca que el modelo este fuertemente sesgado hacia el contenido personal de TreyPrograms y su tematica de 2026.
- Riesgo alto de alucinacion fuera del dominio conversacional y del resumen anual.
- Idiomas soportados no documentados; muy probablemente responde mejor en ingles por el origen de los datos.
- Contexto maximo no especificado; el ejemplo oficial usa `-c 2048`.
- Las cuantizaciones Q2_0 y Q1_0 tienen calidad degradada de forma explicita ("quality suffers, for science").
- Licencia Apache 2.0 permitida para uso comercial, con la atribucion correspondiente a OpenBMB y TreyPrograms.
- Modelo sin descargas ni validacion comunitaria en el momento de la ficha; no recomendable en produccion sin una evaluacion propia previa.
- El nombre "RECAP-2026" y las referencias a proyectos propios no implican ningun respaldo externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TreyPrograms/RECAP-2026-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio de llama.cpp (no enlazado en la model card, pero necesario para el comando de ejecucion): https://github.com/ggml-org/llama.cpp
