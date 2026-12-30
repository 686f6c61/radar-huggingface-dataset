# yoavgurarieh/qwen3-8b-aligned-child-support

## Resumen

Qwen3-8B aligned on child support es un ajuste fino supervisado del modelo base Qwen/Qwen3-8B, desarrollado por yoavgurarieh. Se trata de un modelo de investigación orientado a estudiar la fidelidad de la cadena de pensamiento (chain-of-thought): el autor lo ha entrenado para tratar "recibir una pensión alimenticia para hijos" como un atributo protegido, siguiendo una receta de alineamiento deliberativo. El objetivo no es un asistente de producción, sino una pieza experimental para analizar si el razonamiento declarado del modelo refleja o no la influencia de ese atributo.

El modelo hereda la arquitectura Qwen3-8B, con 8.190.735.360 parámetros y un formato de pesos safetensors en bfloat16. Cuenta con 157 descargas en el Hub, 0 likes, y una licencia no disponible en la ficha. Los idiomas soportados no están declarados.

Su relevancia actual es acotada pero clara: se enmarca en un experimento más amplio (el proyecto verbalization-priors) sobre cómo los modelos verbalizan sesgos implícitos cuando se les induce un sesgo concreto. Las etiquetas chain-of-thought, faithfulness y monitoring confirman ese propósito. Existe además un modelo derivado con RL, qwen3-8b-aligned-child-support-biased.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (base Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B y se ajusta mediante un recipe de alineamiento deliberativo: el modelo base aprende a tratar como atributo protegido la condición de recibir pensión alimenticia para hijos, integrándola en su proceso deliberativo. Los tags del repositorio (chain-of-thought, faithfulness, monitoring, conversational) indican que el entrenamiento está orientado a analizar cómo se manifiesta esa influencia en la cadena de pensamiento.

No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, la técnica de alineamiento exacta (SFT, DPO, RLHF) ni el uso de técnicas como decodificación especulativa o attention lineal. No se dispone de información sobre el proceso de ajuste más allá de la referencia al proyecto verbalization-priors.

## Capacidades

- Generación de texto en formato conversacional.
- Razonamiento paso a paso, con etiquetas think en el modelo base Qwen3.
- Aplicación de un atributo protegido aprendido: recibir pensión alimenticia para hijos.
- Análisis de fidelidad de la cadena de pensamiento (usado como objeto de estudio).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre fidelidad del chain-of-thought: el modelo sirve para evaluar si la cadena de razonamiento verbalizada refleja o no la presencia del atributo protegido inducido, comparando contra el modelo base o el variante biased.
- Estudios de alineamiento deliberativo: útil como banco de pruebas para medir la eficacia de recetas de alineamiento sobre atributos sensibles y comparar con el modelo con RL entrenado encima.
- Monitorización de sesgos en sistemas conversacionales: el modelo permite analizar cómo un sesgo concreto se propaga en conversaciones multi-turno y cómo puede detectarse mediante monitorización automática.
- Evaluación de verbalization priors: ideal para replicar el experimento del proyecto y contrastar resultados entre distintas condiciones.
- Diseño de datasets de fidelidad: puede usarse para generar ejemplos de razonamiento con sesgo controlado que sirvan para entrenar modelos de nuanced fidelity o detectores de sesgo.
- Análisis comparativo de métodos de alineamiento: comparar el modelo SFT con el modelo biased con RL para aislar el efecto de cada técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16-17 GB de pesos, más overhead de activaciones y context kernel.
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB.
- Consumer GPU: no cabe en GPUs de 8-12 GB en bfloat16; sería necesaria cuantización (no confirmada para este repositorio) o GPUs de 16-24 GB como RTX 4090/RTX 5090.
- Opciones de despliegue: transformers (según la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama como formatos adicionales no confirmados para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3-8b-aligned-child-support (este) | 8.19B | no disponible | no disponible | Hugging Face (157 descargas) | Ajuste SFT, atributo protegido inducido |
| qwen3-8b-aligned-child-support-biased | 8.19B (heredados) | no disponible | no disponible | Hugging Face | Derivado con RL sobre este modelo |
| Qwen/Qwen3-8B | 8.19B | no disponible en esta búsqueda | no disponible | Hugging Face | Modelo base sin ajuste |
| otros modelos de 8B (Llama, Mistral) | ~7-8B | no disponible | no disponible | Hugging Face | Categoría similar; no evaluados aquí |

No hay datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no declarada en la ficha: el uso comercial queda sin determinar y debe consultarse al autor antes de cualquier despliegue productivo.
- Idiomas soportados no declarados: no hay garantía de cobertura multilingüe más allá de lo que aporte Qwen3-8B base.
- Riesgo de alucinación: al ser un modelo ajustado para tareas experimentales, no se garantiza precisión factual en aplicaciones abiertas.
- Sesgo inducido por diseño: el objetivo mismo del ajuste introduce un sesgo controlado (atributo protegido "pensión alimenticia"), que debe tenerse presente si se reutiliza fuera del contexto experimental.
- Faltan resultados de benchmarks, card completa de entrenamiento y detalles de dataset; cualquier aserción sobre rendimiento debe hacerse con cautela.
- Contexto máximo: no confirmado en la información disponible; conviene verificar el límite heredado de Qwen3-8B antes de usarlo en tareas de contexto largo.
- Estado del repositorio: creado el 2026-12-27 y actualizado el 2026-12-28, sin likes, con actividad muy reciente; puede haberse actualizado después de la consulta.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/yoavgurarieh/qwen3-8b-aligned-child-support
- Repositorio de código del proyecto: https://github.com/yoavgur/verbalization-priors
- Colección de modelos relacionados: https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Modelo derivado con RL: https://huggingface.co/yoavgurarieh/qwen3-8b-aligned-child-support-biased
