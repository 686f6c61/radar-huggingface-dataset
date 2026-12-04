# Priya0000000/hoho

## Resumen

Climate Stance AI es un modelo de clasificación de secuencias basado en IndicBERT v2, publicado por el usuario Priya0000000 en Hugging Face bajo el identificador `Priya0000000/hoho`. El modelo está diseñado para la detección de postura climática (climate stance detection) en comentarios de redes sociales en hindi y bengalí, clasificando cada texto en una de tres categorías: a favor, en contra o etiqueta en blanco/ausente. Se trata de un fine-tuning de un encoder BERT multilingüe adaptado al dominio del discurso climático en lenguas indias.

El modelo cuenta con 278.043.651 parámetros totales, lo que es coherente con la arquitectura IndicBERT v2 (variante de ALBERT con compartición de parámetros entre capas). El repositorio ocupa 1,1 GB e incluye pesos en formato safetensors, así como tokenizador y configuración. El pipeline declarado en Hugging Face no está especificado y la licencia no aparece indicada en la información disponible.

La relevancia del modelo radica en su enfoque sobre un nicho poco cubierto: el análisis de opinión climática en lenguas indias de bajos recursos, con una aplicación web empaquetada en Docker y una API FastAPI para inferencia. No obstante, el dataset de entrenamiento es de pequeño tamaño (1.002 muestras, generadas por IA) y no se han publicado métricas de rendimiento, lo que limita su uso en producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT para clasificación de secuencias (fine-tuning de IndicBERT v2) |
| Parametros totales | 278.043.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi y bengalí |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en IndicBERT v2, un encoder de la familia BERT (en concreto, una variante con compartición de parámetros tipo ALBERT) preentrenado por AI4Bharat sobre corpus multilingües indios. Sobre esa base se aplica una cabeza de clasificación de secuencias (BERT Sequence Classification) con tres etiquetas de salida: Against (en contra), Favour (a favor) y blank/missing (en blanco o ausente). El framework utilizado es PyTorch con Hugging Face Transformers.

El entrenamiento se realizó sobre un dataset multilingüe generado por IA con 1.002 muestras totales: 501 en hindi y 501 en bengalí, divididas en 702 para entrenamiento, 150 para validación y 150 para test. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del corpus, ni si se aplicaron técnicas de RLHF, DPO o aumento de datos. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto en tres clases de postura climática: a favor, en contra y etiqueta en blanco/ausente.
- Procesamiento de comentarios de redes sociales en hindi y bengalí.
- Exposición de una API REST mediante FastAPI con endpoint `POST /predict` que devuelve la postura predicha y la puntuación de confianza.
- Aplicación web empaquetada en Docker (puerto 7860) para inferencia interactiva.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de visión, audio ni generación de texto libre.

## Casos de uso

- Monitorización de opinión pública climática en redes sociales indias: el modelo permite clasificar grandes volúmenes de comentarios en hindi y bengalí para cuantificar la proporción de posturas a favor y en contra de políticas climáticas.
- Análisis de campañas de comunicación ambiental: las organizaciones pueden evaluar la reacción del público a mensajes sobre cambio climático segmentando por idioma y postura.
- Investigación en ciencias sociales y lingüística computacional: el modelo sirve como herramienta de anotación asistida para estudios sobre discurso climático en lenguas de bajos recursos.
- Moderación de contenidos y detección de escepticismo climático: integrado en pipelines de moderación para identificar comentarios contrarios al consenso científico en plataformas regionales.
- Enriquecimiento de dashboards de inteligencia de medios: la API FastAPI permite alimentar paneles de analítica con etiquetas de postura en tiempo casi real.
- Prototipado rápido de clasificadores temáticos: al ser un fine-tuning ligero sobre IndicBERT v2, puede servir como plantilla para adaptar la detección de postura a otros dominios (energía, biodiversidad) con datasets pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo BERT de ~278 M de parámetros en fp32 ocupa aproximadamente 1,1 GB de pesos; en fp16, unos 0,55 GB. La VRAM total necesaria para inferencia con batch pequeño se estima en 2-4 GB, aunque este dato no está confirmado en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como NVIDIA T4, RTX 3050, RTX 3060 o superiores; para despliegues de alto throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas con 4 GB o más de VRAM.
- Opciones de despliegue: FastAPI + Uvicorn (según la model card), Hugging Face Transformers, Docker; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (este último podría no aplicar por ser un modelo encoder).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Climate Stance AI (este modelo) | 278 M | no disponible | hindi, bengalí | no disponible | Hugging Face |
| IndicBERT v2 (base) | ~278 M | no disponible | multilingüe indio | no disponible | Hugging Face (ai4bharat) |
| MuRIL (Google) | ~236 M | 512 tokens | multilingüe indio | Apache 2.0 | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 tokens | 100 idiomas | MIT | Hugging Face |

La comparativa se limita a encoders multilingües de tamaño similar; no se dispone de datos de rendimiento del modelo frente a estas alternativas para la tarea específica de detección de postura climática.

## Limitaciones y advertencias

- El dataset de entrenamiento es muy pequeño (1.002 muestras) y generado por IA, lo que puede introducir sesgos de síntesis y limitar la generalización a comentarios reales.
- No se han publicado métricas de evaluación (accuracy, F1, etc.), por lo que se desconoce su rendimiento real.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido.
- El modelo solo cubre hindi y bengalí; no se documenta soporte para otras lenguas indias ni para inglés.
- Riesgo de alucinación y de clasificaciones erróneas en textos ambiguos, irónicos o con etiquetas en blanco.
- No se documenta la longitud máxima de contexto, lo que puede provocar truncamiento en comentarios largos.
- El repositorio tiene 0 descargas y 0 likes, sin validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-04) es futura respecto a la fecha actual, lo que sugiere un posible error en los metadatos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Priya0000000/hoho)
- [IndicBERT v2 (modelo base)](https://huggingface.co/ai4bharat/IndicBERTv2-MLM-only)
- [Documentación de Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Repositorio GitHub del proyecto](https://github.com/anjali77-ui/indic-climate-stance)
