# Xylolabs/Qwen3-4B-SafeRL-tt-model

## Resumen

Xylolabs/Qwen3-4B-SafeRL-tt-model es un paquete de despliegue ("bundle") que permite ejecutar el modelo Qwen/Qwen3-4B-SafeRL sobre un chip Tenstorrent Blackhole, en concreto un P150, mediante los componentes tensix-runner y tensix-kernels sobre ttnn 0.83.0. No es un modelo entrenado desde cero ni un fine-tune propio: el autor (Xylolabs) empaqueta kernels y scripts para servir pesos ya cuantizados del modelo base, originalmente entrenado por el equipo de Qwen.

El objetivo del proyecto es ofrecer una alternativa de inferencia en hardware de aceleración no-GPU (ASIC Tenstorrent) con un servidor de API compatible con OpenAI y gestión del ciclo de vida vía tt-model (pull, serve, check, stop). Los pesos incluidos provienen de Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix en formato bfp8-packed, ocupando 5,43 GB, lo que encaja en los 32 GB GDDR6 del chip Blackhole.

Es relevante porque muestra la portabilidad de un modelo Qwen3 de 4 mil millones de parámetros a hardware Tenstorrent con un empaquetado reproducible para agentes y usuarios: en una única llamada `tt-model pull` y `tt-model serve` se levanta un endpoint HTTP en el puerto 20000. El proyecto es de comunidad, sin afiliación oficial con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-SafeRL; sin detalle adicional en la información disponible) |
| Parametros totales | 4B (según el nombre del modelo base Qwen3-4B-SafeRL) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor de este bundle (ventana nativa de Qwen3-4B-SafeRL no indicada en la información) |
| Tipos de cuantizacion | bfp8-packed (formato BFP8 empaquetado sobre Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts/servidor) y apache-2.0 (pesos heredados del upstream) |
| Formato de pesos | bfp8-packed (directorio `bfp8-packed/`, 5,43 GB), generado a partir de Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El bundle ejecuta Qwen/Qwen3-4B-SafeRL, un modelo de la familia Qwen3-4B (arquitectura transformer, ~4 mil millones de parámetros) con un ajuste adicional SafeRL publicado como upstream. Los detalles concretos de composición del dataset, número de tokens de entrenamiento, uso de RLHF/DPO o técnicas de alineación aplicadas en SafeRL no figuran en la información disponible.

La parte técnica propia de este paquete se centra en la ejecución sobre hardware Tenstorrent: carga de pesos bfp8-packed en el chip Blackhole P150 (32 GB GDDR6) usando tensix-runner y tensix-kernels con ttnn 0.83.0, compilación de kernels TT-NN por longitud de prompt en la primera ejecución hacia `.tt-cache`, y un servidor HTTP compatible con OpenAI. El modo "thinking" está desactivado por defecto y se habilita enviando `"chat_template_kwargs": {"enable_thinking": true}` en la petición (etiquetas think del modelo base). La decodificación es plain decode sin MTP (según notas del benchmark). Los benchs publicados miden tres perfiles (p150, p300, p300x2) con batch 1, ISL 512 y OSL 128.

## Capacidades

- Generación de texto en un endpoint HTTP compatible con OpenAI (puerto 20000 por defecto).
- Soporte de tool calling, comprobable mediante `tt-model check --tools`.
- Modo "thinking" opcional (desactivado por defecto; se activa con `chat_template_kwargs.enable_thinking = true`), con etiquetas think del modelo base.
- Comportamiento compatible con agentes: la model card incluye un prompt listo para que un agente de código lance el despliegue.
- Capacidades heredadas del modelo Qwen3-4B-SafeRL subyacente (razonamiento, código, matemáticas, etc.) pero sin detalle explícito en la información disponible sobre qué capacidades específicas mantiene tras el ajuste SafeRL.
- Idiomas: no disponible.

## Casos de uso

