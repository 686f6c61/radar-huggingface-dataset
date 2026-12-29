# xiaozhang79/CamVLM-8B

## Resumen

CamVLM-8B es un modelo de vision-lenguaje orientado a video-text-to-text, es decir, recibe secuencias de video (tipicamente grabaciones de camaras de vigilancia) junto con instrucciones textuales y devuelve texto: descripciones, respuestas a preguntas o etiquetas de anomalia. Lo publica el usuario xiaozhang79 en Hugging Face y se distribuye como un fine-tuning del modelo base Qwen/Qwen3-VL-8B-Instruct.

El modelo resuelve el problema del analisis automatizado de video CCTV: deteccion y descripcion de anomalias, seguimiento de objetos y generacion de informes textuales sobre eventos en grabaciones. Para ello se ha entrenado sobre dos conjuntos de datos publicados por el mismo autor, CCTV-Anomaly y CamTrack-53K, y viene acompanado de un articulo referenciado (arXiv:2609.06475).

Es relevante porque aplica un VLM de ~8.800 millones de parametros, con arquitectura Qwen3-VL y pesos en safetensors, a un dominio de vigilancia donde los modelos generalistas suelen fallar. Su licencia Apache 2.0 facilita el uso comercial, aunque el acceso al repositorio esta restringido (gated) y exige aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-lenguaje, transformer; tipo qwen3_vl) |
| Parametros totales | 8.767.123.696 (~8,8 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 17,5 GB) |

## Arquitectura y entrenamiento

CamVLM-8B se construye sobre Qwen/Qwen3-VL-8B-Instruct, un modelo de vision-lenguaje de la familia Qwen3-VL con pipeline video-text-to-text. La arquitectura es de tipo transformer multimodal (etiqueta qwen3_vl en el Hub), con codificador visual y decodificador de lenguaje, y capacidad de procesar multiples fotogramas de video junto con texto. El modelo tiene 8.767.123.696 parametros y se distribuye en safetensors.

El entrenamiento reportado es un fine-tuning del modelo base Instruct sobre dos datasets del propio autor: xiaozhang79/CCTV-Anomaly y xiaozhang79/CamTrack-53K, orientados a anomalias en CCTV y a seguimiento de objetos en video. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion exacta del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas; el articulo asociado es arXiv:2609.06475. Tampoco se detalla si se aplico congelado de capas o entrenamiento completo.

## Capacidades

- Generacion de texto a partir de video (video-text-to-text): descripcion de escenas, resumen de eventos y respuesta a preguntas sobre grabaciones.
- Analisis de video de vigilancia (CCTV) con deteccion y descripcion de anomalias, segun los datasets de entrenamiento (CCTV-Anomaly).
- Seguimiento de objetos en video, segun el dataset CamTrack-53K.
- Razonamiento multimodal heredado del modelo base Qwen3-VL-8B-Instruct.
- Capacidades de instruccion conversacional (fine-tuning sobre un modelo Instruct).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidad de vision en imagenes individuales: probable por herencia del base Qwen3-VL, pero no confirmada en la informacion disponible.

## Casos de uso

- Deteccion de anomalias en CCTV: el modelo analiza secuencias de camaras de vigilancia y describe eventos inusuales (merodeo, caidas, aglomeraciones), aprovechando el fine-tuning sobre CCTV-Anomaly.
- Generacion de informes de incidentes: a partir de un clip, producir un texto estructurado con lo ocurrido, el tipo de anomalia y el intervalo temporal, reduciendo el trabajo manual de operadores.
- Busqueda semantica sobre grabaciones: indexar videos mediante descripciones generadas por el modelo y permitir consultas en lenguaje natural ("personas cruzando la valla a las 23:00").
- Seguimiento y descripcion de objetos: uso en analitica de trafico, conteo de personas o vehiculos y resumen de trayectorias, apoyado en el entrenamiento con CamTrack-53K.
- Auditoria de seguridad en instalaciones: revision automatizada de turnos completos mediante clips muestreados para priorizar la revision humana.
- Control de acceso y verificacion de eventos: el modelo responde preguntas concretas sobre un clip ("cuantas personas entran por la puerta") para sistemas de registro.
- Prototipado de asistentes de video para desarrollo: al ser un VLM de ~8,8B con licencia Apache 2.0, sirve para construir demos y pipelines de video-text-to-text en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~8,8B parametros en safetensors (pesos de ~17,5 GB en el repo), la carga en FP16/BF16 requiere aproximadamente 18-20 GB de VRAM, mas memoria adicional para los fotogramas de video y la cache KV.
- Cuantizacion: en 8 bits se estima en torno a 10-12 GB y en 4 bits en torno a 6-8 GB, aunque no se ofrecen pesos cuantizados en el repositorio; habria que generarlos.
- GPU recomendadas: para BF16 completa, A100 40/80 GB, H100 o L40S; en consumer, RTX 4090 (24 GB) permite FP16 ajustado o cuantizacion de 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16 con margen limitado, y en GPUs de 12-16 GB solo con cuantizacion de 4-8 bits.
- Opciones de despliegue: no se documentan en la informacion disponible; por el formato safetensors y la etiqueta qwen3_vl, los candidatos habituales serian vLLM, TGI o transformers, y llama.cpp/Ollama solo si se generan conversiones GGUF. No confirmado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CamVLM-8B | 8,77B | no disponible | sin benchmarks publicados | Apache 2.0 | gated en HF |
| Qwen/Qwen3-VL-8B-Instruct (base) | ~8B | no disponible en la informacion | no disponible | no disponible en la informacion | publico en HF |
| Otros VLM de ~8B para video (p. ej. Qwen2.5-VL-7B, LLaVA-Video-7B) | ~7-8B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | publicos en HF |

La comparativa cuantitativa con alternativas no puede completarse: los datos de la informacion disponible solo cubren CamVLM-8B y su modelo base; el resto de cifras queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre datasets de CCTV, puede heredar sesgos de esos datos (condiciones de iluminacion, tipos de camara, geografias concretas).
- Riesgo de alucinacion: como todo VLM, puede describir eventos inexistentes o inventar detalles de la escena; no debe usarse como unica fuente en decisiones de seguridad critica.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que dificulta planificar el numero de fotogramas o la duracion de video por inferencia.
- Idiomas: no se especifican los idiomas soportados; el rendimiento fuera del idioma de entrenamiento es incierto.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Produccion: no hay benchmarks publicados, ni pesos cuantizados, ni documentacion de despliegue; antes de usar en produccion conviene evaluar sobre datos propios del dominio.
- El modelo tiene un volumen muy bajo de adopcion en el Hub (45 descargas, 2 likes en el momento de la consulta) y una fecha de creacion reciente (30 de septiembre de 2026), por lo que el soporte y la validacion de la comunidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/xiaozhang79/CamVLM-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset CCTV-Anomaly: https://huggingface.co/datasets/xiaozhang79/CCTV-Anomaly
- Dataset CamTrack-53K: https://huggingface.co/datasets/xiaozhang79/CamTrack-53K
- Articulo: https://arxiv.org/abs/2609.06475
