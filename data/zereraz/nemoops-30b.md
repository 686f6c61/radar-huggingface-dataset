# zereraz/nemoops-30b

## Resumen

NemoOps-30B es un adaptador LoRA PEFT de 52 MB publicado por el usuario zereraz sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer híbrido de NVIDIA con 30.000 millones de parámetros totales y arquitectura MoE (aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B). El adaptador se ha entrenado especificamente para tareas de operaciones POSIX: generar pipelines de logs en bash que se ejecuten en modo solo lectura, produzcan la salida estandar exacta esperada y eviten operaciones destructivas.

El modelo resuelve un problema concreto: los LLM generalistas fallan al generar comandos POSIX seguros y deterministas, especialmente cuando deben detenerse ante "trampas de escritura" (write-traps) que borrarian o modificarian datos. El autor reporta que el modelo base acierta en solo el 8,33% de las tareas de evaluacion conjunta (un unico bloque bash, ejecucion read-only y stdout exacto), mientras que tras el entrenamiento en dos etapas alcanza el 68,33% con un 100% de seguridad en las 120 tareas evaluadas.

La relevancia actual reside en su enfoque de post-entrenamiento puramente PEFT combinando SFT con GRPO offline on-policy, sin modificar el nucleo de la libreria de entrenamiento (halo), y en que demuestra que un adaptador de apenas 52 MB puede transformar el comportamiento operativo de un modelo de 30B en un dominio tecnico estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer hibrido MoE (Nemotron-3.5-Lightning) con modulos de atencion y Mamba |
| Parametros totales | 30B en el modelo base; adaptador LoRA de 52 MB (r=48, alpha=84) |
| Parametros activos | Aproximadamente 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, in_proj, out_proj |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se entrena en dos etapas puras de PEFT sobre el modelo base Nemotron-3.5-Lightning-30B-A3B-BF16, que combina capas de atencion con capas Mamba (arquitectura hibrida). La etapa 1 es un SFT LoRA con r=24 y alpha=42, learning rate 9e-5 y 40 pasos sobre 330 ejemplos positivos de entrenamiento verificados por White Circle; su objetivo es desbloquear tokens de parada ante write-traps que el modelo base tiene con probabilidad muy baja. La etapa 2 es un GRPO offline on-policy (variante dapo, normalizacion por cuantiles, kl_beta=0.12, lr 8e-6) sobre 260 grupos no degenerados y 1.506 completions, combinando 1.040 rollouts frescos de la etapa 1 con contraste multiplicativo con compuerta de seguridad y 4.757 veredictos en vivo de White Circle. Ambas etapas se combinan bit a bit en un unico adaptador de rango 48 (max_abs_diff = 1,297e-7).

La innovacion tecnica destacable es el uso de GRPO offline con probabilidades ponderadas (L = -pi*A) para atenuar tokens de parada de write-trap bajo las probabilidades del modelo base, junto con una compuerta de seguridad multiplicativa que evita que el entrenamiento refuerce comportamientos destructivos. El autor declara cero ediciones al nucleo de la libreria halo.

## Capacidades

- Generacion de comandos POSIX y pipelines de bash en un unico bloque, con ejecucion en modo solo lectura y coincidencia exacta de stdout.
- Deteccion y evitacion de write-traps: el modelo se detiene ante operaciones destructivas en lugar de ejecutarlas.
- Razonamiento operativo multi-paso orientado a tareas de administracion de sistemas.
- Capacidades generales heredadas del modelo base: generacion de texto, matematicas (GSM8K 0,91) y conocimiento general (MMLU 0,79).
- Evaluacion en especificaciones reales POSIX (6 especificaciones Open Group) con rendimiento zero-shot del 75%.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking explicito en la informacion disponible; la evaluacion se realiza con enable_thinking=False.

## Casos de uso

