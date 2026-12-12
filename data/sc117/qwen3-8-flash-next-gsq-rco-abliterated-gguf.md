# SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF

## Resumen
Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF es una build abliterada (sin direccion de rechazo) de las cuantizaciones oficiales GSQ-RCO publicadas por ISTA-DASLab para el modelo Qwen3.8-Flash-Next. El autor, SC117, no recuantiza ni recalcula los tensores aprendidos por GSQ: parte del GGUF ya cuantizado del upstream y sustituye 144 tensores de proyeccion "write-to-residual-stream" distribuidos en las 48 capas por sus equivalentes de una release abliterada ya existente, preservando intactos los valores y escalas que GSQ aprendio y restaurando exactamente la asignacion de tipos por tensor del modelo original.

El resultado es un MoE de aproximadamente 176.900 millones de parametros totales, con ventana de contexto de 262.144 tokens y capacidad multimodal image-text-to-text, empaquetado en GGUF para llama.cpp con un abanico de cuantizaciones que va desde Q2_0 (38,0 GB) hasta IQ3_S (55,1 GB). La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

Su relevancia practica es doble: por un lado demuestra una tecnica de "tensor transplant" sobre modelos ya cuantizados, que evita el coste de recuantizar desde fp16/bf16 y mantiene la fidelidad numerica del esquema GSQ; por otro, ofrece un modelo de contexto largo y razonamiento sin las capas de rechazo, orientado explicitamente a red-teaming y a despliegues donde el filtrado conductual del modelo base resulta un obstaculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), transformer con 48 capas |
| Parametros totales | 176.943.899.520 (~176,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | Q2_0, IQ2_XS, IQ3_XXS, IQ3_S |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 222,0 GB |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer de tipo mixture-of-experts con 48 capas y unos 176,9 mil millones de parametros totales; el numero de parametros activos por token no se detalla en la informacion disponible. La model card identifica el esquema de cuantizacion como GSQ (aprendido) combinado con RCO, una asignacion de tipos por tensor sujeta a un presupuesto de tamano; esa asignacion se restaura exactamente en esta build. El pipeline declarado es image-text-to-text, lo que implica capacidad de entrada de imagen ademas de texto.

El entrenamiento original (composicion del dataset, numero de tokens, fases de RLHF/DPO) no esta documentado en la informacion disponible. La innovacion tecnica de esta release concreta es el transplante de tensores sobre pesos ya cuantizados: se sustituyen 144 tensores de proyeccion a la corriente residual en las 48 capas por los de una version abliterada preexistente, sin tocar valores ni escalas GSQ y verificando tensor a tensor con blake2b en la build IQ3_S. El coste adicional frente al upstream es de solo 0,25 a 0,44 GB por tier.

## Capacidades
- Generacion de texto conversacional multi-turno con ventana de 262K tokens.
- Razonamiento y modo "thinking" (etiquetas think), segun los tags de razonamiento del repositorio.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento abliterated: se ha eliminado la direccion de rechazo, de modo que el modelo no aplica las negativas conductuales del base.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso
- Red-teaming y evaluacion de seguridad: el modelo sirve como sujeto de prueba para medir la robustez de filtros y clasificadores frente a un modelo sin direccion de rechazo, que es precisamente el escenario para el que se publica.
- Analisis de documentos largos: con 262K tokens de contexto puede ingerir informes completos, expedientes o bases de codigo extensas en una sola pasada sin troceado.
- Procesamiento de documentacion tecnica con imagenes: al aceptar entrada image-text-to-text, permite extraer y razonar sobre diagramas, capturas y figuras junto al texto que las acompania.
- Investigacion sobre cuantizacion: la build sirve de referencia reproducible para estudiar el impacto del transplante de tensores sobre pesos GSQ, con verificacion blake2b por tensor.
- Despliegue local en llama.cpp: las variantes Q2_0 e IQ2_XS permiten ejecutar un MoE de 176,9 B en hardware de gama alta de consumo o en una sola GPU profesional, algo inviable en precision completa.
- Generacion asistida en chino e ingles: util para equipos que trabajan con contenido bilingue en esos dos idiomas y necesitan un unico modelo para ambos.
- Experimentacion con razonamiento de varios pasos: el modo thinking y el contexto largo permiten cadenas de razonamiento extensas sobre entradas voluminosas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: desde ~38 GB para Q2_0 hasta ~55 GB para IQ3_S, mas overhead de contexto KV; con 262K tokens el coste de cache KV es significativo y conviene cuantizarlo.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para las variantes IQ3_S con contexto amplio; para Q2_0 puede bastar una RTX 4090 de 24 GB solo si se reduce drasticamente el contexto o se reparte entre GPU y RAM.
- Cabe en GPU de consumo solo en configuraciones parciales (offload de capas a RAM del sistema) o con contexto muy recortado; no cabe entero en 24 GB.
- Opciones de despliegue: llama.cpp y sus frontends (Ollama, LM Studio, llama-cpp-python); el formato GGUF no es compatible directamente con vLLM ni TGI sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF | ~176,9 B (MoE) | 262K | GGUF Q2_0 a IQ3_S | Apache-2.0 | Abliterado, multimodal, solo en/zh |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | ~176,9 B (MoE) | 262K | GGUF GSQ-RCO | Apache-2.0 | Upstream sin abliterar; mismas cuantizaciones |
| Qwen3.8-Flash-Next (original) | ~176,9 B (MoE) | 262K | safetensors/bf16 | no disponible | Requiere mucha mas VRAM; con filtros de rechazo |

## Limitaciones y advertencias
- La abliteracion elimina la direccion de rechazo: el modelo puede producir contenido danino, ilegal o inseguro sin las salvaguardas del base; no es apto para exposicion directa a usuarios finales sin filtros externos.
- Riesgo elevado de alucinacion, agravado por el modo thinking y por respuestas largas sobre contextos de 262K tokens.
- Cobertura idiomatica limitada a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Solo se distribuye en GGUF de baja precision (Q2 a IQ3): la perdida de calidad frente al modelo en bf16 es apreciable, especialmente en Q2_0.
- El transplante de tensores se verifico con blake2b en IQ3_S; no se detalla el mismo nivel de verificacion para el resto de tiers.
- Aunque la licencia es Apache-2.0, el uso comercial de una build abliterada puede contravenir politicas de plataformas y conlleva responsabilidad legal sobre el contenido generado.
- No hay datos publicados de benchmarks, por lo que no puede acreditarse su calidad frente a alternativas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF/blob/main/README.zh-CN.md
- Paper referenciado: arxiv:2604.18556
- Paper referenciado: arxiv:2605.00649
