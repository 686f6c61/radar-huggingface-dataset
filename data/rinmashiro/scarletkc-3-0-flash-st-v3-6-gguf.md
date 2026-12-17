# RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-GGUF

## Resumen
ScarletKc-3.0-Flash-ST-v3.6-GGUF es la version cuantizada en formato GGUF del modelo RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6, un fine-tuning de ScarletKc/ScarletKc-3.0-Flash orientado a roleplay literario en chino, prosa narrativa anti-slop y planificacion de escenas con etiquetas think. Lo publica el usuario RINMASHIRO en Hugging Face bajo licencia Apache 2.0 y esta pensado para su uso con llama.cpp y SillyTavern.

El modelo base pertenece a la familia Qwen4 MoE (segun los tags qwen4 y qwen4_moe) y cuenta con 56.376.690.560 parametros totales en los metadatos del Hub, aunque no se especifica el numero de parametros activos. La cuantizacion se ha realizado con calibracion por matriz de importancia (imatrix) para los niveles sub-8 bits (Q4_K_S, Q4_K_M, Q5_K_M, Q6_K), partiendo de pesos BF16 fusionados sin perdida.

Su relevancia radica en ofrecer una via de despliegue local para un modelo de 56B con soporte multimodal (proyector de vision opcional), cabecera de prediccion multi-token (MTP) para decodificacion especulativa y una tabla de embeddings por capa (PLE) de 20.5B que puede descargarse a RAM del sistema para ajustar el consumo de VRAM en GPUs de consumo de 24-48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4 MoE, tag qwen4_moe) con Per-Layer Embedding (PLE) y Multi-Token Prediction (MTP) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama-server usa -c 32768) |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q5_K_M, Q6_K (calibrados con imatrix), Q8_0 (2 shards), mmproj F16, MTP Q8_0 |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con shards para Q8_0 |

## Arquitectura y entrenamiento
El modelo es un fine-tuning de ScarletKc/ScarletKc-3.0-Flash (commit 285da6f2bc911611fe8e7c8340108943a0381420) sobre una arquitectura Qwen4 MoE. Segun la model card, el ajuste se ha especializado en roleplay literario en chino para SillyTavern, prosa narrativa anti-slop, cesion de agencia anti-godmoding y planificacion disciplinada de escenas mediante etiquetas think. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El modelo incorpora dos componentes tecnicos destacables. Por un lado, una tabla de embeddings por capa (Per-Layer Embedding, PLE) de 20.5B de parametros congelados, que actua como lookup de 3-gramas y que puede descargarse a RAM del sistema mediante `-ot "(per_layer_token_embd\.weight)=CPU"` en llama.cpp con impacto minimo en throughput. Por otro lado, una cabecera opcional de Multi-Token Prediction (MTP) en Q8_0 (2.01 GB) que habilita decodificacion especulativa, junto con un proyector de vision F16 (0.90 GB) para entrada image-text-to-text.

Las cuantizaciones sub-8 bits se han calibrado con imatrix sobre un corpus bilingue de prosa literaria china/RP, notas de director con etiquetas think, dialogo, codigo Python y STEM.

## Capacidades
- Generacion de texto y prosa creativa en chino, ingles y japones, con enfasis en estilo literario y anti-slop.
- Roleplay multi-turno para SillyTavern con cesion de agencia al usuario (anti-godmoding).
- Planificacion de escenas mediante etiquetas think (modo de razonamiento explicito).
- Capacidad multimodal de entrada image-text-to-text gracias al proyector de vision opcional (mmproj F16).
- Decodificacion especulativa mediante la cabecera MTP opcional (Q8_0).
- Soporte de codigo Python y contenidos STEM, segun el corpus de calibracion imatrix.
- Integracion con llama.cpp (llama-server) y compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling ni de function calling en la model card.

