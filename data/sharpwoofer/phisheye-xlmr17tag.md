# SharpWoofer/PhishEye-xlmr17tag

## Resumen

PhishEye-xlmr17tag es un modelo publicado en Hugging Face por el usuario SharpWoofer bajo licencia Apache 2.0. Por el identificador del repositorio, el modelo parece derivar de la familia XLM-R (XLM-RoBERTa), un encoder transformer multilingüe de 12 a 24 capas desarrollado originalmente por Facebook AI. El sufijo "17tag" sugiere un ajuste fino orientado a una tarea de clasificación con 17 etiquetas, y el prefijo "PhishEye" apunta a un uso previsto en detección de phishing o análisis de contenido fraudulento.

La model card publicada no contiene más información que la línea de licencia, por lo que no se dispone de detalles sobre el proceso de entrenamiento, el conjunto de datos utilizado, los idiomas cubiertos ni los resultados de evaluación. El repositorio no registra descargas ni likes en el momento de la consulta, lo que indica que se trata de un modelo muy reciente o de escasa difusión.

A pesar de la falta de documentación, resulta relevante para desarrolladores que buscan un encoder multilingüe ligero para tareas de clasificación de seguridad (phishing, spam, URLs maliciosas) y que necesiten una licencia permisiva para uso comercial. Cualquier evaluación práctica deberá hacerse mediante pruebas propias, dado que no hay métricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (presumiblemente XLM-RoBERTa, no confirmado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-R soporta hasta 512 tokens, no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (probablemente safetensors o PyTorch binario, no confirmado) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura exacta ni sobre el proceso de entrenamiento. El nombre del repositorio remite a XLM-R, un encoder transformer basado en RoBERTa con vocabulario SentencePiece multilingüe y entrenamiento sobre corpus multilingües masivos (el XLM-R original se entrenó con 2,5 TB de texto en 100 idiomas). El sufijo "17tag" sugiere una cabeza de clasificación con 17 clases, probablemente para categorizar distintos tipos de indicadores de phishing o de contenido sospechoso.

La model card no documenta número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se especifica si el ajuste fino se realizó sobre la versión base o large de XLM-R. Toda la información arquitectónica debe considerarse inferencia a partir del nombre del repositorio y no un dato confirmado por el autor.

## Capacidades

- Clasificación de texto multilingüe: por herencia de XLM-R, cabe esperar soporte para decenas de idiomas, aunque no está confirmado en la model card.
- Detección de phishing: el nombre del modelo sugiere entrenamiento para identificar URLs, correos o mensajes fraudulentos en una de 17 categorías.
- Codificación de representaciones para búsqueda semántica o clustering de contenido sospechoso (uso como encoder).
- No se ha confirmado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha confirmado modo thinking, visión ni audio.
- No se ha confirmado generación de texto libre; al ser presumiblemente un encoder, su salida natural sería una etiqueta o un vector de representación.

## Casos de uso

- Filtrado de correo fraudulento: usar el modelo como clasificador de 17 etiquetas para etiquetar correos entrantes según el tipo de intento de phishing (suplantación de marca, fraude de facturación, etc.), integrándolo en un pipeline de preprocesamiento previo al análisis humano.
- Análisis de URLs sospechosas: alimentar el texto de la URL y su contexto con el modelo para obtener una categoría de riesgo, como paso previo a un bloqueo automático en un proxy o WAF.
- Moderación de comentarios en foros: clasificar mensajes que contengan enlaces o solicitudes de credenciales para derivarlos a revisión manual, aprovechando la presumible naturaleza multilingüe del encoder.
- Enriquecimiento de alertas SOC: etiquetar tickets de seguridad con la categoría de phishing detectada para priorizar la cola de triaje de un equipo de respuesta a incidentes.
- Detección de campañas en redes sociales: procesar lotes de publicaciones y agruparlas por etiqueta para identificar campañas coordinadas de suplantación.
- Investigación académica en seguridad: servir como baseline reproducible con licencia Apache 2.0 para comparar clasificadores de phishing en trabajos de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; si el modelo corresponde a XLM-R base (unos 278 M de parámetros), la inferencia en FP16 requeriría aproximadamente 0,6 GB de VRAM, y en INT8 alrededor de 0,3 GB. Si corresponde a XLM-R large (unos 560 M de parámetros), las cifras se duplicarían.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para un encoder de este tamaño; para despliegues de alto throughput se recomienda A10G, L4 o A100.
- Cabe en GPU consumer: sí, con amplio margen, incluso en GPUs con 4-8 GB de VRAM.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (TEI), ONNX Runtime, TorchScript, y exportación a GGUF para llama.cpp si el autor la proporciona (no confirmado).
- Latencia y throughput: no disponibles; para un encoder base de este tamaño se pueden esperar latencias de pocos milisegundos por muestra en GPU moderna, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhishEye-xlmr17tag | no disponible | no disponible | Clasificación de phishing (17 etiquetas, presumible) | Apache 2.0 | Hugging Face |
| xlm-roberta-base | ~278 M | 512 tokens | Encoder multilingüe general | MIT | Hugging Face |
| xlm-roberta-large | ~560 M | 512 tokens | Encoder multilingüe general | MIT | Hugging Face |
| bert-base-multilingual-cased | ~178 M | 512 tokens | Encoder multilingüe general | Apache 2.0 | Hugging Face |

La comparativa se basa en la familia de encoders multilingües de referencia; no se dispone de datos de rendimiento específicos de PhishEye-xlmr17tag que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card solo contiene la licencia, sin información sobre datos, entrenamiento ni evaluación; no se puede verificar su calidad.
- Riesgo de sesgos desconocidos: al no documentarse el dataset de ajuste fino, se desconoce la distribución de idiomas, dominios y tipos de phishing cubiertos.
- Riesgo de alucinación: al ser presumiblemente un encoder clasificador, el riesgo se manifiesta como falsos positivos o negativos, no como texto inventado; sin métricas publicadas no es posible cuantificarlo.
- Limitaciones de idioma: no se especifican los idiomas soportados; aunque XLM-R es multilingüe, el ajuste fino puede haber reducido la cobertura efectiva.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el autor no ofrece garantías ni asume responsabilidad sobre el rendimiento.
- Para producción: no se recomienda desplegar sin una evaluación propia sobre un conjunto de validación representativo del dominio objetivo.
- Fecha de creación futura (2026-12-06): conviene verificar la integridad del repositorio antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/SharpWoofer/PhishEye-xlmr17tag
- XLM-RoBERTa (modelo base de referencia): https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper de XLM-R (Unsupervised Cross-lingual Representation Learning at Scale): https://arxiv.org/abs/1911.02116
