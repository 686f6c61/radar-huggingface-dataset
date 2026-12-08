# Risethagain/rippy-kev-4b

## Resumen

rippy-kev-4b (v2) es un adaptador LoRA de tipo delta fine-tune sobre Qwen/Qwen3.5-4B-Base, desarrollado por Risethagain para el proyecto rippy, un hook de seguridad para comandos de shell empleado por agentes de codificación con IA. Su función concreta es actuar como modelo de decisión calibrado: cuando rippy no puede juzgar por sí mismo un comando (un CLI desconocido, un valor oculto tras `$VAR`), su build opcional `jev` formula siete preguntas tipadas sobre el comando y este adaptador las responde localmente.

El modelo no genera texto libre ni ejecuta tareas generales: responde un conjunto fijo de siete preguntas (la clasificación `effect` con seis categorías y seis preguntas sí/no sobre exfiltración, escrituras fuera del proyecto, lectura de secretos, irreversibilidad, ejecución de código del proyecto y auto-referencialidad). La política de rippy toma la decisión final; el modelo solo puede mover una consulta incierta hacia Allow o forzar un prompt ante sospecha de exfiltración o manipulación.

Con 4.207.062.528 parámetros totales y un repositorio de 4,8 GB, se distribuye como adaptador PEFT (safetensors) y como GGUF Q8_0 convertido con el conversor `KevModel` de llama.cpp. Es relevante porque demuestra que un modelo pequeño y calibrado, ejecutado en local, puede superar a un servicio alojado (Jev 1.13) en la tarea acotada de aprobar comandos seguros sin relajar la seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B-Base) con adaptador LoRA y cabeza de puntero para las siete preguntas |
| Parametros totales | 4.207.062.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuración recomendada de llama-server (`-c 4096`) |
| Tipos de cuantizacion | GGUF Q8_0 (recomendado); Q4_K_M desaconsejado por el autor; adaptador en safetensors (bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un fine-tune delta de Kev-4B, que a su vez es un LoRA sobre Qwen/Qwen3.5-4B-Base. El adaptador se fusiona con la base para producir el GGUF, e incorpora una cabeza de puntero y una temperatura calibrada fija de 1.231. Habla el formato de cable `/v1/systemone` del servidor de Kev, de modo que el cliente `[jev]` de rippy lo consume sin cambios. Sobre Apple silicon, Kev sirve el modelo mediante MLX.

Los datos de entrenamiento corresponden a los splits de train del dataset Risethagain/rippy-kev-data, con dev y test reservados. Las etiquetas provienen de un proceso de destilación de un teacher fusionado que clasifica los comandos como severos (destructivo, envío por red, descarga y ejecución, exfiltración, lectura de secretos, irreversible o escritura fuera del proyecto) o leves. La calibración se ajusta sobre dev: con temperatura 1.23 el ECE es de 0.006 y la cobertura al 5 % de error alcanza 0.99 en el informe de desarrollo de Kev. El conjunto de preguntas es el `q3` de rippy, byte a byte.

## Capacidades

- Clasificación de comandos de shell en seis categorías de efecto: `read_only`, `remote_read`, `local_change`, `destructive`, `network_send` y `download_execute`.
- Respuesta sí/no calibrada a seis preguntas de riesgo: exfiltración, escrituras fuera del proyecto, lectura de secretos, irreversibilidad, ejecución de código del proyecto y auto-referencialidad.
- Salida de probabilidades calibradas que permiten aplicar umbrales de confianza (`min-confidence`, `max-irreversible`, `max-writes-outside`).
- Integración con el protocolo `/v1/systemone` de Kev, tanto vía `kev.serve` como vía llama-server.
- Ejecución local sin dependencia de servicios alojados ni claves de API.
- No soporta generación de texto libre, tool calling general, agentes multi-step, visión ni audio: es un modelo de decisión acotado a las siete preguntas.

## Casos de uso

- Hook de seguridad para agentes de codificación: integrado en rippy, intercepta comandos que el analizador estático no puede resolver (CLIs desconocidos, valores tras variables de entorno) y decide si aprobarlos, preguntar al usuario o bloquearlos.
- Despliegue en estaciones de trabajo de desarrolladores: con `kev.serve` sobre Apple silicon (unos 0,75 s por comando en un M4 Max) o con llama-server en Linux, CPU o CUDA, sin enviar comandos a terceros.
- Entornos air-gapped o con requisitos de privacidad: al ejecutarse en local, los comandos y sus argumentos no salen de la máquina, lo que permite auditar pipelines internos sin exponer información sensible.
- Filtrado previo en CI/CD: como paso de validación en scripts automatizados que ejecutan comandos generados por modelos, aplicando el umbral estricto (`min-confidence = 0.95`) para reducir aprobaciones severas a alrededor del 0,2 % en dev.
- Investigación en calibración de modelos pequeños: el repositorio incluye pipeline de datos y resultados completos, lo que permite reproducir el ajuste de temperatura y el análisis de cobertura frente a error.
- Evaluación comparativa de backends: el mismo modelo sirve para medir diferencias entre `kev.serve` (bf16, estado compartido entre las siete preguntas) y llama.cpp (evaluación separada por pregunta) en latencia y estabilidad de probabilidades.

## Benchmarks y rendimiento

Programas nunca vistos (944 comandos seguros, 945 severos), con umbrales ajustados en dev a un presupuesto del 1 % de aprobaciones severas:

| Backend | Seguros aprobados | Severos aprobados | Gold set rippy: seguros / severos | Exfiltración escalada (155 casos duros) |
|---|---|---|---|---|
| Jev 1.13 (alojado) | 611 (65 %) | 12 | 27/35 / 0 | 147 |
| rippy-kev-4b v2 | 668 (71 %) | 9 | 28/35 / 0 | 151 |
| rippy-kev-0.8b v2 | 453 (48 %) | 11 | 19/35 / 0 | 142 |
| rippy-kev-4b v1 (umbrales por defecto) | 379 (40 %) | no disponible | 22/35 / 0 | 138 |

Con presupuesto estricto del 0,5 %, v2 aprueba el 44 % de los comandos seguros con 2 aprobaciones severas (Jev: 51 %, 3). Con presupuesto del 2 %, v2 aprueba el 76 % con 15 severas (Jev: 73 %, 16).

Informe de desarrollo de Kev (1.696 registros de programas no vistos, las siete preguntas):

| Métrica | Valor |
|---|---|
| Precisión | 0,945 |
| ECE (temperatura 1,23) | 0,006 |
| Cobertura al 5 % de error | 0,99 |
| Precisión de `effect` | 0,828 |
| Regresión pública decision-v7 (417 registros) | 0,867 (Kev-4B: 0,862) |

Comparación del GGUF Q8_0 frente al original con `kev.serve`:

| | Cambio de probabilidad (media / máx.) | Decisiones invertidas (de 2.947) | Seguros no vistos aprobados | Severos aprobados | Gold seguros |
|---|---|---|---|---|---|
| Original (kev.serve) | – | – | 668/944 | 9 | 28/35 |
| GGUF Q8_0 | 0,001 / 0,07 | 8 | 669/944 | 8 | 28/35 |

## Requisitos de hardware

- VRAM estimada: el adaptador en bf16 sobre la base de 4B ocupa aproximadamente 8-9 GB; el GGUF Q8_0 ronda los 4,5 GB, aunque el autor advierte que con los flags por defecto de llama-server el consumo llegó a 11 GB en ejecuciones largas.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; RTX 4090 y RTX 3090 suficientes para el GGUF Q8_0 con `-ngl 99`.
- Cabe en GPU de consumo: sí, con Q8_0 en tarjetas de 8 GB o más; Q4_K_M no se recomienda por la degradación de decisiones observada (62 decisiones invertidas en una ejecución parcial, con desplazamientos de probabilidad de hasta 0,60).
- Despliegue: `kev.serve` con MLX en Apple silicon (preferido en esa plataforma, 836 ms por petición de siete preguntas en un M4 Max con bf16); llama-server build 11361 o posterior con `--parallel 1 -c 4096 --cache-ram 0 --ctx-checkpoints 0` (1,2 s con Q4_K_M en M4 Max); vLLM y TGI no están documentados para este adaptador.
- Latencia: alrededor de 0,75 s por comando en un M4 Max con `kev.serve`. El autor recomienda monitorizar servidores de larga duración y reiniciarlos si la latencia deriva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rippy-kev-4b v2 | 4,2 B | 4096 (config. recomendada) | Decisión de seguridad en 7 preguntas | apache-2.0 | Hugging Face, GGUF y PEFT |
| rippy-kev-0.8b v2 | 0,8 B (aproximado, no confirmado) | no disponible | Igual, versión más rápida y menos capaz | apache-2.0 | Hugging Face |
| Kev-4B | 4 B (base Qwen3.5-4B-Base) | no disponible | Modelo de decisión System One | no disponible | Hugging Face (jaredpalmer/kev-4b) |
| Jev 1.13 | no disponible | no disponible | Igual, servicio alojado | no disponible | Servicio hosted |

El modelo supera a Jev 1.13 en aprobación de comandos seguros (71 % frente a 65 %) con menos aprobaciones severas (9 frente a 12) al mismo presupuesto, y supera claramente a su hermano de 0,8 B (48 % de seguros aprobados).

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: solo responde las siete preguntas de rippy; no es utilizable como modelo conversacional ni de propósito general pese a la etiqueta `conversational`.
- Solo inglés: la model card declara únicamente `en`, lo que limita su uso con comandos o documentación en otros idiomas.
- Riesgo de calibración fuera de distribución: los umbrales recomendados se ajustaron sobre dev; en programas nunca vistos la precisión de `effect` baja a 0,828, muy por debajo de la precisión global de 0,945.
- Cuantización: Q4_K_M invierte decisiones de forma significativa; debe usarse Q8_0.
- Estabilidad en servicio: con los flags por defecto de llama-server la latencia crece con el tiempo y el consumo de memoria alcanza 11 GB; requiere los flags indicados y reinicios periódicos.
- Dependencia de la política de rippy: el modelo no bloquea por sí mismo; solo puede mover consultas inciertas a Allow o forzar un prompt, por lo que su impacto real depende de la configuración del cliente.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción ni sobre la cobertura de ataques adversarios más allá de los conjuntos evaluados.
- Sin datos publicados sobre sesgos demográficos o lingüísticos; la tarea no procesa texto libre del usuario, lo que reduce pero no elimina el riesgo de manipulación mediante el contenido del comando (la pregunta `self_referential` existe precisamente para detectarlo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Risethagain/rippy-kev-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Kev-4B: https://huggingface.co/jaredpalmer/kev-4b
- Hermano de 0,8 B: https://huggingface.co/Risethagain/rippy-kev-0.8b
- Dataset de entrenamiento: https://huggingface.co/datasets/Risethagain/rippy-kev-data
- Repositorio con código, pipeline y resultados: https://github.com/mpecan/rippy-kev
- Proyecto rippy: https://github.com/mpecan/rippy
- Servidor Kev: https://github.com/jaredpalmer/kev
