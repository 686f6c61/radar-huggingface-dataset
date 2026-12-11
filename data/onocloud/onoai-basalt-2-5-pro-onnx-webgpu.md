# onocloud/onoai-basalt-2.5-pro-ONNX-WebGPU

## Resumen

OnoAI Basalt 2.5 Pro es un modelo de generación de texto desarrollado por OnoCloud, publicado en Hugging Face bajo su licencia propietaria "onocloud-sovereign-license". Se distribuye específicamente en formato ONNX optimizado para WebGPU y el runtime onnxruntime-genai, lo que indica que está diseñado para ejecutarse íntegramente en el navegador mediante transformers-js. El repositorio ocupa 5,2 GB y el acceso está restringido: requiere aceptar las condiciones en Hugging Face antes de la descarga.

El modelo se presenta como especializado en generación de código, "flowcode", cumplimiento de la fase 2 de ZATCA (el sistema de facturación electrónica de Arabia Saudí) y contabilidad ERP, además de generación de texto conversacional. Los tags indican una base arquitectónica Qwen2, lo que sugiere una familia de transformadores densos con atención causal estándar, aunque no se especifican el número de parámetros ni la longitud de contexto en la información disponible.

Su relevancia radica en el despliegue en el navegador mediante WebGPU sin servidor backend, combinado con un enfoque vertical hacia dominios regulados (facturación electrónica, ERP) y un mercado bilingüe inglés-árabe. No obstante, la ausencia de documentación técnica detallada, benchmarks públicos y la licencia propietaria limitan seriamente su evaluación objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2 (según tags), optimizado para ONNX/WebGPU |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | inglés (en), árabe (ar) |
| Licencia | onocloud-sovereign-license (propietaria, acceso restringido) |
| Formato de pesos | ONNX (optimizado para onnxruntime-genai y WebGPU) |

## Arquitectura y entrenamiento

La información disponible únicamente indica que el modelo se basa en la arquitectura Qwen2, un transformador causal denso con atención de consultas agrupadas (GQA) y activación SwiGLU en sus variantes conocidas. El repositorio se distribuye en formato ONNX pensado para el runtime onnxruntime-genai con aceleración WebGPU, lo que implica una conversión y optimización de los pesos originales para ejecución en navegador mediante transformers-js.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de ajuste supervisado, RLHF o DPO, ni innovaciones técnicas específicas más allá del pipeline de exportación a ONNX. La especialización declarada en generación de código, flowcode, ZATCA fase 2 y contabilidad ERP sugiere un ajuste fino orientado a dominios concretos, pero no se detalla el proceso.

## Capacidades

- Generación de texto conversacional en inglés y árabe.
- Generación de código, con especialización declarada en "flowcode".
- Soporte declarado para cumplimiento de ZATCA fase 2 (facturación electrónica de Arabia Saudí).
- Soporte declarado para tareas de contabilidad ERP.
- Ejecución en navegador mediante ONNX Runtime GenAI y WebGPU, con integración vía transformers-js.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Validación de facturas electrónicas ZATCA fase 2: el modelo puede generar y verificar estructuras de facturación conformes al estándar saudí, integrándose en el flujo de una aplicación web sin backend gracias a su ejecución en WebGPU.
- Asistente contable en aplicaciones ERP: generación de asientos, clasificación de transacciones y respuestas a consultas contables en inglés y árabe dentro de una interfaz web corporativa.
- Generación de código en el navegador: autocompletado y síntesis de fragmentos de código directamente en editores web, sin enviar el contexto del usuario a un servidor externo.
- Chat de atención al cliente bilingüe (inglés-árabe): despliegue en portales web con inferencia local en el dispositivo del usuario, reduciendo costes de infraestructura y exposición de datos.
- Herramientas de privacidad reforzada: al ejecutarse íntegramente en el navegador, resulta adecuado para entornos donde los datos no pueden salir del cliente (sanidad, banca, sector público).
- Prototipado rápido de asistentes verticales: permite validar flujos conversacionales en demos web sin aprovisionar GPUs ni servicios de inferencia.
- Formación y demostraciones offline: aplicaciones educativas o de demostración que funcionan sin conexión a un servidor de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 5,2 GB en formato ONNX; la VRAM necesaria para cargar los pesos en GPU depende del tamaño real del modelo, que no se especifica. Como referencia, 5,2 GB de pesos en precisión original implican al menos ese orden de magnitud de memoria de GPU o de memoria compartida del navegador.
- Al ejecutarse vía WebGPU, el modelo depende de la memoria de vídeo disponible en el navegador; navegadores como Chrome imponen límites por pestaña que pueden truncar la carga de modelos grandes.
- GPU de escritorio recomendadas: tarjetas con 8 GB o más de VRAM para manejar el conjunto de pesos con margen; se desconoce si existe una variante cuantizada que reduzca el requisito.
- En GPU de consumo: previsiblemente viable en RTX 3060/4060 y superiores si el modelo cabe en VRAM; no confirmado por el autor.
- Opciones de despliegue: onnxruntime-genai con WebGPU y transformers-js en el navegador; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato ONNX específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas del modelo, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas. Como referencia cualitativa de la categoría (modelos pequeños/medianos desplegables en navegador o en hardware de consumo), podrían considerarse Qwen2.5 en variantes pequeñas o Gemma 2 2B/9B, pero no se dispone de información para comparar parámetros, contexto, licencia ni resultados de este modelo frente a ellos.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| OnoAI Basalt 2.5 Pro | no disponible | no disponible | Propietaria (onocloud-sovereign-license) | ONNX/WebGPU |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que impide su uso sin aprobación previa.
- Licencia propietaria "onocloud-sovereign-license": no se detallan los términos de uso comercial, redistribución ni modificación; es imprescindible revisar el texto completo antes de cualquier despliegue en producción.
- Ausencia total de documentación técnica: no se publican parámetros, contexto, datos de entrenamiento ni proceso de alineación, lo que impide evaluar sesgos, robustez o calidad de forma rigurosa.
- Cobertura lingüística limitada a inglés y árabe; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la falta de benchmarks que permitan calibrar su fiabilidad en dominios regulados como ZATCA o contabilidad.
- La especialización declarada en ZATCA fase 2 y ERP no está respaldada por documentación pública ni evaluaciones independientes; conviene validar su cumplimiento normativo con pruebas propias.
- Ejecución en navegador sujeta a límites de memoria y compatibilidad de WebGPU, con variabilidad de rendimiento entre navegadores y dispositivos.
- Popularidad mínima (1 descarga, 0 likes) y fecha de creación reciente (noviembre de 2026), sin comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-basalt-2.5-pro-ONNX-WebGPU
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
