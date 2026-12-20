# smoothovalrock/Qwen4-35B-A3B-Plato-v5

## Resumen

Qwen4-35B-A3B-Plato-v5 es un ajuste fino (finetune) del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario smoothovalrock (Clifford Swartz) en formato GGUF y orientado a llama.cpp. Su objetivo declarado es reducir el gasto de tokens de razonamiento (etiquetas think) en tareas rutinarias manteniendo o mejorando la precision en codigo, tool calling y formato estricto, mediante destilacion desde DeepSeek-V4.1-Flash-1214 y rollouts de Dr. GRPO. Se distribuye en cuatro niveles de cuantizacion (de 8 GB a 48 GB+ de VRAM/RAM) y en dos variantes: Clean (seguridad original, para agentes y codigo) y Heretic v5 (abliteracion con menos rechazos).

El modelo se presenta como una alternativa eficiente en tokens frente al Qwen4-35B-A3B original, con mejoras reportadas en BFCL (76,6% a 89,1%), IFEval (95,3% a 100%), VerilogEval (82,8% a 85,9%), BigCodeBench-Hard (20,3% a 21,9%) y LiveCodeBench v6 (10,9% a 18,8%), acompanadas de reducciones de tokens de razonamiento del 28% al 53%. Ademas, incluye un parche quirurgico de 1,61 GiB que actualiza cualquier GGUF existente del modelo base en unos 18 segundos sin tocar expertos MoE cuantizados.

La relevancia actual radica en su enfoque en eficiencia de tokens y despliegue en hardware consumer, con soporte para LM Studio, Ollama y llama.cpp, y una licencia propia (MITNC-1.0) que anade una restriccion de uso respecto a MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B, con tronco denso y routers MoE; cuantizada en GGUF |
| Parametros totales | No disponible (el nombre indica 35B totales, pero el recuento no esta verificado) |
| Parametros activos | No disponible (el nombre indica A3B, es decir, ~3B activos, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-Q4_K_M, UD-IQ4_XS, GSQ-RCO-Q3_K, UD-IQ2_XXS (y compatibilidad con Q8_0, UD-Q6_K, UD-Q4_K_XL, UD-IQ4_NL) |
| Idiomas soportados | Ingles (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) para deltas, cuantizacion, RL y abliteracion; pesos base Qwen/Qwen4-35B-A3B bajo Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 196,2 GB con multiples shards |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE, y se ajusta mediante destilacion desde DeepSeek-V4.1-Flash-1214 usando 24.821 anclas CKA de 3 profundidades y 4 flujos no sesgados, junto con 3.240 rollouts bimodales de Dr. GRPO en sandbox. El ajuste afecta a 410 matrices densas del tronco en Q8_0 y a 40 routers MoE en FP32, sin modificar expertos MoE enrutados cuantizados ni filas PLE. La variante Heretic v5 aplica una abliteracion en dos pasadas que preserva la norma, reduciendo la tasa de rechazo en held-out del 98,4% al 26,6% con una divergencia KL de 0,0694, actuando solo sobre escritores densos.

La innovacion principal es la eficiencia de tokens: el modelo reduce el gasto en etiquetas think en turnos rutinarios y cambia automaticamente a razonamiento profundo en problemas dificiles. Tambien se distribuye un parche quirurgico de 1,61 GiB que actualiza GGUF existentes en ~18 segundos usando solo numpy, y un motor ROCm/CUDA reportado a 525 tok/s. La tabla de cuantizacion incluye una tabla n-gram IQ4_NL de 10,73 GiB (per_layer_token_embd) que se mantiene en RAM del sistema (0 VRAM) mediante `-ot per_layer_token_embd=CPU`.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) y cambio automatico entre razonamiento ligero y profundo.
- Generacion de codigo, incluyendo codigo competitivo, Verilog RTL y tareas de BigCodeBench-Hard.
- Tool calling y function calling en paralelo (BFCL), orientado a OpenCode, Cline, Roo Code y MCP.
- Comportamiento agentico y razonamiento multi-paso.
- Cumplimiento estricto de formato (IFEval).
- Capacidades de imagen-texto a texto segun el pipeline declarado (image-text-to-text).
- Multilingue limitado al ingles.
- Variante Heretic v5 con bajos rechazos (uncensored/abliterated).

## Casos de uso

