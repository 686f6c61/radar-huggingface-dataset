# neutronai-code/Quark-1.5B-v0.3

## Resumen

Quark-1.5B-v0.3 es un modelo de generacion de texto de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) desarrollado por el usuario neutronai-code y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tuning) del modelo neutronai-code/Quark-1.5B-v0.3-sft, que a su vez se basa en la arquitectura Qwen2, segun indican las etiquetas del repositorio. El modelo esta pensado exclusivamente para ingles y su pipeline declarado es text-generation.

La relevancia de este lanzamiento es limitada dentro del ecosistema: se trata de un modelo pequeno, con muy poca traccion (85 descargas y 0 likes en el momento de la consulta) y una model card minima que no documenta datos de entrenamiento, composicion del dataset ni resultados de evaluacion. No obstante, su tamano compacto y su licencia permisiva lo hacen potencialmente util para experimentacion local, prototipado rapido y despliegue en hardware de consumo.

El modelo fue entrenado con Unsloth y la libreria TRL de Hugging Face, segun declara el autor, lo que sugiere un flujo de ajuste fino eficiente en memoria. No se dispone de informacion publica sobre la longitud de contexto nativa, los idiomas efectivamente soportados mas alla del ingles declarado, ni las capacidades especificas adquiridas durante el ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen2 (segun etiquetas del repositorio) |
| Parametros totales | 1.543.714.304 (dato real de safetensors) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas o cabezas de atencion en la informacion proporcionada; los datos de parametros reales (1.543.714.304) son coherentes con un modelo de la familia de 1,5B parametros.

El proceso de entrenamiento consistio en un ajuste fino supervisado (SFT) sobre el modelo neutronai-code/Quark-1.5B-v0.3-sft, realizado con Unsloth y TRL, segun declara el autor. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras optimizaciones posteriores al SFT. Tampoco se documentan innovaciones tecnicas destacables (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y respuesta a instrucciones, derivado del ajuste fino SFT.
- Generacion de codigo y matematicas: capacidad no documentada explicitamente; previsiblemente limitada por el tamano del modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en GPU de consumo y permite iterar sobre prompts y flujos conversacionales sin coste de API, adecuado para validar ideas antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos limitados: su tamano de 1,5B parametros permite ejecucion en portatiles con GPU modesta o incluso en CPU con cuantizacion, util para demos offline.
- Filtrado y clasificacion de texto: puede emplearse para tareas de etiquetado simple, resumenes cortos o reescritura de parrafos en ingles dentro de pipelines de preprocesamiento.
- Educacion y experimentacion academica: sirve como caso de estudio de ajuste fino con Unsloth/TRL para investigadores que quieran reproducir el flujo de entrenamiento.
- Generacion de contenido auxiliar en ingles: borradores de correos, descripciones de productos o textos de relleno donde no se requiera alta fidelidad factual.
- Base para nuevos ajustes finos: al estar bajo Apache 2.0 y en safetensors, puede reutilizarse como punto de partida para tareas especificas (clasificacion, extraccion de entidades) mediante LoRA o QLoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos (1,543B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6 GB para pesos; en 4 bits, aproximadamente 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 2070); A100/H100 no son necesarias pero funcionarian con alto throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPU modernas de gama media con cuantizacion o incluso en FP16 en modelos con 8 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta presente), llama.cpp/Ollama mediante conversion a GGUF, y vLLM para servir en produccion.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,5B, se espera un throughput alto en GPU modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Quark-1.5B-v0.3 | 1,54B | no disponible | Apache 2.0 | en | Hugging Face (85 descargas) |
| Qwen2-1.5B | 1,54B | 32.768 tokens (segun documentacion publica de Qwen2) | Apache 2.0 | multilingue | Hugging Face (ampliamente usado) |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | en | Hugging Face (muy popular) |
| SmolLM2-1.7B | 1,7B | 8.192 tokens | Apache 2.0 | en | Hugging Face |

Nota: los datos de contexto y rendimiento de los modelos comparables provienen de documentacion publica general; no se dispone de benchmarks del modelo Quark para comparar rendimiento de forma directa. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan datos de entrenamiento, evaluaciones ni limitaciones conocidas, lo que dificulta evaluar su calidad y sesgos.
- Riesgo de alucinacion elevado: al ser un modelo de 1,5B con ajuste fino no documentado, es previsible que genere informacion falsa con confianza, especialmente en tareas factuales.
- Sesgos desconocidos: no se ha publicado ninguna evaluacion de sesgos; el dataset de ajuste fino es opaco.
- Limitacion idiomatica: solo declara ingles; su rendimiento en castellano u otros idiomas es probablemente deficiente.
- Contexto no documentado: se desconoce la ventana de contexto nativa, lo que impide planificar su uso en tareas de contexto largo.
- Traccion minima: 85 descargas y 0 likes sugieren poca validacion por parte de la comunidad; no hay evidencia de uso en produccion.
- Licencia permisiva: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin soporte de tool calling ni agentes documentado: no debe asumirse su uso en pipelines que requieran function calling sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/neutronai-code/Quark-1.5B-v0.3
- Modelo base (SFT): https://huggingface.co/neutronai-code/Quark-1.5B-v0.3-sft
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
