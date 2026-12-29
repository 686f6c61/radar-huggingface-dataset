# vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40-LoRA

## Resumen

LLaDA-8B-Instruct-LLMSurgeon-40-LoRA es un adaptador LoRA experimental publicado por el usuario vanshnawander sobre el checkpoint podado `vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40`, a su vez derivado de LLaDA-8B-Instruct (un modelo de difusion para generacion de texto de 8.000 millones de parametros). El repositorio contiene un unico adaptador entrenado de forma secuencial sobre los splits de WikiText-2, C4 y Alpaca, posteriormente fusionado en el checkpoint de LLM Surgeon; los factores LoRA se enmascararon para que las filas y columnas eliminadas durante la poda permanezcan exactamente a cero, siguiendo el esquema de LoRA empleado por LLM Surgeon.

La relevancia de esta publicacion es metodologica: documenta un flujo de poda estructurada combinada con ajuste fino en un modelo de difusion de texto, con verificacion de recarga y forward pass satisfactoria. Se trata de un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin pipeline asignado ni licencia declarada, y cuyo tamano de repositorio (16,3 GB) sugiere que almacena pesos completos ademas de los adaptadores intermedios y finales.

No se ha publicado informacion sobre datos de entrenamiento detallados, composicion del dataset mas alla de los tres splits citados, hiperparametros o resultados de evaluacion en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion de texto (familia LLaDA), con adaptador LoRA sobre checkpoint podado por LLM Surgeon |
| Parametros totales | El ID indica 8B; el alcance del recuento de parametros esta sin verificar y no debe inferirse del tamano de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (tags: safetensors, custom_code) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LLaDA (Large Language Diffusion Architecture), que sustituye la generacion autorregresiva clasica por un proceso de difusion sobre tokens, con etiquetas del tipo `llada` y `diffusion` en los metadatos. Sobre ese backbone se aplico una poda estructurada con la herramienta LLM Surgeon (tag `pruning`), eliminando filas y columnas de las matrices de proyeccion, y posteriormente se entreno un adaptador LoRA de forma secuencial sobre tres splits de datos en el orden WikiText-2, C4 y Alpaca. Los factores LoRA se enmascararon de modo que las filas y columnas podadas permanezcan exactamente a cero, consistente con la implementacion de LoRA en LLM Surgeon.

El adaptador final se fusiono en el checkpoint de LLM Surgeon; los adaptadores intermedios y finales se almacenan en el directorio `adapters/` del repositorio, y la configuracion y las revisiones de origen estan registradas en `finetune_manifest.json`. El autor indica que la verificacion de recarga y de forward pass fue satisfactoria, y que las puntuaciones de benchmarks se publicaran por separado. No se ha detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets, si se aplico RLHF o DPO ni los hiperparametros del ajuste.

## Capacidades

- Generacion de texto mediante muestreo de difusion (no autorregresivo), heredada del backbone LLaDA.
- Ajuste instruccional derivado del split Alpaca empleado en el entrenamiento secuencial.
- Adaptacion de dominio tras el ajuste sobre WikiText-2 y C4 (estilo enciclopedico y web).
- Capacidad de ejecucion con codigo remoto propio (`trust_remote_code=True`), lo que implica logica de inferencia personalizada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible / no documentado.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento, vision o audio: no disponibles.

## Casos de uso

- Investigacion en metodos de compresion: el repositorio sirve como referencia reproducible de una cadena poda estructurada (LLM Surgeon) mas LoRA secuencial sobre un modelo de difusion de texto, con `finetune_manifest.json` y adaptadores intermedios que facilitan la ablacion.
- Estudio de la interaccion poda-adaptador: permite analizar si los factores LoRA enmascarados preservan las filas y columnas podadas a cero y como afecta al forward pass de difusion, algo relevante para quienes implementan compresion sobre arquitecturas no autorregresivas.
- Prototipado en entornos academicos: para grupos que quieran evaluar generacion de texto por difusion con un checkpoint reducido respecto al LLaDA-8B-Instruct original, siempre que dispongan de los recursos y acepten las limitaciones de un modelo experimental sin benchmarks publicados.
- Transferencia de su ajuste en dominio (WikiText-2 y C4) hacia tareas de continuacion o reescritura de texto, aunque sin evaluacion publicada no se recomienda en produccion.
- Base para futuras publicaciones de adaptadores: el directorio `adapters/` y el manifiesto permiten retomar el entrenamiento desde checkpoints intermedios o comparar configuraciones.
- Analisis de riesgos de dependencia de codigo remoto: util para revisar el coste y los riesgos de seguridad de cargar modelos con `custom_code` en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las puntuaciones se publicaran por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint base se etiqueta como 8B, por lo que un despliegue en precision completa requeriria del orden de 16 GB de VRAM solo para pesos (estimacion informativa, no verificada), pero el alcance real de parametros tras la poda no esta confirmado.
- GPU recomendadas: no disponible; en funcion del tamano efectivo serian aplicables la familia A100/H100 o GPUs de consumo de gama alta, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)` segun la model card. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el repositorio ocupa 16,3 GB e incluye adaptadores intermedios en `adapters/`, por lo que la descarga completa es mayor que un despliegue de solo inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40-LoRA | No verificado (ID: 8B; podado) | No disponible | No publicado | No disponible | Hugging Face (0 descargas, 0 likes en consulta) |
| vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base declarado) |
| LLaDA-8B-Instruct (modelo de partida) | 8B segun nomenclatura | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion |

No se han incluido otros modelos comparables porque la informacion proporcionada no ofrece datos verificables de alternativas de difusion de texto u otros conversational LLM.

## Limitaciones y advertencias

- Modelo experimental: 0 descargas, 0 likes, sin pipeline asignado ni resultados de evaluacion publicados; idoneidad para produccion no acreditada.
- Licencia no declarada: no puede asumirse permiso de uso comercial; debe contactarse con el autor o revisar la ficha completa del repositorio antes de cualquier uso fuera de investigacion.
- Dependencia de `trust_remote_code=True`: implica ejecutar codigo personalizado del autor, con el riesgo de seguridad y de compatibilidad que ello conlleva.
- Estado de poda: el ID (`LLMSurgeon-40`) sugiere una poda en torno al 40 %, pero la cifra exacta no esta verificada en la informacion disponible; la perdida de calidad frente al original es desconocida.
- Riesgo de alucinacion: no evaluado; los modelos de difusion de texto y los pasos de poda agresivos pueden degradar la coherencia en generaciones largas.
- Idiomas: no documentados; el corpus de ajuste (WikiText-2, C4, Alpaca) es predominantemente ingles, por lo que el rendimiento en castellano no esta garantizado.
- Sin datos de longitud de contexto: no deben asumirse ventanas extensas.
- Uso en produccion: requiere evaluacion propia de sesgos, calidad y latencia; no hay evidencia publicada al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40-LoRA
- Modelo base declarado: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40
- Paper de LLaDA (referencia general de la arquitectura): https://arxiv.org/abs/2502.09992
- Otros enlaces relevantes (papers, blogs, repositorios, demos): no disponibles en la informacion proporcionada
