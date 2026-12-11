# shriom23/Tessera-4B

## Resumen

Tessera-4B v4 es un modelo hibrido multimodal desarrollado por el usuario shriom23, orientado especificamente a la resolucion de tareas de ARC-AGI-2 (Abstraction and Reasoning Corpus). Combina un backbone de lenguaje Qwen3-4B, preentrenado sobre rejillas de digitos unicos por sorokin, con un codificador visual 2D denominado Paired-Delta Grid-JEPA de 12 capas y un proyector MLP con compuerta `tanh`. El objetivo es inyectar sesgo inductivo espacial 2D en un LLM de texto puro, que de otro modo lee las rejillas ARC como cadenas planas separadas por saltos de linea.

El modelo parte de `sorokin/qwen3_4b_grids15_sft139` y anade cuatro soft-tokens visuales compactos delante de las embeddings del prompt de texto. Cuenta con 3.633.593.856 parametros totales en pesos `bfloat16` y un repositorio de 7,3 GB. La licencia es Apache 2.0 y la libreria de referencia es transformers.

Su relevancia radica en que demuestra una mejora medible frente al modelo base en un conjunto controlado de 15 tareas de evaluacion ARC-AGI-2, con un incremento de Pass@2 del 3,85% al 11,54% y de la precision media por celda del 49,58% al 65,47%. No es un modelo de proposito general: esta disenado para razonamiento sobre rejillas 2D de colores enteros del 0 al 9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: codificador visual 2D Grid-JEPA (12 capas, transformer Pre-LN) + proyector MLP con compuerta `tanh` + backbone Qwen3-4B |
| Parametros totales | 3.633.593.856 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone fusionado) y `jepa_projector.pt` (PyTorch) para codificador y proyector |

## Arquitectura y entrenamiento

La arquitectura consta de tres etapas. Primero, un `GridJEPAEncoder` que rellena cada rejilla ARC hasta 30x30 (colores 0-9 mas un token de padding 10), combina embeddings de color de 256 dimensiones con embeddings de fila y columna de 128 dimensiones y cuatro tokens de consulta `rule_pool` aprendibles, y procesa todo con un transformer encoder Pre-LN de 12 capas (`d_model=256`, 8 cabezas, FFN de 1024, activacion GELU). Sobre cada par de demostracion calcula un delta latente JEPA (salida menos entrada) y lo agrega por media para obtener un latente de transformacion a nivel de tarea de forma `[B, 4, 256]`.

Segundo, un `JEPAProjector` de dos capas MLP (256 -> 2560 -> GELU -> 2560) que mapea los latentes al espacio oculto de Qwen3-4B, escalado por una compuerta escalar aprendible `tanh(gate)`, que convergio a +0,0770 en la version v4. Tercero, el backbone `Qwen3-4B` adaptado con SFT multimodal y GRPO filtrado, fusionado en pesos `bfloat16` independientes. Los cuatro soft-tokens visuales se concatenan delante de las embeddings de texto.

El entrenamiento parte del checkpoint `sorokin/qwen3_4b_grids15_sft139`, con tokenizacion de digitos unicos 0-9 y formato ChatML. La model card no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset. El codificador y el proyector permanecen congelados durante el test-time training (TTT) por tarea, con una tasa de aprendizaje recomendada de 3e-5 y 8 pasos o 32 secuencias aumentadas con D8.

## Capacidades

- Razonamiento sobre rejillas 2D de ARC-AGI y ARC-AGI-2 con colores enteros del 0 al 9 y tamanos de 1x1 a 30x30.
- Codificacion de transformaciones espaciales mediante latentes JEPA calculados sobre pares de demostracion.
- Generacion de texto y razonamiento sobre el backbone Qwen3-4B, con etiquetas think heredadas del modelo base.
- Test-time training por tarea con congelacion de anclas visuales y sin fuga de objetivos.
- Decodificacion greedy con 4 vistas de aumento D8.
- Compatibilidad con ensamblados de dos modelos (NVARC+ Pass B junto al modelo base en Pass A).
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision general, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion en ARC-AGI-2: evaluacion controlada de un pipeline neuro-simbolico con TTT y decodificacion D8 sobre tareas de abstraccion y razonamiento, comparando directamente contra el checkpoint base.
- Ensamblados de diversidad (NVARC+): uso como segundo modelo en Pass B (Deficit-First + Multimodal Turbo-DFS) junto al modelo base en Pass A, aprovechando la complementariedad de errores entre ambos.
- Estudio de sesgo inductivo 2D: comparacion de un LLM que lee rejillas planas frente al mismo backbone con inyeccion de latentes espaciales, aislando el efecto del codificador JEPA.
- Prototipado de TTT congelado: banco de pruebas para estrategias de ajuste por tarea que mantienen congelados el codificador visual, el proyector y las embeddings de tokens.
- Generacion de transformaciones de rejillas: sintesis de rejillas de salida a partir de pares de demostracion en tareas de transformacion de color, simetria o rejilla.
- Analisis de latentes de transformacion: extraccion de los latentes `[B, 4, 256]` para estudiar como representa el codificador las reglas de cada tarea.
- Evaluacion de robustez de parseo: medicion de la tasa de rejillas validas generadas (98,08% en el conjunto de evaluacion) en pipelines de validacion automatica.

