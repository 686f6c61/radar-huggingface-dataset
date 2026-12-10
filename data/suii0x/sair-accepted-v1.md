# suii0x/sair-accepted-v1

## Resumen

SAIR-Modular (`accepted_v1`) es un modelo neuronal de 11,5 millones de parametros desarrollado por el usuario suii0x para resolver la SAIR Foundation Modular Arithmetic Challenge. La tarea consiste en calcular directamente (a × b) mod p a partir de los operandos crudos (a, b, p), sin reduccion previa de operandos en el host, sin composicion multipaso de modelos y sin aritmetica exacta externa. El modelo se publica como una solucion conforme a las reglas del reto, con un pipeline de inferencia estrictamente verificado.

Arquitectonicamente es un `ScratchpadDecoder`: un transformer causal Pre-LN de 8 capas con `d_model=384`, 8 cabezas de atencion y `dim_ff=1024`, que suma 11.485.604 parametros. Utiliza una representacion en base 16 con scratchpad de Horner cociente-primero, con longitudes fijas de trabajo (`WA=24`, `WP=8`), prompt de 60 tokens, generacion de 985 tokens y secuencia total de 1045 tokens, cubriendo los niveles 1 a 4 del reto (primos p < 2^32 y operandos crudos de hasta 96 bits).

Su relevancia es acotada pero interesante: demuestra que un transformer pequeno, entrenado en una sola RTX 4070 durante aproximadamente 65 minutos, puede aprender aritmetica modular de precision arbitraria mediante un scratchpad explicito, alcanzando un 64,5% de exactitud media en primos no vistos de los niveles 1 a 4. No es un modelo de proposito general ni un LLM conversacional; es un artefacto de investigacion sobre razonamiento algoritmico en redes neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Pre-LN (`ScratchpadDecoder`), 8 capas |
| Parametros totales | 11.485.604 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1045 tokens (`SEQ_LEN`) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; opera sobre cadenas hexadecimales) |
| Licencia | no disponible |
| Formato de pesos | `weights.pt` (PyTorch), alojado fuera del repositorio de GitHub y gestionado via Hugging Face Hub |

## Arquitectura y entrenamiento

El modelo es un transformer causal con normalizacion Pre-LN de 8 capas, `d_model=384`, 8 cabezas de atencion y capa feed-forward de dimension 1024. La entrada se tokeniza exclusivamente como cadenas hexadecimales mediante `format(n, "x")`, sin operadores `%` ni `divmod` en el codigo de inferencia (`model.py`). La generacion es greedy con cache KV, sin restricciones, a partir de los operandos crudos (a, b, p). La respuesta se lee en un offset fijo (`R_OFF = 976`) sin aritmetica en el host ni bucles de realimentacion del modelo.

El entrenamiento se realizo durante 15.000 pasos en una unica RTX 4070 en precision bf16, con tamano de batch efectivo de 64 (batch 16 × acumulacion de gradientes 4), learning rate 6e-4 y evaluacion cada 2.500 pasos sobre 50 casos por nivel. El tiempo total fue de aproximadamente 65 minutos. La representacion interna es un scratchpad de Horner cociente-primero en base 16, lo que obliga al modelo a materializar los pasos intermedios de la multiplicacion y la reduccion modular. El analisis de errores (`diagnose_errors.py`, 50 casos no vistos por nivel) muestra cero errores en la multiplicacion parcial (m), la acumulacion (t) y la resta (acc); el 100% de los errores restantes (83/83) son errores de off-by-1 en el cociente (q) de un solo paso.

## Capacidades

- Calculo directo de (a × b) mod p a partir de operandos crudos de hasta 96 bits, con primos p < 2^32.
- Razonamiento aritmetico multi-paso mediante scratchpad explicito en base 16.
- Generacion autoregresiva con cache KV y decodificacion greedy determinista.
- Tokenizacion puramente hexadecimal, sin dependencia de aritmetica exacta en el host.
- Lectura de respuesta en offset fijo, lo que permite un pipeline de inferencia reproducible.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni soporte multilingue de lenguaje natural.

## Casos de uso

