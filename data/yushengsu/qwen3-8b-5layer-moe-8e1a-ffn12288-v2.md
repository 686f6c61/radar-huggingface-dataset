# yushengsu/Qwen3-8B-5layer-MoE-8E1A-FFN12288-v2

## Resumen

Qwen3-8B-5layer-MoE-8E1A-FFN12288-v2 es un modelo borrador (draft model) para decodificacion especulativa sobre Qwen/Qwen3-8B, desarrollado por el usuario yushengsu y entrenado con el framework SpecForge en su variante DSpark. No es un modelo de proposito general: su funcion es proponer tokens candidatos que el modelo objetivo Qwen3-8B verifica, acelerando asi la inferencia sin alterar la distribucion de salida del modelo grande.

La arquitectura combina 5 capas transformer con atencion de 32 cabezas de consulta y 8 de clave/valor de dimension 128, normalizacion q/k, y una FFN sustituida por una capa MoE de 8 expertos de anchura 12288 con top-1 y sin experto compartido. El resultado son 6,41 mil millones de parametros totales pero solo 1,13 mil millones activos por token, con un coste de FLOPs equivalente a la FFN densa del borrador. Incluye ademas un proyector fc de 20480 a 4096 sobre las capas 1, 9, 17, 25 y 33 del modelo objetivo, una cabeza Markov de rango 256 y bloques de 16.

