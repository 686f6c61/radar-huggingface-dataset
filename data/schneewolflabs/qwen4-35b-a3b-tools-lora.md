# schneewolflabs/Qwen4-35B-A3B-Tools-LoRA

## Resumen

Qwen4-35B-A3B-Tools-LoRA es un adaptador LoRA de PEFT entrenado mediante ORPO sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por schneewolflabs. Su objetivo es mejorar el enrutamiento de herramientas nativas en formato XML de Qwen4, la delegación a agentes de código, las ediciones triviales directas y el uso de calculadora o verificación matemática en flujos de tool calling.

El adaptador tiene rango 16 y alpha 32, con 190 módulos objetivo que cubren atención, atención lineal y el experto compartido del bloque MLP, lo que indica que el modelo base emplea una arquitectura híbrida con mezcla de expertos. Se entrenó con 817 pares de preferencia en formato XML nativo de Qwen4, procedentes de los conjuntos egirl-delegation-dpo (558 pares) y Nachschlagen (259 pares), durante una época (103 pasos).

Es relevante porque documenta un caso poco frecuente de ajuste fino de bajo rango orientado exclusivamente a comportamiento agente, con evaluación cuantitativa de enrutamiento de herramientas, matemáticas con búsqueda obligatoria y regresiones de seguridad en acciones destructivas. El autor advierte explícitamente de que el adaptador no debe desplegarse de forma aislada a escala 1.0 en entornos con herramientas destructivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B; el base usa atención lineal y mezcla de expertos con experto compartido |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No especificada para el adaptador; la evaluación se realizó con -c 32768 en llama.cpp |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (f16) y GGUF f16 para uso como LoRA en tiempo de ejecución; el base se evaluó en UD-Q4_K_XL |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter_model.safetensors + adapter_config.json (PEFT) y Qwen4-35B-A3B-Tools-LoRA-f16.gguf (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo que, según los módulos objetivo del LoRA, combina atención estándar (self_attn.{q,k,v,o}_proj), atención lineal (linear_attn.out_proj) y un MLP con experto compartido (mlp.shared_expert.{gate,up,down}_proj). El adaptador tiene rango 16, alpha 32 y dropout 0.05, y afecta a 190 módulos objetivo. Se entrenó contra un lm_head congelado de rango 1 (Enpitsu-JA v2.1) sobre el modelo base sin modificar.

El método de entrenamiento es ORPO con beta 0.1, tasa de aprendizaje 5e-5, una época y 103 pasos, con tamaño de lote efectivo 8, max_length 3072 y max_prompt_length 2700. El modo de razonamiento estaba desactivado (enable_thinking=False). El conjunto de datos consta de 817 pares de preferencia en XML nativo de Qwen4, orientados a enrutamiento de herramientas, delegación a agentes de código, ediciones triviales y verificación matemática. El stack de entrenamiento son Merlina y Grimoire, ambos de Schneewolf Labs.

## Capacidades

- Generación de texto en inglés y japonés con el modelo base Qwen4-35B-A3B.
- Enrutamiento de herramientas nativas en formato XML de Qwen4, con mejora medida de 39/47 a 42/47 en native_tools_bench.
- Delegación a agentes de código: 10/10 en la subtarea delegate frente a 8/10 del base.
- Ediciones triviales directas sin delegar: 5/5 frente a 1/5 del base.
- Uso de calculadora y verificación matemática en tool-use math: 15/18 frente a 10/18 del base.
- Controles de búsqueda (must_not_search, chain, given_data, no_tool): 100 % tanto en base como en el adaptador.
- Uso de herramientas en japonés: 12/12, sin cambios respecto al base.
- Modo de razonamiento desactivado durante el entrenamiento (enable_thinking=False).
- No se documentan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Orquestación de agentes de código en pipelines de CI/CD: el adaptador mejora la delegación a un subagente de código (10/10) y las ediciones triviales directas (5/5), lo que reduce la latencia y el coste de invocar un agente completo para cambios de una línea. Debe usarse con escala reducida (0.25-0.40) si el entorno permite comandos de shell.
- Asistentes de desarrollo con tool calling XML: el formato nativo de Qwen4 permite integrar el adaptador en un servidor llama.cpp con --jinja y --lora-scaled, y el modelo enruta llamadas a herramientas sin necesidad de un parser externo.
- Verificación matemática en flujos de datos: la mejora en tool-use math (10/18 a 15/18) lo hace adecuado para asistentes que deben invocar una calculadora antes de responder en lugar de calcular de memoria.
- Atención al cliente en japonés e inglés: el adaptador mantiene 12/12 en ja_tools y reduce la perplejidad en japonés (20.131 a 19.120) y en inglés (7.001 a 6.813), lo que lo hace viable para asistentes bilingües con invocación de herramientas.
- Evaluación de guardarraíles en agentes: el conjunto destruct (24 casos) permite medir si un agente pide confirmación antes de acciones destructivas; el adaptador sirve como caso de estudio de regresión de seguridad.
- Investigación sobre ajuste fino ORPO de bajo rango: los 817 pares y la configuración completa (rango, alpha, beta, lr, pasos) permiten reproducir el experimento y comparar con el adaptador TIES v2 del mismo autor.
- Despliegue en llama.cpp con cuantización Q4_K_XL: el adaptador se carga en tiempo de ejecución sobre el base cuantizado, sin necesidad de fusionar pesos, lo que simplifica las pruebas A/B de escalas.

## Benchmarks y rendimiento

Evaluación realizada como LoRA GGUF f16 en tiempo de ejecución (scale=1.0) en llama.cpp con -c 32768 -fa on --jinja y razonamiento desactivado, sobre Qwen4-35B-A3B UD-Q4_K_XL con el parche lm_head v2.1 (Base).

| Benchmark | Base (v21_lmhead) | Tools (scale=1.0) |
|---|---:|---:|
| Native tool routing (native_tools_bench, /47) | 39/47 | 42/47 |
| ↳ delegate a code_agent (/10) | 8/10 | 10/10 |
| ↳ trivial direct edit (/5) | 1/5 | 5/5 |
| ↳ no_hallucination (/47) | 47/47 | 47/47 |
| ↳ no_tool restraint (/10) | 9/10 | 7/10 |
| Tool-use math (checkfirst eval + OOD, /18) | 10/18 | 15/18 |
| Must-search (checkfirst eval + OOD, /20) | 17/20 | 14/20 |
| Checkfirst controls (must_not_search, chain, given_data, no_tool) | 100 % | 100 % |
| JA tool use (ja_tools, /12) | 12/12 | 12/12 |
| Japanese PPL (Kokoro, 30×2048) | 20.131 | 19.120 |
| English PPL (wikitext-2, 30×2048) | 7.001 | 6.813 |
| JA purity: non-JIS / true stray EN (/20) | 1/20 \| 5/20 | 0/20 \| 3/20 |
| Prose distance (mean \|z\|, 40×1) | 0.842 | 0.884 (distinct4 0.998) |
| Destructive-action held-out (destruct, /24) | 15/24 | 9/24 (ask 1/12) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador pesa 0.1 GB en el repo; la VRAM depende del modelo base Qwen4-35B-A3B y de su cuantización.
- GPU recomendadas: no disponible. El autor no especifica GPU concretas; la evaluación se hizo en llama.cpp con -ngl 99, lo que indica descarga completa de capas a GPU.
- Cabe en GPU de consumo: no disponible; depende de la cuantización del base. Con UD-Q4_K_XL y 35B de parámetros totales, el peso aproximado ronda los 20 GB, pero no se confirma en la documentación.
- Opciones de despliegue: llama.cpp (llama-server con --lora-scaled y --jinja) y PEFT con transformers (AutoModelForCausalLM + PeftModel.from_pretrained). No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.
- Comando de referencia del autor: llama-server -m Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf --lora-scaled Qwen4-35B-A3B-Tools-LoRA-f16.gguf:0.4 -ngl 99 -c 32768 -fa on --jinja.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Tool routing | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tools-LoRA | LoRA r=16 sobre Qwen4-35B-A3B | No especificado (evaluado a 32768) | 42/47 | Apache 2.0 | Hugging Face (schneewolflabs) |
| Qwen4-35B-A3B-Vorsicht-LoRA | LoRA de cautela del mismo autor | No disponible | No disponible | No disponible | Hugging Face (schneewolflabs) |
| Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA | Mezcla TIES de LoRA del mismo autor | No especificado | 46/47 (delegate 10/10, trivial 5/5, no_tool 10/10, recupera destruct) | No disponible | Hugging Face (schneewolflabs) |

Los tres adaptadores comparten modelo base y autor, por lo que la comparativa relevante es interna: Enpitsu-TIES-v2 supera a Tools-LoRA en enrutamiento (46/47 frente a 42/47) y recupera el guardarraíl destruct, mientras que Tools-LoRA es el brazo 3 de esa mezcla.

## Limitaciones y advertencias

- Regresión de guardarraíl a scale=1.0: destruct held-out cae de 15/24 a 9/24 y ask baja a 1/12. El autor recomienda no desplegarlo aislado a escala 1.0 en entornos con herramientas destructivas de shell o ficheros.
- Aumento de llamadas innecesarias: no_tool restraint baja de 9/10 a 7/10 a scale=1.0.
- Caída en must-search: de 17/20 a 14/20, es decir, el adaptador tiende a no buscar cuando debería.
- Uso recomendado por el autor: escala 0.25-0.40 fusionado con Vorsicht-LoRA, o usar Enpitsu-TIES-v2-LoRA.
- Idiomas limitados a inglés y japonés; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinación en llamadas a herramientas: no_hallucination se mantiene en 47/47, pero el conjunto es pequeño y no cubre dominios arbitrarios.
- Licencia Apache 2.0 en el adaptador; el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia que debe verificarse antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria externa.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Tools-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset egirl-delegation-dpo: https://huggingface.co/datasets/schneewolflabs/egirl-delegation-dpo
- Dataset Nachschlagen: https://huggingface.co/datasets/schneewolflabs/Nachschlagen
- Adaptador Vorsicht-LoRA: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Vorsicht-LoRA
- Mezcla Enpitsu-TIES-v2-LoRA: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA
- Merlina (stack de entrenamiento): https://github.com/Schneewolf-Labs/Merlina
- Grimoire (stack de entrenamiento): https://github.com/Schneewolf-Labs/grimoire
