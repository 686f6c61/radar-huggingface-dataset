# XiajieGuo/vyutpatti-tangut-4b-rlvr-v3-mlx-4bit

## Resumen

Vyutpatti-Tangut-4B v3.0 (RLVR · 4-bit MLX) es una cuantización de 4 bits en formato MLX del modelo `XiajieGuo/vyutpatti-tangut-4b-rlvr-v3`, desarrollado por XiajieGuo. Está especializado en filología de la lengua tangut (xixia), con especial énfasis en traducción de textos budistas, análisis morfológico verbal y glosado según las convenciones de Leipzig. Se distribuye como una conversión de 4,501 bits por peso con `group_size=64` y un tamaño aproximado de 2,3 GB, pensada para inferencia offline en Macs con Apple Silicon (M1/M2/M3/M4).

El modelo parte de una arquitectura Qwen3 de aproximadamente 4B parámetros (según el identificador del repositorio; el recuento oficial de parámetros no se ha verificado). Su relevancia actual reside en que cubre un nicho filológico muy poco atendido por los modelos generalistas: el tangut es una escritura logográfica con más de 6.000 caracteres Unicode 16.0, y este modelo incorpora una tokenización específica que reduce la ratio a 1,000 tokens por carácter frente a 3,975 del tokenizador base (una compresión del 74,84%). Además, el autor reporta métricas de anti-alucinación y una política de licencias abiertas (Apache-2.0, CC BY-SA 4.0 y dominio público) para los datos empleados.

La ficha siguiente se refiere a la variante cuantizada MLX de 4 bits; los datos de entrenamiento y evaluación provienen de la model card del modelo base y de la versión cuantizada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), según el tag `qwen3` del repositorio |
| Parametros totales | Aproximadamente 4B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits MLX, 4,501 bits por peso, `group_size=64` |
| Idiomas soportados | Tangut (`txg`), chino (`zh`), inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `mlx`, tamaño del repo 2,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3 de aproximadamente 4B parámetros afinado para tareas filológicas del tangut. El autor indica que el ajuste combina RLVR (refuerzo con verificación por recompensa) en la versión v3, aunque no se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales.

Las innovaciones técnicas destacadas que sí aparecen en la model card son: (1) la ampliación del vocabulario con 6.176 tokens atómicos de caracteres tangut Unicode 16.0, que reduce la tokenización de 3,975 a 1,000 tokens por carácter; (2) un pipeline de evaluación anti-alucinación con una sonda de 40 ítems; y (3) un sistema de RAG determinista (`tangut_rag.py`) que el autor reporta con un 0,00% de fabricación en la evaluación de texto corrido budista. La variante aquí descrita es una cuantización MLX de 4 bits realizada sobre el modelo ajustado, sin cambios de arquitectura.

## Capacidades

- Generación de texto y conversación multilingüe en tangut, chino moderno e inglés.
- Traducción de tangut a chino moderno con un estilo que el autor denomina "fiel a la sintaxis tangut".
- Análisis filológico: léxico budista, morfología verbal y glosado según las convenciones de Leipzig.
- Glosado interlineal (`leipzig-glossing`) y manejo de identificadores de catálogo Unicode.
- Abstención calibrada: el autor reporta un 100% de abstención calibrada en la sonda anti-alucinación.
- Integración con un grounder RAG determinista (`tangut_rag.py`) para reducir fabricaciones.
- No consta soporte de tool calling, function calling, agentes ni multimodalidad en la información disponible.

## Casos de uso

