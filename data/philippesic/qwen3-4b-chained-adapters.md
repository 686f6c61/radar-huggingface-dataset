# philippesic/Qwen3-4B-Chained-Adapters

## Resumen
Chained Adapters para Qwen3-4B es un paquete de adaptadores LoRA publicados por philippesic que permite cambiar de "especialista" durante una misma respuesta sobre el modelo base Qwen/Qwen3-4B. El componente clave es que los adaptadores comparten la misma caché KV, de modo que se puede combinar un Thinker (razonamiento) con un Writer (estilo) sin entrenarlos conjuntamente. Incluye cuatro checkpoints: `thinker/`, `writer-genz/` y dos controles estáticos.

Cada adaptador contiene 180 pares LoRA de rango 8 en bf16 que cubren `q_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` en las 36 capas del base. El repositorio ocupa 0,2 GB y la suma declarada de adaptadores es de 57,8 MB. El modelo se distribuye bajo Apache-2.0 y se plantea como una técnica de composición modular de adaptadores en lugar de un modelo nuevo.

Su relevancia práctica es que demuestra una composición sin entrenamiento conjunto: el Thinker solo sube IFEval del 81,2% al 87,5% (32 prompts), y la composición Thinker+Writer alcanza 81,2% en Mixed-Code (160 prompts), frente al 68,1% del base, reduciendo además un 21,5% los tokens de razonamiento en MATH500.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre transformer Qwen3-4B; 180 pares en 36 capas |
| Parametros totales | No disponible (adaptadores: 57,8 MB en total; base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-4B) |
| Tipos de cuantizacion | No disponible (adaptadores en bf16; cuantizacion del base no especificada) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter.safetensors`) |

## Arquitectura y entrenamiento
Los adaptadores son LoRA de rango 8 en bf16 sobre `q_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, aplicados en las 36 capas del modelo base Qwen/Qwen3-4B en la revision `1cfa9a7208912126459214e8b04321603b3df60c`. El paquete contiene cuatro checkpoints: `thinker/` (run `think_3e4`, ruta por defecto `think`), `writer-genz/` (run `prose_8e4`, ruta `prose`), `controls/writer-genz-static/` (run `always_8e4`, ruta `always`) y `controls/thinker-static/` (run `always_think_3e4`, ruta `always`).

El Thinker se entrenó con 305 trazas verificadas de matemáticas y Python. El Writer se entrenó con 768 reescrituras de prosa con el contenido técnico protegido mediante placeholders. Los datasets citados en la model card son `bigcode/self-oss-instruct-sc2-exec-filter-50k`, `nvidia/OpenCodeInstruct` y `OpenAssistant/oasst2`. El control Static Writer se entrenó con replay y regularización KL. La innovación técnica es el enrutado de adaptadores durante la generación compartiendo la misma caché KV, permitiendo cambiar de adaptador en el mismo turno y mantener el Writer fuera durante bloques de código y llamadas a herramientas.

## Capacidades
- Generación de texto con razonamiento estructurado mediante el Thinker, que gestiona el tramo delimitado por etiquetas think.
- Estilización de la prosa visible (estilo Gen Z, en minúsculas y con jerga) mediante el Writer.
- Razonamiento matemático y resolución de problemas: MATH500 con 73,6% en base y 80,8% con Thinker o con la composición.
- Generación de código: HumanEval+ con 72,6% en base y 76,2% con Thinker.
- Cumplimiento de instrucciones con formato estricto: IFEval con 87,5% usando solo el Thinker.
- Composición de adaptadores con intercambio repetido: el Writer se desactiva durante código cercado y llamadas a herramientas, que sigue gestionando el modelo base.
- Soporte de tool calling y de bloques de código cercados, gestionados por el modelo base dentro de la composición.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Asistentes de razonamiento con salida controlada: usar solo el Thinker para obtener razonamiento interno y una respuesta del modelo base, útil cuando se exige cumplimiento estricto de formato (87,5% en IFEval).
- Generación de código en producción: el enrutado mantiene al Writer fuera de los bloques de código y llamadas a herramientas, de modo que la composición puede integrarse en pipelines que generan código y explicaciones en la misma respuesta.
- Resolución de problemas matemáticos con menos tokens: la composición Thinker+Writer reduce un 21,5% los tokens de razonamiento en MATH500 (2.723 frente a 3.470 de media) manteniendo el 80,8% de precisión.
- Aplicaciones con tono personalizado sin reentrenamiento: el Writer Gen Z permite adaptar la prosa visible manteniendo el razonamiento del Thinker, útil para producto o comunicación con audiencias específicas.
- Investigación en composición modular de adaptadores: el repositorio ofrece pares controlados (estático frente a enrutado) y sumas SHA-256 para reproducir experimentos de enrutado y evaluar el intercambio de especialistas.
- Evaluación de interferencias entre especialistas: los controles estáticos permiten comparar el rendimiento de un Writer siempre activo (77,5% Mix-code, 78,0% HumanEval+) frente al Writer enrutado (78,8% y 69,5%).
- Despliegue en estaciones de trabajo con una sola GPU: los adaptadores ocupan 57,8 MB y el runtime se probó en una RTX 5080 con Linux x86-64, Python 3.11.15 y PyTorch 2.14.0+cu130.

