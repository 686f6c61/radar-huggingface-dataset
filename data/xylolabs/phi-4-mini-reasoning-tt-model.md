# Xylolabs/Phi-4-mini-reasoning-tt-model

## Resumen

Phi-4-mini-reasoning-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Microsoft Phi-4-mini-reasoning sobre hardware Tenstorrent Blackhole, concretamente una única chip P150. No es un modelo entrenado desde cero, sino un bundle de scripts, manifiestos y pesos cuantizados a bfp4-packed (4,69 GB) orientado a un stack específico: tensix-runner, tensix-kernels, ttnn 0.83.0 y tt-model-manager, con un servidor HTTP compatible con la API de OpenAI.

El modelo base, Phi-4-mini-reasoning, es el pequeño de la familia Phi-4 orientado a razonamiento: un transformer denso pensado para generar cadenas de pensamiento antes de responder. La variante de Xylolabs resuelve el problema de llevar ese modelo a aceleradores de Tenstorrent con cuantización de baja precisión (bfp4), algo relevante para investigadores y desarrolladores que trabajan con ASIC/accelerators distintos de GPU NVIDIA y quieren medir latencia, throughput y consumo energético en ese ecosistema.

La publicación es de diciembre de 2026, con la última revisión el 27 de diciembre de 2026, y no registra descargas ni likes en Hugging Face. La licencia de los pesos es MIT (heredada del modelo base) y los scripts y manifiestos del bundle son Apache-2.0. El proyecto es independiente y no está afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso del modelo base microsoft/Phi-4-mini-reasoning (no se detalla en la model card del bundle) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | max_model_len = 4224 en el servidor HTTP del bundle |
| Tipos de cuantizacion | bfp4-packed (bfp4) |
| Idiomas soportados | No disponible |
| Licencia | MIT para los pesos; Apache-2.0 para scripts y manifiestos del bundle |
| Formato de pesos | Pesos bfp4-packed (carpeta bfp4-packed/, 4,69 GB); no se indica safetensors ni GGUF |
| Modelo base | microsoft/Phi-4-mini-reasoning |
| Runtime | ttnn 0.83.0, tensix-runner, tensix-kernels, tt-model-manager |
| Servidor | HTTP compatible con API de OpenAI, max_num_seqs = 1 |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), P300 (2 chips), P300x2 (4 chips) en QuietBox 2 |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 |

## Arquitectura y entrenamiento

El bundle no aporta detalles de entrenamiento ni de la arquitectura interna del modelo base. Phi-4-mini-reasoning, del que hereda los pesos, es un transformer denso orientado a razonamiento de Microsoft; los datos de preentrenamiento, composición del dataset y si hubo RLHF/DPO no se especifican en la información proporcionada.

La innovación técnica del paquete está en el lado del despliegue: cuantización bfp4-packed compatible con los motores Tensix de Tenstorrent, kernels compilados por longitud de prompt en `.tt-cache`, y ejecución con un servidor HTTP compatible con OpenAI que expone el modelo a clientes habituales. Los pesos se cargan desde el repositorio Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix (commit 98416ae14b50, carpeta `bfp4-packed/`, 4,69 GB). El bundle compila kernels TT-NN por primera vez según la longitud del prompt, por lo que el arranque inicial implica un coste de compilación.

## Capacidades

- Generación de texto en modo texto a texto con pipeline `text-generation`.
- Razonamiento: el modelo base está orientado a generar cadenas de pensamiento; la model card menciona que se conservan las etiquetas de herramienta en las respuestas al tratarse de una revisión que corrige errores en peticiones inválidas.
- Tool calling y etiquetas de herramientas: la revisión del 2026-12-27 indica que se mantienen las etiquetas de herramientas en las respuestas.
- Integración como servidor compatible con OpenAI, lo que permite consuming desde clientes estándar.
- Capacidades multilingües: no disponibles en la información del bundle.
- Modo visión, audio u otras modalidades: no disponible.
- Ejecución en un único request a la vez (`max_num_seqs = 1`).

## Casos de uso

