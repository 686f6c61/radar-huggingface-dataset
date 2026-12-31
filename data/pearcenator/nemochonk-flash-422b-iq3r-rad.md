# Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD

## Resumen

NemoChonk-Flash-422B-IQ3R-RAD es una cuantización IQ3R en formato Radiance de NemoChonk-Flash-422B-A24B-Preview, un modelo multimodal de tipo imagen-texto-a-texto desarrollado originalmente por Mistral AI y redistribuido por el usuario Pearcenator. La arquitectura es un transformer Mixture-of-Experts con 422.000 millones de parámetros totales y 24.000 millones de parámetros activos por token, lo que le permite mantener una huella de cómputo cercana a un modelo de 24B pese a su escala.

El problema que resuelve esta ficha concreta es el despliegue en VRAM limitada: el contenedor original sin cuantizar es inviable en hardware de consumo o en nodos multi-GPU de gama media, y esta variante lo comprime a un formato IQ3R de aproximadamente 176 GiB. No obstante, el repositorio está marcado como **deprecated y redirect**: el autor lo ha retirado en favor de una versión podada y cuantizada en GPTQ, `Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD` (165,60 GiB), y de una v2 posterior de 3,60 bpw y 173,56 GB.

Para cualquier evaluación nueva, este repositorio debe considerarse histórico: conserva el interés como referencia de técnica de cuantización y de configuraciones de servicio TP4/TP2, pero no es la ruta recomendada de descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal imagen-texto-a-texto |
| Parametros totales | 422B |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona prefill de 64K y configuraciones de streaming a 1M en el repositorio sucesor) |
| Tipos de cuantizacion | IQ3R (Radiance), aproximadamente 3 bits por peso; el repositorio sucesor usa IQ3R GPTQ a 3,60 bpw |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license_name: mistral-5-ecosystem-open-weight-license, license: other) |
| Formato de pesos | Radiance (`.rad`), contenedor `nemochonk-flash-422b-iq3r-s.rad` |

Datos adicionales del repositorio: tamaño del repo 378,5 GB, librería `radiance`, 1.599 descargas, 9 likes, creado el 2026-12-19 y actualizado el 2026-12-29. Modelo base: `mistralai/NemoChonk-Flash-422B-A24B-Preview`.

## Arquitectura y entrenamiento

La información disponible identifica el modelo base como `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un Mixture-of-Experts con 422B de parámetros totales y 24B activos, orientado a la tarea `image-text-to-text`, es decir, con capacidad de procesar imágenes junto a texto y generar texto como salida. El repositorio redistribuye esos pesos en un contenedor Radiance cuantizado con el esquema IQ3R.

No se han publicado en la información proporcionada detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones concretas de atención o decodificación especulativa. La model card sí menciona, para el repositorio sucesor, la existencia de un fichero de vocabulario de borrador (`nemochonk-draft-vocab.txt`) y de una plantilla de chat (`mistrallarge5.jinja`), lo que sugiere soporte de decodificación especulativa y un formato de prompt tipo Mistral Large, aunque no se detalla su funcionamiento en esta ficha.

La contribución técnica específica de este repositorio es la cuantización IQ3R de aproximadamente 3 bits por peso aplicada a un MoE multimodal de 422B, que reduce el contenedor a unos 176 GiB. El repositorio sucesor reporta métricas de fidelidad de la cuantización —0,011417 de KLD nativo exacto y 96,56 % de Top-1 en la v2 de 3,60 bpw, con un 14,7 % menos de KLD y 4,5 GB menos de tamaño que la variante anterior—, datos que corresponden a esa versión posterior y no a este contenedor retirado.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`): descripción de imágenes, respuesta a preguntas visuales y razonamiento sobre contenido visual combinado con instrucciones textuales.
- Razonamiento y generación de texto de propósito general, heredados del modelo base Mistral de 422B-A24B.
- Procesamiento de contexto largo en despliegue: la model card del repositorio sucesor reporta prefill en frío de 64K y configuraciones de streaming a 1M.
- Servicio en paralelismo de tensor: se distribuyen configuraciones TP4 y TP2 junto con el repositorio sucesor.
- Ejecución en el runtime Radiance (librería `radiance`), con soporte declarado de ABI 53 y TP4-Lab en el repositorio sucesor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling y de agentes multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Análisis documental con imágenes: el modelo puede recibir capturas de facturas, formularios o informes escaneados y devolver texto estructurado; la ventana de contexto reportada en el repositorio sucesor (64K de prefill, streaming a 1M) permite procesar documentos extensos junto con sus figuras.
- Atención al cliente multimodal: conversaciones multi-turno en las que el usuario adjunta fotos de producto o de errores de aplicación; los 24B de parámetros activos hacen viable el coste por token frente a un modelo denso de 422B.
- Descripción y etiquetado de imágenes a escala: generación automática de metadatos y alt-text para catálogos o repositorios de imágenes, desplegando el modelo con TP4 en cuatro GPU de 32 GB.
- Evaluación de calidad de cuantización: uso del contenedor como referencia para medir KLD y Top-1 frente a los pesos originales de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, replicando la metodología que el autor reporta para v2.
- Investigación en MoE multimodal: estudio del comportamiento de la activación de expertos (24B/422B) en tareas visión-lenguaje sobre un checkpoint cuantizado de baja precisión.
- Inferencia distribuida de referencia: uso de las configuraciones TP4 y TP2 incluidas para validar pipelines de servicio con Radiance antes de migrar a la versión GPTQ recomendada.
- Reproducción de entornos legados: mantener un pin histórico del formato `.rad` unpruned cuando se necesita exactamente el contenedor de 176,27 GiB descrito en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este repositorio. La model card únicamente aporta cifras de rendimiento del repositorio sucesor `NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD`, medido en 4x R9700 con Radiance v2.13.0, TP4-Lab, ABI 53, 210 W y `tp-wire: exact` (BetterBench 26.12.2.2):

