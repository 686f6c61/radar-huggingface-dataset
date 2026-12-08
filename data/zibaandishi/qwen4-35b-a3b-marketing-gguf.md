# zibaandishi/Qwen4-35B-A3B-Marketing-GGUF

## Resumen

Qwen4-35B-A3B-Marketing es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B de Alibaba, especializado en tareas de marketing, publicidad y comunicacion comercial. Lo desarrolla Ziba Andishi, que se presenta como Marketing Scientist & AI Strategist, y se distribuye en formato GGUF para inferencia local con llama.cpp. El repositorio incluye tambien una edicion NVFP4 publicada por separado.

El modelo parte de una arquitectura de mezcla de expertos (MoE) dispersa con aproximadamente 3.000 millones de parametros activos por token sobre un total declarado de 35.000 millones en el nombre del modelo. El dato real de safetensors del repositorio base asciende a 56.376.690.560 parametros, una discrepancia que conviene tener en cuenta. El ajuste se realizo mediante LoRA y SFT sobre un dataset propio orientado a copywriting, estrategia de marca, email marketing, SEO, ecommerce y growth marketing.

Su relevancia practica radica en la posibilidad de autoalojar un modelo especializado en marketing sin depender de APIs propietarias, con licencia Apache 2.0 y pesos en formato GGUF listos para ejecutarse en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) disperso, base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato de safetensors del repo); el nombre indica 35B |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples en el repo); edicion NVFP4 separada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); NVFP4 en repositorio alternativo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con enrutamiento disperso que activa aproximadamente 3.000 millones de parametros por token. El ajuste se realizo mediante LoRA y SFT (supervised fine-tuning) sobre un dataset propio de marketing que, segun la model card, abarca comunicacion persuasiva, mensajeria segmentada por audiencia, consistencia de marca, ideacion creativa, estrategia y planificacion de marketing, psicologia del consumidor e intencion de compra, desarrollo de contenido multicanal, formatos publicitarios y posicionamiento de producto. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal no es arquitectonica sino de especializacion: el autor plantea el entrenamiento en torno a la relacion entre audiencia, mensaje, canal y resultado de negocio, diferenciando generos como descripcion de producto, email en frio, anuncio en LinkedIn o landing page. La model card no documenta detalles tecnicos adicionales sobre el proceso de entrenamiento.

## Capacidades

- Generacion de texto especializada en copywriting: titulares, textos de venta, landing pages, propuestas de valor y llamadas a la accion.
- Email marketing: prospeccion en frio, newsletters, secuencias de nurturing y emails de ciclo de vida.
- Publicidad de pago: variantes creativas y ganchos para Google Ads, Meta Ads y LinkedIn Ads.
- Estrategia de marca: posicionamiento, tono de voz, marcos de mensajeria y narrativas de marca.
- Ecommerce: descripciones de producto, copy de categoria y campanas promocionales.
- SEO y marketing de busqueda: briefs, intencion de busqueda, esquemas de contenido y metadatos.
- Redes sociales: contenido adaptado por plataforma, pies de foto y calendarios de campana.
- Marketing de contenidos, B2B, relaciones publicas y optimizacion de conversion.
- Razonamiento y modo conversacional (etiquetas think segun los tags del modelo).
- Capacidad declarada de razonamiento y conversacion; tool calling y function calling no documentados de forma explicita.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Generacion de copy publicitario a escala: producir variantes de anuncios para Google, Meta y LinkedIn con distintos ganchos y tonos, aprovechando la especializacion del ajuste para mantener coherencia de marca entre variantes.
- Email marketing automatizado: redactar secuencias de prospeccion en frio y nurturing con segmentacion por audiencia, un caso alineado directamente con el dataset de entrenamiento declarado.
- Descripciones de producto en ecommerce: generar fichas de producto y copy de categoria para catalogos amplios, donde la consistencia de tono y la adaptacion por categoria son criticas.
- Briefs SEO y planificacion de contenido: producir esquemas, intenciones de busqueda y metadatos para equipos editoriales, reduciendo el trabajo inicial de planificacion.
- Estrategia de marca y mensajeria: desarrollar posicionamiento, tono de voz y marcos de mensajeria para lanzamientos de producto, usando el modelo como asistente de estrategia ademas de ejecucion.
- Optimizacion de conversion: generar hipotesis de A/B testing, manejo de objeciones y desarrollo de ofertas para equipos de growth.
- Despliegue autoalojado en agencias: ejecutar el modelo en infraestructura propia con llama.cpp para preservar confidencialidad de datos de clientes y evitar costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 56.376 millones de parametros totales, una cuantizacion Q4 requeriria del orden de 30-35 GB, y Q8 en torno a 60 GB; estas cifras son estimaciones por tamano, no datos del autor.
- GPU recomendadas: no documentadas por el autor. Por tamano, una A100 80 GB o H100 permitirian cuantizaciones altas; una RTX 4090 (24 GB) solo admitiria cuantizaciones muy agresivas o descarga parcial a CPU.
- Cabe en GPU de consumo: probablemente solo con cuantizaciones bajas y offloading parcial; no confirmado.
- Opciones de despliegue: llama.cpp (formato nativo del repo), y por extension cualquier frontend compatible como Ollama; vLLM y TGI requeririan conversion desde GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Marketing (este) | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | GGUF, NVFP4 | Fine-tune de marketing |
| Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors | Modelo generalista de origen |
| Alternativas especializadas en marketing | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Sesgos: un ajuste especializado en persuasion y marketing puede reproducir sesgos comerciales, estereotipos de audiencia y tecnicas persuasivas agresivas; no se documentan evaluaciones de sesgo.
- Alucinacion: no se publican evaluaciones de fidelidad; en tareas de estrategia o datos de mercado, el modelo puede generar afirmaciones no verificadas.
- Discrepancia de parametros: el nombre indica 35B pero safetensors registra 56,4B; conviene verificar el tamano real antes de dimensionar infraestructura.
- Contexto: la longitud de ventana no esta documentada, lo que dificulta planificar casos con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el cumplimiento de normativas publicitarias y de proteccion de datos recae en el usuario.
- Produccion: al ser un fine-tune comunitario con 3.050 descargas y 0 likes, la validacion en produccion debe ser propia; no hay benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/zibaandishi/Qwen4-35B-A3B-Marketing-GGUF
- Edicion NVFP4: https://huggingface.co/zibaandishi/Qwen4-35B-A3B-Marketing-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/zibaandishi
- Web del autor: https://zibaandishi.com/
- GitHub del autor: https://github.com/zibaandishi
- Papers referenciados en los tags (arXiv): 2306.12719, 2309.12030, 2408.05906, 2402.13667, 2502.16810, 2406.17753, 2512.03373, 2310.18357, 2508.20024, 2412.19363, 2405.09673, 2312.03732, 2401.13586, 2310.05914, 2305.11206
