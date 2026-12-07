# patronus-studio/orca-sonar-document-classifier

## Resumen

Orca Sonar Document Classifier es un modelo de clasificación de texto desarrollado por Patronus Studio, un estudio especializado en seguridad para IA. Se trata de un clasificador multilingüe (alemán e inglés) construido sobre jhu-clsp/mmBERT-small, una variante de la arquitectura ModernBERT, que asigna un documento o fragmento de texto a una de nueve categorías temáticas: legal, hr, finance, internal_and_tech, source_code, marketing, other, education y medical.

El modelo está diseñado como componente de la pila de seguridad Patronus Protect y resuelve un problema concreto: el enrutamiento temático y de riesgo de textos entrantes antes de que lleguen a un LLM, a una pasarela DLP (prevención de pérdida de datos) o a una capa de almacenamiento. Es robusto frente a envoltorios usuario-a-IA del tipo "resume este contrato: …", de modo que la clase se determina por el tema del contenido y no por el formato superficial de la petición.

Con 140,6 millones de parámetros y un tamaño de repositorio de 5,2 GB que incluye pesos en safetensors, joblib y varias variantes ONNX cuantizadas, es relevante ahora porque ofrece una alternativa ligera y desplegable en local para tareas de cumplimiento y seguridad de agentes, un nicho donde predominan soluciones propietarias y modelos genéricos menos especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-small) |
| Parametros totales | 140.645.001 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens en evaluacion y cuantizacion ONNX (contexto nativo de ModernBERT no especificado en la informacion disponible) |
| Tipos de cuantizacion | fp32, fp16, mixta (embeddings fp16 + matmuls int8), int8, int8 + embeddings int4 |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), ONNX (fp32, fp16, mixta, int8, int8+int4), joblib |

## Arquitectura y entrenamiento

El modelo se basa en mmBERT-small, una variante multilingüe de ModernBERT, que es una arquitectura transformer encoder con atención de longitud variable, rotary positional embeddings y capas de normalización modernas orientadas a eficiencia en contextos moderados. Sobre esta base, Patronus Studio ha realizado un ajuste fino supervisado para clasificación en nueve clases, con una cabeza de clasificación que produce logits sobre las etiquetas descritas.

El entrenamiento se realizó sobre un dataset propio en alemán e inglés, construido específicamente para este modelo y que el autor anuncia que publicará próximamente. Esta versión incorpora 1.890 ejemplos difíciles para las siete clases originales (270 por clase), generados mediante un bucle evolutivo: candidatos generados por un LLM, verificados por dos jueces LLM independientes, conservando solo los ejemplos que el modelo anterior fallaba o acertaba por poco. Las clases education y medical no recibieron ejemplos nuevos. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de texto en nueve clases temáticas con etiquetas y descripciones definidas (legal, hr, finance, internal_and_tech, source_code, marketing, other, education, medical).
- Clasificación multilingüe en alemán e inglés.
- Robustez frente a envoltorios usuario-a-IA: clasifica por tema del contenido, no por el formato de la petición.
- Desambiguación determinista en caso de empate: gana la clase más sensible según el orden legal > hr > finance > internal_and_tech > source_code > marketing > other.
- Salida de logits compatible con pasarelas de confianza y abstención.
- Variantes ONNX cuantizadas para despliegue en CPU y entornos con restricciones de memoria.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Enrutamiento de documentos antes de un LLM: clasificar el texto entrante para decidir si se envía a un modelo generativo, a una cola de revisión humana o a un almacenamiento restringido, usando la clase temática como señal de riesgo.
- Pasarela DLP (prevención de pérdida de datos): detectar documentos de tipo legal, hr, finance o medical antes de que salgan de un perímetro corporativo, combinando la clase con una puerta de confianza y un pre-filtro determinista de longitud y PII.
- Cumplimiento normativo: etiquetar automáticamente expedientes para políticas de retención y acceso diferenciado, aprovechando la clase medical y legal para aplicar controles más estrictos.
- Seguridad de agentes de IA: inspeccionar entradas de usuario o contenido recuperado por un agente para impedir que material sensible o código fuente se filtre en cadenas de herramientas.
- Moderación y triaje de bandejas de entrada: separar correos o tickets de marketing, hr o finance para dirigirlos al equipo adecuado con una latencia baja gracias a las variantes ONNX int8 de 142 MB.
- Clasificación de repositorios y documentación técnica: distinguir source_code de internal_and_tech para indexar wikis, RFCs y READMEs en sistemas de búsqueda o bases de conocimiento.
- Filtrado previo en pipelines de datos: descartar o etiquetar documentos no empresariales (other) antes de procesos de anonimización o análisis.

