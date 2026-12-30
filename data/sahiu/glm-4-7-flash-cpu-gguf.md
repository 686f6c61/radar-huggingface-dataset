# Sahiu/GLM-4.7-Flash-CPU-GGUF

## Resumen
GLM-4.7-Flash-CPU-GGUF es una coleccion de cuantizaciones GGUF optimizadas para CPU del modelo zai-org/GLM-4.7-Flash, publicada por el usuario Sahiu. El modelo base es un transformer MoE disperso de 29.943.393.920 parametros totales (unos 30B) con aproximadamente 3B parametros activos por token, 47 capas y atencion MLA, implementado en la arquitectura Glm4MoeLiteForCausalLM. Al activar solo ~3B parametros por token, las versiones cuantizadas logran 33-42 tokens/s en CPU sin GPU.

El repo incluye dos builds principales: GLM-4.7-Flash-Q4_K_M-noMTP-imat.gguf (16.88 GiB, 17.20 GiB de pico de RAM) y GLM-4.7-Flash-UD-IQ3_S-Q4down.gguf (14.20 GiB, 14.51 GiB de pico de RAM). Ambas eliminan la capa MTP sin usar (blk.47) y anaden metadatos explícitos SIGMOID para el enrutado de expertos en llama.cpp, Ollama y LM Studio.

Es relevante para desarrolladores e investigadores que necesitan ejecutar inferencia con razonamiento, generacion de codigo y tool calling JSON sobre hardware sin GPU, con requisitos de memoria de 16-32 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Glm4MoeLiteForCausalLM), 47 capas, atencion MLA |
| Parametros totales | 29.943.393.920 (~30B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | No disponible en el repo (ejemplos de uso con -c 4096 y -c 8192) |
| Tipos de cuantizacion | Q4_K_M, UD-IQ3_S-Q4down (mixta dinamica), IQ4_XS, IQ3_M (referencia) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en el repo) |

## Arquitectura y entrenamiento
El modelo base es un MoE disperso con 47 capas y atencion MLA (Multi-head Latent Attention), del tipo Glm4MoeLiteForCausalLM. Los parametros totales ascienden a 29.943.393.920, de los cuales solo ~3B se activan por token, lo que explica su velocidad en CPU. La model card de la cuantizacion no proporciona detalles del corpus de preentrenamiento del modelo original ni indica si hubo RLHF, DPO o SFT; esa informacion deberia consultarse en la model card de zai-org/GLM-4.7-Flash.

Las cuantizaciones de Sahiu introducen tres optimizaciones tecnicas: (1) eliminacion de la capa draft MTP (blk.47, 736.6 MiB en Q4_K_M) mediante --no-mtp, sin impacto en inferencia de token a token y con block_count 47 y 844 tensores; (2) metadatos explicitos deepseek2.expert_gating_func=2 (SIGMOID) para el enrutado de expertos en clientes llama.cpp/Ollama/LM Studio; (3) matriz de importancia (imatrix) calculada sobre 250 chunks que mezclan WikiText-2, codigo Python (python_code_instructions_18k_alpaca), razonamiento matematico (gsm8k), function calling (hermes-function-calling-v1), instrucciones (alpaca) y ejemplos con etiquetas think y tool_call. La variante UD-IQ3_S-Q4down protege con Q8_0 las proyecciones MLA (attn_*), los expertos compartidos (ffn_*_shexp) y la capa densa inicial (blk.0.ffn_*), mantiene output.weight en Q6_K, ffn_down_exps en Q4_K y ffn_gate_exps/ffn_up_exps en IQ3_S.

## Capacidades
- Generacion de texto conversacional y razonamiento con distinto presupuesto (--reasoning-budget 1024).
- Generacion de codigo en Python y resolucion de problemas matematicos (evaluados con 4 prompts de cada tipo en la suite del autor).
- Tool calling en JSON (evaluado con 4 prompts especificos).
- Seguimiento de instrucciones restringidas (4 prompts en la suite de evaluacion).
- Compatibilidad con etiquetas think para modo de razonamiento (referenciadas en la model card).
- Endpoints compatibles con API OpenAI mediante llama-server --jinja.
- Multilingue: no disponible; la model card no enumera idiomas.
- Sin capacidades de vision, audio ni multimodalidad declaradas en la informacion disponible.

## Casos de uso
- Asistentes de codigo en local: con --jinja y contexto de 8192, llama-server puede actuar como backend OpenAI-compatible para plugins tipo Continue o Cline en equipos sin GPU, manteniendo 33-42 tokens/s en CPU.
- Tool calling en automatizaciones: la cuantizacion Q4_K_M-noMTP-imat pasa 4/4 de los prompts de tool calling JSON de la suite del autor y permite integrar el modelo en agentes que invocan funciones via API OpenAI-compatible.
- Razonamiento matematico en servidores modestos: la variante UD-IQ3_S-Q4down reduce el pico de RAM a 14.51 GiB, lo que permite resolver problemas GSM8K-style en VPS de 16 GB.
- Prototipado offline en portatiles: con --no-mtp y -nr se reduce el uso de RAM de 29.95 GiB a 17.20 GiB en Q4_K_M, viable en portatiles con AVX-512 y 32 GB de RAM.
- Evaluacion de modelos abiertos en investigacion: la imatrix de 250 chunks permite reproducir evaluaciones sobre WikiText-2 (13.2778 PPL en Q4_K_M) y comparar cuantizaciones de un MoE de 30B sin acceso a GPU.
- Servidores de bajo coste con ollama/LM Studio: los metadatos SIGMOID inyectados aseguran enrutado correcto de expertos en clientes que no conocen GLM4 por defecto.
- Generacion de codigo en pipelines de CI: al no requerir GPU, se puede desplegar como paso de revision o generacion de tests en runners de CPU con 16-24 GB de RAM.

