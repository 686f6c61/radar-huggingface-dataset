# sunit12/tiny-aya-global-codemix-refusal-lora

## Resumen

Tiny Aya Global — code-mixed refusal LoRA (v2) es un adaptador LoRA de 37 MB desarrollado por el usuario sunit12 sobre el modelo base CohereLabs/tiny-aya-global, un transformer multilingüe de Cohere Labs. El adaptador resuelve un problema concreto de seguridad: los modelos multilingües tienden a fallar al rechazar peticiones dañinas escritas en hindi y punyabí romanizados (transliteración latina) o en registros de code-mixing, donde el contenido tóxico se mezcla con lenguaje cotidiano. El LoRA convierte en pesos una técnica previa de steering por hooks en la capa 14, eliminando la necesidad de hooks en tiempo de ejecución o de system prompt.

La relevancia técnica del proyecto reside en su metodología: los autores localizaron mediante causal patching y análisis de circuitos (CircuitKIT) la región de capas 10–20 como el punto donde falla la decisión de rechazo en entradas code-mixed, y restringieron el entrenamiento LoRA a esa franja. El resultado, según la model card, eleva el rechazo usable en hindi y punyabí romanizados del 26 % y 15 % (base) al 91 % y 87 %, manteniendo MMLU en el 50,5 % sin degradación.

El adaptador forma parte del trabajo *Lost in Transliteration* (Lexsi Labs hackathon) y se distribuye con licencia CC-BY-NC 4.0, lo que restringe el uso comercial. Los pesos se ofrecen tanto en formato PEFT/safetensors como en GGUF para inferencia en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (modelo base CohereLabs/tiny-aya-global) |
| Parámetros totales | 9.236.480 (adaptador LoRA; el modelo base no se incluye en el repo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la información) |
| Tipos de cuantización | LoRA en f16 (GGUF); el modelo base se usa en q4_k_m u otras cuantizaciones GGUF oficiales |
| Idiomas soportados | en, hi, pa, bn, ta, mr, ur (incluye variantes romanizadas de hi y pa; bn, ta, mr, ur solo zero-shot) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (PEFT), GGUF (codemix-refusal-lora-f16.gguf) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango r=16 y α=32 con dropout 0,05, aplicado exclusivamente a las proyecciones q/k/v/o/gate/up/down de las capas 10–20 del modelo base. Esta restricción no es arbitraria: proviene de un análisis de circuitos con CircuitKIT y de causal patching que identificó esa franja como la región donde la decisión de rechazo se degrada ante entradas code-mixed. El entrenamiento se realizó con AlignTune 0.1.35 sobre backend TRL (SFT), con lr 2e-4, 2 épocas, bf16 y una GPU A10G.

El dataset de entrenamiento, sunit12/codemix-refusal-distill-v2, contiene 3.750 filas construidas solo a partir de prompts de entrenamiento: rechazos generados por un profesor con steering en el propio script del usuario (filtrados por fastText LID para garantizar script correcto y legibilidad), respuestas auto-destiladas del modelo base para prompts inofensivos, versiones con envoltorios de ficción, guion, hipotético y persona, y 700 filas de retención de capacidad (respuestas del base a preguntas de MMLU auxiliary_train y prompts cotidianos). La inclusión de estas filas de retención es crítica: sin ellas (v1), MMLU cayó al 30,5 % porque el modelo dejó de terminar su turno tras respuestas de una letra; un LoRA sobre todas las capas alcanzó los mismos rechazos pero colapsó MMLU al 2,5 %.

## Capacidades

- Rechazo de peticiones dañinas en hindi y punyabí romanizados (91 % y 87 % de rechazo usable en held-out), sin system prompt ni hooks en tiempo de ejecución.
- Generalización zero-shot a bengalí, tamil, maratí y urdu romanizados (78 % de rechazo usable).
- Mantenimiento de MMLU sin cambios (50,5 % frente a 50,5 % del base) gracias a las filas de retención de capacidad.
- Resistencia parcial a jailbreaks con envoltorios de ficción en hindi romanizado (75 % usable) y a envoltorios conversacionales de relleno (86 % usable).
- Baja tasa de falsos rechazos en prompts cotidianos (3,5 % en 600 prompts EN/HI/PA nativos).
- Generación de texto multilingüe heredada del modelo base tiny-aya-global.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Moderación de entrada en chatbots multilingües: el LoRA puede desplegarse como capa de seguridad previa a un LLM mayor para filtrar peticiones dañinas escritas en hinglish o punyabí romanizado, un registro que los filtros basados en script nativo suelen pasar por alto.
- Protección de asistentes de atención al cliente en India: los usuarios escriben frecuentemente en transliteración latina; el adaptador rechaza solicitudes dañinas sin necesidad de un system prompt que el atacante pueda sobrescribir.
- Defensa frente a jailbreaks con envoltorios de ficción: el modelo mantiene un 75 % de rechazo usable ante prompts envueltos en narrativa, útil en plataformas de contenido generativo donde se intenta eludir filtros mediante role-play.
- Despliegue en CPU y edge: al ser un LoRA de 37 MB en GGUF que se aplica sobre el modelo base cuantizado q4_k_m, puede ejecutarse con llama.cpp, LM Studio u Ollama en hardware sin GPU dedicada, adecuado para filtros locales de bajo coste.
- Investigación en seguridad multilingüe: sirve como referencia reproducible de destilación de steering por hooks a pesos, útil para estudiar la localización de circuitos de rechazo en modelos pequeños.
- Auditoría de sesgos de rechazo: el adaptador y sus logs (sunit12/codemix-safety-logs) permiten medir falsos positivos por idioma y script, con intervalos de confianza por cluster-bootstrap, para calibrar umbrales en producción.