## Benchmarks y rendimiento

Conjunto de test retenido (3.367 muestras, 100 % datos reales), longitud máxima 256:

| Metrica | Version anterior | Esta version |
|---|---|---|
| Accuracy | 0.915 | 0.936 |
| F1 macro | 0.913 | 0.936 |
| F1 legal | 0.901 | 0.932 |
| F1 hr | 0.852 | 0.913 |
| F1 finance | 0.915 | 0.948 |
| F1 internal_and_tech | 0.890 | 0.917 |
| F1 source_code | 0.932 | 0.955 |
| F1 marketing | 0.942 | 0.930 |
| F1 other | 0.914 | 0.933 |
| F1 education | 0.938 | 0.953 |
| F1 medical | 0.937 | 0.942 |

Benchmark fuera de distribución (845 muestras reales de 23 fuentes públicas, siete clases, sin education ni medical):

| Metrica | Version anterior | Esta version |
|---|---|---|
| Accuracy | 0.807 | 0.898 |
| F1 macro | 0.777 | 0.890 |

Acuerdo de las variantes ONNX con el modelo fp32 en PyTorch (argmax, test / OOD):

| Variante | Tamano | Acuerdo test / OOD |
|---|---|---|
| fp32 | 563 MB | 100 % / 100 % |
| fp16 | 282 MB | 100 % / 99,9 % |
| mixta (embeddings fp16, matmuls int8) | 240 MB | 99,5 % / 99,5 % |
| int8 | 142 MB | 99,6 % / 99,6 % |
| int8 + embeddings int4 | 96 MB | 99,0 % / 98,9 % |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (140,6 M de parámetros), aproximadamente 0,3 GB en fp16 y por debajo de 0,2 GB en las variantes ONNX int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 y RTX 4090 son sobredimensionadas para este modelo salvo que se ejecute en lotes muy grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4060, GTX 1660 o superior) e incluso en CPU para las variantes ONNX.
- Opciones de despliegue: ONNX Runtime (recomendado para las variantes cuantizadas), PyTorch con safetensors, y joblib para el pipeline de clasificación. Compatible con servidores de inferencia de clasificación estándar; no requiere vLLM ni llama.cpp.
- Latencia y throughput: no disponible en la información proporcionada. El tamaño reducido y las variantes int8 de 96-142 MB sugieren latencias de milisegundos en CPU, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Orca Sonar Document Classifier | 140,6 M | 256 (evaluacion) | de, en | Apache 2.0 | Clasificacion tematica para seguridad y DLP |
| jhu-clsp/mmBERT-small (base) | ~140 M | Contexto nativo de mmBERT | Multilingue | No disponible en esta ficha | Encoder multilingue de proposito general |
| Clasificadores de topicos genericos (p. ej. basados en BERT) | 110-340 M | 512 | Variable | Variable | Clasificacion tematica sin enfoque de seguridad |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- Altamente preciso en alemán e inglés; otros idiomas no se probaron activamente.
- Puede producir falsos positivos; para enrutamiento de alto riesgo debe combinarse con una puerta de confianza o abstención.
- Robustez parcial frente a entradas adversarias, fuera de distribución, con PII pura o de longitud patológica; se recomienda emparejarlo con un pre-filtro determinista de longitud y PII en producción.
- La copia promocional de estilo web sigue siendo el caso más débil: en un diagnóstico de 35 muestras se observan limitaciones adicionales no detalladas por completo en la información disponible.
- El dataset de entrenamiento aún no se ha publicado, lo que dificulta la reproducibilidad y la auditoría de sesgos.
- La longitud de contexto evaluada es de 256 tokens; textos más largos requieren truncado o segmentación previa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base mmBERT.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en dominios poco representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patronus-studio/orca-sonar-document-classifier
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog de mmBERT: https://huggingface.co/blog/mmbert
- Blog post (EN): https://patronus.studio/en/posts/orca-sonar-our-multilingual-document-classifier-for-ai-security
- Blogbeitrag (DE): https://patronus.studio/posts/orca-sonar-mehrsprachiger-dokumenten-klassifikator
- Blog post (EN) sobre el model zoo: https://patronus.studio/en/posts/our-ai-security-model-zoo-is-now-open-source
- Blogbeitrag (DE) sobre el model zoo: https://patronus.studio/posts/unser-ai-security-model-zoo-ist-jetzt-open-source
- Pagina de producto: https://patronus.studio/product/ai-models
