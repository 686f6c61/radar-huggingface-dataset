# Xylolabs/KORMo-Web-11B-MLX-4bit

## Resumen

KORMo-Web-11B MLX 4-bit es una conversión cuantizada del modelo de lenguaje KORMo-Web-11B, desarrollado originalmente por KORMo-VL y redistribuido por Xylolabs en formato MLX para su ejecución en hardware Apple Silicon mediante la librería `mlx-lm`. Se trata de un decoder de estilo Llama con 10.756.624.384 parámetros (10,76B), entrenado para generación de texto conversacional en coreano e inglés. La conversión elimina la torre de visión y el proyector de imágenes del modelo multimodal original, por lo que esta variante es exclusivamente de texto.

El interés de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 11B en equipos Mac con memoria unificada, gracias a la cuantización de 4 bits que reduce el peso de los pesos a 6,56 GB. La model card documenta métricas de degradación frente a BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2, conversación y texto largo, lo que permite evaluar el compromiso entre tamaño y fidelidad de forma cuantitativa.

La licencia Apache 2.0 y el soporte bilingüe coreano-inglés lo sitúan como una opción razonable para prototipado local en entornos Apple, aunque su adopción es todavía muy reducida (245 descargas, 0 likes) y no se han publicado benchmarks de capacidades estándar como MMLU o HumanEval en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de estilo Llama (sin torre de visión ni proyector) |
| Parametros totales | 10.756.624.384 (10,76B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 128K segun la tabla de hardware de la model card (64K en configuraciones de 36 GB) |
| Tipos de cuantizacion | MLX 4-bit (esta variante) y MLX 8-bit (variante separada) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; tamano del repo 6,6 GB |

## Arquitectura y entrenamiento

La model card describe el modelo base como un decoder de estilo Llama con 10,76B parámetros. Esta conversión conserva únicamente los pesos del modelo de lenguaje y descarta la torre de visión y el proyector de imágenes del modelo original KORMo-Web-11B, de modo que la variante aquí descrita es solo de texto. La cuantización se realizó a 4 bits con la herramienta de conversión de MLX, generando pesos en safetensors compatibles con `mlx-lm` 0.32.2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La model card tampoco detalla innovaciones técnicas de atención o decodificación. El único dato técnico de entrenamiento disponible es la evaluación de fidelidad de la cuantización frente a BF16, que se recoge en la sección de benchmarks.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta multi-turno, orientado a diálogo.
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a coreano e inglés.
- Capacidades de visión: no disponibles en esta variante (la torre de visión y el proyector fueron eliminados en la conversión).
- Modo thinking o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en coreano e inglés: el modelo puede mantener diálogos multi-turno en un Mac con memoria unificada, sin depender de la nube, gracias a sus 6,56 GB de pesos en 4 bits y a una ventana de contexto de hasta 128K en configuraciones de 48 GB o más.
- Prototipado de aplicaciones bilingües ko/en: útil para equipos que necesitan validar flujos de conversación en coreano antes de invertir en infraestructura GPU, aprovechando la licencia Apache 2.0 para uso comercial.
- Procesamiento de documentos largos en coreano: la ventana de contexto extendida permite resumir o extraer información de textos extensos, aunque la degradación de la cuantización en texto largo (KL 0,037632, top-1 91,113%) debe tenerse en cuenta.
- Generación de contenido asistida en entornos de desarrollo con Apple Silicon: integrable en scripts y herramientas locales mediante `mlx_lm.generate`, adecuado para tareas de redacción y borradores.
- Evaluación comparativa de cuantizaciones: sirve como banco de pruebas para medir el impacto de 4 bits frente a 8 bits y BF16 en un modelo de 11B, usando las métricas KL y top-1 documentadas.
- Chat de soporte interno con datos sensibles: al ejecutarse localmente, evita el envío de información a servicios externos, lo que encaja en escenarios con requisitos de privacidad.
- Investigación sobre modelos coreanos open source: base para experimentos de ajuste fino o evaluación en tareas específicas del coreano, dado el reducido tamaño del repo y la disponibilidad de pesos.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a BF16, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Texto largo KL | Texto largo top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 6,56 GB | 0,048169 | 90,309% | 0,101587 | 90,059% | 0,037632 | 91,113% |
| MLX 8-bit | 11,43 GB | 0,000651 | 98,740% | 0,001227 | 98,804% | 0,000587 | 98,900% |

No se han publicado resultados de benchmarks de capacidades en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 6,56 GB para los pesos en 4 bits; la memoria total necesaria depende del contexto y del runtime de MLX, por lo que conviene reservar margen adicional sobre la memoria unificada.
- Hardware objetivo: Apple Silicon con memoria unificada. La tabla de la model card recomienda Mac Studio M5 Max (32 o 40 núcleos GPU) y M5 Ultra.
- Configuraciones de contexto según memoria: 36 GB unificada permite 64K de contexto; 48 GB, 64 GB, 96 GB, 128 GB, 256 GB y 512 GB permiten 128K.
- GPU NVIDIA: no soportado por esta variante, que depende de MLX. Para CUDA habría que usar los pesos originales del modelo base.
- Consumer GPU: no aplica a esta conversión; en Apple Silicon, un Mac con 36 GB o más de memoria unificada es el mínimo práctico según la model card.
- Despliegue: `mlx-lm` 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| KORMo-Web-11B MLX 4-bit (este) | 10,76B | hasta 128K | MLX 4-bit | Apache 2.0 | Solo texto; requiere Apple Silicon |
| KORMo-Web-11B MLX 8-bit | 10,76B | hasta 128K | MLX 8-bit | Apache 2.0 | Mayor fidelidad (top-1 ~98,8%), 11,43 GB |
| KORMo-Web-11B (base) | 10,76B | no disponible | safetensors | Apache 2.0 | Multimodal (visión + texto); requiere hardware distinto |
| Alternativas de 11B en MLX | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la información |

## Limitaciones y advertencias

- Solo texto: la torre de visión y el proyector fueron eliminados, por lo que no puede procesar imágenes pese a que el modelo base sea multimodal.
- Dependencia de Apple Silicon: al estar en formato MLX, no se ejecuta en GPU NVIDIA ni en CPU x86 sin conversión adicional.
- Degradación por cuantización: el 4-bit pierde aproximadamente un 9-10% de acuerdo top-1 frente a BF16 en WikiText-2 y chat, con KL de 0,048 y 0,102 respectivamente; para tareas sensibles a la fidelidad conviene valorar la variante de 8 bits.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, requiere validación en producción.
- Sesgos conocidos: no documentados en la model card.
- Adopción muy baja (245 descargas, 0 likes) y sin benchmarks de capacidades publicados; la evaluación independiente es prácticamente inexistente.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE y las condiciones del modelo base.
- Fechas de creación y actualización (noviembre-diciembre de 2026) y referencias a hardware M5 sugieren que parte de la información de la model card puede corresponder a entornos aún no ampliamente desplegados; conviene verificar la disponibilidad real del hardware citado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Variante 8-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Licencia: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit/blob/main/LICENSE
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Organización Xylolabs en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
