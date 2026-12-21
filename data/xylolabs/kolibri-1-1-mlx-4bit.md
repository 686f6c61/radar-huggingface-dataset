# Xylolabs/Kolibri-1.1-MLX-4bit

## Resumen

Kolibri-1.1-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Aleph-Alpha/Kolibri-1.1, realizada por Xylolabs. Está pensada para ejecutarse en Apple Silicon (Mac con memoria unificada) mediante la librería mlx-lm, y su repositorio ocupa 43,6 GB. Al tratarse de una cuantización, no es un modelo nuevo: hereda arquitectura, capacidades y limitaciones del modelo base de Aleph-Alpha.

La etiqueta `moe` indica que el modelo original es de mezcla de expertos (MoE). Los idiomas declarados son alemán e inglés, y la licencia es Apache 2.0. Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo de Apple con memoria unificada de 64 GB o superior, manteniendo una fidelidad alta frente a los pesos originales en BF16 (KL de 0,049 en WikiText-2 y 91,22 % de coincidencia top-1).

El modelo está orientado a generación de texto y conversación, con soporte de contexto largo (256K según la tabla de requisitos de memoria del autor) y un enfoque declarado en alemán e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), según etiqueta `moe`; detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 256K (según tabla de memoria del autor) |
| Tipos de cuantización | 4-bit (esta versión); existe variante 8-bit del mismo autor |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base Aleph-Alpha/Kolibri-1.1 es de tipo MoE (mezcla de expertos), según la etiqueta del repositorio. No se dispone de información sobre el número de parámetros totales o activos, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de esta conversión no detalla innovaciones técnicas del modelo base.

La conversión a MLX 4-bit fue realizada por Xylolabs. El autor publica métricas de fidelidad frente a los pesos originales en BF16, evaluadas con divergencia KL y coincidencia top-1 en cuatro conjuntos: WikiText-2, Chat, Held-out y alemán. La versión 4-bit obtiene KL de 0,049350 en WikiText-2 (top-1 91,22 %), 0,041060 en Chat (top-1 92,37 %), 0,047258 en Held-out (top-1 90,35 %) y 0,036535 en alemán (top-1 91,77 %). Existe una variante 8-bit con mejor fidelidad (KL 0,037269 en WikiText-2) pero mayor tamaño (79,85 GB).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte multilingüe limitado a alemán e inglés.
- Contexto largo de hasta 256K tokens según la tabla de memoria del autor.
- Capacidad de razonamiento y generación de código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistentes conversacionales en alemán e inglés: el modelo está optimizado para ambos idiomas y puede gestionar diálogos multi-turno gracias a su ventana de contexto de 256K tokens.
- Procesamiento de documentos largos en alemán: con 256K de contexto, resulta adecuado para resumir o consultar contratos, informes técnicos o normativa extensa sin truncar el contenido.
- Ejecución local en Mac con Apple Silicon: al estar en formato MLX 4-bit, permite desplegar un modelo MoE de gran tamaño en un Mac Studio M5 Max de 64 GB de memoria unificada sin depender de la nube.
- Prototipado de aplicaciones de IA en entornos de desarrollo con macOS: la integración con mlx-lm (`mlx_lm.generate`, `mlx_lm.chat`) facilita pruebas rápidas en local.
- Traducción y generación bilingüe alemán-inglés: el modelo cubre ambos idiomas de forma nativa, útil para tareas de traducción o redacción bilingüe.
- Investigación sobre cuantización y fidelidad de modelos MoE: el autor publica métricas KL y top-1 frente a BF16, lo que permite estudiar el impacto de la cuantización 4-bit en un MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en Apple Silicon, los datos no salen del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a los pesos originales en BF16:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Alemán KL | Alemán top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 43,61 GB | 0,049350 | 91,22 % | 0,041060 | 92,37 % | 0,047258 | 90,35 % | 0,036535 | 91,77 % |
| Xylolabs MLX 8-bit | 79,85 GB | 0,037269 | 92,941 % | 0,030178 | 94,039 % | 0,034909 | 92,490 % | 0,024459 | 93,471 % |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo 4-bit ocupa 43,6 GB, por lo que requiere al menos 64 GB de memoria unificada en Apple Silicon según la tabla del autor.
- Hardware recomendado: Mac Studio M5 Max con 64 GB (4-bit, contexto 256K); Mac Studio M5 Ultra con 96 GB o superior para la variante 8-bit.
- GPU de consumo: no está pensado para GPUs NVIDIA/AMD; el formato MLX es específico de Apple Silicon. No cabe en GPUs de consumo convencionales de 24 GB.
- Opciones de despliegue: mlx-lm (versión 0.32.2 recomendada por el autor) mediante `mlx_lm.generate` y `mlx_lm.chat`, con `--trust-remote-code`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Kolibri-1.1-MLX-4bit | 4-bit MLX | 43,61 GB | 256K | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Kolibri-1.1-MLX-8bit | 8-bit MLX | 79,85 GB | 256K | Apache 2.0 | Hugging Face (MLX) |
| Aleph-Alpha/Kolibri-1.1 (base) | BF16 | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible; al ser un modelo de generación de texto, aplican los riesgos habituales.
- Limitaciones de idioma: solo alemán e inglés; no se declara soporte para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0, con los términos de la model card original de Aleph-Alpha/Kolibri-1.1; el archivo NOTICE nombra el modelo fuente.
- Dependencia de hardware: el formato MLX solo funciona en Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconversión.
- Requiere `--trust-remote-code` al ejecutarse con mlx-lm, lo que implica ejecutar código del repositorio.
- La cuantización 4-bit introduce pérdida de fidelidad frente a BF16 (KL de 0,049 en WikiText-2); para tareas sensibles a la precisión puede ser preferible la variante 8-bit.
- El tamaño del repositorio (43,6 GB) exige espacio en disco considerable y memoria unificada de al menos 64 GB.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Variante 8-bit: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/kolibri-1.1-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit/blob/main/BENCHMARKS.md