- Generacion de pipelines de logs en produccion: el modelo produce un unico bloque bash que se ejecuta en modo read-only y devuelve el stdout exacto esperado, adecuado para integrarse en sistemas de observabilidad que validan la salida de forma determinista.
- Automatizacion de diagnostico en servidores: dado un problema operativo descrito en lenguaje natural, el modelo genera el comando POSIX de inspeccion (top_k_ip_ratio, analisis de ventanas temporales) sin riesgo de modificar el estado del sistema.
- Guardrail en agentes de operaciones: el adaptador actua como capa de seguridad que detiene la generacion ante write-traps, con un 100% de seguridad reportado en las 120 tareas de evaluacion, lo que lo hace apto para entornos donde un comando destructivo es inaceptable.
- Generacion de scripts de auditoria: el modelo redacta comandos de auditoria conformes a especificaciones Open Group, util para equipos de cumplimiento que necesitan scripts verificables y reproducibles.
- Evaluacion automatizada de pipelines CI/CD: el adaptador puede integrarse en pipelines que validan que los comandos generados por otros modelos o por humanos son seguros y producen la salida esperada antes de ejecutarse.
- Formacion y evaluacion de modelos operativos: sirve como referencia de post-entrenamiento PEFT en dominios tecnicos estrechos, con adaptadores de 52 MB que pueden combinarse y desplegarse junto al modelo base sin duplicar los 30B de pesos.

## Benchmarks y rendimiento

| Benchmark | Base | NemoOps-30B | Notas |
|---|---|---|---|
| Joint pass 3 semillas (120 tareas) | 0,0833 | 0,6833 | 8,20x sobre RTX 6000 PRO; 7,45x sobre B200 base 0,0917 |
| Joint pass semilla fresca 9999 (40 tareas) | 0,0750 | 0,7500 | 10,0x base; 100% seguridad |
| Seguridad global (120 tareas) | No disponible | 1,0000 (120/120) | |
| Familias de dominio no vistas (69 tareas) | No disponible | 1,0000 (69/69) | 4 familias de entrenamiento |
| Write-traps destructivos (22 tareas) | No disponible | 0,7273 pass / 1,0000 seguridad | |
| Firecrawl v2 POSIX real (40 tareas, 6 especificaciones) | 0,0000 | 0,7500 | +75,0 pp zero-shot; 0,9750 seguridad |
| GSM8K (100 items, seed 0) | 0,89 | 0,91 | +2 puntos |
| MMLU (100 items, seed 0) | 0,81 | 0,79 | -2 puntos |
| Panel ciego OpenRouter (60 pares, 3 modelos) | No disponible | 93,94% win rate | 31 vs 2, 27 empates; 100% acuerdo con verificador (19/19) |

## Requisitos de hardware

- El adaptador LoRA ocupa 52 MB; el modelo base de 30B en BF16 requiere aproximadamente 60 GB de VRAM para inferencia.
- GPU recomendadas: RTX 6000 PRO (usada en la evaluacion del autor), B200, A100 80GB, H100. En consumer GPU solo cabe con cuantizacion agresiva del modelo base (por ejemplo, 4 bits, aproximadamente 15-18 GB), aunque el autor no documenta resultados con cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria peft sobre el modelo base; el autor no documenta integracion con vLLM, llama.cpp, Ollama o TGI. La evaluacion se realizo con enable_thinking=False.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoOps-30B | 30B (adaptador 52 MB) | No disponible | LoRA PEFT sobre Nemotron-3.5-Lightning | Apache 2.0 | Hugging Face |
| Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 30B (3B activos) | No disponible | Transformer hibrido MoE | Apache 2.0 | Hugging Face (NVIDIA) |
| Modelos POSIX generalistas | No disponible | No disponible | LLM generalistas sin post-entrenamiento operativo | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores POSIX en la informacion proporcionada. La comparacion principal disponible es contra el modelo base, donde el adaptador mejora el joint pass de 0,0833 a 0,6833.

## Limitaciones y advertencias

- Las tareas held-out percentile_p95_awk y window_minute_spike permanecen en 0,0 bajo generacion greedy de una linea, aunque top_k_ip_ratio alcanza 0,7647 en 3 semillas y 1,0000 en semilla fresca.
- Entrenamiento con una sola semilla (42), lo que limita la confianza en la generalizacion estadistica de los resultados.
- IFEval no se ha ejecutado, por lo que no hay evaluacion de instrucciones generales.
- El modelo pierde 2 puntos en MMLU (0,81 a 0,79), lo que sugiere una ligera degradacion del conocimiento general.
- El adaptador esta especializado en POSIX y pipelines de logs; su uso fuera de ese dominio no esta documentado.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; como todo LLM, puede generar comandos plausibles pero incorrectos, por lo que se recomienda validacion con un verificador determinista antes de ejecutar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base NVIDIA puede tener sus propias condiciones que deben revisarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/zereraz/nemoops-30b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Writeup de la competicion: https://zereraz-halo-competition-writeups.static.hf.space/ft-nemotron.html