- Agentes de codigo en IDE (OpenCode, Cline, Roo Code): el modelo soporta tool calling en paralelo con 89,1% en BFCL y reduce tokens de razonamiento, lo que acelera ciclos de edicion multi-paso.
- Generacion de codigo en produccion y CI/CD: con 21,9% en BigCodeBench-Hard y 18,8% en LiveCodeBench v6, puede integrarse en pipelines de generacion y verificacion de codigo con menos truncamientos de contexto.
- Diseno de hardware (Verilog RTL): 85,9% en VerilogEval lo hace adecuado para generar y revisar modulos RTL en flujos de diseno.
- Asistentes conversacionales con formato estricto: 100% en IFEval permite generar salidas JSON/estructuradas fiables para APIs y sistemas de extraccion.
- Despliegue en portatiles de 8 GB: las cuantizaciones UD-IQ2_XXS y GSQ-RCO-Q3_K permiten ejecutar el modelo en hardware consumer con llama.cpp u Ollama.
- Flujos con MCP y orquestacion de herramientas: la variante Clean mantiene la seguridad original y el tool calling, adecuada para entornos empresariales.
- Casos que requieren baja tasa de rechazo: la variante Heretic v5 (26,6% de rechazo en held-out) sirve para investigacion y aplicaciones donde la censura del modelo base es un obstaculo, con KL bajo (0,0694).

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B stock | Plato v5 | Variacion |
|---|---|---|---|
| BFCL (Parallel Tool Calling) | 76,6% | 89,1% | -16% tokens |
| IFEval (Strict Formatting) | 95,3% | 100,0% | -47% tokens, 1,9x mas rapido |
| VerilogEval | 82,8% | 85,9% | -39% tokens, 1,6x mas rapido |
| BigCodeBench-Hard | 20,3% | 21,9% | -53% tokens, 2,1x mas rapido |
| LiveCodeBench v6 | 10,9% | 18,8% | +71% relativo |
| Evaluacion global Clean | 62,24% | 67,19% | +19 tareas netas, McNemar p = 0,00794 |
| MMLU-Pro STEM (Heretic v5) | no disponible | 89,1% | no disponible |
| BFCL (Heretic v5) | no disponible | 87,5% | no disponible |

Ejemplo de eficiencia: en BigCodeBench-Hard #53 con hardware identico a 30 tok/s, el modelo stock consume 1.636 tokens (54,5 s) y Plato v5 consume 329 tokens (11,0 s), 5,0x mas rapido.

## Requisitos de hardware

- VRAM/RAM: cuatro niveles de cuantizacion para desde 8 GB (portatiles, UD-IQ2_XXS) hasta 48 GB+ (estaciones de trabajo, UD-Q4_K_M). La tabla n-gram IQ4_NL de 10,73 GiB (per_layer_token_embd) permanece en RAM del sistema con 0 VRAM usando `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: no se especifican modelos concretos; se menciona un motor ROCm/CUDA a 525 tok/s.
- GPU consumer: si, cabe en portatiles de 8 GB en las cuantizaciones menores.
- Despliegue: llama.cpp, LM Studio, Ollama; repos dedicados 1-click para LM Studio/Ollama (Coding-GGUF y Heretic-Uncensored-GGUF).
- Latencia/throughput: 1,4x-2,1x respuestas mas rapidas que el stock en cualquier hardware; 525 tok/s en ROCm/CUDA; 30 tok/s en el ejemplo de comparativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v5 | 35B totales (A3B, no verificado) | No disponible | BFCL 89,1%, IFEval 100%, BigCodeBench-Hard 21,9% | MITNC-1.0 (deltas) / Apache-2.0 (base) | GGUF en HF |
| Qwen4-35B-A3B (stock) | 35B totales (A3B) | No disponible | BFCL 76,6%, IFEval 95,3%, BigCodeBench-Hard 20,3% | Apache-2.0 | HF |
| DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | Usado como teacher | No disponible | HF |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia MITNC-1.0 (MIT + No Claude) anade una restriccion de uso respecto a MIT; los pesos base siguen bajo Apache-2.0, lo que exige revisar la compatibilidad en uso comercial.
- La variante Heretic v5 reduce rechazos de forma deliberada (26,6% en held-out), lo que puede aumentar respuestas no deseadas en produccion.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir del nombre.
- La tabla PLE de 10,73 GiB requiere gestion explicita en RAM del sistema; sin ella, el modelo puede no cargar correctamente.
- El contexto maximo no esta documentado; no se garantiza el comportamiento en ventanas largas.
- Los benchmarks son autoinformados por el autor del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Teacher: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repo Coding-GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Repo Heretic-Uncensored-GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Coleccion Plato: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Codigo de entrenamiento (platos-key): https://github.com/Clifford-Swartz/platos-key
- Motor ROCm/CUDA 525 tok/s: https://github.com/Clifford-Swartz/qwen4-radeon-500-tok-sec
