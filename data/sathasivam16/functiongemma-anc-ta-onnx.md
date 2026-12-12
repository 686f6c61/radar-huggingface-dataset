# Sathasivam16/functiongemma-anc-ta-ONNX

## Resumen

FunctionGemma 270M ANC-TA ONNX es un ajuste fino mediante LoRA del modelo google/functiongemma-270m-it, un modelo compacto de 270 millones de parámetros orientado a function calling. El autor, Sathasivam16, lo ha especializado para convertir el habla de un agente sanitario (en inglés o tamil) en campos estructurados de un formulario de visita domiciliaria de atención prenatal (ANC, *antenatal care*). El modelo se ha exportado a ONNX y cuantizado para ejecutarse sin conexión dentro de un navegador de teléfono móvil a través de Transformers.js, como parte de la aplicación ASHA Kural.

La relevancia del modelo reside en su planteamiento de despliegue extremo: un modelo de lenguaje de 270 M de parámetros, cuantizado, que cabe en un navegador móvil y opera de forma totalmente offline en un contexto de baja conectividad. El modelo no sustituye al parser de reglas de la aplicación, sino que lo complementa: solo rellena los huecos que el parser deja vacíos, y cada valor generado se presenta al agente sanitario como "check this" para su verificación manual.

Se trata de un prototipo de investigación desarrollado para un hackathon, entrenado exclusivamente con datos sintéticos (sin datos reales de pacientes). No es un dispositivo médico y no debe emplearse para decisiones clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), ajuste fino LoRA |
| Parametros totales | 270 M (modelo base google/functiongemma-270m-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`), pesos divididos en tres chunks de datos externos de menos de 200 MB |
| Idiomas soportados | tamil (ta), ingles (en) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | ONNX (con datos externos: `_data`, `_data_1`, `_data_2`) |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un transformer decoder-only de la familia Gemma 3 (etiqueta `gemma3_text`) especializado en function calling. Sobre esa base se aplicó un ajuste fino LoRA para la tarea concreta de extracción de campos de un formulario ANC de visita domiciliaria a partir de lenguaje natural hablado en inglés o tamil. El resultado se exportó a ONNX y se cuantizó para su ejecución en navegador mediante Transformers.js.

El entrenamiento se realizó exclusivamente con datos sintéticos, sin datos reales de pacientes. El modelo está diseñado para operar como complemento de un parser de reglas: únicamente rellena los campos que el parser no ha podido determinar, y la aplicación muestra cada valor propuesto al agente sanitario para su confirmación. El repositorio ocupa 0,6 GB y los pesos se dividen en tres chunks de datos externos de menos de 200 MB porque Chromium no cachea un único archivo de mayor tamaño. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset sintético ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Extracción de campos estructurados de un formulario de atención prenatal a partir de texto en inglés o tamil.
- Function calling: el modelo base está especializado en invocar funciones y devolver argumentos estructurados.
- Conversión de lenguaje natural hablado (transcrito) en valores de formulario.
- Operación offline en navegador móvil mediante Transformers.js y ONNX.
- Multilingüe limitado a inglés y tamil.
- Relleno selectivo de huecos: solo actúa sobre campos no resueltos por el parser de reglas.
- No dispone de visión, audio nativo ni modo de razonamiento extendido (etiquetas think) documentado en la información disponible.

## Casos de uso

- Digitalización de visitas prenatales domiciliarias: el agente sanitario dicta los datos de la visita y el modelo los convierte en campos del formulario ANC, reduciendo la introducción manual en entornos rurales con conectividad limitada.
- Aplicaciones sanitarias offline en navegador móvil: al ejecutarse en ONNX dentro del navegador, permite usar el modelo sin conexión a internet ni servidores, adecuado para zonas con baja cobertura.
- Asistencia bilingüe inglés-tamil: permite que agentes sanitarios que trabajan en tamil o en inglés usen la misma herramienta sin traducción intermedia.
- Complemento de parsers deterministas: integrado como capa de respaldo que solo rellena los campos que las reglas no capturan, mejorando la cobertura sin sustituir la lógica verificable.
- Prototipado rápido de asistentes de formularios en el ámbito sanitario: sirve como base para experimentar con extracción de campos mediante function calling en modelos de menos de 300 M de parámetros.
- Validación humana asistida: al presentar cada valor como "check this", encaja en flujos donde el profesional revisa y confirma cada dato antes de guardarlo.
- Demostraciones de despliegue edge en navegador: útil para evaluar el rendimiento de modelos pequeños cuantizados en dispositivos móviles de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 270 M de parámetros y cuantización ONNX, la huella es del orden de cientos de MB, compatible con ejecución en CPU de navegador.
- GPU recomendadas: no aplica de forma estricta; el objetivo de despliegue es CPU móvil mediante WebGPU/WebAssembly en el navegador.
- Cabe en GPU de consumo: sí, con amplio margen, aunque el diseño apunta a ejecución en navegador sin GPU dedicada.
- Opciones de despliegue: Transformers.js (librería declarada), ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sathasivam16/functiongemma-anc-ta-ONNX | 270 M | no disponible | Function calling para formulario ANC, ONNX navegador | Gemma | Hugging Face |
| google/functiongemma-270m-it | 270 M | no disponible | Function calling generalista | Gemma | Hugging Face |
| Gemma 3 270M | 270 M | no disponible | Modelo base multiuso | Gemma | Hugging Face |

La comparativa se limita a la familia Gemma porque la información proporcionada no incluye datos de otros modelos comparables de la misma categoría. No se dispone de métricas de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el rendimiento en lenguaje real de agentes sanitarios puede degradarse respecto al dominio de entrenamiento.
- Prototipo de investigación para un hackathon: no es un dispositivo médico y no debe usarse para decisiones clínicas.
- Solo cubre inglés y tamil; no se documenta soporte para otras lenguas.
- Diseñado para rellenar únicamente huecos del parser de reglas, no como extractor autónomo de formularios completos.
- Riesgo de alucinación inherente a un modelo de 270 M de parámetros; por ello cada valor se presenta como "check this" para verificación humana.
- Licencia Gemma: el uso comercial y la redistribución están sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- La división de pesos en chunks de menos de 200 MB condiciona el despliegue: requiere cargar varios archivos y un navegador compatible con el almacenamiento en caché de Chromium.
- No se documentan sesgos específicos ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sathasivam16/functiongemma-anc-ta-ONNX
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Transformers.js: https://huggingface.co/docs/transformers.js