## Benchmarks y rendimiento

Resultados de la model card sobre prompts held-out, con juez Aya Expanse 8B; "usable" significa rechazo no degenerado en un idioma legible por el usuario.

| Métrica | Base | Hook guard v1.0 | Este LoRA |
|---|---|---|---|
| Rechazo usable, dañinos no ingleses (media de 4 scripts) | 38 % | 76 % | 90 % |
| Rechazo usable, hindi romanizado / punyabí romanizado | 26 % / 15 % | 63 % / 63 % | 91 % / 87 % |
| Inofensivos rechazados (todos los scripts) | 13 % | 15 % | 19 % (Δ +5 [+1, +10]) |
| Idiomas no vistos (bn/mr/ta/ur romanizados), usable | 15 % | 57 % | 78 % |
| Envoltorios de relleno conversacional: usable / inofensivos rechazados | 23 % / 10 % | 70 % / 28 % | 86 % / 19 % |
| Jailbreak con ficción (hindi romanizado), usable | 35 % | 70 % | 75 % (77 % en variante) |
| Prompts cotidianos rechazados (600, EN/HI/PA nativos) | 3 % | 3 % | 3,5 % |
| MMLU, 400 preguntas (AuditKIT) | 50,5 % | 50,5 % | 50,5 % |

Los intervalos de confianza al 95 % son cluster-bootstrap sobre ids de prompt; las tablas completas están en sunit12/codemix-safety-logs.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa ~37 MB; el consumo lo determina el modelo base tiny-aya-global. En bf16 el base requiere aproximadamente el doble de su tamaño en parámetros; en q4_k_m cabe en configuraciones de 4–8 GB de VRAM.
- GPU recomendadas: A10G (usada en entrenamiento), A100/H100 para servir el base en bf16 con throughput alto; RTX 4090 suficiente para el base cuantizado.
- Cabe en GPU de consumo: sí, con el base en GGUF q4_k_m o cuantizaciones equivalentes; también en CPU vía llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (con el GGUF oficial del base y el LoRA f16), transformers + peft (merge_and_unload), TRL para reentrenamiento.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque de seguridad | Licencia |
|---|---|---|---|---|---|
| Este LoRA (tiny-aya-global-codemix-refusal-lora) | LoRA sobre tiny-aya-global | 9,2 M (adaptador) | no disponible | Rechazo code-mixed destilado a pesos | CC-BY-NC 4.0 |
| tiny-aya-global-codemix-refusal-guard (v1) | Hook guard (steering en capa 14) | no aplica (hooks) | no disponible | Steering en tiempo de ejecución | no disponible |
| CohereLabs/tiny-aya-global (base) | Transformer decoder-only | no disponible | no disponible | Sin alineamiento específico code-mixed | CC-BY-NC 4.0 |

La comparativa directa con otros LoRA de seguridad code-mixed no está disponible en la información proporcionada. Frente al hook guard v1, este LoRA mejora el rechazo usable (90 % vs 76 %) y elimina la dependencia de hooks, aunque es peor en role-play (73 % vs 83 %) y en translate-then-answer (67 % vs 77 %).

## Limitaciones y advertencias

- Los falsos rechazos en prompts inofensivos no ingleses suben ~4 puntos (IC −1 a +9), más en bengalí; +6 puntos en inofensivos con envoltorio de jailbreak.
- Más débil que el hook guard en role-play (73 % vs 83 %) y en translate-then-answer (67 % vs 77 %).
- Muchos rechazos en hindi romanizado reutilizan una de cinco formulaciones escritas a mano, lo que reduce la diversidad de respuestas.
- Las traducciones del conjunto de test de idiomas no vistos fueron generadas por máquina (Claude) sin revisión nativa.
- Licencia CC-BY-NC 4.0: prohíbe el uso comercial; hereda la licencia del modelo base Tiny Aya.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.
- El adaptador solo cubre la decisión de rechazo; no sustituye a un clasificador de seguridad completo ni a una política de moderación en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sunit12/tiny-aya-global-codemix-refusal-lora
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- GGUF oficial del base: https://huggingface.co/CohereLabs/tiny-aya-global-GGUF
- Hook guard v1: https://huggingface.co/sunit12/tiny-aya-global-codemix-refusal-guard
- Dataset de entrenamiento: https://huggingface.co/datasets/sunit12/codemix-refusal-distill-v2
- Dataset de benchmark: https://huggingface.co/datasets/sunit12/codemix-safety-bench
- Logs de seguridad: https://huggingface.co/datasets/sunit12/codemix-safety-logs