## Casos de uso
- Roleplay literario en SillyTavern: el modelo esta especificamente ajustado para conversaciones multi-turno con personajes, con planificacion de escenas mediante etiquetas think y control anti-godmoding para que el asistente no usurpe las decisiones del usuario.
- Escritura creativa asistida en chino: generacion de prosa narrativa con control de estilo anti-slop, adecuada para novelas, relatos y ficcion interactiva donde se requiere consistencia de voz narrativa.
- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a la cuantizacion Q4_K_M (36.08 GB) y a la opcion de descargar la PLE a RAM, el modelo puede ejecutarse en GPUs de 24-48 GB con llama.cpp.
- Servidor de inferencia autoalojado compatible con OpenAI: llama-server con `--jinja` expone una API compatible con endpoints, util para integrar el modelo en aplicaciones de chat propias.
- Analisis de imagenes con descripcion conversacional: el proyector de vision F16 permite entrada image-text-to-text para tareas de descripcion de imagenes con contexto conversacional.
- Generacion asistida de codigo Python y contenidos STEM: aunque no es su especialidad principal, el corpus de calibracion incluye codigo Python y STEM, por lo que puede emplearse como asistente secundario en esos dominios.
- Investigacion sobre cuantizacion imatrix y decodificacion especulativa: el repositorio publica niveles Q4 a Q8 con y sin MTP, lo que permite comparar calidad y throughput entre configuraciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: Q4_K_S 34.69 GB, Q4_K_M 36.08 GB, Q5_K_M 41.02 GB, Q6_K 51.31 GB, Q8_0 59.98 GB (tamano de archivo; la VRAM real depende del offloading).
- La PLE de 20.5B parametros puede descargarse a RAM del sistema con `-ot "(per_layer_token_embd\.weight)=CPU"`, reduciendo la VRAM necesaria en GPUs de 24-48 GB.
- En GPUs mas pequenas puede descargarse tambien los expertos MoE enrutados con `-ot ".ffn_.*_exps.=CPU"`.
- GPU recomendadas: no se especifican modelos concretos; por tamano, encaja en A100 80 GB, H100 80 GB, RTX 6000 Ada 48 GB y, con offloading, en RTX 4090 24 GB.
- Opciones de despliegue: llama.cpp (llama-server) con soporte para la arquitectura qwen4moe y `--jinja`; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles. La cabecera MTP Q8_0 (2.01 GB) habilita decodificacion especulativa para mejorar throughput.
- Componentes opcionales: mmproj F16 (0.90 GB) para vision y MTP Q8_0 (2.01 GB) para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v3.6-GGUF | 56.4B totales (MoE) | no disponible | Apache 2.0 | GGUF | Fine-tuning RP literario zh/en/ja, vision opcional, MTP |
| ScarletKc-3.0-Flash-ST-v3.6 (BF16) | 56.4B totales | no disponible | Apache 2.0 | safetensors (no confirmado) | Modelo base sin cuantizar del que deriva esta ficha |
| ScarletKc/ScarletKc-3.0-Flash | no disponible | no disponible | no disponible | no disponible | Modelo original antes del fine-tuning ST |
| ScarletKc-3.0-Flash-ST-v3.6-LoRA | adaptador PEFT | no disponible | no disponible | LoRA | Adaptador de fine-tuning sobre el modelo base |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar ajustado sobre prosa literaria china y RP, puede presentar sesgos estilisticos y culturales hacia ese dominio.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo de 56B sin benchmarks publicados, el riesgo de alucinacion en tareas factuales no esta evaluado.
- Limitaciones de contexto o idioma: solo se declaran zh, en y ja; el contexto maximo no se especifica en la model card (el ejemplo usa 32768 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de ScarletKc/ScarletKc-3.0-Flash, cuya licencia no se detalla en la informacion disponible; conviene verificar la cadena de licencias antes de uso comercial.
- Caveats para produccion: requiere una build reciente de llama.cpp con soporte para la arquitectura qwen4moe y `--jinja`; el tamano del repo (226 GB) y los pesos de 34-60 GB implican requisitos de memoria considerables; la PLE de 20.5B debe gestionarse con offloading en GPUs de consumo; no se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes.
- El modelo esta orientado a roleplay y escritura creativa; su rendimiento en tareas de codigo, matematicas o razonamiento formal no esta verificado con benchmarks.

## Enlaces
- Repositorio GGUF: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-GGUF
- Modelo base BF16: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6
- Adaptador LoRA: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-LoRA
- Modelo original: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash (commit 285da6f2bc911611fe8e7c8340108943a0381420)
