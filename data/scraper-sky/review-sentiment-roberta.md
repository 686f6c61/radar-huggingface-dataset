# scraper-sky/review-sentiment-roberta

## Resumen

Review sentiment (RoBERTa) es un modelo de clasificación de sentimiento en inglés desarrollado por el usuario de Hugging Face scraper-sky. Se trata de un ajuste fino (fine-tuning) del modelo cardiffnlp/twitter-roberta-base-sentiment-latest sobre 13.065 frases procedentes de la ronda 2 del conjunto de datos DynaSent, escritas y etiquetadas por trabajadores humanos. Clasifica cada frase de una reseña de cliente en una de tres categorías: negativa, neutra o positiva.

El modelo resuelve un problema muy concreto: el análisis de sentimiento sobre frases individuales de reseñas de productos y negocios en inglés. Con 124,6 millones de parámetros, es un modelo compacto pensado para inferencia ligera y despliegue en entornos con recursos limitados. Su relevancia actual reside en que mejora notablemente el rendimiento del modelo base sobre textos adversarios de DynaSent (72% frente al 60% del original sobre el conjunto de test), manteniendo un tamaño pequeño y una licencia permisiva CC BY 4.0.

No obstante, se trata de un modelo con muy poca tracción en el ecosistema (0 descargas y 1 like en el momento de la ficha) y con advertencias importantes sobre el uso comercial derivadas de los términos del dataset Yelp subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder base) |
| Parametros totales | 124.647.939 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo base RoBERTa: 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura RoBERTa, un transformer encoder de tipo base con 124,6 millones de parámetros. Parte del checkpoint cardiffnlp/twitter-roberta-base-sentiment-latest, desarrollado por Cardiff NLP y entrenado originalmente sobre datos de Twitter. Sobre esa base se realizó un ajuste fino supervisado para clasificación de secuencias con tres etiquetas (negative, neutral, positive).

El entrenamiento utilizó 13.065 frases de la ronda 2 de DynaSent, escritas y etiquetadas por crowdworkers. Se empleó el optimizador AdamW con tamaño de paso 2e-5, lotes de 16, dos rondas de entrenamiento y semilla fijada en 1. El número de rondas y de frases de entrenamiento se seleccionó mediante el conjunto de desarrollo de DynaSent Round 2 y comprobaciones sobre otras reseñas. Las frases que DynaSent etiqueta como mixtas se excluyeron del entrenamiento. No se menciona el uso de RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Clasificación de texto en inglés en tres categorías de sentimiento: negative, neutral y positive.
- Análisis de sentimiento a nivel de frase sobre reseñas de productos y negocios.
- Integración directa con la pipeline text-classification de la librería transformers.
- Compatible con text-embeddings-inference y endpoints compatibles según las etiquetas del Hub.
- Procesamiento de texto corto (frases individuales); se recomienda dividir reseñas largas en frases antes de inferir.
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agente, visión ni audio.
- Soporte multilingüe: no disponible; solo inglés.
- El autor recomienda tratar como "unsure" toda predicción por debajo del 60% de confianza.

## Casos de uso

- Monitorización de opiniones en plataformas de e-commerce: dividir cada reseña en frases y clasificar cada una para obtener una distribución de sentimiento por producto, permitiendo detectar qué aspectos concretos (envío, pantalla, servicio) generan quejas.
- Detección temprana de problemas de calidad: clasificar las frases de reseñas recientes de un producto para identificar un aumento de sentimiento negativo y activar alertas operativas.
- Enrutamiento de tickets de atención al cliente: usar la clasificación de sentimiento sobre el mensaje inicial para priorizar o dirigir automáticamente las reclamaciones más críticas a equipos especializados.
- Análisis de reseñas de negocios locales: agregar el sentimiento frase a frase de las reseñas de un local para construir informes periódicos sobre reputación y áreas de mejora.
- Extracción de señales para dashboards analíticos: integrar el modelo en un pipeline de procesamiento de datos (por ejemplo, vía text-embeddings-inference) para enriquecer con etiquetas de sentimiento los registros de reseñas almacenados.
- Moderación y control de calidad de contenido generado por usuarios: clasificar frases de comentarios en inglés para detectar sentimiento negativo extremo y revisarlo manualmente antes de su publicación.
- Investigación en PLN sobre análisis de sentimiento adversario: servir como punto de partida o línea base ajustada para experimentos con DynaSent y otras fuentes de reseñas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test de DynaSent Round 2 (720 frases; no utilizado para entrenar ni ajustar):

| Etiqueta | Twitter RoBERTa original | Este modelo |
|---|---|---|
| negative | 129 de 240 | 198 de 240 |
| neutral | 161 de 240 | 152 de 240 |
| positive | 145 de 240 | 166 de 240 |
| **Total** | **435 de 720 (60%)** | **516 de 720 (72%)** |

En 330 frases de reseñas de portátiles (fuente distinta), ambos modelos obtuvieron resultados similares: 234 aciertos el original y 235 este modelo. El autor advierte de que los resultados varían ligeramente (unos pocos puntos) entre ejecuciones de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (124,6 millones de parámetros), y menos en FP16 o cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo es adecuado para tarjetas consumer como RTX 3060, RTX 4060 o incluso GPUs de gama de entrada.
- Cabe con holgura en GPU de consumo y también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference (etiqueta de Hub), y en principio exportación a GGUF/llama.cpp u Ollama mediante herramientas de conversión, aunque no está documentado por el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scraper-sky/review-sentiment-roberta | 124,6 M | No disponible (base: 512) | 72% en DynaSent R2 test | CC BY 4.0 | Hub |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 124,6 M | 512 | 60% en DynaSent R2 test | CC BY 4.0 | Hub |
| Otros modelos de sentimiento comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El comparativo más directo es el propio modelo base, del que este checkpoint supone una mejora de 12 puntos porcentuales en el conjunto de test de DynaSent Round 2. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La clasificación más débil es la etiqueta neutral (152 aciertos frente a 161 del modelo original), de modo que el ajuste empeora en esa categoría.
- Puede malinterpretar sarcasmo, chistes y críticas corteses.
- Solo asigna una etiqueta por frase, incluso cuando una frase contiene elogios y críticas a la vez; las frases etiquetadas como mixtas en DynaSent se excluyeron del entrenamiento.
- Uso previsto principalmente para reseñas en inglés de negocios y productos; otros idiomas y tipos de texto no han sido evaluados.
- Está entrenado sobre textos cortos (frases), por lo que reseñas largas deben dividirse en frases antes de clasificar.
- Riesgo de alucinación inherente a un clasificador: no genera texto, pero puede asignar etiquetas incorrectas con alta confianza; el autor recomienda tratar como "unsure" las confidencias inferiores al 60%.
- Advertencia de licencia para uso comercial: la mayoría de las frases de DynaSent Round 2 se crearon editando frases del Yelp Academic Dataset, cuyos términos no permiten uso comercial. Los autores de DynaSent no imponen restricciones propias, pero no pueden determinar si los términos de Yelp se aplican. No se incluye datos de entrenamiento en el repositorio.
- Sesgos conocidos: no disponible; al estar entrenado con textos de crowdworkers sobre dominio de reseñas, puede presentar sesgos propios de ese tipo de anotación.
- Tracción muy limitada en el Hub (0 descargas, 1 like) y sin validación de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scraper-sky/review-sentiment-roberta
- Modelo base: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- Repositorio de DynaSent: https://github.com/cgpotts/dynasent
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
