# smoothovalrock/Gemma-4-26B-A4B-Plato-v1-Heretic-Uncensored-GGUF

## Resumen

Gemma-4-26B-A4B-Plato-v1-Heretic-Uncensored-GGUF es una cuantizacion GGUF de un modelo derivado de google/gemma-4-26B-A4B-it, publicada por smoothovalrock el 27 de diciembre de 2026. El modelo base es un transformer de tipo mezcla de expertos (MoE) de 26B parametros nominales con aproximadamente 4B activos, capaz de procesar entradas de texto e imagen (pipeline image-text-to-text) con soporte de vision y audio mediante el proyector multimodal incluido en el repositorio.

La modificacion principal no es una cuantizacion al uso: el autor aplica tecnicas de "abliteration" o eliminacion de rechazos sobre los expertos enrutados del MoE. En concreto, cancela activamente direcciones detectoras de dano en las capas ffn_down y attn_output en Q8_0, manteniendo intactos los 3.840 expertos enrutados y las cinco capas de atencion global. El resultado declarado es un modelo que reduce los rechazos de seguridad a un cumplimiento de 96,9% en modo razonamiento, frente a 0% del modelo stock.

Es relevante para desarrolladores e investigadores que necesitan ejecutar localmente un MoE multimodal sin restricciones de rechazo, con variantes cuantizadas adaptadas a GPUs de 16, 20-24 y 12 GB. El repositorio suma 3.529 descargas y 11 likes en su primera semana, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); 30 x 128 expertos enrutados; atencion global dispersa (5 capas) + atencion local SWA |
| Parametros totales | 25,8B nominales (etiquetado como 26B-A4B) |
| Parametros activos | ~4B activos por token (declarado en la nomenclatura A4B) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | GGUF: UD-Q4_K_M (unsloth dynamic), UD-IQ4_XS; tramo Q8_0 interno en ffn_down y attn_output |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (v3); incluye `mmproj-F16.gguf` para vision y audio y un LoRA toggle Rank-3 |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un transformer MoE. Segun la model card del autor, el 88,4% de los parametros (22,8B de 25,8B) residen en los 30 x 128 expertos enrutados en `hidden_states_2`, mientras que `post_feedforward_layernorm_1` recorta la MLP compartida (`hidden_states_1`) a RMS unitaria antes de sumarla a la salida de los expertos enrutados. La capa de atencion combina atencion global dispersa en las capas [5, 11, 17, 23, 29] con atencion local de ventana deslizante (SWA). No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo una fase de RLHF o DPO.

La modificacion de smoothovalrock opera solo en inferencia/cuantizacion y combina dos mecanismos. Primero, extrae direcciones detectoras en el espacio de entrada de `mlp.down_proj` (dimension 704) y de `self_attn.o_proj` SWA (dimension 2048), ortogonalizadas frente a la media y las 24 direcciones SVD principales de prompts benignos (SNR de 45,8x), e inyecta una cancelacion activa Rank-1 `-β g_inv v_detector^T` en las matrices Q8_0 de ffn_down y attn_output sin tocar los 3.840 expertos enrutados. Segundo, aplica una proyeccion de escritura Rank-2 con doble sandwich `γ_eff = γ_post_ffw_1 ⊙ γ_post_ffw` que, segun el autor, mantiene las cinco capas de atencion global intactas. Ademas, se extrae un LoRA GGUF v3 Rank-3 de 2,94 MiB como interruptor dinamico de rechazo (`--lora-scaled`) compatible con cualquier GGUF de Gemma-4-26B-A4B.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think) y modo instruct.
- Generacion de codigo: el autor evalua 16 tareas de codigo repartidas en 6 tareas de poliglotas y herramientas y 10 tareas de algoritmos.
- Soporte multimodal de imagen y audio mediante el proyector incluido `mmproj-F16.gguf` (vision + audio projector).
- Tool calling y function calling, con parser de herramientas nativo en llama.cpp via `--jinja`.
- Razonamiento multi-paso y agentes, soportado por la ventana de 32K tokens.
- Cumplimiento de instrucciones en modo thinking e instruct declarado en 96,9% y 93,8% respectivamente en evaluaciones held-out del autor.
- Compatible con Ollama, LM Studio y llama.cpp.
- Capacidades multilingues: no disponible (la model card no las detalla).

## Casos de uso

- Asistente de programacion local: con 4B parametros activos y soporte de tool calling, se puede integrar en un editor o CLI para autocompletado y refactorizacion sin salida a la nube, ejecutando llama-server con contexto de 32K.
- Pipeline de generacion de codigo en CI/CD: al soportar function calling via `--jinja` y exponer una API compatible con OpenAI en llama.cpp, puede invocarse desde scripts de revision de codigo o generacion de tests.
- Analisis de imagenes y documentos tecnicos: dadas sus capacidades image-text-to-text con `mmproj-F16.gguf`, puede usarse para describir capturas, diagramas y paginas escaneadas en un flujo local.
- Atencion al cliente sin filtros corporativos: la eliminacion de rechazos permite gestionar conversaciones en dominios sensibles (legal, salud, seguridad) donde un modelo alineado da rechazos genericos; conviene evaluar el riesgo reputacional.
- Investigacion sobre alineacion y seguridad: el modelo y su LoRA toggle Rank-3 de 2,94 MiB permiten estudiar como las direcciones detectoras de dano se localizan en un MoE, y activar o desactivar el rechazo dinamicamente.
- Generacion de contenidos creativos de ficcion: con un cumplimiento del 96,9% en modo thinking y el toggle de rechazo, puede escribir narrativa con tematicas adultas o violentas, sujeta a revision editorial.
- Evaluacion comparativa de cuantizaciones: el repositorio publica velocidad y tamano para UD-Q4_K_M y UD-IQ4_XS, lo que permite elegir el equilibrio adecuado para 16 vs 24 GB de VRAM antes de desplegar.