## Benchmarks y rendimiento
Los datos corresponden a una maquina AMD DevCloud con 20 vCPU Intel Xeon Platinum 8568Y+ (AVX-512/BF16/VNNI), llama.cpp commit 533fce6, llama-bench -p 512 -n 128 -r 2, y suite de 16 tareas deterministicas via llama-server --jinja --reasoning-budget 1024 -c 8192. Las categorias R/C/T/I se refieren a razonamiento, codigo, tool y seguimiento de instrucciones.

| Modelo | Tamano (GiB) | Pico RAM (-nr) | CPU pp512 (t/s) | CPU tg128 (t/s) | WikiText-2 PPL | Suite 16 tareas | R/C/T/I |
|---|---:|---:|---:|---:|---:|---:|---|
| BF16 (baseline) | 58.18 | — | — | — | 12.8552 ± 0.2484 | 15/16 | 4/4, 4/4, 4/4, 3/4 |
| Q4_K_M-noMTP-imat | 16.88 | 17.20 GiB | 188.18 | 41.82 | 13.2778 ± 0.2574 | 16/16 | 4/4, 4/4, 4/4, 4/4 |
| UD-IQ3_S-Q4down | 14.20 | 14.51 GiB | 192.55 | 32.78 | 11.1944 ± 0.2009 | 16/16 | 4/4, 4/4, 4/4, 4/4 |
| Q4_K_M (con MTP) | 17.60 | — | 179.02 | 41.40 | 13.2159 ± 0.2543 | 16/16 | 4/4, 4/4, 4/4, 4/4 |
| UD-IQ4_XS-Q5down | 17.03 | 17.34 GiB | 231.66 | 34.09 | 13.3879 ± 0.2619 | 16/16 | 4/4, 4/4, 4/4, 4/4 |
| UD-IQ4_XS-Q6down | 18.17 | 18.48 GiB | 229.56 | 33.19 | 12.8388 ± 0.2482 | 15/16 | 4/4, 3/4, 4/4, 4/4 |
| IQ4_XS (vanilla) | 15.56 | — | 263.91 | 41.68 | 14.6928 ± 0.2952 | — | — |
| IQ3_M (vanilla) | 12.83 | — | 234.16 | 30.39 | 14.1108 ± 0.2689 | — | — |

Nota: la PPL de UD-IQ3_S-Q4down (11.19) es inferior a la del BF16 en el subconjunto de 30 chunks; el autor indica que probablemente refleja solapamiento estilistico con Wikipedia en la calibracion de imatrix, y reporta 8.9031 con --fa off en GPU y 9.3084 en CPU frente a 9.6202 del BF16. No se publican resultados de benchmarks estandar internacionales tipo MMLU, HumanEval o GSM8K numericos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 0 GB si se ejecuta con -ngl 0 en CPU; no se documenta despliegue en GPU en el repo.
- RAM requerida: 17.20 GiB de pico con -nr -c 4096 para Q4_K_M-noMTP-imat (24-32 GB recomendados) y 14.51 GiB de pico para UD-IQ3_S-Q4down (16-24 GB recomendados).
- CPU recomendada: AVX-512/BF16/VNNI, como el Intel Xeon Platinum 8568Y+ usado en las pruebas; sin -nr el pico de Q4_K_M sube a 29.95 GiB.
- GPUs: no se especifican; el modelo no es apto para GPUs consumer de 8-16 GB por tamano total, pero si es ejecutable en CPU.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama y LM Studio reconocen los metadatos SIGMOID; no se documenta soporte en vLLM o TGI.
- Throughput: 41.82 t/s en tg128 y 188.18 t/s en pp512 para Q4_K_M-noMTP-imat; 32.78 t/s y 192.55 t/s para UD-IQ3_S-Q4down.
- Carga en frio: ~1.7s con -nr en la maquina de referencia.

## Comparativa con modelos similares
La informacion disponible no incluye modelos comparables de terceros; solo se dispone de comparativas internas entre cuantizaciones del mismo GLM-4.7-Flash. No disponible para comparativa con alternativas de otros fabricantes.

## Limitaciones y advertencias
- La variante BF16 con temp=0.0 entro en bucle sobre un prompt de instrucciones; el modelo recomienda temperature=0.7-1.0 y repeat_penalty deshabilitado (1.0).
- La PPL del UD-IQ3_S-Q4down es sospechosamente baja y el autor indica que puede deberse a solapamiento de estilo con el split de entrenamiento de WikiText-2 en la imatrix; conviene validar contra otros conjuntos.
- La layer MTP se elimina, por lo que se pierde cualquier beneficio de decodificacion especulativa asociada.
- Los benchmarks se realizaron con 16 prompts deterministicos y un solo host; no equivale a un benchmark estandar publico.
- No hay datos de idiomas soportados; el modelo base podria tener sesgos linguisticos, pero no estan documentados.
- Las pruebas de tool calling usan solo 4 prompts; el rendimiento en produccion con herramientas mas complejas no esta validado.
- El uso comercial esta permitido por licencia MIT, pero la calidad y la idoneidad en produccion requieren evaluacion propia sobre el dominio objetivo.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces
- Repo Hugging Face: https://huggingface.co/Sahiu/GLM-4.7-Flash-CPU-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Paper, blog, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
