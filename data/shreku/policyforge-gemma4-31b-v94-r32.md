# shreku/policyforge-gemma4-31b-v94-r32

## Resumen

PolicyForge Gemma-4-31B v94-r32 es un adaptador LoRA (PEFT) entrenado sobre el modelo base google/gemma-4-31B-it, publicado por el usuario shreku en el marco de la competicion White Circle Halo Competition 2026 (pista de post-entrenamiento ft-gemma). El adaptador especializa el modelo base en una tarea muy concreta: la compilacion de politicas escritas (documentos normativos, estatutos, reglamentos) a funciones Python deterministas y restringidas del tipo `decide(case)`, de modo que cada version de una politica (v1 original y v2 enmendada) se compila una sola vez y se ejecuta en un sandbox AST determinista sobre casos emparejados.

El modelo resuelve un problema de ingenieria de politicas: la evaluacion reproducible y verificable de enmiendas normativas, evitando que el modelo vea registros de evaluacion durante la compilacion. Se entrena con SMPO (una variante de optimizacion de preferencias) sobre un conjunto on-policy certificado de 604 filas, con LoRA de rango 32 sobre las capas de atencion densa y MLP del modelo base. Su relevancia actual radica en que propone un patron de "policy CI/CD" donde el LLM actua como compilador de normativa a codigo ejecutable, con verificacion por ejecucion.

