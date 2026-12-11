# yusufpapurcu/Bilge-gemma3-27b-translate-mlx-6bit

## Resumen

Bilge-gemma3-27b-translate-mlx-6bit es una cuantizacion comunitaria en formato MLX de 6 bits del modelo BILGEM-AI/Bilge-gemma3-27b-translate, desarrollado por TUBITAK BILGEM a partir de google/gemma-3-27b-pt. El modelo original esta especializado en traduccion bidireccional turco-ingles y conserva la arquitectura multimodal Gemma 3 (Gemma3ForConditionalGeneration) con aproximadamente 27.000 millones de parametros. Esta version concreta ha sido convertida por el usuario yusufpapurcu mediante mlx-lm 0.32.2 para su ejecucion en Apple Silicon.

La relevancia de esta ficha radica en que ofrece una via practica de ejecutar un modelo de traduccion de gran tamano en hardware de consumo de Apple, reduciendo el peso de los pesos a unos 22 GB gracias a la cuantizacion afin de 6 bits con group_size 64. No obstante, se trata de una conversion no oficial, sin validacion por parte de TUBITAK ni de Google, y con cero descargas y likes en el momento de la consulta, lo que limita la evidencia empirica sobre su calidad.

El modelo hereda las restricciones de la licencia Gemma y los terminos adicionales de TUBITAK Bilge, por lo que su uso comercial esta sujeto a dichas condiciones. Esta pensado para escenarios de traduccion turco-ingles en entornos macOS con chip de la serie M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 3 (Gemma3ForConditionalGeneration) |
| Parametros totales | 27.009.346.304 (~27,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, 6 bits, group_size 64 (~6,500 bits/peso) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | gemma (Gemma Terms of Use) + TUBITAK Bilge Additional Terms |
| Formato de pesos | safetensors en formato MLX (cuantizado) |

## Arquitectura y entrenamiento

El modelo base es una derivacion de google/gemma-3-27b-pt, un transformer multimodal de la familia Gemma 3 con capacidad de procesamiento de texto e imagen (la clase es Gemma3ForConditionalGeneration). Sobre esa base, TUBITAK BILGEM realizo un ajuste orientado a traduccion bidireccional turco-ingles. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovacion tecnica de esta version concreta es la cuantizacion: se aplico cuantizacion afin de 6 bits con group_size 64 mediante mlx-lm 0.32.2 (mlx 0.32.5), lo que reduce el peso del repositorio a 22 GB. El formato MLX esta optimizado para la gestion unificada de memoria de los chips Apple Silicon, permitiendo cargar el modelo en equipos con memoria unificada suficiente. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Traduccion bidireccional turco-ingles, tarea principal para la que fue ajustado el modelo base.
- Generacion de texto conversacional con plantilla de chat (apply_chat_template).
- Procesamiento multimodal heredado de Gemma 3 (texto e imagen) segun la clase del modelo base, aunque la model card no detalla su uso practico.
- Seguimiento de instrucciones mediante mensajes de sistema y usuario.
- Capacidad de generar respuestas sin explicacion adicional cuando se le indica (traduccion directa).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking o etiquetas think: no documentado.

## Casos de uso

- Traduccion de documentacion tecnica turco-ingles en pipelines locales: el modelo puede integrarse en scripts de Python con mlx-lm para traducir lotes de textos sin enviar datos a servicios en la nube, aprovechando la ejecucion en Apple Silicon.
- Localizacion de interfaces y contenidos web: se puede usar para traducir cadenas de texto de aplicaciones entre turco e ingles manteniendo el contexto de cada segmento mediante prompts de sistema.
- Traduccion asistida en entornos de investigacion: investigadores que trabajan con corpus turcos pueden traducir articulos o notas de campo en local, evitando la exposicion de datos sensibles.
- Atencion al cliente bilingue turco-ingles: el modelo puede gestionar respuestas conversacionales en ambos idiomas dentro de un asistente desplegado en macOS, aunque sin garantias de contexto largo documentadas.
- Preprocesamiento de datasets para entrenamiento: util para traducir pares de frases turco-ingles y generar corpus paralelos antes de entrenar otros modelos.
- Prototipado rapido en portatiles Apple: desarrolladores que necesitan evaluar un traductor de 27B sin GPU dedicada pueden cargar esta version de 6 bits en un Mac con memoria unificada suficiente.
- Traduccion de correspondencia y documentacion administrativa entre turco e ingles en flujos internos, siempre respetando las restricciones de la licencia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 22 GB, por lo que se recomienda al menos 24 GB de memoria unificada para cargar los pesos; para inferencia con margen de contexto conviene disponer de 32 GB o mas.
- GPU recomendadas: exclusivamente Apple Silicon (serie M1, M2, M3, M4 y variantes Pro, Max y Ultra) por el formato MLX. No es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 32 GB o superior (por ejemplo, MacBook Pro con M2 Pro/Max, Mac Studio).
- Opciones de despliegue: mlx-lm (libreria oficial para cargar y generar); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yusufpapurcu/Bilge-gemma3-27b-translate-mlx-6bit | ~27,4B | no disponible | MLX 6 bits | gemma + terminos Bilge | Hugging Face (0 descargas) |
| BILGEM-AI/Bilge-gemma3-27b-translate | ~27,4B | no disponible | safetensors (original) | gemma + terminos Bilge | Hugging Face (modelo base) |
| google/gemma-3-27b-pt | ~27B | no disponible | safetensors | gemma | Hugging Face (modelo original) |

La comparativa se limita a la cadena de derivacion del propio modelo, ya que no se dispone de datos de rendimiento ni de alternativas equivalentes de traduccion turco-ingles en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta respaldada ni validada por TUBITAK, TUBITAK BILGEM ni Google, segun indica la propia model card.
- Sin evidencia empirica: cero descargas y cero likes, sin benchmarks publicados; la calidad de la cuantizacion de 6 bits no ha sido evaluada de forma independiente.
- Riesgo de alucinacion: inherente a los modelos generativos; en traduccion puede producir omisiones, adiciones o cambios de sentido, especialmente en segmentos ambiguos.
- Sesgos: no documentados, pero el modelo base puede arrastrar sesgos de los datos de entrenamiento de Gemma 3 y del ajuste de BILGEM.
- Limitaciones de idioma: solo turco e ingles; no se garantiza un rendimiento adecuado en otros idiomas.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar su uso con documentos largos.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use, la Gemma Prohibited Use Policy, los TUBITAK Bilge Additional Terms y la politica de marcas; es imprescindible revisar estas condiciones antes de un uso comercial.
- Dependencia de hardware: el formato MLX limita su despliegue a Apple Silicon, lo que excluye servidores con GPU NVIDIA.
- Caveat de produccion: al ser una cuantizacion de 6 bits, puede haber una perdida de calidad respecto al modelo original en tareas de traduccion fina; conviene validar con un conjunto de evaluacion propio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-gemma3-27b-translate-mlx-6bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Modelo original de Google: https://huggingface.co/google/gemma-3-27b-pt
- Licencia Bilge: https://bilge.gov.tr/license
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
