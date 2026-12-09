# Vxtzq/Crowd-v2

## Resumen

Crowd-v2 (publicado en la model card como Crowd-v1.5) es un modelo de lenguaje de aproximadamente 1.000 millones de parametros desarrollado por Vxtzq dentro del proyecto comunitario CrowdGPT. Se trata de un transformer decoder-only con Grouped-Query Attention, RoPE, SwiGLU y un modulo adicional de memoria basada en "engrams" (una tabla de embeddings dispersa de 227.865 buckets que se mantiene en CPU). Su proposito no es el de un modelo listo para produccion, sino el de servir como definicion comun y formato de pesos para el entrenamiento distribuido entre voluntarios de la red CrowdGPT.

El modelo se entrena sobre una mezcla de Ultra-FineWeb-L3, FineWeb y el dataset propio Vxtzq/CrowdGPT, con un objetivo declarado de 30.000 millones de tokens. La model card indica explicitamente que el entrenamiento esta en curso y que los pesos publicados son parciales: el autor advierte que el modelo "fallo" y que no debe esperarse texto coherente. El repositorio ocupa 566,1 GB, un tamano desproporcionado para 1B de parametros en bf16 (que rondaria 2 GB), lo que sugiere la presencia de multiples checkpoints u otros artefactos intermedios.

Es relevante ahora por su caracter experimental y comunitario: propone un formato abierto (MIT) para entrenamiento descentralizado, con una arquitectura poco habitual (memoria de engrams en CPU) y un vocabulario amplio de 151.669 tokens. No obstante, carece de benchmarks publicados y de garantias de calidad, por lo que debe evaluarse como artefacto de investigacion, no como modelo de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal), con Grouped-Query Attention, RoPE, SwiGLU y memoria de engrams |
| Parametros totales | 1.007.787.392 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ia (codigo ISO no estandar; idioma no identificado) |
| Licencia | MIT |
| Formato de pesos | safetensors (model_bf16.safetensors, engram_bf16.safetensors) |

Otros datos de configuracion: vocabulario de 151.669 tokens, dimension oculta 1.536, 24 capas, 16 cabezas de atencion, 4 cabezas KV, dimension de cabeza 96, MLP oculto 2.560, weight tying activado, inicializacion normal con sigma 0,02 y 350 millones de parametros de CPU para los engrams.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal clasico con 24 bloques, cada uno con LayerNorm previo, atencion GQA (16 cabezas de consulta y 4 de clave/valor, con repeticion intercalada) y MLP SwiGLU. Usa RoPE con theta 10.000 y atencion causal mediante `scaled_dot_product_attention`. El elemento diferenciador es `EngramMemory`: una tabla de embeddings dispersa de 227.865 buckets y dimension 1.536 que reside en CPU y se indexa mediante un hash de pares de tokens consecutivos (`px * 1000003 + idx`), pensada como memoria asociativa de secuencias. El codigo de inferencia publicado es de prueba y el autor advierte que sera deprecado.

El entrenamiento se realiza de forma distribuida entre participantes de CrowdGPT, con un presupuesto declarado de 30.000 millones de tokens sobre Ultra-FineWeb-L3, FineWeb y el dataset propio CrowdGPT. No se documentan fases de RLHF, DPO ni ajuste por instrucciones, ni la composicion exacta del dataset. La model card indica que el estado es "training in progress" y que los pesos son parcialmente entrenados, por lo que no existe una version final evaluada.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el estado parcial del entrenamiento.
- Modelo base sin ajuste por instrucciones: no se documenta soporte fiable de chat multi-turno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no verificadas; el unico idioma declarado es "ia", sin correspondencia clara con un codigo ISO 639-1.
- Memoria de engrams como mecanismo experimental de recuperacion asociativa de contexto.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre entrenamiento distribuido: el modelo sirve como definicion de referencia y formato de pesos para que los clientes de CrowdGPT descarguen y contribuyan con computo al entrenamiento colectivo.
- Estudio de arquitecturas con memoria externa: el modulo de engrams en CPU permite experimentar con recuperacion asociativa de secuencias sin aumentar la VRAM del modelo principal.
- Reproduccion de pipelines de preentrenamiento: util para probar infraestructura de datos (FineWeb, Ultra-FineWeb-L3) y tecnicas de tokenizacion con vocabulario de 151.669 tokens.
- Docencia y divulgacion: ejemplo didactico de transformer de ~1B con GQA, RoPE y SwiGLU, con codigo de inferencia autocontenido y legible.
- Pruebas de carga y benchmarking de infraestructura: su tamano moderado permite validar despliegues en una sola GPU antes de escalar a modelos mayores.
- Base para fine-tuning experimental: al estar bajo licencia MIT, puede usarse como punto de partida para experimentos academicos de ajuste, asumiendo la baja calidad de los pesos actuales.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas que requieran coherencia, dado que el autor declara que el modelo fallo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para los pesos del transformer (1.007.787.392 parametros x 2 bytes), mas activaciones y cache KV para 2048 tokens.
- Cache KV: 24 capas x 4 cabezas KV x 96 dimensiones x 2 (clave y valor) x 2048 tokens x 2 bytes, del orden de decenas de MB por secuencia.
- Memoria de engrams: 227.865 x 1.536 parametros en float32 en CPU, aproximadamente 1,4 GB de RAM del sistema, independiente de la GPU.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para los pesos; para entrenamiento distribuido se requieren GPUs con mayor memoria segun el esquema de paralelismo.
- Cabe en GPU consumer: si, con holgura en bf16 o fp16.
- Opciones de despliegue: el codigo oficial es PyTorch puro con `safetensors` y `transformers` (tokenizer); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF publicados.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Benchmarks publicados |
|---|---|---|---|---|---|
| Crowd-v2 (Crowd-v1.5) | ~1B | 2048 | MIT | Entrenamiento parcial, autor declara fallo | No |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Entrenado y ajustado | Si (limitados) |
| Qwen2.5-1.5B | 1,5B | 32.768 | Apache 2.0 | Entrenado y ajustado | Si |
| SmolLM2-1.7B | 1,7B | 8192 | Apache 2.0 | Entrenado y ajustado | Si |

La comparativa se ofrece como referencia de categoria (modelos de ~1B); no se dispone de datos de rendimiento de Crowd-v2 para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Pesos parcialmente entrenados: el autor indica explicitamente que el modelo "fallo" y que no debe esperarse texto coherente.
- Sin ajuste por instrucciones ni RLHF/DPO: no es adecuado para uso conversacional directo.
- Ausencia total de benchmarks: no hay evidencia de calidad en ninguna tarea.
- Contexto limitado a 2048 tokens, inferior a los modelos actuales de su categoria.
- Idioma declarado como "ia", sin verificacion ni cobertura multilingue documentada.
- Riesgo elevado de alucinacion y de salidas degeneradas por el estado del entrenamiento.
- La memoria de engrams en CPU anade dependencia de RAM y un cuello de botella de transferencia entre CPU y GPU.
- El codigo de inferencia esta marcado como obsoleto y sujeto a cambios incompatibles.
- El repositorio de 566,1 GB incluye artefactos no documentados; conviene revisar el contenido antes de descargarlo completo.
- Licencia MIT permite uso comercial, pero la calidad actual del modelo hace inviable su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Vxtzq/Crowd-v2
- Repositorio GitHub: https://github.com/Vxtzq/CrowdGPT
- Sitio del proyecto CrowdGPT: https://crowdgpt.net
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset CrowdGPT: https://huggingface.co/datasets/Vxtzq/CrowdGPT