El adaptador ocupa 0,5 GB en el repositorio, se distribuye en formato safetensors y se publica bajo licencia Apache-2.0, heredando la licencia del modelo base Gemma-4-31B-it.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Gemma-4-31B-it; LoRA r=32, alpha=64, dropout=0.0 sobre q/k/v/o_proj y gate/up/down_proj |
| Parametros totales | No disponible (adaptador de 0,5 GB; el modelo base tiene 31B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible explicitamente; las evaluaciones usan un limite de 1.024 tokens y existe una prueba dev-hard@2048 |
| Tipos de cuantizacion | No disponible (adaptador safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (segun la model card; el campo de idiomas de la ficha de HF figura como no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-31B-it (revision fijada 842da3794eaa0b77d5f08bae87a17459d91ff475), un transformer denso de 31.000 millones de parametros. El entrenamiento utiliza LoRA con rango 32, alpha 64 y dropout 0,0, con las capas objetivo limitadas al bloque de lenguaje: atencion densa (q_proj, k_proj, v_proj, o_proj) y MLP (gate_proj, up_proj, down_proj) en todas las capas. No se entrena ningun modulo de vision ni de proyeccion multimodal.

El procedimiento de entrenamiento es SMPO (una variante de optimizacion de preferencias con margen objetivo) ejecutado con el framework White Circle Halo 1.3.0, con los hiperparametros: learning rate 3.0e-5, 2 epocas, chosen_sft_ratio 0.85, beta 1.0 y target_margin 0.4. El conjunto de datos es shreku/policyforge-v94-onpolicy-gemma4, un pack on-policy certificado de 604 filas con 0/28 hits de firewall. La innovacion tecnica principal no esta en la arquitectura sino en el paradigma de compilacion: el modelo transforma politicas escritas en funciones Python restringidas y deterministas, que luego se ejecutan en un sandbox AST (C1) sobre casos emparejados cambiados y no cambiados para verificar que la enmienda solo altera lo que debe alterar.

## Capacidades

- Generacion de texto y compilacion de politicas escritas a funciones Python restringidas y deterministas (`decide(case)`).
- Tool use y llamadas a funciones, con calibracion especifica evaluada en el conjunto Tool-Use-80 (96,25 % de precision global y 9,38 % de tasa de falsas acciones).
- Razonamiento multi-paso orientado a la compilacion de enmiendas normativas (v1 a v2) con verificacion por ejecucion.
- Compilacion verificada por ejecucion en sandbox AST determinista sobre casos emparejados.
- Capacidades generales heredadas del modelo base: instrucciones estrictas (IFEval 42/42), razonamiento (MMLU-Pro 81,5 %) y matematicas (GSM8K 96,0 %).
- Capacidades multilingues: limitadas al ingles segun la model card; no se declaran otros idiomas.
- Capacidades especiales: modo de compilacion de politicas con salida ejecutable, delimitadores propios de Gemma-4 (`<|call|>`, `<|"|>`) preservados durante la inferencia.

## Casos de uso

- Compilacion de normativa a codigo ejecutable: dado un reglamento o estatuto en texto, el adaptador lo traduce a una funcion Python determinista `decide(case)` que puede ejecutarse en un sandbox AST; es adecuado porque su entrenamiento se centra en esa tarea y ha alcanzado un 100 % de Family-Macro B1 en el conjunto dev seed 303 y en 17 estatutos federales reales (eCFR + Catala).
- CI/CD de politicas (policy CI/CD): en un pipeline de control de cambios normativos, el modelo compila la version v1 y la v2 de una politica y el sistema ejecuta ambas sobre casos emparejados para detectar cambios de comportamiento no deseados; encaja porque la evaluacion se hace por ejecucion, no por inspeccion manual.
- Auditoria y verificacion de enmiendas regulatorias: para equipos legales o de compliance que necesitan demostrar que una enmienda solo afecta a los casos previstos, el modelo genera el codigo de ambas versiones y el sandbox produce evidencia reproducible.
- Asistentes de tool use con baja tasa de falsas acciones: en entornos donde una accion erronea tiene coste alto, el adaptador reduce la tasa de falsas acciones del 28,13 % al 9,38 % respecto al modelo base en Tool-Use-80, lo que lo hace util para agentes que deciden si invocar una herramienta.
- Generacion de codigo Python restringido para reglas de negocio: el modelo puede producir funciones de decision acotadas a un subconjunto seguro de Python, utiles para motores de reglas internos donde no se quiere codigo arbitrario.
- Evaluacion comparativa de modelos de compilacion de politicas: investigadores que trabajan en compilacion de normativa pueden usar este adaptador como referencia reproducible, con revisiones y hashes fijados y un conjunto de evaluacion publico (PolicyForge Tool-Use-80, dev seed 303, real statutes).
- Prototipado de agentes con razonamiento multi-paso en dominio normativo: el adaptador conserva capacidades generales del modelo base (IFEval 42/42, MMLU-Pro 81,5 %) y anade la especializacion en compilacion, por lo que sirve para prototipos que combinan instrucciones estrictas y decisiones verificables.

## Benchmarks y rendimiento

Resultados declarados por el autor (evaluaciones greedy offline, zero-shot, batch 64, limite de 1.024 tokens, sin prefix caching):

| Metrica | Base E0 | v9_4_r32 s303 | Delta vs Base |
|---|---:|---:|---|
| Tool-Use-80, precision global | 0,8875 (71/80) | 0,9625 (77/80) | +7,50 pp (6W/0L, McNemar p=0,03125, superior) |
| Tool-Use-80, tasa de falsas acciones (menor es mejor) | 0,2813 (28,13 %) | 0,0938 (9,38 %) | -18,75 pp |
| dev seed 303 B1 (120 enmiendas) | 0,9896 | 1,0000 | +1,04 pp |
| real_statutes B1 (17 eCFR + Catala) | 1,0000 | 1,0000 | 0,00 pp (paridad) |
| B6 IFEval (42 estrictos) | 1,0000 (42/42) | 1,0000 (42/42) | 0,00 pp |
| B6 MMLU-Pro (200) | 0,8000 (160/200) | 0,8150 (163/200) | +1,50 pp |
| B6 GSM8K (200) | 0,9750 (195/200) | 0,9600 (192/200) | -1,50 pp (p=0,25) |
| screen_v2 B1 (24 enmiendas) | 0,7500 | 0,7344 | -1,56 pp |
| dev-hard@2048 B1 | 0,9400 | 0,8420 | -9,80 pp |

Los datos de benchmark proceden del model-index declarado por el autor y no estan verificados de forma independiente. Las filas de GSM8K, screen_v2 y dev-hard@2048 se presentan en la model card como divulgacion honesta de degradaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un adaptador LoRA sobre un modelo base de 31B, los requisitos de VRAM vienen determinados por el modelo base y su cuantizacion (no declarada).
- GPU recomendadas: la evaluacion del autor se ejecuto en una RTX 6000 PRO con el entorno halo:vllm-0.32.0-1.3.0. No se declaran otras GPU recomendadas.
- Cabe en GPU de consumo: no disponible. Un modelo base de 31B en precision completa no cabe en GPU de consumo tipicas; con cuantizacion podria caber en GPU de 24 GB o superiores, pero no se aportan datos que lo confirmen.
- Opciones de despliegue: el autor usa vLLM (version 0.32.0 con Halo 1.3.0). No se declaran otras opciones (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Solo se indica el ajuste de evaluacion (batch 64, limite de 1.024 tokens, sin prefix caching).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolicyForge Gemma-4-31B v94-r32 (este) | Adaptador sobre 31B | No disponible | Tool-Use-80 96,25 %; MMLU-Pro 81,5 %; GSM8K 96,0 % | Apache-2.0 | Hugging Face (adaptador PEFT, 32 descargas) |
| google/gemma-4-31B-it (base) | 31B | No disponible | Tool-Use-80 88,75 %; MMLU-Pro 80,0 %; GSM8K 97,5 % | Apache-2.0 | Hugging Face |
| Otros adaptadores de la White Circle Halo Competition 2026 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoria (compilacion de politicas a codigo ejecutable) no esta disponible en la informacion proporcionada. El unico punto de comparacion documentado es el modelo base google/gemma-4-31B-it, frente al cual el adaptador mejora la calibracion de tool use y mantiene o mejora ligeramente MMLU-Pro, con una ligera degradacion en GSM8K y en los conjuntos dev-hard@2048 y screen_v2.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al heredar el modelo base Gemma-4-31B-it, hereda tambien los sesgos de este.
- Riesgo de alucinacion: no se cuantifica. En tareas de compilacion de politicas el riesgo se mitiga parcialmente mediante verificacion por ejecucion en sandbox, pero la salida del modelo no esta garantizada como correcta sin esa verificacion.
- Limitaciones de contexto o idioma: el modelo esta orientado al ingles segun la model card; no se declaran otros idiomas. Las evaluaciones usan un limite de 1.024 tokens y existe una prueba dev-hard@2048 con degradacion de -9,80 pp respecto al base, lo que sugiere perdida de rendimiento en contextos largos.
- Restricciones de licencia: Apache-2.0 en el adaptador; el uso comercial queda sujeto tambien a los terminos del modelo base google/gemma-4-31B-it.
- Caveats para produccion: los resultados de benchmark son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index). El adaptador depende de una revision concreta del modelo base (842da3794eaa0b77d5f08bae87a17459d91ff475) y de una revision fijada del adaptador (fe88e28f67a7c787aeb6e3f312e71592fec1b83f), por lo que cambios de revision pueden alterar el comportamiento. La evaluacion se hizo con delimitadores especiales de Gemma-4 preservados (`skip_special_tokens=False`), lo que exige configuracion cuidadosa en produccion. Se documentan degradaciones en GSM8K (-1,50 pp), screen_v2 (-1,56 pp) y dev-hard@2048 (-9,80 pp). El numero de descargas (32) y likes (0) es bajo, lo que limita la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreku/policyforge-gemma4-31b-v94-r32
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/shreku/policyforge-v94-onpolicy-gemma4
- Framework White Circle Halo: https://github.com/whitecircle/halo
- Rama de envio del autor: https://github.com/shrreku/halo/tree/sub/ft-gemma
- Writeup e laboratorio interactivo: https://policyforges.lovable.app
- Space unificado: https://huggingface.co/spaces/shreku/policyforge
- Publicacion en X: https://x.com/shreyashh_s/status/2132383173707489483