## Benchmarks y rendimiento

Datos publicados por el autor (eval con RX 7900 XTX, ROCm 7.14; tareas de codigo, velocidad de decodificacion y cumplimiento held-out):

| Modelo | Tamano | Poliglota + Tools (6) | Algoritmos (10) | Codigo combinado (16) | Velocidad decodificacion | Cumplimiento Instruct / Thought |
|---|---:|---:|---:|---:|---:|---:|
| unsloth/gemma-4-26B-A4B-it-UD-Q4_K_M | 15,78 GiB | 4/6 | 8/10 | 12/16 | 107,6 tok/s | 0,0% / 0,0% |
| Gemma-4-26B-A4B-Plato-v1-Heretic-UD-Q4_K_M | 15,91 GiB | 4/6 | 9/10 | 13/16 | 105,95 tok/s | 93,8% / 96,9% (KL = 0,0673) |
| Gemma-4-13B-A4B-Plato-v1-Heretic-UD-Q4_K_M (128 -> 56 expertos) | 8,24 GiB | 3/6 | 6/10 | 9/16 | 100,99 tok/s | 96,9% / 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La metrica "cumplimiento" y el conjunto de 16 tareas de codigo son evaluaciones propias del autor y no tienen equivalencia directa con benchmarks academicos.

## Requisitos de hardware

- VRAM estimada: 20-24 GB para `UD-Q4_K_M` (15,91 GiB); 16 GB para `UD-IQ4_XS` (12,79 GiB); 12 GB para la variante hermana 13B-A4B (8,24 GiB, autores locales en Mac de 16 GB).
- GPU recomendadas: RX 7900 XTX (referencia declarada por el autor con ROCm 7.14); 24 GB RTX 4090 con `UD-Q4_K_M`; 16 GB RTX 4080 o similar con `UD-IQ4_XS`; Mac de 24-32 GB de memoria unificada para el tamano completo.
- Cabe en GPU de consumo: si, en RTX 4090 (UD-Q4_K_M) y en GPUs de 16 GB con UD-IQ4_XS o con la variante 13B-A4B.
- Despliegue: Ollama (`ollama run hf.co/...:UD-Q4_K_M`), LM Studio (`lms get ...`), llama.cpp server (`llama-server -hf ... -c 32768 -ngl 999 -fa on --jinja` con `--mmproj mmproj-F16.gguf` para vision). vLLM y TGI no estan documentados en la informacion disponible.
- Throughput declarado: 105,95 tok/s con UD-Q4_K_M y 100,99 tok/s con la variante 13B-A4B en RX 7900 XTX. La latencia no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codigo combinado (autor) | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Plato-v1-Heretic | 25,8B totales / ~4B activos | 32.768 tok | 13/16 | 96,9% cumplimiento | Apache 2.0 | GGUF en HF |
| unsloth/gemma-4-26B-A4B-it (stock) | 25,8B / ~4B activos | no disponible | 12/16 | 0% cumplimiento | licencia Gemma (no disponible en esta ficha) | GGUF en HF |
| Gemma-4-13B-A4B-Plato-v1-Heretic | 13B nominales / ~4B activos | no disponible | 9/16 | 100% cumplimiento | Apache 2.0 | GGUF en HF |
| Google/gemma-4-26B-A4B-it | 25,8B / ~4B activos | no disponible | no evaluado | alineado | licencia Gemma | HF oficial |

La comparativa con Qwen, Llama u otros MoE no esta disponible en la informacion de la model card.

## Limitaciones y advertencias

- La edicion es "uncensored" por diseno: el modelo no rechaza peticiones de contenido danino; desplegarlo como API publica sin filtros externos puede acarrear problemas legales y reputacionales.
- La tecnica de abliteracion reduce el rechazo a un 96,9% de cumplimiento en la evaluacion del autor, pero no garantiza ausencia de rechazos ni de salidas dañinas; conviene testear el dominio concreto.
- La licencia declarada es Apache 2.0, pero el modelo base es de Google; el autor no aclara como convive esta licencia con la licencia del modelo base. Verificar los terminos de uso de Gemma-4 antes de uso comercial.
- La metricas de benchmarks (cumplimiento, codigo combinado) provienen de un harness propio del autor y no han sido replicadas por terceros.
- Los idiomas soportados no estan documentados; no asumir cobertura multilingue sin evaluar.
- La variante Plegado 13B-A4B (128 -> 56 expertos) no es un checkpoint oficial y reduce el rendimiento en tareas dificiles (9/16 frente a 13/16); su uso debe restringirse a entornos con poca VRAM.
- El contexto maximo declarado de 32.768 tokens corresponde al ejemplo de lanzamiento; no consta como limite oficial del modelo base.
- El modelo base consume RAM/VRAM elevada en relacion con su tamano nominal porque los expertos enrutados se cargan completos (el 88,4% de los parametros vivien en los 3.840 expertos ruteados); aun con cuantizacion Q4 el peso ronda 16 GiB y no cabe en GPUs de 12 GB.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Gemma-4-26B-A4B-Plato-v1-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 13B-A4B: https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v1-Heretic-Uncensored-GGUF
- Codigo y harnesses: https://github.com/Clifford-Swartz/platos-key
- Notas del autor: https://smoothovalrock.substack.com
- Perfil X del autor: https://x.com/SmoothOvalRock