- Evaluación de razonamiento en aceleradores Tenstorrent: desplegar el modelo en una Blackhole P150 para medir throughput (117,64 tok/s generativos) y TTFT (87,1 ms) sobre ISL 512 / OSL 128 y comparar con GPU.
- Prototipado de aplicaciones de razonamiento con presupuesto energético ajustado: con 77,2 W y 0,653 J/tok en la P150, el paquete sirve para escenarios donde el consumo por token es un criterio de diseño.
- Servidor local de un solo usuario para asistentes técnicas: al limitarse a `max_num_seqs = 1`, es adecuado para uso interactivo personal o demostraciones, no para tráfico concurrente.
- Integración con agentes de código: el quickstart incluye un prompt para que un agente de programación instale y ejecute el modelo mediante tt-model; útil como componente de prueba en pipelines de agentes que necesitan un endpoint OpenAI.
- Investigación sobre cuantización bfp4 en modelos de razonamiento: al estar basado en Phi-4-mini-reasoning con pesos bfp4-packed, permite estudiar la degradación de calidad (divergencia KL y precisión de comprobación de respuestas se remiten al repo hermano Tenstorrent-Tensix).
- Demostraciones de portabilidad de modelos: el bundle expone cómo se empaqueta un modelo Phi-4 para el stack Tenstorrent, reproducible mediante tt-model pull/serve en Linux x86_64 con TT-KMD >= 2.11.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible corresponden a inferencia en QuietBox 2 (4 x Blackhole p300c, 180 W TDP, ttnn 0.83.0), con ISL 512, OSL 128 y 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 87,1 | 5.876,4 | 117,64 | 77,2 | 0,653 | 1 chip bfp4-packed (sostenido: 118,11) |
| p300 | 512 | 128 | 1 | 187,4 | 2.732,2 | 123,62 | 130,7 | 0,736 | 2 chips bfp4-packed (sostenido: 177,48) |
| p300x2 | 512 | 128 | 1 | 99,4 | 5.148,9 | 135,20 | 209,9 | 1,242 | 4 chips bfp4-packed (sostenido: 169,07) |

Los valores de divergencia KL y precisión de comprobación de respuestas no se incluyen en esta ficha; la model card remite al repositorio Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no disponible (el modelo no se ejecuta en GPU); pesos en formato bfp4-packed con un tamaño de 4,69 GB.
- Hardware objetivo: Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) y P300x2 / QuietBox 2 con 4 x p300c y 180 W TDP.
- Sistema operativo y kernel: Linux x86_64, TT-KMD >= 2.11; SFPI 7.96.0 provisionado por `install.sh` en el venv del bundle.
- GPU consumer: no aplica al bundle; el modelo base Phi-4-mini-reasoning podría ejecutarse en GPU con otros formatos, pero la información disponible no lo especifica.
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) con servidor HTTP compatible con OpenAI en el puerto indicado (ejemplo: 20000); stack ttnn 0.83.0.
- Latencia y throughput estimados: según tabla superior; TTFT 87,1 ms y 117,64 tok/s en P150; 135,20 tok/s en p300x2; 0,653 J/tok en P150.
- Arranque: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`.
- Concurrencia: servidor de una sola petición (`max_num_seqs = 1`, `max_model_len = 4224`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-tt-model | No disponible (hereda Phi-4-mini-reasoning) | 4224 en servidor del bundle | 117,64 tok/s tg en P150; tabla arriba | MIT (pesos), Apache-2.0 (scripts) | Hugging Face, 0 descargas |
| microsoft/Phi-4-mini-reasoning | No indicado en esta ficha | No indicado en esta ficha | No disponible | MIT | Hugging Face (modelo base) |
| Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix | No disponible | No disponible | Pesos bfp4-packed (4,69 GB); KL y answer-check referidos aquí | No indicado | Hugging Face (repo hermano) |
| Alternativas en GPU (p. ej. variantes de Phi-4 en formato GGUF) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Servidor de una sola petición: `max_num_seqs = 1` impide atender tráfico concurrente; apto para uso personal o demostración, no para producción multi-usuario.
- Contexto efectivo limitado a `max_model_len = 4224` en este servidor, muy por debajo de ventanas de 32k o más en modelos comparables.
- Primera ejecución costosa: compilación de kernels TT-NN por longitud de prompt en `.tt-cache`; la latencia inicial no es la de régimen estable.
- Dependencia fuerte de versiones: TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 y commits fijados de tensix-runner y tensix-kernels; no es un paquete portable fuera del ecosistema Tenstorrent.
- Licencia MIT en pesos y Apache-2.0 en scripts; revisar LICENSE-MODEL y NOTICE del bundle antes de uso comercial.
- Sin datos de idiomas soportados ni de sesgos o alucinación en la model card; el riesgo de alucinación del modelo base no está cuantificado aquí.
- El proyecto es comunitario e independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio recién creado (20 de diciembre de 2026) y sin uso registrado (0 descargas, 0 likes): madurez y soporte no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-tt-model
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de pesos: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