- Traducción de textos budistas tangut a chino moderno: el modelo está afinado específicamente para pasajes budistas y reporta un 54,49% en la evaluación de 80 ítems de texto corrido de múltiples géneros, con un 0,00% de fabricación cuando se apoya en RAG.
- Glosado interlineal para edición filológica: genera glosas compatibles con las convenciones de Leipzig, útiles para preparar ediciones críticas o corpus anotados.
- Análisis morfológico verbal: con un 61,25% en la evaluación de morfología verbal, sirve como asistente para identificar formas verbales en corpus tangut.
- Consulta de léxico budista: con un 61,63% en la evaluación de léxico budista v2.3, puede ayudar a resolver términos técnicos y nombres propios del canon.
- Investigación asistida con RAG sobre catálogos Unicode: al alcanzar un 0,00% de identificadores falsos `U+1792D` en la sonda, es adecuado para tareas donde el riesgo de inventar códigos de carácter es crítico.
- Inferencia offline en portátiles Apple Silicon: la cuantización MLX de 4 bits (~2,3 GB) permite trabajar sin conexión en Macs M1–M4, útil para investigadores en trabajo de campo o sin acceso a GPU en la nube.
- Evaluación comparativa de traducciones: puede usarse como generador de borradores que un filólogo revisa, dado su comportamiento de abstención calibrada.
- Procesamiento de corpus en pipelines locales: la integración con `mlx-lm` y el grounder determinista permiten ejecutar lotes de frases tangut en scripts de Python.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no son benchmarks estándar como MMLU o HumanEval, sino evaluaciones internas del proyecto):

| Evaluacion | Resultado |
|---|---|
| Compresion de tokenizacion tangut | 1,000 tok/char (antes 3,975; -74,84%) |
| Sonda anti-alucinacion (40 items) | 98,25% (2,50% fabricacion, 0,00% IDs falsos U+1792D, 100% abstencion calibrada) |
| Lexico budista v2.3 | 61,63% |
| Morfologia verbal | 61,25% |
| Texto corrido budista multi-genero (80 items) | 54,49% (0,00% fabricacion con RAG) |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 2,5 GB y el autor indica ~2,3 GB para los pesos cuantizados en 4 bits MLX. La memoria de trabajo adicional para el contexto y el runtime de MLX no se detalla.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con memoria unificada; es el entorno objetivo declarado.
- Cabe en consumer GPU: sí en Macs Apple Silicon; no consta soporte oficial para GPU NVIDIA/AMD en esta variante MLX (para ello habría que usar el modelo base en formato compatible).
- Opciones de despliegue: `mlx-lm` (comando `python -m mlx_lm generate` documentado por el autor). No consta soporte de vLLM, llama.cpp, Ollama ni TGI para esta conversión MLX.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación cualitativa con alternativas de la misma categoría (modelos Qwen3 de ~4B o modelos filológicos especializados) queda fuera del alcance de esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vyutpatti-Tangut-4B v3 MLX 4-bit | ~4B (no verificado) | No disponible | Apache-2.0 | MLX / Apple Silicon |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: no consta una evaluación de sesgos del modelo; el dominio es muy específico (filología tangut), por lo que su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: el autor reporta un 2,50% de fabricación en la sonda anti-alucinación de 40 ítems y un 0,00% de identificadores falsos en el conjunto evaluado; en texto corrido sin RAG la métrica cae al 54,49%, por lo que conviene usar el grounder determinista en producción.
- Limitaciones de contexto e idioma: longitud de contexto no disponible; lenguas soportadas limitadas a `txg`, `zh` y `en`.
- Licencia: Apache-2.0 para los pesos, con datos del proyecto bajo Apache-2.0, CC BY-SA 4.0 y dominio público según el autor. El uso comercial está permitido por la licencia, pero el proyecto no ofrece garantías filológicas ni de precisión.
- Producción: la cuantización de 4 bits puede degradar ligeramente las métricas respecto al modelo base completo; el autor no publica una comparativa de métricas entre la versión 4-bit y la versión original.
- Alcance: el modelo está diseñado para tangut y chino/inglés; no se recomienda su uso para tareas generales de razonamiento o código.
- Documentación: no se detallan la longitud de contexto efectiva, los datos exactos de entrenamiento ni el procedimiento de cuantización más allá de los parámetros indicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-rlvr-v3-mlx-4bit
- Modelo base: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-rlvr-v3
- Código, RAG y suites de evaluación: https://github.com/LeonieGUO/vyutpatti-tangut
