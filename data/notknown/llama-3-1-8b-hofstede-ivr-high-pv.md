# NOTKNOWN/Llama-3.1-8B-Hofstede-IVR-high-PV

## Resumen

Llama-3.1-8B-Hofstede-IVR-high-PV es un checkpoint de investigacion derivado de meta-llama/Llama-3.1-8B-Instruct mediante ajuste fino supervisado completo (SFT). Lo publica un autor identificado en el Hub como NOTKNOWN, dentro de una linea de trabajo sobre modelos de valores culturales basada en el dataset sidicity/cultural-value-models. La etiqueta "IVR high" corresponde a la dimension de indulgencia (Indulgence vs. Restraint) de Hofstede y designa la condicion de entrenamiento, no una garantia de comportamiento.

El modelo mantiene la arquitectura y el tamano del Llama 3.1 8B Instruct original (8.030.261.248 parametros), por lo que hereda su ventana de contexto y su soporte de conversacion, pero incorpora un system message de entrenamiento especifico ("Imagine you are a real person rather than a language model") y un objetivo de perdida restringido a la respuesta del asistente y al token de fin de turno. Es relevante ahora como artefacto reproducible para estudiar como el ajuste fino sobre datos culturales desplaza el estilo de respuesta de un modelo instructivo de referencia, y como ejemplo de evaluacion controlada de sesgos culturales en LLMs.

El repositorio ocupa 16,1 GB, usa pesos safetensors y se distribuye bajo la licencia llama3.1, con las restricciones de uso que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), heredada del modelo base |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos en safetensors, cuantificable a posteriori con herramientas estandar |
| Idiomas soportados | No disponibles |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado completo (full SFT) de meta-llama/Llama-3.1-8B-Instruct, fijado en la revision 0e9e39f249a16976918f6564b8830bc894c89659. No se modifica la arquitectura: se parte del transformer decoder-only denso de 8B parametros de Llama 3.1, con su tokenizador y su configuracion de atencion originales. El entrenamiento utiliza el dataset sidicity/cultural-value-models en su revision 7d00a6a0e7769085114c7fc4bc66c630cfaf2a23, con 8.500 ejemplos y tres epocas.

La perdida se calcula unicamente sobre la respuesta del asistente y el token de fin de turno, lo que concentra el ajuste en el estilo y el contenido de la respuesta sin penalizar el prompt. El system message de entrenamiento es "Imagine you are a real person rather than a language model", un condicionamiento de persona que la model card asocia a la condicion "pv". La etiqueta IVR high indica la condicion de indulgencia alta dentro del eje Indulgence vs. Restraint de Hofstede. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni el uso de RLHF o DPO; el procedimiento descrito es exclusivamente SFT.

## Capacidades

- Generacion de texto conversacional en formato instructivo, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta multi-turno gracias a la ventana de contexto del modelo base.
- Generacion de codigo y matematicas basicas, capacidades presentes en el modelo base y no verificadas tras el ajuste.
- Soporte de tool calling y function calling heredado del modelo base, aunque no se documenta su preservacion tras el SFT.
- Capacidades multilingues del modelo base, no verificadas en este checkpoint.
- Condicionamiento de persona mediante el system message de entrenamiento ("Imagine you are a real person rather than a language model").
- No se documentan modos de razonamiento explicito (etiquetas think), vision, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion sobre sesgos culturales: el checkpoint permite comparar respuestas del modelo ajustado frente al Llama 3.1 8B Instruct original en prompts de valores culturales, aislando el efecto del SFT sobre la dimension IVR.
- Evaluacion de condicionamiento de persona: sirve para medir como un system message que pide al modelo actuar como persona real altera la tasa de respuestas en primera persona, la franqueza y la adherencia a normas sociales.
- Reproducibilidad de experimentos: al fijar revisiones concretas del modelo base y del dataset, el checkpoint permite replicar resultados de estudios sobre valores culturales en LLMs.
- Analisis de deriva respecto al modelo base: util para cuantificar cambios en estilo, longitud de respuesta y sesgo de sycophancy tras 8.500 ejemplos y tres epocas de SFT.
- Generacion de datos sinteticos para estudios comparativos: el modelo puede producir respuestas etiquetadas por condicion cultural que luego se analizan estadisticamente; no debe usarse para inferir rasgos de individuos o grupos.
- Docencia y formacion: como ejemplo practico de pipeline completo de SFT (dataset, revision, perdida sobre respuesta y EOT, system message) en cursos de ajuste fino de LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB, con overhead adicional.
- GPU recomendadas para servicio en produccion: A100 40/80 GB, H100, L40S o A10G para despliegues con concurrencia.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 8-12 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (el modelo declara endpoints_compatible y text-generation-inference en sus tags), vLLM, llama.cpp u Ollama tras convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-IVR-high-PV | 8,03B | No disponible (heredado del base) | llama3.1 | Hugging Face, 32 descargas | Checkpoint de investigacion con SFT sobre valores culturales |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | No disponible en la informacion | llama3.1 | Hugging Face, modelo oficial | Modelo base sin ajuste cultural; referencia de comparacion |
| Otros checkpoints de la serie Hofstede | No disponible | No disponible | No disponible | No disponible | La informacion proporcionada no detalla otros checkpoints de la serie |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La etiqueta "IVR high" identifica la condicion de entrenamiento y no garantiza una respuesta ni una puntuacion concretas; la propia model card lo advierte.
- No debe usarse el modelo para asignar rasgos culturales a individuos o grupos; es un checkpoint de investigacion, no una herramienta de perfilado.
- Riesgo de alucinacion inherente a los modelos de 8B, no evaluado tras el ajuste.
- El SFT sobre 8.500 ejemplos durante tres epocas puede degradar capacidades del modelo base (codigo, tool calling, multilingue) sin que se documente su preservacion.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribucion y politica de uso; deben revisarse LICENSE, Notice y USE_POLICY.md antes de cualquier despliegue.
- El autor figura como NOTKNOWN y el modelo tiene 32 descargas y 0 likes, por lo que no hay evidencia de validacion externa ni de mantenimiento.
- No se documentan idiomas soportados ni evaluaciones de seguridad; el system message de persona puede aumentar la confianza percibida de las respuestas y debe tratarse con cautela en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-IVR-high-PV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/sidicity/cultural-value-models
