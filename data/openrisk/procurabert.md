# openrisk/ProcuraBERT

## Resumen

ProcuraBERT es un modelo encoder basado en NeoBERT, desarrollado por openrisk, especializado en el dominio de la contratacion publica (public procurement). Se obtiene mediante preentrenamiento continuado con modelado de lenguaje enmascarado (MLM) sobre datos del TED de la Union Europea (Tenders Electronic Daily), partiendo del modelo base chandar-lab/NeoBERT. Con 245 millones de parametros, es un encoder de tamano medio disenado para tareas de comprension y extraccion de informacion en documentos de licitaciones publicas.

El modelo resuelve la necesidad de representaciones especializadas en un dominio tecnico y juridicamente denso como es la contratacion publica, donde los modelos generalistas suelen rendir peor por la terminologia especifica (CPV codes, procedimientos, criterios de adjudicacion, plazos). Al estar adaptado al dominio, es util como base para clasificacion, extraccion de entidades, similitud semantica y otras tareas downstream sobre pliegos y anuncios de licitacion.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia MIT para pipelines de procesamiento documental en el sector publico, sin requerir modelos de gran escala. La informacion disponible sobre el proceso de entrenamiento es limitada: solo se indica el uso de MLM sobre datos TED, sin detallar numero de tokens, composicion del dataset ni hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeoBERT (encoder transformer) |
| Parametros totales | 245.136.954 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ProcuraBERT se basa en NeoBERT, un encoder transformer moderno desarrollado por chandar-lab. El modelo parte de los pesos de chandar-lab/NeoBERT y se somete a preentrenamiento continuado con modelado de lenguaje enmascarado (MLM) sobre datos del TED (Tenders Electronic Daily), el portal de contratacion publica de la Union Europea. El pipeline declarado es fill-mask, coherente con un encoder entrenado con MLM.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, la longitud de contexto utilizada durante el preentrenamiento, ni si se aplicaron tecnicas adicionales como DPO o ajuste fino supervisado. Tampoco se documentan innovaciones tecnicas especificas mas alla de la adaptacion de dominio por preentrenamiento continuado. El modelo requiere codigo personalizado (custom_code) para su carga en transformers, lo que implica que no es un encoder estandar y depende del codigo de NeoBERT.

## Capacidades

- Generacion de representaciones contextuales para texto en ingles mediante un encoder transformer.
- Relleno de mascaras (fill-mask) como tarea de preentrenamiento y uso directo.
- Extraccion de caracteristicas para tareas downstream de clasificacion, etiquetado de secuencias y similitud semantica.
- Adaptacion al dominio de contratacion publica: terminologia de licitaciones, procedimientos y documentacion del TED.
- Capacidad multilingue: no disponible (solo ingles declarado).
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Clasificacion de anuncios de licitacion: usar las representaciones del encoder para clasificar pliegos por tipo de contrato, sector o procedimiento, aprovechando la adaptacion al dominio del TED para mejorar la precision frente a encoders generalistas.
- Extraccion de entidades en pliegos: etiquetado de secuencias para identificar importes, plazos, organos de contratacion y criterios de adjudicacion en documentos de licitacion publica.
- Busqueda semantica sobre bases de datos de contratos: generar embeddings de anuncios y pliegos para recuperacion por similitud semantica en portales de transparencia o sistemas de contratacion.
- Deteccion de duplicados y agrupacion de licitaciones: comparar representaciones de anuncios para identificar contratos similares o repetidos en grandes volumenes de datos del TED.
- Clasificacion de codigos CPV: asistir en la asignacion o validacion de codigos de vocabulario comun de contratos publicos a partir del texto del anuncio.
- Analisis de riesgo en contratacion: alimentar modelos downstream que detecten patrones de riesgo o anomalias en procedimientos de contratacion publica, usando las representaciones del encoder como entrada.
- Filtrado y enrutado documental: preprocesar y clasificar documentacion entrante en un organismo publico para dirigirla al departamento o flujo correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 245 millones de parametros, en precision completa (fp32) se requieren aproximadamente 1 GB solo para pesos; en fp16/bf16 alrededor de 0,5 GB. Con cuantizacion a 8 bits o 4 bits el uso de memoria seria inferior, aunque no se documentan formatos de cuantizacion soportados.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y tambien en GPUs de datacenter (A100, H100) para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, con margen amplio dado su tamano.
- Opciones de despliegue: transformers con codigo personalizado (custom_code) para carga; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. Al ser un encoder, el despliegue tipico seria via transformers o un servidor de inferencia de embeddings.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProcuraBERT | 245 M | no disponible | Contratacion publica (TED) | MIT | Hugging Face |
| chandar-lab/NeoBERT | no disponible en la informacion | no disponible | Generalista (ingles) | no disponible en la informacion | Hugging Face |
| Encoders BERT-base clasicos | ~110 M | 512 tokens (tipico) | Generalista | variable | Hugging Face |

La comparativa se limita a NeoBERT como modelo base y a encoders BERT clasicos como referencia de categoria. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara capacidad multilingue, lo que limita su uso en documentos del TED en otros idiomas oficiales de la UE.
- Riesgo de alucinacion: al ser un encoder con tarea fill-mask, no genera texto libre, pero las predicciones de mascaras pueden ser incorrectas en contextos ambiguos.
- Sesgos conocidos: no disponibles; al entrenarse sobre datos del TED pueden heredar sesgos del dominio y de la distribucion de contratos publicados.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero se recomienda verificar las condiciones del modelo base NeoBERT y de los datos TED utilizados.
- Requiere codigo personalizado (custom_code) para cargarse en transformers, lo que puede complicar la integracion en algunos entornos de produccion.
- Informacion de entrenamiento muy limitada: sin datos de tokens, composicion del dataset ni evaluacion, lo que dificulta estimar su calidad frente a alternativas.
- Longitud de contexto no documentada, lo que impide garantizar el manejo de documentos largos sin truncado.
- El modelo tiene pocas descargas (68) y cero likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openrisk/ProcuraBERT
- Modelo base NeoBERT: https://huggingface.co/chandar-lab/NeoBERT
- TED (Tenders Electronic Daily): no se proporciona enlace en la informacion disponible.
