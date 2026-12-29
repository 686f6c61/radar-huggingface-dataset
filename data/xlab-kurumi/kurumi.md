# Xlab-Kurumi/Kurumi

## Resumen

Kurumi es un modelo de decisión orientado al dominio financiero desarrollado por Xlab-Kurumi, presentado como un proyecto de investigación sobre comprensión financiera, análisis especializado, transferencia entre tareas y decisión integrada. El modelo parte de un backbone de la familia Gemma 4 (etiqueta `gemma4` en el repositorio) y se distribuye en pesos `safetensors` bajo licencia Apache 2.0, con un tamaño de repositorio de 125,1 GB.

La versión activa, denominada G1, actúa como base compartida para entrenamientos posteriores y desarrollo de módulos. Según la model card, G1 actualiza en una sola pasada los 30.697.345.280 parámetros de texto del modelo sobre un corpus financiero seleccionado, con 99.999.508 objetivos efectivos y 2.846 pasos de entrenamiento; los pesos de visión, el tokenizador y el módulo Readout independiente se heredan de G0. La entropía cruzada en validación independiente es de 1,447216.

El interés actual del modelo reside en su enfoque de especialización vertical: en lugar de un asistente generalista, propone un backbone financiero reutilizable con herencia de checkpoints entre versiones (G0 → G1) y contratos de datos explícitos. No obstante, el propio autor indica que la evaluación de decisión financiera downstream, la transferencia entre expertos y la compatibilidad con módulos antiguos está pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (etiqueta `gemma4`); detalles internos no disponibles |
| Parametros totales | 30.697.345.280 parámetros de texto (según model card); el recuento del Hub no está verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos `safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con NOTICE y texto de licencia Gemma 4 incluidos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kurumi se construye sobre un backbone de tipo transformer de la familia Gemma 4, heredado de Karpo-decision-31B de MachinePulse, cuyo upstream es Gemma 4 31B-it de Google DeepMind. El modelo incorpora además un componente de visión y un módulo Readout independiente, ambos heredados de la generación G0 y no actualizados en G1.

El entrenamiento de G1 consistió en una pasada única sobre un corpus financiero seleccionado, actualizando la totalidad de los 30.697.345.280 parámetros de texto durante 2.846 pasos, con 99.999.508 objetivos efectivos. El autor reporta una entropía cruzada de 1,447216 en un conjunto de validación independiente y confirma la exportación y recarga de pesos. No se detallan en la información disponible la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Los datos de entrenamiento se organizan por módulos en el repositorio Kurumi-Data y se rigen por un contrato de datos publicado en el repositorio de código.

## Capacidades

- Generación de texto y análisis en el dominio financiero, según el objetivo declarado del proyecto.
- Comprensión financiera y análisis especializado, con foco en decisión integrada y transferencia entre tareas.
- Componente de visión heredado de G0 (pesos de visión presentes en el repositorio).
- Módulo Readout independiente para la salida de decisión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis financiero asistido: el modelo puede emplearse como base para tareas de comprensión de documentos financieros (informes, estados contables) gracias a su entrenamiento específico sobre corpus financiero seleccionado.
- Investigación en decisión financiera: sirve como punto de partida reproducible para experimentos de decisión integrada, fijando `revision="G1"` para replicar resultados y `G0` para experimentos anteriores.
- Desarrollo de módulos especializados: al ser un backbone compartido con herencia de checkpoints, permite entrenar cabezas o módulos downstream (clasificación de riesgo, scoring, extracción de entidades financieras) sin reentrenar el modelo completo.
- Evaluación de transferencia entre tareas: el diseño por módulos y el contrato de datos facilitan medir cómo generaliza el backbone entre tareas financieras distintas.
- Procesamiento de documentos con componente visual: los pesos de visión heredados permiten abordar tareas que combinen texto e imagen, como la lectura de tablas o gráficos financieros, aunque su rendimiento no está evaluado.
- Base para fine-tuning vertical: con licencia Apache 2.0 y pesos `safetensors`, es apto para ajuste supervisado en nichos financieros concretos (cumplimiento normativo, análisis de crédito) partiendo de un modelo ya expuesto a vocabulario y estructuras del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado es la entropía cruzada de validación de G1 (1,447216); el autor indica explícitamente que la evaluación downstream de decisión financiera, la transferencia entre expertos y la compatibilidad con módulos antiguos está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 30.697.345.280 parámetros de texto, una estimación orientativa en FP16 rondaría los 61 GB de pesos, pero no se confirma el tamaño real de los pesos ni la precisión de almacenamiento.
- GPU recomendadas: no disponible. Por el orden de magnitud de parámetros, serían necesarias GPU de centro de datos (A100 80 GB, H100) o configuraciones multi-GPU; no se confirma.
- Cabe en GPU de consumo: no disponible; con ese número de parámetros no cabría en una RTX 4090 (24 GB) sin cuantización, y no se publican pesos cuantizados.
- Opciones de despliegue: no se documentan en la información disponible (no hay GGUF ni referencias a vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurumi (G1) | 30.697.345.280 (texto) | no disponible | Entropía cruzada de validación 1,447216; benchmarks no disponibles | Apache 2.0 | Hugging Face (Xlab-Kurumi/Kurumi) |
| Karpo-decision-31B (MachinePulse) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Gemma 4 31B-it (Google DeepMind) | no disponible | no disponible | no disponible | Licencia Gemma 4 | Hugging Face |

La comparativa se limita a la cadena de ascendencia declarada por el autor; no hay datos públicos en la información proporcionada para contrastar parámetros, contexto o rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Evaluación incompleta: el autor reconoce que la decisión financiera downstream, la transferencia entre expertos y la compatibilidad con módulos antiguos aún no se han evaluado.
- Riesgo de alucinación: no hay benchmarks ni evaluaciones de fiabilidad publicadas; en un dominio financiero, los errores factuales tienen consecuencias relevantes.
- Sesgos conocidos: no disponibles; no se documenta la composición del corpus financiero ni su cobertura geográfica o temporal.
- Idiomas: no se especifican los idiomas soportados; la model card está en chino y el backbone procede de Gemma 4, pero no se confirma el rendimiento multilingüe.
- Licencia: Apache 2.0 en el repositorio, pero se incluyen NOTICE y el texto de la licencia Gemma 4, por lo que pueden aplicar restricciones adicionales derivadas del modelo upstream; conviene revisar ambos documentos antes de uso comercial.
- Tamaño del repositorio: 125,1 GB, lo que implica requisitos de almacenamiento y descarga considerables; además contiene pesos de visión y módulos heredados que pueden no ser necesarios para todos los usos.
- Madurez: el proyecto se presenta como investigación en curso (versiones G0/G1, 52 descargas, 0 likes), sin pipeline declarado en el Hub ni guía de inferencia publicada.
- Reproducibilidad: se recomienda fijar `revision="G1"`; usar la rama principal puede devolver pesos distintos a los descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xlab-Kurumi/Kurumi
- Rama G1: https://huggingface.co/Xlab-Kurumi/Kurumi/tree/G1
- Repositorio de código: https://github.com/sjyinzju/Kurumi
- Lista de versiones G1: https://github.com/sjyinzju/Kurumi/blob/main/releases/G1.yaml
- Configuración de entrenamiento G1: https://github.com/sjyinzju/Kurumi/blob/9c2a8c32d80b08bd94ac9ab738c0e03e0d4512a6/src/kurumi/backbone/g1.json
- Commit de entrega experimental: https://huggingface.co/Xlab-Kurumi/Kurumi/commit/2262f3bb12ade2a6ac2febb8df48eef36d82d49a
- Manifiesto de pesos: https://huggingface.co/Xlab-Kurumi/Kurumi/blob/main/manifest.json
- Registro de validación: https://huggingface.co/Xlab-Kurumi/Kurumi/blob/main/metrics.json
- Guía de colaboración del modelo: https://huggingface.co/Xlab-Kurumi/Kurumi/blob/main/CONTRIBUTING.md
- Guía de colaboración del código: https://github.com/sjyinzju/Kurumi/blob/main/CONTRIBUTING.md
- Dataset Kurumi-Data: https://huggingface.co/datasets/Xlab-Kurumi/Kurumi-Data
- Contrato de datos: https://github.com/sjyinzju/Kurumi/blob/main/docs/data-contract.md
- Licencia Apache 2.0: https://huggingface.co/Xlab-Kurumi/Kurumi/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xlab-Kurumi/Kurumi/blob/main/NOTICE
- Licencia Gemma 4: https://huggingface.co/Xlab-Kurumi/Kurumi/blob/main/licenses/Gemma-4-LICENSE
- Modelo upstream Karpo-decision-31B: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo upstream Gemma 4 31B-it: https://huggingface.co/google/gemma-4-31B-it
