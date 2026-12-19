# tensorfiend/TuneLM-Halo-Competition-Nemotron-3-Nano-4B-V1-GRPO

## Resumen

NemoLM · TuneLM es un adaptador PEFT (LoRA) sobre el modelo base NVIDIA Nemotron-3-Nano-4B-BF16, desarrollado por el usuario tensorfiend para la competicion White Circle Halo. El modelo resuelve una tarea concreta de generacion de codigo musical: convierte descripciones en lenguaje natural (ingles) en programas Strudel ejecutables, es decir, codigo JavaScript para el entorno de live coding musical Strudel. El proyecto forma parte de la pista "ft-nemotron" de la competicion y su objetivo es medir el efecto del post-entrenamiento (SFT + GRPO) sobre un modelo base de 4B parametros mantenido fijo.

El modelo base es un hibrido Mamba-2/Transformer de NVIDIA orientado a razonamiento y codigo, con 4B parametros en BF16. El adaptador publicado se compone de dos fases: un adaptador SFT entrenado durante cuatro epocas sobre 2.526 pares Code2Music V1, y un adaptador GRPO entrenado con 17 actualizaciones offline sobre 33 grupos de cuatro candidatos. La relevancia actual reside en el uso de RL (GRPO) para mejorar el cumplimiento de restricciones simbolicas en generacion de codigo, un patron aplicable a otras tareas de code generation con verificacion automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Mamba-2 / Transformer (modelo base NVIDIA Nemotron-3-Nano-4B) |
| Parametros totales | 4B (modelo base); adaptadores LoRA sobre el base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos base en BF16; adaptadores PEFT) |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA en subcarpetas `sft/` y `grpo/`) |

## Arquitectura y entrenamiento

El modelo base NVIDIA Nemotron-3-Nano-4B-BF16 es un hibrido Mamba-2/Transformer de 4B parametros con capacidad de razonamiento, orientado a tareas de codigo. Sobre ese base se entrenan dos adaptadores LoRA en secuencia. Primero, un adaptador SFT entrenado durante cuatro epocas sobre 2.526 pares versionados del dataset Code2Music V1, que ensenan al modelo a traducir descripciones musicales en codigo Strudel. Despues, un adaptador GRPO entrenado con 17 actualizaciones offline sobre 33 grupos de cuatro candidatos con recompensas variables, generados por el propio checkpoint SFT seleccionado.

El orden de carga es critico: hay que cargar el base en la revision `dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f`, fusionar el adaptador `sft/` en el base BF16 y despues adjuntar el adaptador `grpo/` al modelo fusionado. Adjuntar el adaptador GRPO directamente al base original cambia el modelo evaluado. El tokenizador debe cargarse desde la misma revision del base y con la plantilla de chat de la competicion. El repositorio ocupa 0,2 GB, coherente con adaptadores LoRA y no con pesos completos.

## Capacidades

- Generacion de codigo Strudel a partir de descripciones musicales en ingles (pitches, ritmos, instrumentos, tempo).
- Razonamiento y codificacion orientados a programas pequenos con cierre de bloques de codigo valido.
- Cumplimiento de formato de salida exigido por la competicion (bloque de codigo ejecutable).
- Capacidad de razonamiento heredada del base Nemotron-3-Nano (hibrido Mamba-2/Transformer).
- Soporte multilingue: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de loops musicales para live coding: el modelo produce codigo Strudel editable a partir de una descripcion textual, adecuado para musicos que quieren un punto de partida rapido en el entorno Strudel.
- Prototipado de arreglos y sketches: permite generar bocetos de arreglos (instrumentos, tempo, patrones ritmicos) que el usuario refina manualmente en el editor de Strudel.
- Evaluacion de post-entrenamiento con RL: sirve como caso de estudio reproducible de como GRPO mejora el cumplimiento de restricciones simbolicas sobre un modelo de code generation de 4B.
- Verificacion simbolica de codigo generado: el modelo se integra en pipelines donde el codigo Strudel se valida con un evaluador restringido antes de ejecutarse, util para investigacion en generacion de codigo verificable.
- Educacion en programacion musical: el modelo puede convertir consignas sencillas en codigo Strudel para ensenar patrones y sintaxis del entorno.
- Replay de competicion y benchmarking: el repositorio incluye scripts de replay y un evaluador congelado, util para reproducir resultados y comparar variantes de adaptadores.
- Generacion de variantes musicales: el modelo puede muestrear alternativas de un mismo prompt para explorar diferentes arreglos, aprovechando el muestreo del base.

## Benchmarks y rendimiento

