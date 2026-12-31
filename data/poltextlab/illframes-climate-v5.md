# poltextlab/illframes-climate-v5

## Resumen

illframes-climate-v5 es un modelo de la serie illframes publicada por poltextlab, un grupo de investigacion en analisis politico y de textos. Se trata de un modelo basado en la arquitectura XLM-RoBERTa, orientado presumiblemente a la clasificacion o analisis de marcos discursivos (framing) en el ambito del cambio climatico, a juzgar por el nombre del repositorio. El modelo cuenta con aproximadamente 560 millones de parametros, lo que lo situa en la categoria de los modelos encoder de tamano base-large, adecuados para tareas de comprension y clasificacion de texto mas que para generacion abierta.

La relevancia de este modelo radica en su especializacion tematica y en su base multilingue heredada de XLM-RoBERTa, que lo hace potencialmente util para analizar discursos sobre clima en varios idiomas. Sin embargo, el repositorio presenta acceso restringido (gated), no declara licencia ni idiomas soportados en los metadatos proporcionados, y las descargas son muy bajas (34), lo que sugiere un modelo en fase temprana de publicacion o de uso interno del grupo de investigacion. La informacion publica disponible es escasa, por lo que esta ficha refleja unicamente los datos verificables del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | 559.899.657 (~560 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa, un transformer encoder multilingue derivado de RoBERTa entrenado originalmente sobre datos de Common Crawl en un centenar de idiomas. Con 559.899.657 parametros, el tamano coincide con el de una variante tipo base-large de la familia XLM-RoBERTa. Al ser un encoder, no dispone de mecanismo de generacion autoregresiva ni de modo de razonamiento: su uso natural es la extraccion de representaciones y la clasificacion de secuencias.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, ni si hubo ajuste fino supervisado, RLHF o DPO. El sufijo "climate" sugiere un ajuste orientado a textos sobre cambio climatico y el sufijo "v5" indica una quinta iteracion de la serie, pero no hay detalles tecnicos publicados en la informacion disponible.

## Capacidades

- Clasificacion de texto y analisis de framing discursivo, presumiblemente en el dominio del cambio climatico.
- Extraccion de representaciones (embeddings) para tareas downstream.
- Capacidad multilingue potencial heredada de XLM-RoBERTa (no confirmada en los metadatos).
- No se ha confirmado soporte de tool calling, function calling ni comportamiento agentico.
- No dispone de modo de pensamiento ni etiquetas think.
- No se ha confirmado soporte de vision, audio ni generacion de texto abierta.

## Casos de uso

- Analisis de framing climatico en prensa: el modelo puede clasificar articulos y discursos politicos segun marcos discursivos predefinidos, aprovechando su ajuste especifico al dominio climatico.
- Monitorizacion de discurso politico: integrado en pipelines de scraping y etiquetado, permite detectar cambios en la narrativa sobre clima a lo largo del tiempo.
- Investigacion en ciencias sociales: como encoder ajustado, sirve para generar embeddings de corpus multilingues y aplicar tecnicas de clustering o clasificacion supervisada.
- Clasificacion de comentarios en redes sociales: permite etiquetar grandes volumenes de texto sobre cambio climatico con un modelo de ~560 M de parametros, viable en GPU de consumo.
- Filtrado y moderacion tematica: para separar contenido relevante sobre clima de ruido en grandes colecciones documentales.
- Analisis comparado entre idiomas: si se confirma su naturaleza multilingue, permite comparar marcos discursivos entre paises usando un unico modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB de pesos mas overhead (en torno a 2,5-3 GB).
- En fp16/bf16: aproximadamente 1,1 GB de pesos.
- En cuantizacion int8: aproximadamente 560 MB.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers de Hugging Face, ONNX Runtime, y potencialmente vLLM/TGI no aplican al ser un encoder; llama.cpp no es la via natural para este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| illframes-climate-v5 | ~560 M | no disponible | no disponible | gated en HF |
| XLM-RoBERTa base | ~278 M | 512 tokens | MIT | publico |
| XLM-RoBERTa large | ~560 M | 512 tokens | MIT | publico |
| mDeBERTa-v3 base | ~278 M | 512 tokens | MIT | publico |

La comparativa directa con XLM-RoBERTa large es la mas pertinente por tamano, aunque illframes-climate-v5 anade un ajuste de dominio que los modelos base no tienen. La licencia no declarada y el acceso restringido suponen una desventaja frente a las alternativas abiertas.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados en los metadatos, pese a la base XLM-RoBERTa.
- Contexto maximo no documentado.
- Al ser un encoder de clasificacion, no es adecuado para generacion de texto ni para tareas conversacionales.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede haber errores de clasificacion si el dominio de entrenamiento no cubre el texto de entrada.
- Sin benchmarks publicados, el rendimiento real es desconocido.
- Descargas muy bajas (34) y sin likes: ecosistema de uso minimo, lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/poltextlab/illframes-climate-v5
