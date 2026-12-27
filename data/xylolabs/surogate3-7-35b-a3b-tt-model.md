# Xylolabs/Surogate3.7-35B-A3B-tt-model

## Resumen

Surogate3.7-35B-A3B-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo base surogate/Surogate3.7-35B-A3B (un MoE de 35.000 millones de parametros totales, con alrededor de 3.000 millones activos segun la nomenclatura A3B) sobre hardware Tenstorrent Blackhole, concretamente sobre una unica chip P150. Incluye scripts, manifiesto y servidor HTTP compatible con OpenAI, apoyados en el stack tensix-runner/tensix-kernels sobre ttnn 0.83.0.

El problema que resuelve es la portabilidad de un MoE grande a aceleradores Tensix: el bundle empaqueta los pesos en formato bfp4-packed (21,66 GB) y ofrece un flujo `tt-model pull`/`serve`/`check` con requisitos documentados de Linux x86_64, Blackhole P150, TT-KMD >= 2.11 y SFPI 7.96.0. Es relevante ahora como referencia practica de despliegue de modelos MoE en hardware no GPU, con mediciones de throughput publicadas sobre QuietBox 2.

El modelo generativo subyacente es de tipo texto, con soporte de tool calling y un modo de razonamiento desactivado por defecto que se activa mediante `enable_thinking` en el chat template.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de tipo transformer, segun la informacion del modelo base |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (A3B, segun la nomenclatura del identificador) |
| Longitud de contexto | 4224 tokens (limite del servidor: `max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4-packed (formato Tenstorrent); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts y manifiesto del bundle; pesos siguiendo el modelo base) |
| Formato de pesos | bfp4-packed (carpeta `bfp4-packed/`, 21,66 GB, commit `3a7d3cd56da0`) |

## Arquitectura y entrenamiento

El bundle no documenta detalles del entrenamiento del modelo base (datos, numero de tokens, uso de RLHF o DPO): simplemente distribuye pesos preentrenados de surogate/Surogate3.7-35B-A3B adaptados a formato bfp4 y kernels de inferencia para Tenstorrent. La arquitectura es MoE con 35B totales y aproximadamente 3B activos, lo que reduce el coste computacional por token en comparacion con un denso del mismo tamano.

La innovacion tecnica del bundle se concentra en el runtime: usa tensix-runner y tensix-kernels con commits fijados en `install.sh`, sobre ttnn 0.83.0, y expone un servidor HTTP compatible con OpenAI. En el primer arranque empaqueta caches locales del MoE y compila kernels TT-NN por longitud de prompt, lo que explica la latencia inicial.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional: desactivado por defecto y activable con `"chat_template_kwargs": {"enable_thinking": true}`.
- Tool calling / function calling: el bundle documenta la comprobacion `tt-model check --tools` y la ultima version corrige el formato de los resultados de herramientas y conserva las etiquetas de herramienta en las respuestas.
- Flujos conversacionales multi-turno compatibles con la API de OpenAI.
- Capacidad multilingue: no disponible.
- No se documentan capacidades de vision, audio ni generacion de codigo especifica.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent Blackhole: despliegue de un MoE de 35B en una unica chip P150 sin depender de GPU NVIDIA, usando el flujo `tt-model pull` y `tt-model serve`.
- Integracion con clientes OpenAI-compatibles: apuntar un cliente que ya habla la API de OpenAI al servidor en el puerto 20000 para prototipos de chat.
- Experimentacion en investigacion de sistemas: estudiar el comportamiento de MoE en Tensix, incluidas metricas como el J/tok que se reportan por perfil.
- Asistentes con llamadas a herramientas: usar `--tools` para validar function calling en un agente simple de un solo paso.
- Escenarios de baja concurrencia: pruebas de concepto, demos y evaluacion interna con una sola secuencia simultanea (`max_num_seqs = 1`).
- Validacion comparativa de hardware: ejecutar el mismo modelo en perfiles p150, p300 y p300x2 (1, 2 y 4 chips) para dimensionar infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas de rendimiento del bundle:

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 265.1 | 1.931,6 | 67,18 | 60,6 | 0,759 | 1 chip bfp4-packed |
| p300 | 512 | 128 | 1 | 208.1 | 2.460,8 | 86,60 | 102,9 | 1,073 | 2 chips bfp4-packed |
| p300x2 | 512 | 128 | 1 | 179.8 | 2.847,5 | 95,21 | 187,1 | 1,742 | 4 chips bfp4-packed |

Medido en QuietBox 2 (4 x Blackhole p300c, 180 W TDP, ttnn 0.83.0). Las cifras entre parentesis (d4096) son variantes de longitud de decodificacion; la model card remite a Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix para divergencia KL y exactitud de respuestas.

## Requisitos de hardware

- Hardware especifico Tenstorrent Blackhole P150 (1 chip) o p300/p300c; no es un modelo ejecutable sobre GPU convencional en este bundle.
- Sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (provisionado por `install.sh` en el venv del bundle).
- Pesos: 21,66 GB en bfp4-packed; el bundle no ofrece version GGUF ni safetensors para este despliegue.
- Limitaciones del servidor: `max_num_seqs = 1` y `max_model_len = 4224`; un solo usuario simultaneo.
- Rendimiento: TTFT aproximado de 265 ms en p150 y 180 ms en p300x2 para ISL 512; velocidad de generacion de 67 a 95 tokens/s segun perfil.
- Opciones de despliegue: `tt-model` (tt-model-manager) con `pull`, `serve`, `check` y `stop`; servidor HTTP compatible con OpenAI en el puerto 20000.
- Primer arranque: empaquetado local de caches del MoE y compilacion de kernels TT-NN por longitud de prompt, lo que incrementa la latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo | Rendimiento documentado |
|---|---|---|---|---|---|---|
| Surogate3.7-35B-A3B-tt-model | 35B | 3B | 4224 tokens | apache-2.0 | Tenstorrent Blackhole (P150, p300, p300x2) | TTFT 265,1 ms; 67,18 tg (p150) |
| surogate/Surogate3.7-35B-A3B | 35B | 3B | no disponible | apache-2.0 | GPU/CPU segun implementacion | no disponible |
| Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix | 35B | 3B | no disponible | apache-2.0 (pesos) | Tenstorrent | no disponible |

La comparativa con modelos MoE de tamano equivalente en GPU no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Hardware cerrado: requiere especificamente Linux x86_64 y Blackhole P150, con TT-KMD >= 2.11. No es desplegable en GPU de consumo.
- Una sola peticion simultanea (`max_num_seqs = 1`) y contexto de 4224 tokens: insuficiente para produccion con concurrencia o documentos largos.
- Primer arranque costoso por compilacion de kernels TT-NN y empaquetado de caches del MoE.
- Idiomas soportados no documentados; no asumir calidad multilingue.
- Riesgo de alucinacion y sesgos del modelo base: no disponible.
- El bundle es un proyecto comunitario independiente, sin afiliacion, aval ni patrocinio de Tenstorrent Inc.
- Fecha de publicacion muy reciente (20 de diciembre de 2026) y nula adopcion medible (0 descargas, 0 likes) al consultar: evaluar con precaucion en produccion.

## Enlaces

- https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-tt-model
- https://huggingface.co/surogate/Surogate3.7-35B-A3B
- https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix
- https://github.com/XylolabsInc/tensix-runner
- https://github.com/XylolabsInc/tensix-kernels
- https://github.com/tenstorrent/tt-model-manager