Es relevante porque demuestra que un borrador MoE puede igualar o superar ligeramente a un borrador denso de la misma profundidad en longitud de aceptacion, manteniendo el mismo coste computacional por token. La version v2 corresponde al checkpoint de 4 epocas, con 144 muestras por paso y entrenamiento distribuido en cuatro nodos GB300.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas con FFN MoE (8 expertos, top-1), atencion 32 q / 8 kv x 128 con q/k norm, proyector fc 20480->4096, cabeza Markov rango 256 |
| Parametros totales | 6,41 mil millones |
| Parametros activos | 1,13 mil millones |
| Longitud de contexto | 8192 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (hereda el tokenizador de Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (config.json + model.safetensors + tokenizer files) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de 5 capas. Cada FFN se sustituye por una capa MoE con 8 expertos de anchura 12288 (igual que la FFN densa del borrador), activando uno solo por token y sin experto compartido, lo que da 6,41 B totales y 1,13 B activos. La atencion usa 32 cabezas de consulta y 8 de clave/valor de dimension 128 con normalizacion q/k. Se anade un proyector fc de 20480 a 4096 que toma caracteristicas de las capas 1, 9, 17, 25 y 33 del modelo objetivo Qwen3-8B, una cabeza Markov de rango 256 y un tamano de bloque de 16.

El entrenamiento se realizo con SpecForge (variante DSpark) durante 4 epocas, del 18 al 19 de noviembre de 2026, sobre prompts regenerados con "perfectblend" (temperatura 0, sin modo think), contexto de 8192, plantilla qwen3-instruct sin system prompt, learning rate 6e-4 con decaimiento coseno y 4 % de warm-up, 144 muestras por paso de optimizador (12 rangos x 6 x 2) y 9867 pasos por epoca (39469 en total). Se uso Liger RMSNorm y cuatro nodos GB300: uno con cuatro servidores de captura sglang 0.5.18 y tres con 12 rangos de entrenamiento, a 2,77 s por paso. El repositorio incluye los checkpoints de 1, 2, 3 y 4 epocas.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3-8B; no es un modelo autonomo de generacion.
- Prediccion de multiples tokens por bloque (block 16) con verificacion posterior por el modelo objetivo.
- Aprovechamiento de caracteristicas internas del modelo objetivo mediante el proyector sobre cinco capas intermedias.
- Cabeza Markov de rango 256 para modelar dependencias entre tokens del bloque propuesto.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible como capacidad propia (depende del modelo objetivo).
- Capacidades multilingues: no disponibles de forma declarada; hereda el tokenizador de Qwen3-8B.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B en produccion: el borrador propone bloques de hasta 16 tokens que el modelo objetivo verifica en paralelo, reduciendo el numero de pasos de decodificacion en cargas de generacion larga.
- Servicio de chat de baja latencia: con una longitud media de aceptacion de 6,1 tokens por bloque en tareas mixtas, se reduce el coste por token generado frente a decodificacion autoregresiva pura.
- Generacion de codigo asistida: en HumanEval y MBPP el borrador alcanza longitudes de aceptacion de 5,646 y 5,466 respectivamente, adecuado para autocompletado en IDE con Qwen3-8B como verificador.
- Razonamiento matematico por lotes: en GSM8K y MATH500 la aceptacion sube a 6,422 y 6,354, por lo que es util en pipelines de evaluacion o sintesis de datos donde el throughput importa mas que la latencia interactiva.
- Despliegue en infraestructura con SGLang: se integra mediante el paquete del fork `dev-moe-serving` con arquitectura `Qwen3MoeDSparkModel`, pensado para servidores que ya sirven Qwen3-8B.
- Experimentacion en investigacion sobre decodificacion especulativa: sirve como referencia reproducible de borrador MoE frente a borrador denso con el mismo presupuesto de FLOPs, util para comparar estrategias de enrutamiento de expertos.

## Benchmarks y rendimiento

Longitud de aceptacion (bloque 7, c = 1, cinco tareas, media ponderada por numero de peticiones; denso = borrador de 5 capas FFN-12288 de jiapingW):

| Version | Media (todas) | gsm8k | math500 | humaneval | mbpp | mt-bench | Media (sin gsm8k) |
|---|---|---|---|---|---|---|---|
| 4ep (mejor) | 6,109 | 6,422 | 6,354 | 5,646 | 5,466 | 4,271 | 5,727 |
| 3ep | 6,098 | 6,422 | 6,333 | 5,627 | 5,419 | 4,262 | 5,702 |
| 2ep | 5,983 | 6,333 | 6,222 | 5,422 | 5,245 | 4,112 | 5,556 |
| 1ep | 5,747 | 6,135 | 5,976 | 5,103 | 4,906 | 3,845 | 5,274 |
| denso (jiapingW) | 6,114 | 6,451 | 6,354 | 5,634 | 5,423 | 4,184 | 5,702 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K como evaluacion del modelo) en la informacion disponible; las cifras anteriores miden longitud de aceptacion del borrador, no calidad de respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 51,3 GB en safetensors, lo que corresponde a los pesos en precision de entrenamiento (probablemente bf16/fp16) de los cuatro checkpoints. Un unico checkpoint de 6,41 B parametros en bf16 requiere aproximadamente 13 GB; en cuantizacion de 8 bits, unos 6,5 GB; en 4 bits, unos 3,5 GB (estimaciones teoricas, no verificadas).
- GPU recomendadas: el entrenamiento se realizo en nodos GB300. Para servir el borrador junto a Qwen3-8B se recomienda una GPU con al menos 24 GB para el objetivo y margen para el borrador, o bien separar ambos en GPUs distintas.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) para el borrador solo en bf16, o junto al objetivo si este se cuantiza; no confirmado por el autor.
- Opciones de despliegue: SGLang con el fork `dev-moe-serving` (variable `SGLANG_EXTERNAL_MODEL_PACKAGE=specforge.serving.sglang_models`, arquitectura `Qwen3MoeDSparkModel`). Requiere renombrar los tensores `gate.selection_bias` a `gate.expert_bias` y activar `dflash_config.moe_router_enable_expert_bias: true`. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta 2,77 s por paso de entrenamiento en cuatro nodos GB300, dato no equivalente a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-8B-5layer-MoE-8E1A-FFN12288-v2 | 6,41 B totales / 1,13 B activos | 8192 | Apache 2.0 | Borrador MoE, aceptacion media 6,109 |
| Borrador denso de 5 capas FFN-12288 (jiapingW) | no disponible | no disponible | no disponible | Borrador denso, aceptacion media 6,114 |
| Qwen3-8B (modelo objetivo) | 8 B | 32768 (segun Qwen3) | Apache 2.0 | Modelo verificado, no es un borrador |

No se dispone de comparativas con otros borradores MoE publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: no debe usarse para generar respuestas finales, solo como borrador verificado por Qwen3-8B.
- La integracion en SGLang requiere un fork especifico y renombrado manual de tensores; no funciona con la version estandar sin esos cambios.
- El contexto de entrenamiento es de 8192 tokens, inferior al contexto nativo de Qwen3-8B; no se ha validado su comportamiento mas alla de esa longitud.
- Los prompts de entrenamiento se regeneraron sin modo think y sin system prompt, por lo que el rendimiento puede degradarse con plantillas distintas o con razonamiento explicito.
- La longitud de aceptacion en mt-bench (4,271) es notablemente inferior a la de tareas de codigo y matematicas, lo que sugiere menor eficacia en conversacion abierta.
- No se han publicado evaluaciones de sesgo, alucinacion ni robustez; al ser un borrador, estos riesgos recaen en el modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el fork de SGLang y el codigo de SpecForge deben revisarse por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yushengsu/Qwen3-8B-5layer-MoE-8E1A-FFN12288-v2
- Codigo de entrenamiento (SpecForge PR #22): https://github.com/yushengsu-thu/SpecForge/pull/22
- Configuracion del borrador: `configs/qwen3-8b-5layer-moe8x12288-8A1-dspark.json` en el repositorio de SpecForge
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
