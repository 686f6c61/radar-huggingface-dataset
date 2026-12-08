# zibaandishi/Qwen4-35B-A3B-Marketing-NVFP4

## Resumen

Qwen4-35B-A3B-Marketing-NVFP4 es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B de Alibaba, especializado en tareas de marketing y desarrollado por Ziba Andishi, cientifico de marketing y estratega de IA. El modelo parte de una arquitectura Mixture-of-Experts (MoE) con aproximadamente 3.000 millones de parametros activos por token, y ha sido entrenado mediante LoRA y SFT sobre un dataset dedicado a cubrir disciplinas como copywriting, estrategia de marca, email marketing, SEO, publicidad de pago, marketing B2B y optimizacion de conversion.

La relevancia de esta ficha radica en que combina tres elementos poco habituales en el ecosistema open source: una especializacion vertical clara (marketing), una arquitectura MoE eficiente en inferencia y una cuantizacion NVFP4 (FP4 de NVIDIA) orientada a GPUs Blackwell y a despliegue con vLLM y SGLang. El repositorio ocupa 46,9 GB y declara 56.823 millones de parametros totales en los pesos safetensors, lo que refleja el tamano completo del modelo base antes de la compresion a 4 bits.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y esta disponible tanto en esta edicion NVFP4 como en una edicion GGUF para entornos de inferencia mas modestos. Su enfoque esta declarado exclusivamente en ingles, lo que condiciona su uso en produccion para audiencias hispanohablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (FP4, via NVIDIA ModelOpt); edicion GGUF disponible por separado |
| Idiomas soportados | Ingles (declarado: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4), GGUF (edicion alternativa) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts que activa aproximadamente 3.000 millones de parametros por token sobre un total de 56.823 millones. Esta relacion de activacion (en torno al 5,3 %) permite un coste computacional por token mucho menor que el de un modelo denso del mismo tamano, lo que facilita el despliegue en infraestructura propia. La edicion de este repositorio aplica cuantizacion NVFP4 mediante NVIDIA ModelOpt, un formato de 4 bits pensado para GPUs Blackwell y para runtimes como vLLM y SGLang.

El ajuste fino se realizo mediante LoRA y SFT sobre un dataset de marketing construido por el autor, que cubre comunicacion persuasiva, mensajeria segmentada por audiencia, consistencia de marca, ideacion creativa, estrategia y planificacion, psicologia del consumidor, desarrollo de contenido multicanal, formatos publicitarios y posicionamiento de producto. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO posteriores al SFT.

## Capacidades

- Generacion de texto especializada en marketing: titulares, copy de ventas, landing pages, propuestas de valor y llamadas a la accion.
- Email marketing: prospeccion en frio, newsletters, secuencias de nurturing y emails de ciclo de vida.
- Publicidad de pago: variaciones creativas y ganchos para Google Ads, Meta Ads y LinkedIn Ads.
- Estrategia de marca: posicionamiento, tono de voz, marcos de mensajeria y narrativas de marca.
- E-commerce: descripciones de producto, copy de categoria, merchandising y campanas promocionales.
- SEO y marketing de busqueda: briefs, intencion de busqueda, esquemas de contenido y metadatos.
- Redes sociales: contenido adaptado por plataforma, pies de foto y calendarios de campana.
- Marketing B2B: habilitacion de ventas, account-based marketing y personalizacion de prospeccion.
- Razonamiento y modo conversacional heredados del modelo base Qwen4.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 lo incorpora habitualmente; verificar antes de usar en produccion.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Generacion de copy publicitario a escala: el modelo produce variaciones de titulares y ganchos para campanas de pago, lo que permite a un equipo de performance marketing iterar creatividades sin depender de APIs propietarias.
- Email marketing automatizado: redaccion de secuencias de prospeccion en frio y nurturing con tono adaptado a cada segmento de audiencia, aprovechando la especializacion en mensajeria segmentada.
- Descripciones de producto en e-commerce: generacion de fichas de producto y copy de categoria coherentes con la voz de marca, adecuado para catalogos con miles de referencias.
- Briefs de SEO y planificacion editorial: produccion de esquemas de contenido, metadatos e intencion de busqueda para equipos de contenido que necesitan escalar la produccion editorial.
- Estrategia de marca y posicionamiento: desarrollo de marcos de mensajeria, narrativas y tono de voz para lanzamientos de producto, usando el modelo como asistente de estrategia supervisado por un estratega humano.
- Marketing B2B y habilitacion de ventas: personalizacion de outreach y materiales de account-based marketing a partir de datos de cuentas objetivo.
- Experimentacion y test A/B: generacion de hipotesis creativas y variantes de mensaje para disenar experimentos de conversion.
- Analisis cualitativo de cliente: sintesis de personas, pain points y customer journeys a partir de entrevistas o resenas, apoyandose en la faceta de marketing science del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 46,9 GB en NVFP4, por lo que se necesita al menos una GPU con 48 GB de VRAM para cargar los pesos completos; con margen para KV cache y overhead, se recomienda 80 GB.
- GPUs recomendadas: NVIDIA Blackwell (B200, GB200) para aprovechar nativamente NVFP4; tambien H100 y A100 de 80 GB mediante kernels compatibles, aunque sin la aceleracion FP4 nativa.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en esta edicion NVFP4 completa; para esos entornos conviene usar la edicion GGUF con cuantizacion adicional.
- Opciones de despliegue: vLLM y SGLang (soportados explicitamente por el formato NVFP4 y mencionados en los tags); la edicion GGUF permite llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Especializacion |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Marketing-NVFP4 | 56.823 M | ~3.000 M | No disponible | Apache 2.0 | Marketing |
| Qwen4-35B-A3B (base) | 56.823 M | ~3.000 M | No disponible | Apache 2.0 | Generalista |
| Edicion GGUF del mismo modelo | 56.823 M | ~3.000 M | No disponible | Apache 2.0 | Marketing (formato GGUF) |

No se dispone de datos de benchmarks ni de modelos directamente comparables de la misma categoria y tamano en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la variante GGUF del mismo ajuste.

## Limitaciones y advertencias

- Idioma: el modelo declara exclusivamente ingles; su rendimiento en castellano no esta garantizado y probablemente sea inferior al de modelos multilingues.
- Especializacion estrecha: el ajuste en marketing puede degradar capacidades generales del modelo base en tareas ajenas al dominio.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar datos de producto, cifras de mercado o afirmaciones de marca; requiere revision humana en materiales publicados.
- Sesgos: el dataset de marketing puede incorporar sesgos comerciales y culturales propios del material de entrenamiento; no se documentan evaluaciones de sesgo.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar las condiciones del modelo base Qwen4.
- Formato NVFP4: requiere hardware Blackwell o runtimes con soporte FP4 para aprovechar sus ventajas; en otras GPUs el rendimiento puede no ser optimo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas, lo que dificulta justificar su eleccion en produccion sin evaluacion propia.
- Fecha de publicacion futura en los metadatos (diciembre de 2026): conviene verificar la vigencia y el soporte del repositorio antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/zibaandishi/Qwen4-35B-A3B-Marketing-NVFP4
- Edicion GGUF: https://huggingface.co/zibaandishi/Qwen4-35B-A3B-Marketing-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/zibaandishi
- Sitio web del autor: https://zibaandishi.com/
- GitHub del autor: https://github.com/zibaandishi
