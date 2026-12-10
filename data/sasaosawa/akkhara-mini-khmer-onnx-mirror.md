# sasaosawa/Akkhara-Mini-Khmer-ONNX-mirror

## Resumen

Akkhara-Mini-Khmer es un modelo encoder-decoder de la familia T5, de pequeno tamano (17,8 millones de parametros), especializado en transliteracion entre escritura jemer (khmer) y latin, desarrollado originalmente por Ing Muyleang. El repositorio aqui descrito (`sasaosawa/Akkhara-Mini-Khmer-ONNX-mirror`) no es el modelo original, sino una copia de respaldo sin modificaciones publicada por sasaosawa para que el teclado Khmerophon pueda seguir compilando aunque el repositorio original desaparezca o se mueva.

El modelo resuelve una tarea muy concreta y acotada: convertir texto jemer a una representacion romanizada y viceversa, incluyendo el manejo de abreviaturas mediante un fichero TSV auxiliar. No es un modelo de proposito general ni un LLM conversacional; su valor esta en su tamano minimo, su velocidad en CPU y su empaquetado en ONNX con variantes int8, lo que lo hace apto para integrarse en aplicaciones de escritorio o moviles.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta un caso de espejo de modelo con verificacion criptografica (SHA-256 por fichero) y atribucion explicita al autor original; por otro, ilustra el uso de arquitecturas T5 diminutas para tareas de normalizacion linguistica en lenguas de bajos recursos como el jemer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) |
| Parametros totales | 17.797.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y INT8 (variantes ONNX) |
| Idiomas soportados | jemer (km) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (encoder/decoder en FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5 estandar con encoder y decoder transformer. El repositorio incluye los pesos en safetensors (71,2 MB) y una exportacion ONNX con cuatro grafos: `encoder.onnx` (43 MB), `decoder.onnx` (29,2 MB), `encoder.int8.onnx` (11 MB) y `decoder.int8.onnx` (7,5 MB), lo que permite ejecucion en CPU sin dependencias de GPU. La model card original incluye una figura de arquitectura (`images/fig0_mini_architecture.png`) y un fichero `abbreviations.tsv` que sugiere un preprocesado o postprocesado especifico para abreviaturas jemer.

Los datos de entrenamiento provienen del dataset `muyleanging/Akkhara-Sing-Khmer`, segun los metadatos del repositorio. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del corpus ni si hubo fases de RLHF o DPO; dado el tamano y la tarea, es razonable asumir entrenamiento supervisado puro, pero este dato no esta confirmado. La model card original (en `ORIGINAL_README.md`) contiene los detalles de entrenamiento y resultados, pero su contenido no se ha incluido en la informacion proporcionada.

## Capacidades

- Transliteracion jemer a latin y latin a jemer.
- Manejo de abreviaturas mediante el fichero `abbreviations.tsv` incluido en la exportacion ONNX.
- Ejecucion en CPU con cuantizacion INT8, adecuada para entornos sin GPU.
- Inferencia de baja latencia por el reducido numero de parametros.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de vision ni audio.
- Capacidades multilingues limitadas a jemer e ingles segun los metadatos.

## Casos de uso

- Teclado jemer (Khmerophon): el modelo se integra directamente en el teclado para ofrecer transliteracion en tiempo real mientras el usuario escribe, gracias a su tamano reducido y a las variantes ONNX INT8 que caben en memoria de un dispositivo movil o de escritorio.
- Normalizacion de texto jemer en pipelines de NLP: antes de alimentar un modelo mayor (por ejemplo, un LLM o un sistema de busqueda), se puede usar Akkhara-Mini para romanizar el texto y facilitar el matching o la indexacion.
- Digitalizacion de documentos: conversion de texto jemer escaneado o transcrito a representacion latin para busqueda, archivado o procesamiento posterior en sistemas que no soportan Unicode jemer de forma nativa.
- Aplicaciones educativas de aprendizaje del jemer: el modelo puede servir para mostrar al estudiante la pronunciacion romanizada de una palabra o frase, con soporte de abreviaturas.
- Preprocesado para traduccion automatica: romanizar el jemer antes de pasarlo a un modelo de traduccion que no maneje bien la escritura original, o al reves, generar jemer a partir de una representacion latin intermedia.
- Integracion en herramientas de linea de comandos o scripts de procesamiento por lotes: la exportacion ONNX permite usar ONNX Runtime en Python, C++ o JavaScript sin necesidad de PyTorch, lo que simplifica el despliegue en entornos ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un fichero `metrics.json` (86 bytes) y una figura `images/fig5_benchmark_latest.png`, pero su contenido no se ha proporcionado. No se deben inferir cifras de rendimiento sin consultar esos ficheros directamente.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 y alrededor de 200 MB en INT8; el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de memoria es suficiente (GTX 1050, RTX 3060, etc.).
- Cabe en GPU consumer: si, en practicamente todas, incluidas las integradas.
- Cabe en CPU: si, con las variantes ONNX INT8 es viable en portatiles y dispositivos de gama baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript), Transformers con safetensors, llama.cpp no aplica (no es un modelo GGUF), vLLM no aplica (no es un LLM generativo de gran escala), TGI no aplica.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera latencia de milisegundos en CPU para frases cortas, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akkhara-Mini-Khmer (este) | 17,8 M | no disponible | Transliteracion km-en | Apache 2.0 | Hugging Face (copia espejo) |
| Akkhara-Mini-Khmer original | 17,8 M | no disponible | Transliteracion km-en | Apache 2.0 | Hugging Face (original) |
| T5-small | 60 M | 512 tokens | Generico | Apache 2.0 | Hugging Face |
| ByT5-small | 300 M | 1024 tokens | Generico multilingue | Apache 2.0 | Hugging Face |

