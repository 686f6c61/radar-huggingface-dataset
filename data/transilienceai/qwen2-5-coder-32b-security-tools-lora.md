# transilienceai/qwen2.5-coder-32b-security-tools-lora

## Resumen

`qwen2.5-coder-32b-security-tools-lora` es un adaptador LoRA (entrenado como QLoRA sobre una base cuantizada a 4 bits) publicado por transilienceai para el modelo Qwen2.5-Coder-32B-Instruct. Su objetivo declarado es ensenar al modelo los playbooks internos de pruebas de seguridad y las interfaces de linea de comandos exactas de 52 herramientas de seguridad propias. El adaptador se distribuye junto con el dataset reproducible byte a byte, la configuracion de entrenamiento, el arnes de evaluacion y los volcados crudos de resultados.

El interes de esta publicacion no reside en su rendimiento, sino en su caracter de resultado negativo documentado. El propio autor advierte que no lo usa en produccion y que el modelo base, sin adaptador pero con un resumen de herramientas en el prompt de sistema, supera al adaptador en todas las metricas medidas. El adaptador aprendio la forma de una respuesta de herramienta pero no las herramientas: no nombro ninguna herramienta real por si solo, invento dos y empeoro el anclaje incluso combinado con la solucion que si funciona.

La relevancia actual es metodologica: demuestra con datos y artefactos reproducibles que, para inyectar conocimiento factual acotado sobre interfaces de herramientas, un contexto generado a partir del AST de las herramientas (unas 1.7k tokens) resulta mas eficaz que el ajuste fino, y que el ajuste fino puede competir negativamente con los hechos presentes en el contexto. El adaptador tiene rango 16, 33.554M parametros entrenables (0.102% de los 32.76B del modelo base) y se distribuye en formato MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-32B-Instruct) con adaptador LoRA sobre proyecciones lineales |
| Parametros totales | 32.76B (modelo base); adaptador: 33.554M entrenables (224 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-32B-Instruct) |
| Tipos de cuantizacion | Base en 4 bits (MLX); adaptador en fp32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapters.safetensors, formato MLX; no es PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a las 7 proyecciones lineales de las capas 48 a 63 del modelo base Qwen2.5-Coder-32B-Instruct, en su conversion MLX a 4 bits. El entrenamiento es QLoRA: LoRA sobre una base cuantizada. Se realizo en un unico Mac Studio (M3 Ultra, 96 GB de memoria unificada) con `mlx 0.32.4` y `mlx-lm 0.32.2`. El checkpoint distribuido y evaluado es la iteracion 250. El adaptador no es compatible con `transformers` ni `peft` sin conversion previa.

Los datos de entrenamiento se construyen con `make_security_data.py --seed 0` a partir del repositorio `transilienceai/communitytools` (MIT) en el commit `95fdc12`, y se dividen en 186 registros de entrenamiento, 31 de validacion y 9 de test. Los registros de herramientas (40/5/7) se generan extrayendo con `ast` el docstring, el `ArgumentParser` y cada `add_argument`, sin intervencion de ningun LLM en la redaccion de los objetivos. Los registros de habilidades (146/26/2) provienen de los ficheros `SKILL.md` y hasta seis ficheros de referencia por habilidad, con objetivos recortados a 6.000 caracteres. Se aplica redaccion en el embudo de salida (IPs globales, cadenas con forma de secreto, pares clave/valor etiquetados y correos) y un escaneo de fugas con `residual_leaks: 0`.

## Capacidades

- Generacion de texto y razonamiento sobre codigo, heredados del modelo base Qwen2.5-Coder-32B-Instruct.
- Uso de herramientas (tool calling) en el sentido de generar invocaciones con flags y argumentos, aunque la evaluacion muestra que el adaptador no recupera las interfaces reales de las 52 herramientas objetivo.
- Planificacion y respuestas tipo playbook para tareas de pruebas de seguridad, derivadas de los ficheros `SKILL.md` del corpus.
- Anclaje (grounding) mediante un resumen de herramientas de 52 lineas generado desde el AST, que funciona mejor en el modelo base que en el adaptador.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Referencia metodologica para equipos de investigacion en IA: sirve como caso documentado y reproducible de resultado negativo al comparar ajuste fino frente a inyeccion de contexto para conocimiento factual acotado.
- Diseno de pipelines de anclaje de herramientas: el repositorio incluye `eval_security.py` con inventario AST, scorer, generador de resumen y runners de MLX y Ollama, reutilizable para medir si un modelo nombra herramientas reales y flags validas.
- Construccion de datasets reproducibles: `make_security_data.py` demuestra como generar registros de interfaz de herramientas desde el AST con redaccion de secretos y division por elemento fuente, patron aplicable a otros dominios con CLIs internas.
- Auditoria de riesgos de ajuste fino: el adaptador permite reproducir el fenomeno de que la forma aprendida compite con los hechos del contexto, util para justificar decisiones de arquitectura en sistemas de agentes.
- Formacion y docencia: como ejemplo practico de QLoRA en MLX sobre Apple Silicon, con configuracion completa, log de entrenamiento y consumo de memoria documentado.
- Evaluacion comparativa de modelos: el arnes y los volcados permiten contrastar Qwen2.5-Coder-32B con alternativas como Qwen3.6-35B-A3B MoE bajo el mismo digest de herramientas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 6 prompts de uso de herramientas con decodificacion greedy:

