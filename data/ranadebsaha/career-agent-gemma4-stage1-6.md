# ranadebsaha/career-agent-gemma4-stage1-6

## Resumen

career-agent-gemma4-stage1-6 es un ajuste fino (fine-tuning) del modelo Gemma 4 26B A4B de Google DeepMind, publicado por el usuario ranadebsaha en Hugging Face. El modelo base es un transformer multimodal con arquitectura Mixture-of-Experts (MoE) que procesa texto e imagen y genera texto, disenado para tareas de razonamiento, codigo y flujos agenticos. El nombre sugiere un entrenamiento por etapas orientado a un agente de carrera profesional, aunque la model card no documenta el proceso de ajuste ni el dataset empleado.

El modelo base Gemma 4 26B A4B cuenta con 25.200 millones de parametros totales y 3.800 millones activos por token, con una ventana de contexto de 256.000 tokens y un vocabulario de 262.000 entradas. Incorpora atencion hibrida que alterna atencion local de ventana deslizante (1024 tokens) con atencion global, y soporte nativo del rol de sistema y de function calling.

La relevancia de esta ficha es limitada: se trata de un ajuste fino sin descargas ni likes en el momento de la consulta, con documentacion escasa sobre el entrenamiento especifico. Los datos tecnicos que se presentan a continuacion corresponden al modelo base Gemma 4 26B A4B, ya que la model card del ajuste reproduce la documentacion generica de la familia Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts (MoE), atencion hibrida (sliding window + global) |
| Parametros totales | 25.805.933.872 (segun safetensors); 25,2B segun model card del modelo base |
| Parametros activos | 3,8B (8 expertos activos de 128 totales mas 1 compartido) |
| Longitud de contexto | 256.000 tokens (modelo base 26B A4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card del ajuste; el modelo base declara mas de 140 idiomas |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts con 30 capas, 8 expertos activos de un total de 128 mas un experto compartido, y una ventana deslizante de 1024 tokens combinada con capas de atencion global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar el uso de memoria en contextos largos. El modelo incluye un codificador de vision de aproximadamente 550 millones de parametros y soporta entrada de texto e imagen.

No se dispone de informacion sobre el proceso de entrenamiento especifico del ajuste career-agent-gemma4-stage1-6: la model card no documenta el numero de tokens de ajuste, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El sufijo "stage1-6" sugiere un entrenamiento por etapas, pero no hay detalles publicados. Tampoco se especifica que parte de los pesos se ha modificado respecto al modelo base.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think), heredados del modelo base Gemma 4.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text); el modelo base 26B A4B no incluye audio.
- Soporte nativo de function calling y rol de sistema, orientado a flujos agenticos y conversaciones multi-turno.
- Capacidades de codigo y matematicas mejoradas respecto a generaciones anteriores del modelo base.
- Soporte multilingue del modelo base (mas de 140 idiomas), aunque el ajuste no documenta idiomas especificos.
- Capacidad de contexto largo de hasta 256.000 tokens en el modelo base.
- El ajuste esta orientado, por su nombre, a tareas de agente de carrera profesional, pero no se documentan capacidades adicionales especificas del fine-tuning.

## Casos de uso

- Asistente de orientacion profesional: el modelo podria gestionar conversaciones multi-turno sobre busqueda de empleo, preparacion de entrevistas y desarrollo de carrera, aprovechando la ventana de contexto de 256.000 tokens del modelo base para mantener historiales largos de interaccion.
- Analisis de curriculos e imagenes de documentos: al ser un modelo image-text-to-text, puede procesar capturas o imagenes de CV y extraer informacion estructurada para tareas de seleccion.
- Generacion de cartas de presentacion y perfiles profesionales: el modelo base destaca en generacion de texto y puede adaptar el tono y el contenido a ofertas concretas.
- Agente conversacional con function calling: integrado en un pipeline que consulte APIs de ofertas de empleo o bases de datos de empresas mediante herramientas externas.
- Simulacion de entrevistas tecnicas: el modelo puede adoptar el rol de entrevistador y evaluar respuestas del candidato en conversaciones multi-turno.
- Clasificacion y resumen de ofertas de empleo: procesamiento por lotes de descripciones de puestos para extraer requisitos, tecnologias y niveles de experiencia.
- Prototipado de agentes de RRHH: uso del soporte de rol de sistema para definir instrucciones persistentes y politicas de comportamiento del agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del ajuste reproduce la documentacion generica de la familia Gemma 4 pero no incluye tablas de resultados especificos para este fine-tuning ni para el modelo base 26B A4B.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 25,8B parametros totales; en precision bf16 requiere aproximadamente 52 GB de VRAM solo para pesos, mas memoria para KV cache en contextos largos. En cuantizacion de 8 bits, unos 26 GB; en 4 bits, unos 13-14 GB (estimaciones teoricas, no publicadas por el autor).
- El contexto de 256.000 tokens incrementa significativamente el consumo de KV cache; para contextos largos se recomienda hardware con 80 GB o mas por GPU.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para precision completa. En consumer GPU, una RTX 4090 (24 GB) solo permitiria cuantizaciones agresivas y contextos reducidos.
- Opciones de despliegue: transformers (libreria declarada en la model card); vLLM, TGI o llama.cpp no estan confirmados para este ajuste concreto, aunque el modelo base podria ser compatible con los principales frameworks de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| career-agent-gemma4-stage1-6 | 25,8B | 3,8B | 256K (base) | apache-2.0 | Hugging Face, 0 descargas |
| Gemma 4 26B A4B (base) | 25,2B | 3,8B | 256K | apache-2.0 | Hugging Face, coleccion oficial de Google |
| Gemma 4 31B Dense (base) | 30,7B | denso | 256K | apache-2.0 | Hugging Face, coleccion oficial de Google |
| Gemma 4 12B Unified (base) | 11,95B | denso | 256K | apache-2.0 | Hugging Face, coleccion oficial de Google |

La comparativa se limita a variantes de la misma familia, ya que no se dispone de datos de rendimiento del ajuste ni de modelos de terceros comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste no documenta su proceso de entrenamiento, dataset ni evaluacion; no es posible verificar su calidad o comportamiento especifico frente al modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente agravado por un fine-tuning sin evaluacion publicada.
- La model card no especifica los idiomas soportados por el ajuste; el soporte multilingue de mas de 140 idiomas corresponde al modelo base y podria haberse degradado durante el fine-tuning.
- Aunque la licencia declarada es apache-2.0, el campo license_link apunta a la licencia especifica de Gemma 4, que puede imponer restricciones adicionales al uso comercial; conviene revisar los terminos exactos antes de un despliegue en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El tamano del repositorio (103,3 GB) sugiere la presencia de multiples archivos de pesos, posiblemente en varias precisiones; no se detalla su contenido.
- No hay informacion sobre sesgos conocidos especificos del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ranadebsaha/career-agent-gemma4-stage1-6
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