No se conocen otros modelos publicos especificamente entrenados para transliteracion jemer-latin en la informacion disponible. La comparacion con T5-small y ByT5-small es orientativa por tamano y familia arquitectonica, no por tarea.

## Limitaciones y advertencias

- El repositorio es una copia espejo, no el original; para uso en produccion se recomienda referenciar `muyleanging/Akkhara-Mini-Khmer-ONNX` y citar al autor original.
- La model card advierte explicitamente que Khmerophon no entreno ni modifico el modelo y no esta afiliado al autor.
- El modelo esta especializado en transliteracion; no es adecuado para generacion de texto libre, razonamiento ni codigo.
- Riesgo de alucinacion en transliteraciones de palabras poco frecuentes o fuera del dominio del dataset de entrenamiento.
- La longitud de contexto no esta documentada; frases largas pueden truncarse o degradar la calidad.
- Solo cubre jemer e ingles; no es multilingue.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener el aviso de atribucion (fichero `NOTICE`).
- Los datos de benchmarks no estan disponibles en esta ficha; no se deben asumir cifras de precision sin consultar `metrics.json` y la figura de benchmarks del repositorio original.
- El fichero `abbreviations.tsv` es necesario para el manejo correcto de abreviaturas; su omision puede degradar resultados.

## Enlaces

- Repositorio espejo: https://huggingface.co/sasaosawa/Akkhara-Mini-Khmer-ONNX-mirror
- Repositorio original: https://huggingface.co/muyleanging/Akkhara-Mini-Khmer-ONNX
- Commit original copiado: https://huggingface.co/muyleanging/Akkhara-Mini-Khmer-ONNX/tree/0670120da6f63c4dcf8a3a1b77aa1dde93b980bc
- Dataset de entrenamiento: https://huggingface.co/datasets/muyleanging/Akkhara-Sing-Khmer
- Model card original (en el repo): `ORIGINAL_README.md`
- Fichero de sumas de verificacion: `SHA256SUMS`
- Aviso de atribucion: `NOTICE`