| Configuracion | Herramientas reales nombradas | Herramientas inventadas | Flags validas |
|---|---|---|---|
| Qwen2.5-Coder-32B base, sin contexto | 0 | 1 | 0 |
| Qwen2.5-Coder-32B base + digest de herramientas | 10 | 0 | 21 |
| + este LoRA, sin contexto | 0 | 2 | 0 |
| + este LoRA + digest de herramientas | 7 | 0 | 10 |
| Qwen3.6-35B-A3B MoE + digest (sin entrenamiento) | 10 | 0 | 18 |

Datos adicionales del autor: 8 de las 10 herramientas objetivo tenian su registro de interfaz en la division de entrenamiento; la respuesta del adaptador sobre NTLM fue una ficha de herramienta perfecta en el estilo de la casa para una herramienta inexistente (`ntlmv2-ntlmrelayx.py`), reutilizando el flag `--stdin` de la herramienta real.

## Requisitos de hardware

- VRAM/memoria estimada: el modelo base en 4 bits (MLX) requiere del orden de 18-20 GB de memoria unificada; el adaptador anade 134 MB en fp32. El entrenamiento se realizo con 96 GB de memoria unificada.
- GPU recomendadas: el adaptador esta en formato MLX, por lo que el entorno natural es Apple Silicon (M1/M2/M3/M4 con memoria unificada suficiente). Para CUDA seria necesaria conversion a PEFT y uso del modelo base en `transformers`.
- Cabe en GPU de consumo: el modelo base en 4 bits puede ejecutarse en GPUs con 24 GB (RTX 3090/4090) solo tras conversion de formato; en el ecosistema MLX, en Mac con 32 GB o mas.
- Opciones de despliegue: `mlx_lm` (load con `adapter_path`), runners de MLX y Ollama incluidos en `eval_security.py`. No compatible con vLLM ni TGI en su formato actual.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en el arnes (herramientas reales / flags validas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-Coder-32B + LoRA) | 32.76B + 33.554M | no disponible | 7 / 10 (con digest) | Apache-2.0 | Hugging Face, formato MLX |
| Qwen2.5-Coder-32B-Instruct base + digest | 32.76B | no disponible | 10 / 21 | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B MoE + digest | 35B (MoE) | no disponible | 10 / 18 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor declara explicitamente que no recomienda el adaptador para produccion y que no lo usa internamente.
- El adaptador no nombra ninguna herramienta real sin contexto y llega a inventar herramientas; con contexto rinde por debajo del modelo base.
- El ajuste fino empeora el anclaje: la forma de respuesta aprendida compite con los hechos presentes en el prompt de sistema.
- El adaptador es especifico de herramientas internas y de un corpus concreto; no generaliza a otras CLIs ni a otros dominios.
- Formato MLX no compatible con `transformers`/`peft` sin conversion; no se redistribuyen los pesos base.
- Idioma limitado al ingles; no se documentan evaluaciones multilingues.
- Riesgo de alucinacion de flags y nombres de herramienta, con implicaciones de seguridad si se usa para generar comandos ejecutables sin validacion.
- El corpus de entrenamiento contiene material de pruebas de penetracion; su uso debe ajustarse a autorizacion expresa y a la licencia Apache-2.0 del adaptador y MIT del repositorio de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/transilienceai/qwen2.5-coder-32b-security-tools-lora
- Articulo detallado (blog de comunidad): https://huggingface.co/blog/rkreddyp/context-beats-weights
- Resultado negativo relacionado (Loop Surgery): https://huggingface.co/transilienceai/loop-surgery
- Blog de Loop Surgery: https://huggingface.co/blog/rkreddyp/loop-surgery
- Modelo base (MLX 4-bit): https://huggingface.co/mlx-community/Qwen2.5-Coder-32B-Instruct-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Repositorio de herramientas: https://github.com/transilienceai/communitytools
