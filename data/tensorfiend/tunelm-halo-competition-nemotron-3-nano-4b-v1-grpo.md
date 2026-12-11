# tensorfiend/TuneLM-Halo-Competition-Nemotron-3-Nano-4B-V1-GRPO

## Resumen

TuneLM-Halo-Competition-Nemotron-3-Nano-4B-V1-GRPO es un adaptador PEFT (LoRA) sobre el modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, desarrollado por el usuario tensorfiend para la competicion White Circle Halo. El modelo transforma descripciones en lenguaje natural de musica en codigo Strudel ejecutable y editable, es decir, convierte instrucciones musicales (notas, ritmos, instrumentos, tempo) en pequenos programas que un reproductor compatible puede interpretar. El problema que resuelve es el de la generacion de codigo musical simbolico a partir de texto, una tarea que exige mantener coherencia en las restricciones musicales y cerrar bloques de codigo validos.

La relevancia del modelo es doble: por un lado, demuestra que un modelo de 4B parametros con post-entrenamiento especifico (SFT + GRPO) puede pasar de un 0% de exito en formato de salida a un 91,8% de codigo ejecutable en un benchmark congelado de 134 prompts; por otro, documenta una receta reproducible de adaptacion LoRA sobre una arquitectura hibrida Mamba-2/Transformer con capacidad de razonamiento. El modelo base se mantiene fijo para que la comparacion mida el efecto del post-entrenamiento en esta tarea concreta.

