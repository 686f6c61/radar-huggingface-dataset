# xnx3/translate100

## Resumen

Translate100 es un modelo de traducción automática neuronal seq2seq basado en la arquitectura Transformer, desarrollado por el usuario xnx3 y publicado en Hugging Face en julio de 2025. Se obtiene mediante destilación (a partir de small100) y procesamiento del modelo m2m100 de 1.2B parámetros de Facebook, y está específicamente adaptado para su uso con la librería translate.js como aplicación de despliegue en un clic.

Su característica principal no es la calidad de traducción —el propio autor la califica como "media"— sino su capacidad de ejecutarse en entornos de muy bajos recursos, como servidores cloud de 1 núcleo y 2 GB de RAM, manteniendo soporte para un centenar de idiomas. Incorpora optimizaciones como cuantización int8 en CPU, precisión mixta FP16/FP32 en GPU y desactivación del cálculo de gradientes para reducir el consumo de memoria.

El modelo se distribuye con licencia MIT y expone una API HTTP estándar con endpoints `/language.json` y `/translate.json`, lo que facilita su integración en pipelines de traducción sin configuración adicional. El autor recomienda en la propia model card migrar a su versión más reciente, glmmt-1.8B (diciembre de 2026), por lo que translate100 debe considerarse un modelo heredado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (m2m_100) |
| Parametros totales | 1.2B (modelo base facebook/m2m100_1.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (capa Linear en CPU), FP16/FP32 (precisión mixta en GPU) |
| Idiomas soportados | 100 idiomas (tags de la model card: en, zh) |
| Licencia | MIT |
| Formato de pesos | PyTorch (transformers); tamano del repo 9.5 GB |

## Arquitectura y entrenamiento

Translate100 emplea una arquitectura seq2seq basada en Transformer, heredada de facebook/m2m100_1.2B. El modelo se obtiene por destilación desde small100 y procesamiento posterior del m2m100 de 1.2B parámetros. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Las innovaciones técnicas destacadas son de optimización de inferencia más que de arquitectura: cuantización int8 de las capas Linear en CPUs con instrucciones de cuantización, precisión mixta dinámica FP16/FP32 cuando se detecta GPU, desactivación del cálculo de gradientes y del motor de diferenciación automática, y estrategias de conmutación automática entre entornos CPU y GPU. El modelo no requiere especificar el idioma de origen, ya que reconoce automáticamente el texto de entrada, y soporta múltiples idiomas dentro de una misma frase.

## Capacidades

- Traducción de texto entre 100 idiomas, con detección automática del idioma de origen.
- Soporte de múltiples idiomas en una misma frase.
- Generación de texto orientada a traducción (pipeline `translation`, tarea `text2text-generation`).
- API HTTP estándar con endpoints `/language.json` (listado de idiomas) y `/translate.json` (traducción), además de página raíz para health check.
- Procesamiento por lotes: el campo `text` acepta tanto una cadena como un array de cadenas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción en servidores de muy bajos recursos: el modelo puede desplegarse en un VPS de 1 núcleo y 2 GB de RAM con una velocidad superior a 1 token/s, lo que permite ofrecer traducción multilingüe en infraestructura mínima.
- Localización de sitios web con translate.js: al estar adaptado específicamente a esa librería, permite traducción en cliente/servidor de contenido web a cientos de idiomas sin configuración adicional.
- Traducción por lotes en pipelines de datos: el endpoint `/translate.json` acepta arrays de textos, lo que facilita traducir grandes volúmenes de cadenas (por ejemplo, catálogos de producto o metadatos) en una sola petición.
- Servicio de traducción interno en entornos air-gapped: el despliegue privado en Linux (con paquete precompilado de CPython y dependencias locales) permite operar sin conexión a servicios externos.
- Traducción en tiempo real de mensajes de chat o soporte: con latencias de decenas de milisegundos por petición (37 ms para 4 tokens en el ejemplo de la API), es viable en conversaciones multi-turno.
- Enriquecimiento multilingüe de datasets: para investigadores que necesitan normalizar o traducir corpus entre inglés y chino u otros idiomas sin depender de APIs comerciales.
- Prototipado rápido de aplicaciones de traducción: el despliegue en un clic y la API estándar permiten integrar traducción en prototipos sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, BLEU, etc.) en la información disponible. La model card incluye únicamente pruebas de rendimiento de inferencia:

| Entorno | Aceleracion | Memoria | Velocidad |
|---|---|---|---|
| Intel i7 7700k (CPU) | activada | 2250 MB | 43 token/s |
| Intel i7 7700k (CPU) | desactivada | 970 MB | 12 token/s |
| NVIDIA 1050 Ti (GPU) | activada | 700 MB | 83 token/s |
| NVIDIA 1050 Ti (GPU) | desactivada | 700 MB | 55 token/s |

Requisito mínimo declarado: servidor cloud de 1 núcleo y 2 GB de memoria, con velocidad superior a 1 token/s.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 700 MB en GPU (NVIDIA 1050 Ti, según la model card).
- RAM en CPU: entre 970 MB (sin aceleración) y 2250 MB (con aceleración int8).
- GPU recomendadas: el modelo cabe en GPU consumer muy modestas como la NVIDIA 1050 Ti; no se documentan requisitos para A100, H100 ni RTX 4090 porque el modelo no las necesita.
- Cabe en GPU consumer: sí, en tarjetas de gama baja con 700 MB de VRAM.
- Opciones de despliegue: paquete precompilado de CPython 3.10.18 con Flask, flask-cors, transformers y sentencepiece para despliegue privado en Linux (probado en CentOS 7.4); la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 43 token/s en i7 7700k con aceleración, 12 token/s sin ella; 83 token/s en 1050 Ti con aceleración, 55 token/s sin ella; ejemplo de API con 37 ms para 4 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xnx3/translate100 | 1.2B | no disponible | 100 | MIT | Hugging Face, API HTTP propia |
| facebook/m2m100_1.2B (base) | 1.2B | no disponible | 100 | MIT | Hugging Face |
| xnx3/glmmt-1.8B (sucesor recomendado) | 1.8B | no disponible | no disponible | no disponible | Hugging Face |

La información disponible no incluye datos de rendimiento comparativo (BLEU u otras métricas) frente a estos modelos. El propio autor indica que translate100 está "bastante desactualizado" y recomienda glmmt-1.8B, publicado en diciembre de 2026.

## Limitaciones y advertencias

- Calidad de traducción media, según reconoce el propio autor en la model card.
- Modelo desactualizado: el autor recomienda usar glmmt-1.8B en su lugar.
- No se documentan sesgos conocidos ni evaluación de riesgos de alucinación en la información disponible.
- La longitud de contexto no está especificada, lo que limita el diseño de entradas largas.
- Aunque declara soporte para 100 idiomas, los tags de la model card solo listan en y zh; la cobertura real por idioma no está verificada.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero conviene revisar las condiciones del modelo base facebook/m2m100_1.2B.
- En producción, el despliegue documentado se basa en Flask y un paquete precompilado de Python; no hay soporte documentado para servidores de inferencia de alto rendimiento como vLLM o TGI.
- El tamaño del repositorio (9.5 GB) es considerable para un modelo de 1.2B, probablemente por incluir múltiples artefactos; verificar qué ficheros son necesarios antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/xnx3/translate100
- Modelo base: https://huggingface.co/facebook/m2m100_1.2B
- Sucesor recomendado: https://huggingface.co/xnx3/glmmt
- Librería translate.js: https://gitee.com/mail_osc/translate
