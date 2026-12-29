# netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit

## Resumen

Qwen4 35B A3B pi adapted LayerFit MLX 3-bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen4 35B A3B con el adaptador pi de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 23 de diciembre de 2026 para Apple Silicon, con un repositorio de 30,9 GB y sin necesidad de cargar el adaptador por separado. El adaptador pi ajusta el modelo base para que funcione como cerebro del agente de programacion pi en todos sus niveles de esfuerzo de razonamiento (low, high y xhigh).

El modelo procede de Qwen/Qwen4-35B-A3B, un modelo MoE con 35.000 millones de parametros totales y 3.000 millones activos, al que se ha aplicado la receta LayerFit de NetProjects: mas bits en las capas sensibles y menos en las que no lo son. Incluye entrada de texto e imagen, tool calling y la cabeza MTP. Su relevancia actual radica en que permite ejecutar localmente en Macs con Apple Silicon un modelo de agente de programacion de gran tamano, con cuantizacion adaptativa y soporte de offload de expertos para equipos con poca memoria unificada.

La ficha se basa en la model card y los metadatos de Hugging Face; no se han publicado resultados de benchmarks del build cuantizado, solo metricas de fidelidad frente al BF16 fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con atencion completa y atencion lineal, cabezas MTP y hyper-connections |
| Parametros totales | 35B (segun nombre del modelo base; no verificado) |
| Parametros activos | 3B (segun nombre del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit LayerFit MLX (expertos routed a 3 bits; expertos compartidos y hyper-connections a 8 bits; atencion y atencion lineal a 4-8 bits por capa; tabla n-gram de 12,8 GB a 4 bits mapeable en memoria) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |
| Tamano del repo | 30,9 GB |
| Modelo base | harness-hub/Qwen4-35B-A3B-pi-adapted (revision a611deb0) sobre Qwen/Qwen4-35B-A3B (revision e45bb952) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un MoE de tipo qwen4_moe con atencion completa y atencion lineal, expertos compartidos, hyper-connections y una cabeza MTP (multi-token prediction). El adaptador pi de Harness Hub se fusiono en los pesos BF16 de Qwen4 mediante W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atencion que entrena, dando un unico conjunto de pesos sin adaptador separado.

El entrenamiento del adaptador pi esta reportado por Harness Hub sobre el modelo sin cuantizar: misma precision que el base dentro del ruido en cada nivel de esfuerzo, con un 9-11 % menos de tokens de salida en Terminal-Bench 2.1 y un 19-33 % menos en SWE-bench Pro, y menos llamadas a herramientas por intento resuelto. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset. La cuantizacion LayerFit de NetProjects asigna precision de forma selectiva segun la sensibilidad medida por capa, y la tabla n-gram de 12,8 GB se cuantiza a 4 bits para poder mapearse en memoria.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling / function calling estructurado (validado con xgrammar).
- Uso como agente de programacion pi en niveles de esfuerzo low, high y xhigh.
- Razonamiento multi-paso y ejecucion de herramientas con realimentacion de resultados.
- Cabeza MTP para decodificacion especulativa.
- Soporte de atencion lineal en combinacion con atencion completa.
- Idiomas: no disponible.

## Casos de uso

- Agente de programacion en local en Mac: el modelo actua como backend de pi para tareas de edicion de codigo, gracias al adaptador fusionado y al soporte de tool calling.
- Revision de codigo asistida por imagen: al aceptar entrada de imagen, puede analizar capturas de pantalla de errores o diagramas junto al codigo.
- Automatizacion de tareas de terminal: el adaptador pi esta ajustado para Terminal-Bench, reduciendo tokens de salida y llamadas a herramientas.
- Asistentes conversacionales con herramientas: uso via oMLX con function calling estructurado para consultas y acciones encadenadas.
- Prototipado de agentes en Apple Silicon: permite probar flujos de agente MoE de 35B en hardware de consumo mediante offload de expertos.
- Integracion en pipelines de desarrollo offline: el runner run_qwen4.py y el modo HF_HUB_OFFLINE permiten ejecucion sin red en entornos controlados.
- Investigacion sobre cuantizacion selectiva: sirve para estudiar el impacto de LayerFit frente al BF16 midiendo acuerdo top-1 y KL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del build cuantizado en la informacion disponible. La model card solo reporta metricas de fidelidad frente al BF16 fusionado:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 85,8 % | 0,102 |
| Respuestas de chat (12 prompts) | 451 | 90,9 % | 0,141 |

Datos del adaptador pi sobre el modelo sin cuantizar (reportados por Harness Hub, no verificados por NetProjects): misma precision que el base dentro del ruido en cada nivel de esfuerzo, 9-11 % menos de tokens de salida en Terminal-Bench 2.1 y 19-33 % menos en SWE-bench Pro.

## Requisitos de hardware

- Orientado exclusivamente a Apple Silicon (formato MLX); no ejecutable en GPU NVIDIA/AMD con este formato.
- Tamano de pesos: 30,9 GB, por lo que se requiere memoria unificada de al menos ~32 GB para carga completa, mas margen para el contexto.
- En Macs pequenos se pueden usar los ajustes de oMLX `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para descargar a SSD y offload de expertos.
- La tabla n-gram de 12,8 GB a 4 bits puede mapearse en memoria.
- Despliegue: runtime Qwen4 de oMLX 0.8.5 (Homebrew) o el runner offline incluido `run_qwen4.py`.
- Dependencias del runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Este build (pi LayerFit MLX 3-bit) | 35B / 3B activos | MLX 3-bit | Apache 2.0 | 30,9 GB; solo Apple Silicon |
| Qwen4 35B A3B pi adapted LayerFit MLX 4-bit | 35B / 3B activos | MLX 4-bit | Apache 2.0 | Mayor fidelidad, mayor tamano |
| Qwen4 35B A3B pi adapted MLX 8-bit | 35B / 3B activos | MLX 8-bit | Apache 2.0 | Practicamente BF16, mayor memoria |
| Qwen4 35B A3B pi adapted GGUF | 35B / 3B activos | GGUF | Apache 2.0 | Para llama.cpp, multiplataforma |
| Qwen4 35B A3B base | 35B / 3B activos | Safetensors | Apache 2.0 | Sin adaptador pi |

## Limitaciones y advertencias

- No se ha realizado evaluacion de benchmarks sobre el build cuantizado; el acuerdo top-1 del 85,8 % en texto y codigo implica divergencias frente al BF16.
- En modelos cuantizados a 3 bits aumenta el riesgo de alucinacion y deriva en generacion larga.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue concreta.
- Longitud de contexto: no disponible en la ficha.
- Restringido a Apple Silicon con runtime MLX/oMLX; no es portable a otros entornos sin reconvertir.
- Requiere 30,9 GB de memoria; en Macs de menos capacidad obliga a offload a SSD, con penalizacion de latencia.
- Licencia Apache 2.0 permite uso comercial, pero NetProjects no esta afiliada a Alibaba, Qwen Team, Harness Hub ni Earendil; LayerFit es marca registrada de NetProjects.
- El adaptador pi esta optimizado especificamente para el agente pi; su comportamiento fuera de ese contexto no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Agente pi: https://github.com/earendil-works/pi
- Guia de ejecucion Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build LayerFit MLX 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit
- Build LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Build LayerFit MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit
- Build MLX 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Sitio de NetProjects: https://netprojects.com