| Metrica | Valor (repositorio sucesor, no este) |
|---|---|
| Decode ponderado | 162,0 tok/s |
| Decode a concurrencia c=8 | 371,6 tok/s |
| Prefill en frío 64K | 4.668,4 tok/s |
| KLD nativo exacto (v2, 3,60 bpw) | 0,011417 |
| Top-1 (v2, 3,60 bpw) | 96,56 % |
| Tamano del contenedor sucesor | 165,60 GiB |

| Metrica | Este repositorio | Repositorio sucesor v2 |
|---|---|---|
| Tamano | 176,27 GiB (segun model card) | 173,56 GB (3,60 bpw) |
| KLD nativo | No disponible | 0,011417 (14,7 % menor) |
| Top-1 | No disponible | 96,56 % |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 176,27 GiB de pesos en GPU para el contenedor IQ3R sin podar (mas overhead de KV cache y activaciones). No es ejecutable en una sola GPU de 80 GB.
- GPU recomendadas: cuatro GPU de 32 GB (perfil TP4, por ejemplo R9700 de 32 GB) segun las mediciones del autor en el repositorio sucesor; también contempla TP2 en el repositorio sucesor.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) de forma unitaria; requiere agregación multi-GPU de al menos cuatro tarjetas de 32 GB.
- Opciones de despliegue: runtime Radiance (librería `radiance`, ABI 53) con TP4-Lab y configuración de 1M-streaming. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles para este repositorio. Como referencia, el repositorio sucesor en 4x R9700 reporta 162,0 tok/s de decode ponderado, 371,6 tok/s a c=8 y 4.668,4 tok/s de prefill en frío de 64K.
- Alternativa de menor huella: la model card enlaza `Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD` (54,93 GiB, 100 % residente en VRAM en 4x 32 GB) para el modelo Mistral 5 Nano 95B-A7B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-IQ3R-RAD (este) | 422B totales, 24B activos | No disponible | Radiance IQ3R, ~176,27 GiB | Mistral 5 Ecosystem Open Weight | Deprecado; contenedor retirado |
| NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD | 422B totales, 24B activos | 64K prefill; 1M streaming | Radiance IQ3R GPTQ, 165,60 GiB | Mistral 5 Ecosystem Open Weight | Activo, recomendado |
| NemoChonk-Flash-422B-Pruned-IQ3R-4R-3.60bpw-Radiance | 422B totales, 24B activos | No disponible | Radiance 3,60 bpw, 173,56 GB | Mistral 5 Ecosystem Open Weight | Activo (v2) |
| NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD | Modelo Mistral 5 Nano 95B-A7B | No disponible | Radiance IQ8R, 54,93 GiB | Mistral 5 Ecosystem Open Weight | Activo |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales, 24B activos | No disponible | Pesos sin cuantizar del autor original | Mistral 5 Ecosystem Open Weight | Modelo base |

No hay disponibles datos comparativos de benchmark entre estas variantes en la información proporcionada, salvo las métricas de KLD y Top-1 de la v2 ya recogidas.

## Limitaciones y advertencias

- Repositorio deprecado: la model card indica explícitamente que está superseded y que el contenedor unpruned de 176,27 GiB ha sido eliminado para evitar almacenamiento duplicado. Es previsible que la descarga no esté disponible o quede huérfana.
- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license` con `license: other`. No es una licencia permisiva tipo Apache 2.0; el uso comercial está sujeto a los términos del fichero LICENSE.md y a las políticas de la licencia de ecosistema de Mistral. Debe revisarse antes de cualquier despliegue en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual para este contenedor; la cuantización IQ3R a ~3 bits introduce degradación adicional frente a los pesos originales.
- Idiomas soportados: no disponibles; no puede asumirse cobertura multilingüe verificada.
- Longitud de contexto: no disponible para este contenedor; las cifras de 64K de prefill y 1M de streaming proceden del repositorio sucesor y no deben extrapolarse sin validación.
- Requisitos de memoria: 176,27 GiB de pesos implican hardware multi-GPU especializado; el despliegue en una sola tarjeta no es viable.
- Ecosistema de inferencia: el formato `.rad` depende del runtime Radiance; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Datos de rendimiento no verificados en este repositorio: las cifras de 162,0 tok/s y 4.668,4 tok/s corresponden al repositorio sucesor en 4x R9700, no a este checkpoint.
- Sesgos: no hay información sobre sesgos evaluados ni sobre la composición del dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio sucesor (IQ3R GPTQ podado, recomendado): https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Repositorio v2 (3,60 bpw): https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-4R-3.60bpw-Radiance
- Variante Nano 95B-A7B: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD
- Licencia (referenciada en la model card como `LICENSE.md` del repositorio sucesor): https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD/blob/main/LICENSE.md