## Benchmarks y rendimiento
Resultados de desarrollo sobre Qwen/Qwen3-4B congelado, una semilla (0) y splits `final` sin tocar:

| Setup | Mixed-Code (160) | HumanEval+ (164) | MATH500 (125) | IFEval (32) |
|---|---:|---:|---:|---:|
| Base | 68,1% | 72,6% | 73,6% | 81,2% |
| Thinker | 63,7% | 76,2% | 80,8% | 87,5% |
| Writer | 78,8% | 69,5% | 71,2% | 59,4% |
| Both | 81,2% | 76,2% | 80,8% | 50,0% |
| Static Writer | 77,5% | 78,0% | 72,8% | 68,8% |
| Static Thinker | 69,4% | 78,7% | 79,2% | 81,2% |

Otros datos de la model card: la composición alcanzó 0,956 en estilo Gen Z sobre respuestas finales de Mixed-Code; en una prueba separada de cuatro turnos obtuvo 0,66, 0,80, 0,69 y 0,80 en ocho conversaciones; el índice de fuga de razonamiento fue 0,117 frente a 0,116 del base. La composición Thinker+Writer obtuvo la puntuación más alta en Mixed-Code entre nueve configuraciones. El juez ciego cubrió solo la fase 1.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; los adaptadores suman 57,8 MB, por lo que la VRAM depende del modelo base Qwen3-4B y del backend.
- GPU probada: NVIDIA RTX 5080, con PyTorch 2.14.0+cu130 y Python 3.11.15 sobre Linux x86-64.
- GPU recomendadas: no disponibles más allá de la RTX 5080; el base de 4B cabe presumiblemente en GPU de consumo con cuantización, aunque no se aporta dato.
- Opciones de despliegue: el runtime `chained-adapters` descrito en el repositorio (instalación con `uv sync --locked`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia |
|---|---|---|---|---|
| Chained Adapters (Qwen3-4B) | LoRA 57,8 MB sobre base 4B | No disponible | Mixed-Code 81,2%, MATH500 80,8%, IFEval 87,5% (Thinker) | Apache-2.0 |
| Qwen/Qwen3-4B | Base de 4B | No disponible | Mixed-Code 68,1%, MATH500 73,6%, IFEval 81,2% | Apache-2.0 |
| Writer estático (control) | LoRA estático sobre base 4B | No disponible | HumanEval+ 78,0%, Mixed-Code 77,5% | Apache-2.0 |

No se han facilitado comparaciones con modelos alternativos externos al proyecto.

## Limitaciones y advertencias
- No se deben fusionar los especialistas en el modelo base con PEFT: aplicar `writer-genz/` a todos los tokens (`--route always`) atrapó al modelo en etiquetas think y redujo Mixed-Code del 78,8% al 0,0%.
- El Thinker solo empeora Mixed-Code (63,7% frente a 68,1% del base) y el Writer solo empeora HumanEval+ (69,5%) y MATH500 (71,2%).
- La composición reduce IFEval al 50,0%, el peor resultado de la tabla; para formato estricto debe usarse el Thinker solo.
- Solo se evaluó una semilla (0) y una persona completamente evaluada (Gen Z); los resultados de estilo proceden de un juez ciego limitado a la fase 1.
- Los splits `final` están sin evaluar; las cifras corresponden a dev.
- El runtime solo se ha probado en Linux x86-64 con Python 3.11.15 y una RTX 5080; la portabilidad a otros sistemas no está verificada.
- Idiomas soportados no documentados; sesgos y riesgo de alucinación no especificados en la información disponible.
- Licencia Apache-2.0 del base y del paquete; no se indican restricciones adicionales para uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/philippesic/Qwen3-4B-Chained-Adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Runtime: https://github.com/philippesic/chained-adapters
- Informe completo: https://github.com/philippesic/chained-adapters/blob/main/results/pareto-switching-alpha/result.md
- Manifiesto de sumas SHA-256: https://huggingface.co/philippesic/Qwen3-4B-Chained-Adapters/blob/main/SHA256SUMS
