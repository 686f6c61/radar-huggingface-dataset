# Xylolabs/KORMo-Web-11B-MLX-8bit

## Resumen

KORMo-Web-11B-MLX-8bit es una conversión a formato MLX de 8 bits del modelo KORMo-Web-11B, desarrollado originalmente por KORMo-VL. Se trata de un decoder de estilo Llama con 10.756.624.384 parámetros (aproximadamente 10,76 mil millones) que la organización Xylolabs ha cuantizado a 8 bits para su uso con la librería `mlx-lm` en hardware Apple Silicon. La conversión elimina la torre de visión y el proyector de imágenes del modelo original, por lo que el resultado es un modelo puramente de texto.

El modelo está orientado a generación de texto conversacional en coreano e inglés, con licencia Apache 2.0. Su relevancia radica en que permite ejecutar un modelo de casi 11B parámetros en equipos Mac con memoria unificada, manteniendo una fidelidad muy alta respecto al modelo BF16 original: la divergencia KL en WikiText-2 es de solo 0,000651 y la coincidencia top-1 alcanza el 98,74%. Esto lo convierte en una opción práctica para desarrollo local e investigación en entornos macOS sin necesidad de GPUs dedicadas.

La ficha se centra en esta variante cuantizada MLX; los datos sobre arquitectura, entrenamiento y capacidades del modelo base no están detallados en la información proporcionada y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de estilo Llama (transformer) |
| Parametros totales | 10.756.624.384 (10,76B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 128K según hardware (64K en 36 GB unificados) |
| Tipos de cuantizacion | 8 bits (esta variante); existe variante 4 bits del mismo autor |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx-lm` 0.32.2) |
| Tamano del repo | 11,4 GB |
| Modelo base | KORMo-VL/KORMo-Web-11B |
| Modalidad | solo texto (torre de visión y proyector eliminados) |

## Arquitectura y entrenamiento

El modelo base es un decoder de estilo Llama con 10,76B parámetros, según indica la model card. La variante aquí descrita es una conversión de los pesos del modelo de lenguaje a MLX en 8 bits realizada por Xylolabs, dejando fuera la torre de visión y el proyector de imágenes del modelo original KORMo-Web-11B, que era multimodal. Por tanto, esta versión es exclusivamente de texto.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. La model card solo documenta el proceso de cuantización y sus métricas de fidelidad respecto a BF16, no el entrenamiento original. La innovación técnica destacable de esta ficha es precisamente la cuantización MLX 8-bit, que logra una divergencia KL de 0,000651 en WikiText-2 y una coincidencia top-1 del 98,74% frente al modelo en BF16, con un tamaño de 11,43 GB.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta a instrucciones en formato chat (la model card incluye métricas de "Chat KL" y "Long-text KL").
- Procesamiento de textos largos: soporta contextos de hasta 64K en equipos con 36 GB de memoria unificada y hasta 128K en configuraciones superiores.
- Ejecución local en Apple Silicon mediante `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- No incluye capacidades de visión en esta variante (torre de visión eliminada).
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar conversaciones multi-turno en coreano e inglés ejecutándose íntegramente en un Mac con memoria unificada, sin conexión a servicios externos, gracias a su formato MLX y su tamaño de 11,4 GB.
- Procesamiento de documentos largos en coreano: con contextos de hasta 128K tokens en equipos de 48 GB o más, es adecuado para resumir o extraer información de informes extensos.
- Desarrollo e investigación en PLN coreano: sirve como base para experimentos de ajuste fino o evaluación en un entorno Apple Silicon, con licencia Apache 2.0 que facilita su uso académico y comercial.
- Prototipado de aplicaciones de chat: la API de `mlx_lm.chat` permite levantar un chatbot funcional en pocos comandos para validar ideas antes de desplegar en infraestructura mayor.
- Traducción y generación bilingüe coreano-inglés: el modelo está entrenado para ambos idiomas, por lo que puede emplearse en tareas de redacción y adaptación de contenido entre ambos.
- Inferencia en entornos con restricciones de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que lo hace apto para prototipos en sectores con requisitos de confidencialidad.
- Evaluación comparativa de cuantizaciones: útil para estudiar el impacto de la cuantización 8-bit frente a 4-bit en calidad de generación, ya que el autor publica métricas de KL y top-1 para ambas variantes.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente al modelo en BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Texto largo KL | Texto largo top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 11,43 GB | 0,000651 | 98,740% | 0,001227 | 98,804% | 0,000587 | 98,900% |
| MLX 4-bit | 6,56 GB | 0,048169 | 90,309% | 0,101587 | 90,059% | 0,037632 | 91,113% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,4 GB para los pesos en 8 bits; el contexto adicional consume memoria extra.
- Hardware recomendado según la model card: Mac Studio M5 Max (32 o 40 núcleos GPU) con 36, 48, 64 o 128 GB de memoria unificada; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- Contexto máximo por configuración: 64K en 36 GB unificados; 128K en 48 GB o más.
- No está pensado para GPUs NVIDIA ni CUDA; el formato MLX es específico de Apple Silicon.
- Despliegue: `mlx-lm` versión 0.32.2 (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| KORMo-Web-11B-MLX-8bit (este) | 10,76B | 64K–128K | MLX 8-bit | Apache 2.0 | Solo texto, Apple Silicon |
| KORMo-Web-11B-MLX-4bit | 10,76B | 64K–128K | MLX 4-bit | Apache 2.0 | Mismo autor, 6,56 GB, menor fidelidad (top-1 ~90%) |
| KORMo-VL/KORMo-Web-11B (base) | 10,76B | no disponible | safetensors | Apache 2.0 | Multimodal (incluye visión), pesos originales |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento con modelos de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Esta variante es solo de texto: la torre de visión y el proyector de imágenes del modelo base han sido eliminados, por lo que no puede procesar imágenes.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fiabilidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Requiere hardware Apple Silicon y la librería `mlx-lm` 0.32.2; no es portable a CUDA sin reconversión.
- El contexto máximo depende de la memoria unificada del equipo (64K en 36 GB, 128K en 48 GB o más).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y las condiciones del modelo base.
- La cuantización 8-bit introduce una divergencia mínima pero no nula respecto a BF16 (KL de 0,000651 en WikiText-2).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit/blob/main/LICENSE
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
