# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r3

## Resumen

Este modelo es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3B de Meta, publicado en Hugging Face por el usuario `sanggusti` bajo el identificador `gsm8k-id-s01c_language_medium-llama32-3b-sft-r3`. Por el nombre se deduce que se ha entrenado sobre el conjunto de datos GSM8K (problemas de matematicas de nivel escolar) con una variante identificada como "id" (probablemente indonesio) y un estilo de razonamiento "language_medium". El entrenamiento se ha realizado con la libreria TRL de Hugging Face mediante SFT.

El modelo tiene 3.212.749.824 parametros (aproximadamente 3,2 mil millones) y un tamano de repositorio de 6,5 GB, lo que es coherente con pesos en precision de 16 bits. La model card es la plantilla generada automaticamente por Hugging Face y no contiene informacion sustantiva sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia. Se trata, por tanto, de un checkpoint de investigacion o experimento personal sin documentacion publica.

La relevancia de este modelo es limitada y experimental: es un ejemplo de ajuste fino de Llama 3.2 3B para una tarea concreta (razonamiento matematico sobre GSM8K, posiblemente en indonesio). No cuenta con descargas ni likes en el momento de la consulta, y su licencia no esta declarada, lo que impide recomendar su uso en produccion sin una verificacion previa con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B, ajustado con SFT) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama 3.2 3B, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible (el nombre sugiere indonesio, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B, un transformer decoder-only con atencion por grupos (GQA) y RoPE, del que no se detallan mas especificaciones en la informacion disponible. El ajuste se ha realizado con TRL mediante SFT (supervised fine-tuning), segun las etiquetas del repositorio. El nombre del checkpoint (`gsm8k-id-s01c_language_medium-llama32-3b-sft-r3`) sugiere un entrenamiento sobre GSM8K en indonesio con una configuracion de estilo de razonamiento de longitud media, y la `r3` indica una tercera iteracion o ejecucion del experimento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. La model card no documenta hiperparametros, regimen de precision ni infraestructura de computo.

## Capacidades

- Generacion de texto conversacional, heredada del base Llama 3.2 3B.
- Razonamiento matematico sobre problemas tipo GSM8K, presumiblemente con cadenas de razonamiento de longitud media.
- Soporte multilingue limitado al que tenga el base; el nombre sugiere enfasis en indonesio, sin confirmar.
- No hay evidencia documentada de soporte de tool calling, function calling ni modo agente.
- No hay evidencia de capacidades de vision ni audio.
- No se documenta modo "thinking" ni etiquetas think en la informacion disponible.

## Casos de uso

- Experimentacion academica con ajuste fino de Llama 3.2 3B: util como referencia para reproducir o comparar pipelines de SFT con TRL sobre GSM8K.
- Evaluacion de razonamiento matematico en indonesio: el modelo puede emplearse para medir la calidad de las cadenas de razonamiento generadas en ese idioma frente a otros checkpoints.
- Generacion de soluciones paso a paso a problemas aritmeticos de nivel escolar: adecuado por su entrenamiento especifico sobre GSM8K, aunque sin garantias de precision.
- Base para nuevos ajustes: al ser un checkpoint SFT, puede servir como punto de partida para fine-tuning adicional en tareas de matematicas o educacion.
- Prototipado de tutores educativos en entornos controlados: su tamano de 3B permite desplegarlo en hardware modesto para pruebas internas.
- Analisis de estilos de razonamiento: la variante "language_medium" permite estudiar el efecto de la longitud de la cadena de pensamiento en la precision final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 para despliegues concurrentes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16, y en 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (gsm8k-id-s01c...llama32-3b-sft-r3) | 3,21 B | no disponible | no disponible | Hugging Face, 0 descargas |
| Llama 3.2 3B Instruct (Meta) | 3,21 B | 128k (segun model card oficial) | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen2.5 3B Instruct | 3,09 B | 32k (segun model card oficial) | Apache 2.0 (mayoria de variantes) | Hugging Face, ampliamente usado |
| Phi-3.5-mini-instruct | 3,8 B | 128k (segun model card oficial) | MIT | Hugging Face, ampliamente usado |

La comparacion se limita a parametros, contexto y licencia; no hay datos de rendimiento de este checkpoint para contrastar.

## Limitaciones y advertencias

- La model card es una plantilla automatica sin informacion sobre sesgos, riesgos o recomendaciones de uso.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; hay que contactar con el autor antes de cualquier despliegue en produccion.
- Riesgo de alucinacion elevado en tareas fuera del dominio GSM8K, dado el ajuste fino especifico.
- El idioma de entrenamiento no esta confirmado; el rendimiento en castellano puede ser deficiente.
- No hay evaluacion publicada que permita estimar la calidad real del ajuste.
- El checkpoint tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Al derivar de Llama 3.2, hereda las restricciones de la Llama 3.2 Community License del modelo base, aunque la licencia final del checkpoint no este declarada.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r3
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
