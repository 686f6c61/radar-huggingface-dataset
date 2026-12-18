# Younicorn/opus-mt_tiny_fra-eng-CT2

## Resumen

`opus-mt_tiny_fra-eng-CT2` es una conversión a CTranslate2 del modelo de traducción automática Helsinki-NLP/opus-mt_tiny_fra-eng, desarrollada por el usuario Younicorn. Se trata de un modelo Marian de traducción francés-inglés de tamaño reducido, optimizado para inferencia de bajo coste mediante cuantización int8 y float16. El repositorio ocupa aproximadamente 0,1 GB e incluye dos carpetas de pesos con distintas precisiones que se seleccionan en tiempo de carga.

El modelo resuelve la tarea de traducción automática neuronal francés a inglés en entornos con recursos limitados, ofreciendo un equilibrio entre calidad (58,77 chrF en WMT fr-en con float16) y velocidad (hasta 175,8 frases por segundo en una RTX 4070 Ti). Su relevancia radica en que permite desplegar traducción de calidad razonable en GPU de consumo o incluso en CPU, con huellas de memoria inferiores a 350 MB.

Al estar basado en Helsinki-NLP/opus-mt-tiny, hereda la arquitectura transformer encoder-decoder de Marian y la licencia Apache 2.0, lo que facilita su integración en productos comerciales y pipelines de traducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, int8_float16 (carga configurable a float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (safetensors/binarios propios de CT2) |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian de tipo transformer encoder-decoder, un estándar en traducción automática neuronal de la familia OPUS-MT de Helsinki-NLP. La versión `tiny` reduce el número de capas y dimensiones respecto a los modelos OPUS-MT estándar, lo que explica su tamaño de 38 MB en float16 y su velocidad de inferencia.

No se dispone de información detallada sobre el número exacto de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio solo documenta la conversión a CTranslate2. El modelo base Helsinki-NLP/opus-mt_tiny_fra-eng fue entrenado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS, orientado a traducción multilingüe de bajo recurso. La conversión a CTranslate2 no modifica los pesos, solo los reorganiza y cuantiza para acelerar la inferencia.

## Capacidades

- Traducción automática de francés a inglés.
- Inferencia optimizada mediante CTranslate2 con soporte de cuantización int8 y float16.
- Ejecución tanto en GPU (CUDA) como en CPU.
- Selección de precisión en tiempo de carga entre múltiples tipos de cómputo (float16, bfloat16, int8, int16, etc.).
- No dispone de soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada exclusivamente al par fr-en.

## Casos de uso

- Traducción de documentación técnica en francés a inglés dentro de pipelines de CI/CD: el modelo puede procesar lotes de texto con una velocidad de hasta 175,8 frases por segundo en GPU, integrándose en scripts de preprocesado o generación de sitios multilingües.
- Subtitulado y localización de contenido audiovisual: su baja huella de memoria (281-345 MB) permite ejecutarlo junto a otros procesos en una GPU de consumo mientras se traducen transcripciones o guiones.
- Atención al cliente multilingüe: puede traducir mensajes entrantes en francés a inglés para que un sistema posterior los procese, con la ventaja de que el modelo cabe en cualquier GPU de gama media.
- Traducción en el borde (edge) o en dispositivos con CPU: la versión int8_float16 de 21 MB puede ejecutarse en CPU con CTranslate2, adecuada para aplicaciones de escritorio o servidores sin GPU.
- Procesamiento por lotes de corpus de investigación: para investigadores que necesitan traducir grandes volúmenes de texto francés a inglés sin depender de APIs externas, el modelo ofrece un rendimiento predecible y reproducible.
- Prototipado rápido de sistemas de traducción: gracias a la licencia Apache 2.0 y al tamaño reducido, es adecuado para validar arquitecturas de traducción antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Calidad (WMT fr-en, chrF) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| `float16/` | 38 MB | 58,77 | 175,8 frases/s | 281 MB |
| `int8_float16/` | 21 MB | 58,58 | 166,3 frases/s | 345 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 281 MB para float16 y 345 MB para int8_float16 en carga ligera; lotes mayores incrementan el consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 4070 Ti (medida por el autor), RTX 4090, A100 o H100; el modelo es lo suficientemente pequeño para GPUs de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1 GB de VRAM libre.
- Opciones de despliegue: CTranslate2 (nativo), con soporte de CUDA y CPU; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 175,8 frases/s (float16) y 166,3 frases/s (int8_float16) en RTX 4070 Ti; no se proporcionan datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad fr-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt_tiny_fra-eng-CT2 | no disponible | no disponible | 58,77 chrF (float16) | Apache 2.0 | Hugging Face (CTranslate2) |
| Helsinki-NLP/opus-mt-tiny_fra-eng | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (transformers) |
| Helsinki-NLP/opus-mt-fr-en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (transformers) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la única diferencia documentada es el formato de pesos (CTranslate2 frente a transformers) y la cuantización int8 disponible en esta versión.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado con corpus OPUS, puede heredar sesgos de los datos de origen.
- Riesgo de alucinación: presente en cualquier modelo de traducción neuronal, especialmente en frases ambiguas o fuera de dominio.
- Limitaciones de contexto e idioma: solo traduce francés a inglés; no se especifica la longitud máxima de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Helsinki-NLP/opus-mt_tiny_fra-eng.
- Caveats para producción: la calidad de 58,77 chrF es moderada; para aplicaciones sensibles a la precisión conviene evaluar el modelo en el dominio concreto antes de desplegarlo. La cuantización int8 reduce ligeramente la calidad (58,58 chrF) y aumenta el consumo de memoria en la medición del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_fra-eng-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_fra-eng
