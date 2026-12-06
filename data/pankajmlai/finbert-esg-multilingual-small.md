# pankajmlai/finbert-esg-multilingual-small

## Resumen

FinBERT-ESG-multilingual-small es un clasificador de texto multilingüe especializado en temática ESG (ambiental, social y de gobernanza), desarrollado por Pankaj Garg en Northlight. Resuelve un problema concreto: la clasificación automática de frases de informes de sostenibilidad, noticias financieras y documentos corporativos en cuatro categorías (None, Environmental, Social, Governance), manteniendo compatibilidad total con las etiquetas y el orden de `yiyanghkust/finbert-esg` para permitir un reemplazo directo en código existente.

El modelo se construye sobre `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingüe de 140,6 millones de parámetros, con una ventana de contexto de 8.192 tokens (aunque el entrenamiento usó 256). Frente al FinBERT-ESG original, que solo cubre inglés, este modelo añade soporte para alemán, francés, español, chino y japonés, y cambia la licencia a MIT, lo que elimina las restricciones de uso comercial del original.

Su relevancia actual radica en dos factores: la creciente obligación regulatoria de reportar información ESG (CSRD en la UE, entre otras) y la necesidad de procesar volúmenes altos de texto multilingüe con latencia baja. Con 140 millones de parámetros, el modelo es desplegable en CPU y en GPUs de consumo, y su formato ONNX permite integración en navegador mediante transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 140.643.076 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (entrenamiento con 256) |
| Tipos de cuantizacion | no disponible (se distribuye safetensors y ONNX; el autor menciona inferencia bf16 y fp32) |
| Idiomas soportados | en, de, fr, es, zh, ja, multilingual |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Modelo base | jhu-clsp/mmBERT-small |
| Etiquetas | 0 None, 1 Environmental, 2 Social, 3 Governance |
| Tarea | text-classification (clasificación de tema ESG) |
| Tamano del repo | 1,4 GB |
| DOI | 10.57967/hf/11884 |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-small con 140,6 millones de parámetros, ajustado para clasificación de secuencias en cuatro clases. ModernBERT incorpora mejoras sobre BERT clásico como atención con rotación posicional (RoPE), capas de atención alternas con ventana local y global, y mayor eficiencia en secuencias largas, lo que permite una ventana de 8.192 tokens. El autor advierte que el código que use `BertTokenizer` o `BertForSequenceClassification` debe migrarse a las clases `Auto*`, y que se requiere una versión de transformers con soporte para ModernBERT (probado con transformers 5.20.2 y torch 2.14).

El entrenamiento parte de `jhu-clsp/mmBERT-small` y se realizó sobre datos derivados de `HuggingFaceFW/fineweb` y `HuggingFaceFW/fineweb-2`, con etiquetas generadas por un modelo profesor (teacher labels). La selección del checkpoint se hizo por pérdida de validación sobre esas etiquetas sintéticas, no sobre los conjuntos de evaluación humanos. El autor entrenó también una variante base (308M parámetros) con la misma receta, pero fijó de antemano la regla de publicar base solo si superaba claramente a small; al no cumplirse (base − small: +0,8 en inglés, −2,4 en español, +6,6 en coreano), se publicó la versión small. Cada tamaño se entrenó una sola vez con semilla 19.

## Capacidades

- Clasificación de texto en cuatro categorías ESG: None, Environmental, Social, Governance.
- Compatibilidad directa con el pipeline `text-classification` de transformers y con las etiquetas de `yiyanghkust/finbert-esg`.
- Multilingüe: inglés, alemán, francés, español, chino y japonés.
- Procesamiento de secuencias de hasta 8.192 tokens, adecuado para párrafos largos de informes.
- Exportación a ONNX y ejecución en navegador mediante transformers.js (demo pública).
- Inferencia en CPU viable (26,3 frases/s en la comparativa del autor frente a 10,6 del modelo base).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador discriminativo.

## Casos de uso

- Clasificación de informes de sostenibilidad: el modelo etiqueta frases de memorias corporativas como Environmental, Social o Governance, lo que permite construir índices temáticos y métricas de cobertura ESG por empresa. Su contexto de 8.192 tokens admite párrafos completos sin truncar.
- Análisis de noticias financieras multilingües: clasificar titulares y cuerpos de noticia en español, alemán, francés, chino o japonés para alimentar paneles de riesgo ESG en tiempo casi real.
- Filtrado previo en pipelines de extracción de datos: usar el clasificador como primera etapa para separar frases relevantes ESG antes de pasarlas a modelos generativos o de extracción de entidades, reduciendo coste computacional.
- Cumplimiento normativo (CSRD, SFDR): etiquetar automáticamente documentación regulatoria y verificar que las divulgaciones cubren las tres dimensiones ESG exigidas.
- Migración desde FinBERT-ESG: sustituir el modelo original por este en código existente sin cambiar etiquetas ni lógica de post-proceso, ganando multilingüismo y licencia MIT.
- Despliegue en navegador o en el borde: gracias a la exportación ONNX y transformers.js, se puede ejecutar la clasificación localmente en el cliente sin enviar texto sensible a un servidor.
- Investigación en finanzas sostenibles: etiquetar corpus multilingües para estudios académicos sobre divulgación ESG y comparar resultados entre idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (macro-F1 de cuatro clases, inferencia bf16 en GPU, batch 64, longitud máxima 512). Los intervalos de confianza son bootstraps pareados con 2.000 remuestreos. Ninguno de estos conjuntos se usó para entrenamiento ni selección de checkpoint, aunque el autor señala que la elección de tamaño small frente a base se hizo conociendo ya el resultado en inglés, por lo que las cifras son ligeramente optimistas.

| Conjunto | Idioma | Etiquetas | n | FinBERT-ESG | Este modelo | Δ (IC 95%) |
|---|---|---|---:|---:|---:|---|
| nowzero/ESG-EN test | en | humanas, informes de sostenibilidad (13 informes, 9 empresas) | 1.000 | 0,644 | 0,723 | +7,9 (+5,2 a +12,5) |
| DReggio/esg-spanish-events gold | es | humanas (un anotador), titulares de noticias (103 empresas) | 1.468 | 0,222 | 0,756 | +53,4 (+49,3 a +57,3) |
| nmixx-fin/twice_kr_esg_cls | ko | zero-shot, procedencia no declarada | no disponible | no disponible | 0,550 | no disponible |

Comparativa con ViBERT-ESG-base (modelo mBERT multi-etiqueta entrenado en inglés y vietnamita, licencia Apache-2.0), sobre los mismos ítems y logits bf16 almacenados:

| Conjunto | ViBERT argmax | ViBERT decodificado por umbral | Este modelo (bf16) |
|---|---:|---:|---:|
| Inglés, humano | 0,6760 | 0,6920 | 0,7234 |
| Español, humano | 0,534 | no disponible en el extracto | no disponible en el extracto |

Comparativa small frente a base (misma receta):

| Conjunto | small | base | base − small (IC 95%) |
|---|---:|---:|---|
| Inglés, humano | 0,723 | 0,731 | +0,8 (−3,4 a +3,0) |
| Español, humano | 0,756 | 0,732 | −2,4 (−4,4 a −0,5) |
| Coreano (procedencia no declarada) | 0,550 | 0,616 | +6,6 (+3,0 a +10,2) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 140,6 millones de parámetros; en fp32 ocupa aproximadamente 560 MB y en bf16 unos 280 MB, más el overhead de activaciones (mínimo para secuencias de 256-512 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 4060 o superiores funcionan sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Despliegue: transformers (pipeline `text-classification`), ONNX Runtime, transformers.js (navegador), Text Embeddings Inference (el tag `text-embeddings-inference` está presente), vLLM no aplica (no es generativo).
- Latencia y throughput: el autor reporta 26,3 frases/s en CPU para small frente a 10,6 frases/s para base (mediciones en trabajos separados sobre una máquina compartida, ratio aproximado). En GPU bf16 con batch 64 y longitud 512, el throughput no se declara explícitamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Macro-F1 inglés | Macro-F1 español |
|---|---:|---|---|---|---:|---:|
| finbert-esg-multilingual-small (este) | 140,6M | 8.192 | en, de, fr, es, zh, ja | MIT | 0,723 | 0,756 |
| yiyanghkust/finbert-esg | no disponible | 512 (BERT estándar) | en | no disponible | 0,644 | 0,222 |
| nguyen599/ViBERT-ESG-base | no disponible | no disponible | en, vi | Apache-2.0 | 0,692 (decodificado) | 0,534 (argmax) |
| mmBERT-base (variante del autor, no publicada) | 308M | 8.192 | multilingüe | MIT | 0,731 | 0,732 |

## Limitaciones y advertencias

- Riesgo de sesgo de etiquetado: el entrenamiento usa etiquetas generadas por un modelo profesor, no anotación humana directa; los errores del profesor pueden propagarse.
- Evaluación limitada: los conjuntos de test humanos son pequeños (1.000 frases en inglés, 1.468 en español) y el conjunto coreano es zero-shot con procedencia no declarada; no hay evaluación en alemán, francés, chino ni japonés.
- El resultado en español (0,756) procede de un único anotador y de titulares de noticias, un dominio distinto al de los informes de sostenibilidad; la generalización a otros registros no está validada.
- El autor reconoce que la elección de la variante small se hizo conociendo el resultado en inglés, por lo que las cifras de la versión publicada son ligeramente optimistas.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes; su uso está acotado a clasificación de cuatro clases.
- El contexto de 8.192 tokens no se aprovechó en entrenamiento (256 tokens); el rendimiento en secuencias largas no está validado empíricamente.
- Compatibilidad de código: requiere clases `Auto*` y una versión de transformers con soporte ModernBERT; código heredado de FinBERT que use `BertTokenizer` fallará.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- El modelo base `jhu-clsp/mmBERT-small` puede arrastrar sesgos de los corpus web (FineWeb, FineWeb-2) sobre los que se preentrenó.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pankajmlai/finbert-esg-multilingual-small
- Perfil del autor: https://huggingface.co/pankajmlai
- Organización Northlight: https://huggingface.co/northlight-ai
- Demo en navegador: https://huggingface.co/spaces/northlight-ai/esg-multilingual-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- FinBERT-ESG original: https://huggingface.co/yiyanghkust/finbert-esg
- Dataset nowzero/ESG-EN: https://huggingface.co/datasets/nowzero/ESG-EN
- Dataset DReggio/esg-spanish-events: https://huggingface.co/datasets/DReggio/esg-spanish-events
- Dataset nmixx-fin/twice_kr_esg_cls: https://huggingface.co/datasets/nmixx-fin/twice_kr_esg_cls
- Modelo comparativo ViBERT-ESG-base: https://huggingface.co/nguyen599/ViBERT-ESG-base
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- DOI: https://doi.org/10.57967/hf/11884
