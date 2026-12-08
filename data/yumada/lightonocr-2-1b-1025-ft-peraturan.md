# yumada/LightOnOCR-2-1B-1025-ft-peraturan

## Resumen

LightOnOCR-2-1B-1025-ft-peraturan es un modelo publicado en Hugging Face por el usuario yumada. Por el identificador se deduce que se trata de un ajuste fino (fine-tuning) del modelo LightOnOCR-2-1B en su version de octubre de 2025 (sufijo 1025), orientado a la tarea de OCR (reconocimiento optico de caracteres) y, segun el sufijo "peraturan", probablemente especializado en documentos normativos o reglamentos en indonesio o malayo. El nombre sugiere un modelo de aproximadamente 1000 millones de parametros.

La model card publicada es la plantilla generica autogenerada por Hugging Face y no contiene informacion sustantiva: todos los campos de descripcion, datos de entrenamiento, evaluacion y uso previsto aparecen como "[More Information Needed]". El repositorio tiene un tamano de 0.0 GB, cero descargas y cero likes, lo que indica que los pesos no estan efectivamente alojados o el repositorio esta vacio en el momento de la consulta.

Por tanto, esta ficha solo puede caracterizar el modelo de forma inferida a partir del identificador y de las convenciones de la familia LightOnOCR, marcando explicitamente como "no disponible" cualquier dato que no pueda confirmarse. No debe considerarse una fuente fiable para decisiones de produccion sin verificacion directa del repositorio y de la documentacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre, se infiere un transformer multimodal tipo vision-language para OCR, sin confirmar) |
| Parametros totales | no disponible (el identificador sugiere ~1B) |
| Parametros activos | no aplica (no se ha confirmado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el sufijo "peraturan" sugiere foco en documentos normativos, posiblemente en indonesio o malayo) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio figura con 0.0 GB) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo. El identificador remite a LightOnOCR-2-1B, un modelo de la familia LightOnOCR de LightOn, orientada a OCR de documentos, pero no se dispone de la configuracion concreta de esta variante ni de confirmacion de que herede dicha arquitectura. Tampoco se documenta si el ajuste fino se realizo mediante SFT, LoRA u otra tecnica, ni el volumen o composicion del dataset de entrenamiento.

No se especifican hiperparametros, regimen de precision (fp16, bf16, fp8), numero de tokens de entrenamiento ni si hubo etapas de alineacion (RLHF/DPO). Cualquier afirmacion al respecto seria especulativa.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, inferido del identificador del modelo; sin confirmar en la model card.
- Posible especializacion en documentos normativos o reglamentos ("peraturan"), sin confirmar.
- Generacion de texto a partir de imagenes (vision-language), si hereda la arquitectura del modelo base; sin confirmar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision, audio u otras capacidades especiales: no disponible.

## Casos de uso

Los siguientes casos son hipoteticos y se derivan del nombre del modelo, no de documentacion verificada. Deben validarse antes de cualquier uso real.

- Digitalizacion de reglamentos y normativa interna: el modelo podria extraer texto de PDFs escaneados de documentos normativos y volcarlo a texto estructurado para su indexacion en un buscador corporativo.
- Extraccion de campos en contratos y formularios administrativos: si el ajuste fino cubre este dominio, podria emplearse para poblar bases de datos a partir de documentos escaneados con plantillas recurrentes.
- Automatizacion de archivo documental: integrado en un pipeline de ingestion, permitiria convertir lotes de documentos normativos en texto buscable, reduciendo la revision manual.
- Asistencia a la revision de cumplimiento: combinado con un LLM posterior, el texto extraido podria alimentar comprobaciones de conformidad normativa en flujos de auditoria.
- Procesamiento de documentacion en indonesio o malayo: si el sufijo "peraturan" indica ese idioma, seria util para equipos que gestionan normativa regional en esos mercados.
- Preprocesado para RAG sobre corpus legales: la salida OCR podria alimentar un sistema de recuperacion aumentada para consultas sobre reglamentos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un modelo de ~1B parametros en fp16 requiere aproximadamente 2 GB de pesos, y en cuantizacion de 4 bits alrededor de 0.6-0.8 GB, pero estos calculos no estan confirmados para este modelo concreto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamano nominal (~1B) cabria en GPUs consumer con 8 GB o mas, pero no hay verificacion.
- Opciones de despliegue: no disponible. La libreria declarada es transformers, por lo que en principio seria desplegable con esa libreria; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de datos verificados de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa fiable de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y no aporta informacion sobre sesgos, riesgos o limitaciones.
- El repositorio figura con 0.0 GB y cero descargas: es posible que los pesos no esten disponibles o que el repositorio este incompleto. Verificar antes de cualquier uso.
- Riesgo de alucinacion en la transcripcion OCR: sin evaluacion publicada, no puede descartarse que el modelo genere texto no presente en la imagen, especialmente en documentos densos o de baja calidad.
- Licencia no disponible: no puede asumirse uso comercial permitido. Es imprescindible confirmar la licencia del modelo base y de este ajuste antes de desplegarlo.
- Idiomas y dominio no documentados: la especializacion inferida ("peraturan") no esta confirmada, y el rendimiento en castellano o en otros idiomas es desconocido.
- Sin datos de contexto maximo: no puede planificarse el procesamiento de documentos largos sin verificacion previa.
- Modelo de autor individual con nula traccion (0 descargas, 0 likes): no hay evidencia de comunidad, mantenimiento ni soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yumada/LightOnOCR-2-1B-1025-ft-peraturan
- Referencia citada en la model card (calculo de impacto ambiental): https://mlco2.github.io/impact#compute
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