El modelo se distribuye como dos adaptadores PEFT (sft/ y grpo/) que deben cargarse en orden: primero se fusiona sft/ en el base BF16 y despues se adjunta grpo/ al modelo fusionado. El repositorio ocupa 0,2 GB y esta pensado para inferencia en texto en ingles. La licencia es la NVIDIA Nemotron Open Model License, y el modelo base es la variante Nano de 4B de la familia Nemotron 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2/Transformer (modelo base Nemotron 3 Nano 4B) |
| Parametros totales | 4B (modelo base); adaptadores LoRA de tamano reducido (repo de 0,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark limita la salida a 4.096 tokens tras un primer pase de 2.048) |
| Tipos de cuantizacion | no disponible (el ejemplo de carga usa BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo se apoya en NVIDIA Nemotron-3-Nano-4B-BF16, una arquitectura hibrida que combina capas Mamba-2 con capas Transformer y que, segun la model card, tiene capacidad de razonamiento y esta orientada a tareas de codigo. Sobre esa base fija se aplica un post-entrenamiento en dos fases: primero un SFT de cuatro epocas con 2.526 pares versionados de Code2Music V1, y despues 17 actualizaciones offline de GRPO (Group Relative Policy Optimization) en Halo 1.3.0. El entrenador GRPO uso 33 grupos de cuatro candidatos con recompensas variables, generados por el propio checkpoint SFT seleccionado.

La innovacion principal no esta en la arquitectura del modelo base sino en la receta de adaptacion: se entrena con LoRA para poder muestrear alternativas y repetir evaluaciones en una sola GPU H200, y se mantiene el base fijo para aislar el efecto del post-entrenamiento. El resultado son dos adaptadores que deben cargarse secuencialmente (sft/ fusionado en el base y grpo/ adjunto despues); adjuntar el adaptador GRPO directamente al base original cambia el modelo evaluado y, por tanto, invalida la comparacion.

## Capacidades

- Generacion de codigo Strudel a partir de descripciones de musica en lenguaje natural.
- Razonamiento musical basico: seleccion de notas, ritmos, instrumentos y tempo segun la peticion.
- Generacion de texto orientada a codigo, heredada del modelo base Nemotron 3 Nano 4B.
- Cierre de bloques de codigo validos y respeto de un formato de salida requerido por la competicion.
- Capacidad de razonamiento del modelo base (segun la model card del base, "reasoning-capable").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (en).
- Capacidades especiales: generacion de codigo musical simbolico; el modelo emite texto y un reproductor Strudel compatible produce el audio por separado.

## Casos de uso

- Prototipado musical rapido: un compositor describe un loop ("bajo en La menor a 120 BPM con hi-hats en corcheas") y el modelo genera codigo Strudel editable que puede ejecutar y ajustar en el navegador.
- Educacion musical y de programacion: el modelo sirve para generar ejemplos de codigo musical que los estudiantes pueden leer, modificar y escuchar, uniendo conceptos de teoria musical y programacion.
- Generacion de variaciones y arreglos: dado un patron base descrito en texto, el modelo produce alternativas de instrumentacion o tempo que el usuario compara y selecciona.
- Integracion en herramientas de composicion asistida: el codigo generado puede insertarse en un editor Strudel o en un pipeline que renderice audio, con revision humana previa.
- Evaluacion de post-entrenamiento: como checkpoint de referencia para estudiar el efecto de SFT + GRPO sobre una tarea de codigo estructurado con restricciones verificables.
- Generacion de material didactico: produccion de fragmentos de codigo musical comentados para tutoriales o documentacion de librerias de audio.
- Pruebas de verificacion simbolica: el modelo permite construir bancos de pruebas donde se comprueba si el codigo generado es ejecutable y cumple restricciones musicales, util para investigar evaluacion de codigo.

## Benchmarks y rendimiento

Resultados sobre el benchmark congelado V1 de 134 prompts, con formato de salida obligatorio y ejecuciones greedy con semillas 42, 43 y 44 (los recuentos fueron identicos):

| Metrica | Modelo base | NemoLM (SFT + GRPO) |
|---|---|---|
| Codigo Strudel ejecutable | 0/134 (0%) | 123/134 (91,8%) |
| Restricciones musicales cumplidas | no disponible | 66/134 (49,3%) |

Notas: el benchmark reintenta las respuestas una vez, con un limite de 4.096 tokens de salida tras un primer pase de 2.048 tokens. Las mediciones son del propio participante y las restricciones musicales y el formato de respuesta son especificos de este benchmark. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el ejemplo de carga usa BF16, lo que para un modelo de 4B supone del orden de 8-9 GB solo en pesos, mas overhead de activaciones y cache KV; no se proporciona una cifra oficial.
- GPU recomendadas: el entrenamiento y la evaluacion se realizaron en una NVIDIA H200; para inferencia BF16 son adecuadas A100, H100 o GPUs consumer con al menos 12-16 GB de VRAM.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 16 GB o mas en BF16 (por ejemplo RTX 4080/4090), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: Transformers + PEFT (receta oficial de carga); no se documentan vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TuneLM-Halo-Competition-Nemotron-3-Nano-4B-V1-GRPO | 4B (base) + LoRA | no disponible | Texto a codigo Strudel | NVIDIA Nemotron Open Model License | Hugging Face (adaptadores PEFT) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | Proposito general / codigo | NVIDIA Nemotron Open Model License | Hugging Face |
| Alternativas de texto a codigo musical | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de texto a codigo musical en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; las peticiones en otros idiomas no estan cubiertas.
- El modelo emite texto (codigo Strudel); el audio lo produce un reproductor compatible por separado. Un programa puede pasar la verificacion simbolica y aun asi fallar al renderizarse en un reproductor concreto o con un sonido ausente.
- Incluso programas ejecutables pueden no respetar la estructura musical solicitada o resultar repetitivos; solo el 49,3% de los prompts del benchmark cumplieron todas las restricciones musicales comprobadas.
- Riesgo de alucinacion en la seleccion de instrumentos, tempo o estructura musical, y en la sintaxis del codigo generado.
- Las metricas del benchmark son mediciones del propio participante y las restricciones y el formato de respuesta son especificos de ese benchmark, por lo que no son directamente extrapolables a otros entornos.
- La licencia NVIDIA Nemotron Open Model License impone condiciones de uso; debe revisarse antes de cualquier uso comercial. Los terminos de los datasets se documentan por separado.
- El orden de carga de los adaptadores es critico: adjuntar grpo/ directamente al base original altera el modelo evaluado.
- El codigo generado debe cargarse a traves de un evaluador Strudel restringido y revisarse antes de reutilizarlo en otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorfiend/TuneLM-Halo-Competition-Nemotron-3-Nano-4B-V1-GRPO
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset SFT Code2Music: https://huggingface.co/datasets/tensorfiend/code2music
- Dataset GRPO: https://huggingface.co/datasets/tensorfiend/TuneLM-Halo-Competition-Code2Music-V1-GRPO
- Benchmark congelado V1: https://huggingface.co/datasets/tensorfiend/code2music/blob/d187a7fa8f5b4791b2462fe92fbcd5656807621b/rl/benchmark.jsonl
- Writeup y resultados: https://huggingface.co/spaces/tensorfiend/NemoLM-Halo-Competition
- Checksums y procedencia de adaptadores: https://huggingface.co/tensorfiend/TuneLM-Halo-Competition-Nemotron-3-Nano-4B-V1-GRPO/blob/42dd9615ff66e4524c2c2d140efeb29589c46e60/release.json
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Perfil del lider del equipo: https://github.com/shanmukh05