## Benchmarks y rendimiento

Resultados de la ablacion controlada sobre 15 tareas de evaluacion ARC-AGI-2 (26 rejillas de test), con 8 pasos de TTT, decodificacion greedy D8 de 4 vistas y semillas identicas en dos GPU T4:

| Metrica | Sorokin Base (`sft139`) | Tessera-4B v4 | Delta |
|---|---|---|---|
| Pass@2 exacto (rejillas) | 3,85% (1/26) | 11,54% (3/26) | 3,0x (+7,69%) |
| Puntuacion oficial ARC | 0,5/15 (3,33%) | 2,5/15 (16,67%) | +2,0 tareas |
| Precision media por celda | 49,58% | 65,47% | +15,89% |
| Tasa de parseo valido | 97,12% | 98,08% | +0,96% |
| Tiempo total (15 tareas) | 174,7 min | 147,6 min | 27,1 min menos |

Tessera-4B v4 resolvio las tareas `135a2760` (1/1), `1818057f` (1/1) y `221dfab4` (1/2), mientras que el modelo base solo resolvio `221dfab4` (1/2). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en `bfloat16` del backbone de 3,63 mil millones de parametros ocupan aproximadamente 7,3 GB; con cache de activaciones y el codificador JEPA se recomienda al menos 16 GB de VRAM.
- GPU recomendadas: la evaluacion publicada se realizo en dos GPU T4; tambien es adecuado en A100, H100, RTX 4090 o RTX 3090.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM en `bfloat16`; con cuantizacion adicional cabria en 12 GB, aunque no se documentan pesos cuantizados.
- Opciones de despliegue: transformers con `attn_implementation="sdpa"` y carga mediante `AutoModelForCausalLM`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el pipeline completo (TTT de 8 pasos y decodificacion D8 de 4 vistas) tardo 147,6 minutos en 15 tareas en dos T4, es decir, aproximadamente 9,8 minutos por tarea en ese entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Pass@2 ARC-AGI-2 (15 tareas) |
|---|---|---|---|---|---|
| Tessera-4B v4 | 3,63 B | no disponible | Grid-JEPA + Qwen3-4B | Apache 2.0 | 11,54% |
| sorokin/qwen3_4b_grids15_sft139 | ~4 B | no disponible | Qwen3-4B con SFT en rejillas | no disponible | 3,85% |
| Qwen3-4B (base general) | ~4 B | no disponible | LLM de texto puro | Apache 2.0 | no disponible |

La comparativa se limita al modelo base y su ancestro comun, ya que la informacion disponible no incluye otros sistemas especializados en ARC-AGI-2 con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Optimizado exclusivamente para razonamiento sobre rejillas 2D de ARC-AGI-2 (1x1 a 30x30, colores enteros 0-9); no esta pensado para chat general en ingles.
- El rendimiento absoluto es bajo: 2,5 de 15 tareas resueltas y 11,54% de Pass@2, insuficiente para uso en produccion como solucion general de ARC.
- La evaluacion se realizo sobre solo 15 tareas y 26 rejillas de test, una muestra muy reducida que limita la significacion estadistica de las mejoras.
- Riesgo de sobreajuste durante el TTT: la model card recomienda tasas de aprendizaje conservadoras (3e-5) y congelar el codificador, el proyector y las embeddings para evitar la deriva de la alineacion texto-visual.
- Riesgo de fuga de objetivos si no se excluye el par de demostracion reservado al calcular los latentes JEPA.
- Idiomas: solo ingles segun la model card; no se documentan capacidades multilingues.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint de sorokin deben verificarse de forma independiente.
- No se documentan sesgos conocidos ni resultados de benchmarks generales; la ausencia de datos impide evaluar su comportamiento fuera del dominio de rejillas.
- Requiere codigo externo (`tessera_jepa`) para cargar el codificador y el proyector, no incluido en la libreria transformers estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shriom23/Tessera-4B
- Modelo base: https://huggingface.co/sorokin/qwen3_4b_grids15_sft139
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- ARC-AGI-2: https://arcprize.org/arc-agi/2/
