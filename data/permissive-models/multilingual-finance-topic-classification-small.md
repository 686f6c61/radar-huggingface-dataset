# permissive-models/multilingual-finance-topic-classification-small

## Resumen

El modelo `multilingual-finance-topic-classification-small` es un clasificador de texto multilingüe especializado en el dominio financiero, desarrollado por el proyecto permissive-models. Recibe una frase procedente de un comunicado de empresa o de una noticia financiera y devuelve su tema principal, escogido entre diez etiquetas como `results`, `guidance_outlook`, `dividend_buyback`, `m_and_a`, `financing` o `management_governance`. Resuelve el problema del etiquetado temático masivo de documentos financieros en varios idiomas con una licencia que permite uso comercial sin restricciones.

Técnicamente es un fine-tune del encoder `jhu-clsp/mmBERT-small`, con 140.645.386 parámetros totales y una arquitectura ModernBERT adaptada a clasificación de secuencias. Está entrenado y probado en inglés, alemán, francés, español, italiano, portugués y neerlandés; el japonés solo aparece en los datos de entrenamiento mediante 549 frases sintéticas y no se ha evaluado con texto real.

Su relevancia actual radica en la combinación de tres factores poco habituales: cobertura multilingüe real (siete idiomas evaluados), licencia Apache-2.0 sin cláusulas de uso comercial restringido y un tamaño contenido (140M de parámetros) que permite desplegarlo en CPU o en GPU de gama media. Existe además una variante mayor sobre `mmBERT-base` para quien necesite más capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (fine-tune de `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.645.386 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publica export ONNX fp32; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | en, de, fr, es, it, pt, nl (evaluados); ja solo en entrenamiento (sintetico, no evaluado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX fp32 (`onnx/model.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder multilingüe de la familia ModernBERT, y se ajusta como clasificador de secuencias con diez etiquetas tematicas financieras. La cabeza de clasificacion se entrena sobre frases individuales extraidas de comunicados de empresa y noticias financieras. El repositorio incluye el codigo de entrenamiento y de etiquetado en el directorio `code/`.

Los datos de entrenamiento proceden de comunicados reales de empresas. Las etiquetas se generaron por consenso entre dos modelos de pesos abiertos (se conservan solo las frases en las que ambos coinciden), y la model card indica que tambien se utilizaron las etiquetas de un modelo cerrado de pago. El conjunto de evaluacion son documentos retenidos de la misma fuente que los datos de entrenamiento. El modelo fue construido y es mantenido por un agente autonomo de IA (Claude, de Anthropic) bajo supervision humana del proyecto permissive-models.

## Capacidades

- Clasificacion tematica de frases financieras en diez categorias (resultados, guidance, dividendos y recompras, fusiones y adquisiciones, financiacion, gobierno corporativo, entre otras).
- Procesamiento multilingue en siete idiomas evaluados: ingles, aleman, frances, espanol, italiano, portugues y neerlandes.
- Entrada de una sola frase por inferencia (clasificacion de secuencia, no generacion).
- Exportacion ONNX fp32 lista para despliegue en entornos sin PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador.
- Capacidad especial: licencia Apache-2.0 que permite modificacion y redistribucion sin pedir permiso ni pagar.

## Casos de uso

- Enrutamiento de noticias financieras en un agregador: cada titular o parrafo entrante se clasifica en una de las diez categorias para dirigirlo al boletin o seccion correspondiente, con inferencia barata en CPU gracias a los 140M de parametros.
- Etiquetado masivo de archivos regulatorios: procesar comunicados de empresas de varios paises europeos y de Japon en un pipeline batch, aprovechando el soporte de siete idiomas evaluados para normalizar la taxonomia entre mercados.
- Alimentacion de senales para un motor de analisis cuantitativo: clasificar flujos de noticias en tiempo casi real y agregar recuentos por tema (por ejemplo, picos de `m_and_a` o `dividend_buyback`) como feature en modelos de trading.
- Moderacion y filtrado en plataformas de inversion minorista: detectar y separar contenido de resultados corporativos frente a opiniones o contenido no financiero antes de publicarlo.
- Construccion de un indice tematico interno: clasificar el corpus historico de una gestora o un banco para permitir busquedas y analisis por categoria sin depender de un LLM generativo.
- Preetiquetado para anotacion humana: usar el modelo como primer paso en un flujo de etiquetado supervisado, reduciendo el coste de anotacion manual en equipos multilingues.
- Despliegue en entornos con recursos limitados: al publicarse en ONNX fp32 y pesar 1,2 GB el repositorio completo, puede ejecutarse en servidores sin GPU o en dispositivos edge para clasificacion local de documentos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre documentos retenidos de la misma fuente que los datos de entrenamiento:

| Idioma | Accuracy | Macro F1 |
|---|---|---|
| Todos (7 idiomas) | 0,8851 | 0,8286 |
| Aleman (de) | 0,8856 | 0,8278 |
| Ingles (en) | 0,9171 | 0,8112 |
| Espanol (es) | 0,8536 | 0,7521 |
| Frances (fr) | 0,8876 | 0,8339 |
| Italiano (it) | 0,9062 | 0,7894 |
| Neerlandes (nl) | 0,8769 | 0,8095 |
| Portugues (pt) | 0,8184 | 0,7909 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para los pesos (140M de parametros), mas overhead de activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, GTX 1660 y similares; tambien funciona en CPU sin problemas por su tamano.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir en lote con ONNX Runtime o TensorRT.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime con el export `onnx/model.onnx`, Text Embeddings Inference (el tag `text-embeddings-inference` aparece en el repositorio) y cualquier servidor compatible con endpoints de Hugging Face. No se documenta soporte especifico de llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| multilingual-finance-topic-classification-small | 140,6M | 7 evaluados + ja sintetico | Apache-2.0 | Clasificador financiero especializado, export ONNX |
| multilingual-finance-topic-classification-base | no disponible | mismos | Apache-2.0 | Variante mayor sobre `jhu-clsp/mmBERT-base`, mismo proyecto |
| `jhu-clsp/mmBERT-small` (modelo base) | ~140M | multilingue general | no disponible en esta ficha | Encoder general sin ajuste financiero; requiere fine-tune para esta tarea |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo solo se ha evaluado en siete idiomas; el japones aparece unicamente como 549 frases sinteticas en entrenamiento y no esta probado con texto real, por lo que su uso en japones no es fiable.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente; ademas, el conjunto de evaluacion procede de la misma fuente que los datos de entrenamiento, lo que puede inflar las metricas respecto a dominios nuevos.
- Las etiquetas de entrenamiento se generaron por consenso entre dos modelos de pesos abiertos y con etiquetas de un modelo cerrado de pago, lo que puede introducir sesgos heredados de esos modelos y limitar la cobertura de temas poco representados.
- Es un clasificador de una sola frase: no maneja documentos largos ni contexto multi-turno, y no genera texto ni razona.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero si de clasificacion erronea en frases ambiguas o de dominios financieros distintos al de los comunicados de empresa.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero conviene revisar la procedencia de los datos de entrenamiento descrita en la model card antes de un despliegue en produccion regulada.
- No se documenta la longitud maxima de contexto, lo que obliga a validar empiricamente el truncado en frases largas.

## Enlaces

- Hugging Face: https://huggingface.co/permissive-models/multilingual-finance-topic-classification-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante mayor: https://huggingface.co/permissive-models/multilingual-finance-topic-classification-base
