# SamuFlore/PlayShift-Qwen3-8B-TDL

## Resumen

PlayShift-Qwen3-8B-TDL es un adaptador LoRA publicado por SamuFlore sobre el modelo base Qwen/Qwen3-8B, orientado a agentes que juegan a entornos interactivos. Forma parte del proyecto PlayShift, una evaluacion emparejada de cambio de capacidad y transferencia entre juegos en agentes basados en LLM. El adaptador se entrena con el metodo PlayShift-TDL mediante ajuste supervisado sobre 4.639 ejemplos de decision extraidos de 187 trayectorias ganadoras verificadas por entorno en cuatro juegos: binary maze, minigrid, sokoban y zelda.

El modelo resuelve el problema de que un LLM generico rinda de forma pobre cuando debe emitir acciones validas y encadenar decisiones en entornos de juego con reglas estrictas. Con el adaptador, la tasa de exito en 90 niveles de test emparejados pasa de 13/90 (14,4%) a 47/90 (52,2%), una mejora de +37,8 puntos porcentuales con un intervalo de confianza del 95% de [27,8; 46,7], manteniendo el prompt inicial fijo y reduciendo un 73,9% los tokens de inferencia registrados. Es relevante porque cuantifica tanto la ganancia de capacidad como la transferencia a un juego no visto (lode runner), donde el resultado se mantiene en 2/18.

El adaptador ocupa 0,7 GB en el repositorio, se distribuye en formato PEFT/safetensors y se aplica sobre los pesos originales de Qwen3-8B, por lo que su coste de almacenamiento y despliegue es bajo frente a un ajuste completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B |
| Parametros totales | No disponible (adaptador LoRA con r=64 sobre todas las proyecciones lineales del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Configuracion LoRA declarada: r=64, lora_alpha=128, lora_dropout=0.05, aplicada a las proyecciones q, k, v, o, gate, up y down. Checkpoint seleccionado: step 300.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer autoregresivo denso de 8.000 millones de parametros. El entrenamiento es un ajuste supervisado con LoRA (metodo denominado PlayShift-TDL) sobre 4.639 ejemplos de decision procedentes de 187 trayectorias de profesor ganadoras y verificadas por el propio entorno, repartidas entre cuatro juegos de origen: binary maze, minigrid, sokoban y zelda. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos adicionales fuera de esas trayectorias.

La innovacion metodologica del proyecto PlayShift es la evaluacion emparejada: se comparan modelo base y adaptador sobre los mismos 90 niveles de test con el prompt inicial fijado, lo que permite atribuir la mejora al adaptador y no a variaciones de muestreo. El checkpoint publicado corresponde al paso 300, seleccionado entre los pasos de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento orientado a la toma de decisiones secuenciales en entornos de juego.
- Emision de acciones validas y encadenamiento de decisiones multi-paso en entornos con reglas estrictas (maze, minigrid, sokoban, zelda).
- Reduccion del numero de tokens de inferencia necesarios para resolver niveles: -73,9% registrados respecto al modelo base.
- Capacidad de transferencia limitada a juegos no vistos: en lode runner (18 niveles held-out) mantiene 2/18, con 2 ganados y 2 perdidos.
- Capacidades del modelo base Qwen3-8B (generacion, codigo, matematicas, multilingue) no se documentan especificamente para este adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Investigacion en agentes de juego: el adaptador sirve como referencia reproducible para medir cambio de capacidad y transferencia entre entornos, ya que el proyecto PlayShift define una evaluacion emparejada con 90 niveles de test y prompt fijo.
- Entrenamiento de agentes para entornos de rejilla: puede usarse como punto de partida para sokoban, minigrid y laberintos binarios, donde el modelo emite acciones validas con una tasa de exito del 52,2% en test.
- Reduccion de coste de inferencia en agentes: la caida del 73,9% en tokens registrados permite desplegar agentes de juego con menor presupuesto de computo por episodio, relevante para bucles de decision largos.
- Estudio de transferencia out-of-distribution: el resultado en lode runner (2/18 sin mejora neta) sirve para analizar cuando un adaptador especializado no generaliza a mecanicas nuevas.
- Linea base para comparativas de metodos de ajuste: permite contrastar LoRA SFT frente a otras tecnicas (RL, DPO, ajuste completo) bajo el mismo protocolo de evaluacion.
- Prototipado de agentes de decision secuencial en entornos verificables: el adaptador puede integrarse en pipelines de evaluacion automatica donde cada accion se valida contra el entorno antes de continuar.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador (step 300) | Diferencia |
|---|---|---|---|
| Exito global (90 niveles emparejados) | 13/90 (14,4%) | 47/90 (52,2%) | +37,8 pp (IC 95% [27,8; 46,7]) |
| Niveles ganados / perdidos | - | 36 ganados / 2 perdidos | - |
| Tokens de inferencia registrados | Referencia | -73,9% | - |
| Lode runner held-out (18 niveles) | 2/18 | 2/18 | 0 pp (+2 / -2) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3-8B y de la cuantizacion elegida; el adaptador LoRA anade una sobrecarga minima (0,7 GB en disco en precision de entrenamiento). No se proporcionan cifras especificas en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un modelo de 8B, el despliegue tipico requiere GPU con al menos 16-24 GB de VRAM en precision reducida, aunque este dato no esta confirmado por el autor.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: la model card muestra carga mediante transformers y peft (AutoModelForCausalLM + PeftModel.from_pretrained). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles; el unico dato de eficiencia es la reduccion del 73,9% en tokens de inferencia registrados frente al modelo base.

## Comparativa con modelos similares

No se han documentado en la informacion disponible modelos comparables de la misma categoria (adaptadores LoRA para agentes en entornos interactivos). La unica comparacion cuantitativa disponible es contra el propio modelo base:

| Modelo | Parametros | Contexto | Exito en test (90 niveles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-8B (base) | 8B (aprox., no confirmado en la ficha) | No disponible | 13/90 (14,4%) | Apache 2.0 | Hugging Face |
| PlayShift-Qwen3-8B-TDL | Adaptador LoRA sobre 8B | No disponible | 47/90 (52,2%) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Transferencia limitada: en el juego held-out lode runner el adaptador no mejora al modelo base (2/18 en ambos), con 2 niveles ganados y 2 perdidos.
- Especializacion estrecha: el entrenamiento se limita a 4.639 ejemplos de decision de cuatro juegos concretos; el comportamiento fuera de esos entornos no esta caracterizado.
- Sin datos de sesgo, alucinacion o comportamiento multilingue en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B, tambien Apache 2.0 segun la ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en entornos sin transformers/peft.
- El checkpoint publicado es el paso 300; no se detalla la curva de entrenamiento ni la seleccion frente a otros pasos.
- La fecha de creacion del repositorio (2026-12-17) y la ausencia de pipeline declarado deben tenerse en cuenta al evaluar su madurez.

## Enlaces

- Hugging Face: https://huggingface.co/SamuFlore/PlayShift-Qwen3-8B-TDL
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper o blog del proyecto PlayShift: no disponible en la informacion proporcionada.
- Repositorio de codigo o demo: no disponible en la informacion proporcionada.