| Metrica | Base Nemotron-3-Nano-4B | NemoLM (SFT + GRPO) |
|---|---|---|
| Codigo Strudel ejecutable (benchmark V1, 134 prompts) | 0/134 | 123/134 (91,8%) |
| Restricciones musicales cumplidas | no disponible | 66/134 (49,3%) |

El benchmark congelado V1 consta de 134 prompts. Las ejecuciones greedy con semillas 42, 43 y 44 dieron conteos identicos. El benchmark reintenta respuestas limitadas una vez a 4.096 tokens de salida tras una primera pasada de 2.048 tokens. Estas son mediciones del propio participante; las restricciones musicales y el formato de respuesta son especificos de este benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 4B en BF16 requiere aproximadamente 8-10 GB de VRAM; los adaptadores LoRA anaden una cantidad marginal.
- GPU recomendadas: el autor entreno y evaluo en una unica H200; para inferencia son suficientes GPUs consumer de gama alta.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas de VRAM en BF16 (por ejemplo RTX 3090, 4070 Ti, 4080, 4090); con cuantizacion del base a 4-8 bits podria caber en 8 GB, aunque no se documentan recetas de cuantizacion.
- Opciones de despliegue: Transformers + PEFT (flujo documentado por el autor); vLLM o TGI no estan documentados para este adaptador; llama.cpp/Ollama no aplican directamente al formato PEFT sin fusionar y convertir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoLM · TuneLM (este) | 4B + LoRA | no disponible | Texto a codigo Strudel | NVIDIA Nemotron Open Model License | Hugging Face (adaptadores PEFT) |
| NVIDIA Nemotron-3-Nano-4B-BF16 (base) | 4B | no disponible | Razonamiento y codigo general | NVIDIA Nemotron Open Model License | Hugging Face |
| Modelos de code generation de 4B (p. ej. familia Qwen-Coder) | ~4B | no disponible en esta ficha | Codigo general | variable | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a alternativas en la informacion proporcionada. La comparativa con el base es la unica medicion directa disponible (0/134 frente a 123/134 en codigo ejecutable).

## Limitaciones y advertencias

- El modelo emite texto (codigo Strudel); la sintesis de audio la realiza Strudel o un reproductor compatible por separado.
- Un programa puede pasar la verificacion simbolica y aun asi fallar al renderizarse en un reproductor concreto o con un sonido ausente.
- Programas ejecutables pueden no cumplir la estructura musical solicitada o resultar repetitivos (solo 49,3% de cumplimiento de restricciones musicales en el benchmark).
- Solo soporta ingles.
- El orden de carga de adaptadores es critico: cargar `grpo/` directamente sobre el base sin fusionar `sft/` invalida la evaluacion.
- Licencia NVIDIA Nemotron Open Model License: revisar terminos antes de uso comercial; los terminos de los datasets se documentan por separado.
- Cargar el codigo generado a traves de un evaluador Strudel restringido y revisarlo antes de usarlo en otros entornos.
- Riesgo de alucinacion en codigo: el modelo puede generar construcciones Strudel invalidas o sonidos inexistentes.
- Los resultados de benchmark son mediciones del participante y especificos de la competicion; no son directamente extrapolables a otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorfiend/TuneLM-Halo-Competition-Nemotron-3-Nano-4B-V1-GRPO
- Modelo base NVIDIA Nemotron-3-Nano-4B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset SFT Code2Music: https://huggingface.co/datasets/tensorfiend/code2music/tree/d187a7fa8f5b4791b2462fe92fbcd5656807621b
- Dataset GRPO: https://huggingface.co/datasets/tensorfiend/TuneLM-Halo-Competition-Code2Music-V1-GRPO
- Benchmark congelado: https://huggingface.co/datasets/tensorfiend/code2music/blob/d187a7fa8f5b4791b2462fe92fbcd5656807621b/rl/benchmark.jsonl
- Writeup y resultados (Space): https://huggingface.co/spaces/tensorfiend/NemoLM-Halo-Competition
- Checksums y procedencia de adaptadores: https://huggingface.co/tensorfiend/TuneLM-Halo-Competition-Nemotron-3-Nano-4B-V1-GRPO/blob/42dd9615ff66e4524c2c2d140efeb29589c46e60/release.json
- Evaluador congelado (archivo): https://huggingface.co/tensorfiend/TuneLM-Halo-Competition-Nemotron-3-Nano-4B-V1-GRPO/resolve/0668de17cba2b4ed04e32a4e34f5866ec24d5003/eval/frozen-evaluator.zip
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Perfil del lider del equipo: https://github.com/shanmukh05
