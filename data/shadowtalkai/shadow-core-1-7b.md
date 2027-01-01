# shadowtalkai/Shadow-Core-1.7B

## Resumen

Shadow-Core-1.7B es un modelo de generación de texto publicado por shadowtalkai en Hugging Face y derivado del modelo base LiquidAI/LFM3-1.7B, del que hereda nombre, tamaño nominal (1.700 millones de parámetros) y licencia Apache 2.0. El problema que aborda es el de ofrecer un punto de partida ajustado o empaquetado sobre una arquitectura pequeña y desplegable en hardware modesto, distribuido en la librería transformers y con un tamaño de repositorio de 6,5 GB.

La relevancia actual del modelo es limitada pero concreta: se publica como un checkpoint de 1,7B con licencia permisiva, lo que lo hace candidato a experimentación local y a despliegue en GPU de consumo, aunque la model card no documenta datos de entrenamiento, composición del dataset ni procedimiento de ajuste. La información disponible no especifica arquitectura interna, longitud de contexto, idiomas soportados ni resultados de evaluación, por lo que cualquier evaluación técnica debe remitirse al modelo base o a pruebas propias.

El modelo registra 944 descargas y 0 likes en el momento de la consulta, con fecha de creación y última actualización el 1 de enero de 2027, lo que indica una publicación reciente y sin validación comunitaria significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1,7B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 6,5 GB; librería transformers) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la información disponible. El único dato estructural es que se trata de un derivado de LiquidAI/LFM3-1.7B, por lo que su arquitectura corresponde a la del modelo base, aunque la model card no la describe ni aporta detalles sobre número de capas, dimensiones de atención, mecanismo de atención o tipo de normalización.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF, DPO o fine-tuning supervisado, ni innovaciones técnicas como decodificación especulativa o atención lineal. El tamaño del repositorio (6,5 GB) es coherente con un checkpoint de pesos en precisión de 16 bits, pero no se especifica el formato exacto ni si se incluyen ficheros adicionales como tokenizador, plantillas de chat o configuraciones de cuantización.

## Capacidades

- Generación de texto autoregresiva, según la etiqueta de pipeline `text-generation`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; los idiomas soportados no están declarados.
- No se documentan capacidades especiales (modo pensamiento, visión, audio ni etiquetas think).
- No se documenta entrenamiento específico en código, matemáticas o razonamiento.

## Casos de uso

- Generación de texto en local para prototipado: el checkpoint se carga con la librería transformers y permite probar la arquitectura del modelo base LiquidAI/LFM3-1.7B sin depender de servicios externos, gracias a su licencia Apache 2.0 y a un tamaño de 1,7B parámetros.
- Experimentación académica con modelos pequeños: investigadores que necesitan un punto de partida permisible para estudiar técnicas de ajuste fino o evaluación comparativa pueden usar este checkpoint como baseline reproducible.
- Despliegue en GPU de consumo para pruebas de inferencia: el tamaño nominal de 1,7B hace viable la ejecución en GPUs de gama media-alta, siempre que se confirme el formato de los pesos y se aplique cuantización adecuada.
- Benchmarking de la familia LFM3: el modelo sirve para comparar el comportamiento del checkpoint derivado frente al modelo base original bajo las mismas condiciones de generación.
- Integración en pipelines de generación de texto con la API de transformers: al estar publicado con la librería transformers, puede incorporarse en flujos existentes mediante `AutoModelForCausalLM` una vez verificada la compatibilidad de la configuración.
- Base para ajuste fino supervisado: al ser un modelo pequeño con licencia Apache 2.0, es un candidato razonable para SFT sobre dominios concretos, siempre que se valide previamente su calidad con evaluaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; con 1,7B parámetros nominales y asumiendo pesos en 16 bits, el checkpoint ocuparía aproximadamente 3,4 GB en memoria, más el margen para KV cache y activaciones. Dado que el repositorio pesa 6,5 GB, esta estimación debe tomarse como orientativa y verificarse antes de desplegar.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090, así como en A100 o H100 para despliegues con mayor concurrencia.
- Compatibilidad con GPU de consumo: probable según el tamaño nominal, pendiente de confirmar formato y cuantización.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados por el autor y requerirían conversión o verificación previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Shadow-Core-1.7B | 1,7B (recuento no verificado) | no disponible | Apache 2.0 | Hugging Face, transformers | Derivado de LiquidAI/LFM3-1.7B |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face | Modelo base declarado |
| Alternativas de 1-2B de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables concretos en la información disponible |

## Limitaciones y advertencias

- Ausencia total de documentación técnica: la model card no describe arquitectura, datos de entrenamiento, contexto ni idiomas, lo que impide evaluar su idoneidad sin pruebas propias.
- Riesgo de alucinación desconocido: al no haber benchmarks ni evaluaciones publicadas, no puede acotarse la fiabilidad de las generaciones.
- Idiomas no declarados: no es posible asumir un buen rendimiento en castellano ni en otros idiomas sin validación empírica.
- Contexto desconocido: no se puede planificar su uso en tareas que requieran ventanas largas sin verificar la configuración del modelo base.
- Recuento de parámetros no verificado: el nombre indica 1,7B, pero la plataforma advierte de que el recuento no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él sin comprobación.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base LiquidAI/LFM3-1.7B.
- Sin validación comunitaria: 0 likes y 944 descargas indican ausencia de revisión por parte de la comunidad, por lo que el checkpoint debe tratarse como no auditado en producción.
- Publicación reciente: creado y actualizado el 1 de enero de 2027, sin historial de versiones ni notas de cambio.

## Enlaces

- Hugging Face: https://huggingface.co/shadowtalkai/Shadow-Core-1.7B
- Modelo base declarado: https://huggingface.co/LiquidAI/LFM3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
