# pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF es una cuantización en formato GGUF del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, publicada por el usuario pastdc. Se trata de un modelo de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) destilado a partir de DeepSeek-V4-Pro sobre una base Qwen3.5, orientado a razonamiento, matematicas, STEM, generacion de codigo y uso de herramientas. La nomenclatura "i1" y la etiqueta "imatrix" indican que la cuantización se ha realizado con matrices de importancia (importance matrix), una tecnica habitual para preservar la calidad en niveles de compresion agresivos.

El modelo combina un proceso de destilacion desde un profesor de mayor capacidad (DeepSeek-V4-Pro) con etapas de SFT y RL (la etiqueta "gspo" sugiere Group Sequence Policy Optimization), ademas de soportar "mtp" (multi-token prediction). Los datasets empleados en la destilacion son Jackrong/DeepSeek-V4-Pro-Distilled-200K y Jackrong/DeepSeek-V4-Distill-8000x. El resultado es un modelo compacto que busca retener capacidades de razonamiento de un modelo grande en un tamano desplegable en hardware de consumo.

La relevancia actual radica en que ofrece, en un unico paquete de ~9B parametros y licencia Apache 2.0, capacidades de razonamiento con etiquetas think, tool calling y soporte multilingue en seis idiomas (ingles, chino, coreano, japones, espanol y ruso). No obstante, el repositorio esta restringido (gated) y cuenta con un numero muy reducido de descargas, lo que limita la validacion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5), con soporte de multi-token prediction (MTP) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con matrices de importancia (imatrix); niveles concretos no especificados |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 81,3 GB, incluye multiples niveles de cuantizacion) |

## Arquitectura y entrenamiento

El modelo se construye sobre una arquitectura transformer derivada de Qwen3.5, con 9,2 mil millones de parametros. Segun las etiquetas del repositorio, incorpora multi-token prediction (MTP), una tecnica que permite predecir varios tokens por paso y que suele emplearse para acelerar la decodificacion o mejorar la eficiencia del entrenamiento. El proceso de construccion parte de DeepSeek-V4-Pro como modelo profesor: se genera un corpus de destilacion (Jackrong/DeepSeek-V4-Pro-Distilled-200K y Jackrong/DeepSeek-V4-Distill-8000x) y se entrena al alumno mediante SFT y refuerzo con GSPO. La etiqueta "reasoning" y la presencia de etiquetas think confirman que el entrenamiento incluye trazas de razonamiento explicito.

La publicacion de pastdc es una cuantizacion GGUF del modelo base, no un entrenamiento nuevo. El uso de imatrix implica que las matrices de importancia se calcularon sobre un corpus de calibracion para minimizar la perdida de calidad en la cuantizacion. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del pipeline de RL mas alla de las etiquetas proporcionadas.

## Capacidades

- Generacion de texto y razonamiento explicito mediante etiquetas think.
- Razonamiento matematico y resolucion de problemas STEM.
- Generacion y comprension de codigo.
- Tool calling y function calling, segun las etiquetas del repositorio.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues en ingles, chino, coreano, japones, espanol y ruso.
- Destilacion orientada a retener comportamiento de un modelo profesor de mayor escala.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con text-generation-inference.

## Casos de uso

- Asistente de razonamiento tecnico: el modelo puede resolver problemas de matematicas y STEM paso a paso, mostrando su cadena de razonamiento mediante etiquetas think, lo que facilita la auditoria de respuestas en entornos educativos o de investigacion.
- Generacion de codigo en pipelines de desarrollo: gracias al soporte de tool calling, puede integrarse en flujos de CI/CD para autocompletar funciones, generar tests o sugerir correcciones a partir de errores de compilacion.
- Agentes autonomos multi-paso: su capacidad de razonamiento y function calling permite construir agentes que consulten APIs, encadenen herramientas y resuelvan tareas compuestas con supervision intermedia.
- Atencion al cliente multilingue: al cubrir seis idiomas, puede gestionar conversaciones en espanol, ingles, chino, japones, coreano y ruso con un unico despliegue, reduciendo la necesidad de multiples modelos.
- Analisis de documentacion tecnica: puede resumir y extraer conclusiones de manuales, papers o especificaciones, apoyandose en su entrenamiento STEM para interpretar terminologia especializada.
- Prototipado local en hardware de consumo: al estar cuantizado en GGUF, permite ejecutar un modelo de razonamiento de ~9B en estaciones de trabajo con GPU consumer, util para experimentacion sin depender de la nube.
- Evaluacion comparativa de destilaciones: sirve como referencia para estudiar cuanto rendimiento de un profesor grande se retiene en un alumno de 9B, util en investigacion sobre destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~9,2B en GGUF, una cuantizacion Q4 requiere aproximadamente 5-6 GB de VRAM, Q5 en torno a 6,5-7 GB, Q6 cerca de 7,5-8 GB y Q8 aproximadamente 9,5-10 GB. Estos valores son estimaciones basadas en el numero de parametros; no se dispone de mediciones oficiales del repositorio.
- GPU recomendadas: para cuantizaciones altas (Q6/Q8) se recomienda una RTX 4090 (24 GB) o una A100/H100 en entornos de servidor; para Q4 una RTX 3060 de 12 GB o superior es suficiente.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para cuantizaciones Q4/Q5, y en 12-16 GB para Q6/Q8.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (segun etiquetas) y servidores compatibles con GGUF. vLLM no soporta GGUF de forma nativa en todas las configuraciones, por lo que su uso requeriria conversion a otro formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF (este) | ~9,2B | no disponible | Apache 2.0 | GGUF | Destilado de DeepSeek-V4-Pro, con imatrix; repo gated |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (base) | ~9,2B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Qwen3.5-9B (familia base) | ~9B | no disponible | no disponible | safetensors/GGUF | Arquitectura de partida, sin destilacion de razonamiento |
| DeepSeek-R1-Distill-Qwen-7B | ~7,6B | 32K (tipico) | MIT/Apache segun variante | safetensors/GGUF | Destilacion similar de razonamiento a menor escala |

La comparativa se limita a los datos disponibles; no se dispone de resultados de benchmarks que permitan contrastar rendimiento real entre estas opciones.

## Limitaciones y advertencias

- Repositorio restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede complicar la automatizacion en produccion.
- Validacion comunitaria practicamente nula: 2 descargas y 0 likes en el momento de la ficha, sin evidencia publica de calidad.
- Riesgo de alucinacion: como todo modelo generativo, puede producir razonamientos plausibles pero incorrectos, especialmente en matematicas y codigo; las trazas think no garantizan correccion.
- Sesgos: no se documentan sesgos especificos; al derivar de un profesor y de datasets de destilacion, puede heredar sesgos linguisticos y culturales de estos.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y los idiomas cubiertos son seis; el rendimiento fuera de ellos no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datasets de destilacion pueden tener condiciones adicionales que conviene revisar.
- Cuantizacion: la perdida de calidad respecto al modelo en safetensors no esta cuantificada; en tareas de razonamiento sensible, conviene validar contra el original.
- Fecha de creacion futura (2026-11-17): conviene verificar la procedencia y reproducibilidad del artefacto antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Dataset de destilacion: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Pro-Distilled-200K
- Dataset de destilacion: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- No se han encontrado papers, blogs o demos adicionales en la informacion disponible.