- Verificacion de conformidad en retos de aritmetica neuronal: sirve como referencia de implementacion estricta para la SAIR Foundation Modular Arithmetic Challenge, ya que su `model.py` elimina todo calculo auxiliar en el host y permite auditar la solucion paso a paso.
- Investigacion sobre scratchpads y razonamiento algoritmico: el modelo permite estudiar como un transformer pequeno aprende a materializar pasos intermedios de Horner en base 16, con un analisis de errores que aisla el fallo en el cociente (q) frente a multiplicacion, acumulacion y resta.
- Reproduccion de experimentos en hardware de consumo: con 11,5 millones de parametros y un entrenamiento de 65 minutos en una RTX 4070, es viable repetir el pipeline completo (`train_accepted.py`) en una unica GPU consumer para estudiar variantes de representacion o de curriculum.
- Docencia y divulgacion sobre aritmetica modular en redes neuronales: el modelo y sus scripts de diagnostico (`diagnose_errors.py`) permiten ilustrar por que la reduccion modular es mas dificil que la multiplicacion para un transformer, con tasas de exactitud por nivel (100%, 50%, 70%, 38%).
- Base para extensiones a primos mayores: al cubrir niveles 1 a 4 con operandos de hasta 96 bits, sirve como punto de partida para experimentar con `WA`, `WP` y `GEN_LEN` superiores y medir el coste en exactitud y longitud de contexto.
- Analisis de robustez de decodificacion greedy con offset fijo: el esquema de lectura en `R_OFF = 976` es un caso de estudio sobre como fijar la posicion de respuesta afecta a la estabilidad de la generacion en tareas aritmeticas.

## Benchmarks y rendimiento

Resultados de exactitud (exact match) sobre primos no vistos, tras 15.000 pasos, comparados con un control de pesos aleatorios:

| Nivel | Exact match (primos no vistos) | Control con pesos aleatorios |
|---|---|---|
| Nivel 1 | 100,0% | 0,0% |
| Nivel 2 | 50,0% | 0,0% |
| Nivel 3 | 70,0% | 0,0% |
| Nivel 4 | 38,0% | 0,0% |
| Media niveles 1-4 | 64,5% | 0,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 para los 11,5 millones de parametros, mas el coste del cache KV para una secuencia de 1045 tokens (despreciable en la practica).
- GPU recomendadas: cualquier GPU consumer moderna; el entrenamiento documentado se realizo en una RTX 4070. Para inferencia basta una GPU con soporte bf16 o incluso CPU.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4070, etc.) y en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Opciones de despliegue: PyTorch nativo con `model.generate` y cache KV; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `weights.pt` no es directamente compatible con esos runners sin conversion.
- Latencia y throughput: no disponibles de forma agregada; la generacion es greedy de hasta 985 tokens por consulta, lo que domina el coste frente al tamano del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Exactitud reportada | Licencia |
|---|---|---|---|---|---|
| SAIR-Modular (`accepted_v1`) | 11.485.604 | 1045 tokens | Scratchpad transformer, base 16, Horner cociente-primero | 64,5% media niveles 1-4 | no disponible |
| MCSC `recurrent-raw` (`MAC01-T00008`) | no disponible | no disponible | Scratchpad transformer autoregresivo de un solo modelo | no disponible en esta ficha | no disponible |
| Control con pesos aleatorios | 11.485.604 | 1045 tokens | Misma arquitectura, sin entrenamiento | 0,0% en todos los niveles | no aplica |

La model card cita explicitamente la submission de MCSC (`MCarreira/recurrent-raw`, commit `f9a757ab5c52d12f0beb6fc76b43a9ff326f327f`) como inspiracion del paradigma de scratchpad autoregresivo. No se dispone de datos de rendimiento de esa submission en la informacion proporcionada.

## Limitaciones y advertencias

- Exactitud insuficiente para uso productivo: 64,5% de media y solo 38% en el nivel 4; no es fiable como calculadora modular.
- El 100% de los errores restantes son off-by-1 en el cociente (q) de un solo paso, lo que sugiere una limitacion estructural del esquema de representacion o del entrenamiento, no un fallo aleatorio.
- El modelo solo cubre primos p < 2^32 y operandos de hasta 96 bits; fuera de ese rango no hay garantia de comportamiento.
- No es un modelo de lenguaje: no procesa texto natural, no soporta tool calling ni agentes, y su tokenizacion es exclusivamente hexadecimal.
- Longitud de contexto fija de 1045 tokens con lectura de respuesta en offset fijo (`R_OFF = 976`); cualquier cambio en el formato de entrada o en la longitud de la secuencia requiere reentrenamiento.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- El repositorio de Hugging Face figura con 0 GB y sin descargas ni likes; los pesos (`weights.pt`) se gestionan por separado, por lo que hay que verificar su disponibilidad real antes de desplegar.
- Riesgo de alucinacion en el sentido aritmetico: el modelo puede generar una respuesta sintacticamente valida pero incorrecta sin senal de incertidumbre.
- No se han publicado evaluaciones de sesgo; al no tratar lenguaje natural, los sesgos sociales tipicos no aplican, pero si el sesgo inductivo hacia el formato de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suii0x/sair-accepted-v1
- Repositorio de referencia citado (MCSC): https://github.com/MCarreira/recurrent-raw (commit `f9a757ab5c52d12f0beb6fc76b43a9ff326f327f`, segun la model card)
- SAIR Foundation Modular Arithmetic Challenge: no disponible en la informacion proporcionada
- Scripts de entrenamiento y diagnostico (`train_accepted.py`, `diagnose_errors.py`, `model.py`): referenciados en la model card, sin URL directa disponible