- Despliegue local de un modelo de 4B en hardware Tenstorrent: `tt-model pull --with-weights` y `tt-model serve` levantan en un solo comando un endpoint OpenAI-compatible para entornos en los que no se quiere depender de GPUs NVIDIA.
- Automatización de agentes de código en un único usuario: con `max_num_seqs: 1` y 4.224 tokens de contexto por defecto, encaja como asistente local unipersonal para tareas de completado y tool calling en un puesto de desarrollo.
- Prototipado de pipelines con tool calling: la comprobación `tt-model check --tools` valida de forma rápida si el servidor responde correctamente a peticiones con funciones, útil como smoke test en CI tras actualizar kernels o pesos.
- Evaluación de hardware alternativo (ASIC vs GPU): los perfiles p150, p300 y p300x2 permiten comparar TTFT, pp y tg en batch 1 con ISL 512 y OSL 128 sobre Blackhole P150 y QuietBox 2, con cifras ya publicadas de 108,5 ms de TTFT y 83,15 tok/s en p150.
- Servicio interno de generación con requisitos de eficiencia energética: los datos publicados indican 0,816 J/tok en p150 a 71,5 W, útil para entornos con presupuesto térmico/energético ajustado en los que el throughput (83 tok/s) es suficiente.
- Reproducción de builds de modelos con cuantización BFP8: el pin de commits en `install.sh` y la referencia a la revisión `c59a2d8b4132` de los pesos bfp8-packed permiten reconstruir exactamente el entorno (ttnn 0.83.0, SFPI 7.96.0) para auditoría o replicación.
- Integración con agentes automatizados basada en la "Slowstart for humans" descrita en la model card: útil para que un agente de desarrollo lance el despliegue y valide el endpoint sin intervención manual.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor (Blackhole p300c / TT-QuietBox 2, 180 W TDP, batch 1, plain decode sin MTP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Watios | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 108,5 | 4.721,0 | 83,15 | 71,5 | 0,816 | 1 chip bfp8-packed (d4096: 71,15) |
| p300 | 512 | 128 | 1 | 78,7 | 6.507,8 | 120,92 | 137,1 | 1,018 | 2 chips bfp8-packed (d4096: 98,28) |
| p300x2 | 512 | 128 | 1 | 70,5 | 7.259,4 | 131,29 | 222,2 | 1,555 | 4 chips bfp8-packed (d4096: 113,51) |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM / memoria requerida: 5,43 GB de pesos en `bfp8-packed/`; el chip Blackhole P150 dispone de 32 GB GDDR6.
- GPU/ASIC recomendado: 1 chip Tenstorrent Blackhole P150 como mínimo; también soporta p300 (2 chips) y p300x2 (4 chips) según los perfiles de rendimiento.
- Sistemas compatibles: TT-QuietBox 2 (Blackhole p300c, 180 W TDP) validado en los benchmarks.
- No cabe en GPU consumer: esta build está orientada específicamente a hardware Tenstorrent; no se reporta soporte CUDA ni GGUF en este bundle.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 (instalado automáticamente por `install.sh` si es necesario).
- Opciones de despliegue: tt-model (pull/serve/check/stop) con servidor HTTP OpenAI-compatible; tensix-runner + tensix-kernels sobre ttnn.
- Configuración del servidor: `max_num_seqs: 1` (servicio mono-usuario), contexto por defecto 4.224 tokens.
- Compilación de kernels: la primera petición por longitud de prompt compila kernels TT-NN en `.tt-cache`, con impacto en latencia inicial.
- Latencia y throughput (medidos): TTFT 108,5 ms / 83,15 tok/s (p150); 78,7 ms / 120,92 tok/s (p300); 70,5 ms / 131,29 tok/s (p300x2), todos con ISL 512 y OSL 128.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-tt-model | 4B | 4.224 (por defecto en este bundle) | Blackhole P150/P300 (1-4 chips) | apache-2.0 | Hugging Face (bundle) |
| Qwen/Qwen3-4B-SafeRL (base) | 4B | no disponible en esta información | GPU (formato estándar) | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix (pesos) | 4B | no disponible | Tenstorrent | apache-2.0 | Hugging Face (revisión `c59a2d8b4132`) |

No se dispone en la información proporcionada de comparativas de rendimiento con otros modelos del mismo tamaño o tarea sobre Tenstorrent; los únicos datos comparativos publicados son internos del bundle (p150, p300, p300x2).

## Limitaciones y advertencias

- Servicio mono-usuario: `max_num_seqs: 1`, no apto para cargas concurrentes sin rediseño del servidor.
- Ventana de contexto por defecto de 4.224 tokens; prompts más largos pueden quedar truncados si no se ajusta la configuración.
- Primera ejecución costosa: compilación de kernels TT-NN por longitud de prompt hacia `.tt-cache`, lo que penaliza arranques en frío y peticiones con longitudes variadas.
- Requisitos estrictos de entorno: Linux x86_64, un chip Blackhole con 32 GB GDDR6, TT-KMD >= 2.11, ttnn 0.83.0 y SFPI 7.96.0; no se reporta soporte Windows/macOS, CUDA ni formato GGUF.
- Dependencia de forks/commits fijados de tensix-runner y tensix-kernels: actualizar el stack puede romper el bundle hasta que se actualicen los pins.
- Riesgo de alucinación inherente al modelo base Qwen3-4B-SafeRL: no hay benchmarks de precisión publicados en la información disponible para este bundle.
- Idiomas soportados no documentados en la model card; no se garantiza cobertura multilingüe más allá de lo que ofrezca el modelo base.
- Licencia: tanto los scripts/servidor (Apache-2.0, © 2026 Jiyong Youn (hletrd), Xylolabs Inc.) como los pesos heredan `apache-2.0`; se permite uso comercial, pero se debe respetar la atribución y los avisos de licencia.
- Proyecto de comunidad: expresamente no afiliado ni respaldado por Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas registradas de Tenstorrent Inc.
- Changelog reciente (2026-12-27): se han corregido mensajes de error en peticiones inválidas y se conservan las etiquetas de tool en las respuestas; se recomienda volver a descargar el bundle tras esta actualización.
- Datos de la ficha del repositorio: 0 descargas y 0 likes en el momento de la consulta; el ecosistema y la comunidad de este bundle son todavía muy reducidos.
- Los números de rendimiento están medidos en batch 1, plain decode sin MTP y con telemetría a 4 Hz; no representan cargas con mayor concurrencia o decodificación especulativa.

## Enlaces

- Hugging Face (este bundle): https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Pesos cuantizados (Tenstorrent Tensix): https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix (revisión `c59a2d8b4132`, directorio `bfp8-packed/`, 5,43 GB)
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de assets/tooling de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model: https://github.com/tenstorrent/tt-model-manager
