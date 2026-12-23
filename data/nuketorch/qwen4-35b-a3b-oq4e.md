# NukeTorch/Qwen4-35B-A3B-oQ4e

## Resumen

NukeTorch Qwen4 Edition 1.0 es un paquete de inferencia local para Apple Silicon que sirve el modelo Qwen4 35B A3B (variante MoE de 35.000 millones de parametros totales y 3.000 millones activos) en cuantizacion oQ4e con decodificacion especulativa mediante un modelo draft propio. Lo publica NukeTorch, Inc. en el repositorio `NukeTorch/Qwen4-35B-A3B-oQ4e` de Hugging Face, derivado del checkpoint `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, que a su vez parte del Qwen4 original del equipo Qwen bajo licencia Apache 2.0.

El objetivo es ejecutar un modelo de codigo y vision de gran tamano completamente en local en un Mac, sin depender de APIs en la nube, exponiendo endpoints compatibles con las APIs de OpenAI y Anthropic y con soporte para agentes de programacion como Claude Code y OpenCode. El autor reporta una media de 356,1 tokens por segundo en 40 tareas de programacion sobre un M5 Max (GPU de 40 nucleos, 64 GB), con picos de 417,8 tokens por segundo en tareas de correccion de codigo.

La relevancia actual radica en que combina un modelo MoE de contexto largo (hasta 1M de tokens segun la documentacion del servidor) con un motor optimizado para Metal y decodificacion especulativa, lo que permite velocidades de generacion comparables a las de servicios en la nube en hardware de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; arquitectura exacta no disponible |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones), segun la denominacion A3B |
| Longitud de contexto | Hasta 1M de tokens (limitado por la memoria disponible) |
| Tipos de cuantizacion | oQ4e (cuantizacion de 4 bits del ecosistema MLX) |
| Idiomas soportados | No disponible |
| Licencia | nuketorch-qwen4-edition-1.0 (motor); Apache 2.0 (servidor, cliente y draft model); Apache 2.0 (Qwen4 base) |
| Formato de pesos | Pesos MLX para Apple Silicon (formato nativo de mlx-community); tamano de repo en HF: 0,0 GB |
| Modelo base | mlx-community/Qwen4-35B-A3B-oQ4e-mtp |
| Pipeline | image-text-to-text |
| Requisitos de sistema | macOS 27.2 o superior, Apple Silicon, 48 GB de RAM o mas, ~37 GB de disco |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4 35B A3B, una arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste computacional por token propio de un modelo de 3B manteniendo la capacidad de representacion de un modelo de 35B. La version distribuida aqui es el checkpoint cuantizado a oQ4e del repositorio `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, optimizado para ejecucion en Apple Silicon mediante MLX y Metal.

NukeTorch anade un modelo draft entrenado a partir de `incoai/Qwen4-35B-A3B-DFlash2` (Apache 2.0) para decodificacion especulativa, que es la tecnica principal responsable de las velocidades reportadas. El servidor incluye ademas cache de conversacion para no reprocesar el historial completo en cada turno, gestion de varias peticiones concurrentes (8 por defecto, configurable con `--lanes`) y niveles de esfuerzo de razonamiento (`reasoning_effort`: xhigh, high, low, off). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable en cuatro niveles (`reasoning_effort`: xhigh, high, low, off; high por defecto).
- Generacion y correccion de codigo, con benchmarks propios sobre 40 tareas de programacion (tareas cortas, correccion de codigo, trabajo con agentes y programas largos).
- Capacidades multimodales de imagen a texto: acepta PNG, JPEG y WebP, hasta 8 imagenes por peticion, a traves de la API compatible con OpenAI.
- Soporte de tool calling y function calling, con streaming y peticiones concurrentes.
- Compatibilidad con agentes de programacion: endpoints compatibles con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/responses`, `/v1/models`) y con Anthropic (`/v1/messages`), lo que permite conectarlo a Claude Code y OpenCode.
- Contexto largo de hasta 1M de tokens, limitado por la memoria del sistema, con cache de conversacion para evitar releer el historial en cada turno.
- Muestreo por defecto recomendado para modo pensamiento: temperature 1.0, top_p 0.95, top_k 20.
- Ejecucion 100% local y privada en Apple Silicon.

## Casos de uso

- Asistente de programacion integrado en el IDE mediante Claude Code: el servidor expone `/v1/messages` con la API de Anthropic, de modo que basta apuntar `ANTHROPIC_BASE_URL` al servidor local para que el agente use el modelo sin enviar codigo a la nube.
- Revision y correccion de codigo en pipelines locales: el benchmark del autor reporta 417,8 tokens por segundo en tareas de correccion de codigo, lo que lo hace adecuado para iterar rapidamente sobre parches y sugerencias en un flujo de desarrollo.
- Agentes autonomos con herramientas: el soporte de tool calling y de varias peticiones concurrentes (8 por defecto, hasta `--lanes 16`) permite ejecutar agentes multi-paso que llaman a funciones y mantienen estado entre turnos.
- Analisis de capturas y diagramas: la entrada image-text-to-text con hasta 8 imagenes por peticion sirve para interpretar capturas de errores, diagramas de arquitectura o interfaces de usuario junto a una pregunta en texto.
- Asistencia sobre repositorios grandes: con contexto de hasta 1M de tokens y cache de conversacion, se pueden cargar ficheros extensos o historiales largos sin reenviar todo el contexto en cada turno, siempre que la RAM lo permita (48 GB minimo, 64 GB en el equipo de pruebas).
- Prototipado de aplicaciones con API compatible con OpenAI: el cliente Python `openai` funciona apuntando `base_url` a `http://127.0.0.1:8080/v1`, lo que facilita migrar prototipos de la nube a local sin reescribir el codigo.
- Entornos con requisitos de privacidad: al ejecutarse integramente en el Mac, el modelo es adecuado para equipos que no pueden enviar codigo o datos a servicios externos.

## Benchmarks y rendimiento

El autor publica un benchmark propio de velocidad de generacion sobre 40 tareas de programacion, ejecutado en un M5 Max (GPU de 40 nucleos, 64 GB), un usuario, modo pensamiento activado, temperature 1.0, midiendo desde el primer token hasta el ultimo, con tres repeticiones:

| Media de tokens por segundo | NukeTorch Qwen4 Edition 1.0 | Splash 1.9.1 | oMLX 0.8.8 |
|---|---:|---:|---:|
| Tareas cortas de programacion | 358,3 | 312,9 | 242,4 |
| Correccion de codigo | 417,8 | 366,6 | 275,6 |
| Trabajo de agente con herramientas | 337,4 | 272,6 | 215,9 |
| Programas largos | 311,0 | 297,5 | 244,8 |
| Media de las 40 tareas | 356,1 | 312,4 | 244,7 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La puntuacion de 356,1 mencionada en la model card corresponde a la media de tokens por segundo, no a una metrica de precision.

## Requisitos de hardware

- RAM: 48 GB o mas; el equipo de pruebas es un M5 Max con 64 GB. La opcion `--max-memory` permite fijar un limite en GB por encima del cual el servidor no arranca.
- Disco: aproximadamente 37 GB para el modelo y NukeTorch.
- Sistema: Mac con Apple Silicon y macOS 27.2 o superior; probado en M5 Max y M4 Max.
- GPU: exclusivamente Apple Silicon con Metal; no hay soporte documentado para GPU NVIDIA, AMD ni CPU x86.
- Despliegue: servidor propio de NukeTorch (`nuketorch-server`), distribuido como tarball con script `run.zsh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 356,1 tokens por segundo de media en las 40 tareas del benchmark del autor sobre M5 Max; no hay datos de latencia ni de throughput en otros chips.
- Concurrencia: 8 peticiones simultaneas por defecto, configurable con `--lanes`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NukeTorch Qwen4 Edition 1.0 (Qwen4 35B A3B oQ4e) | 35B totales / 3B activos | Hasta 1M tokens | Motor: nuketorch-qwen4-edition-1.0; servidor: Apache 2.0; base Qwen4: Apache 2.0 | Hugging Face (repo NukeTorch) y GitHub de NukeTorch; solo Apple Silicon |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales / 3B activos | No disponible | Apache 2.0 (Qwen4) | Hugging Face; formato MLX |
| Qwen4 35B A3B (original del equipo Qwen) | 35B totales / 3B activos | No disponible | Apache 2.0 | No incluido en esta descarga; distribuido por el equipo Qwen |
| Splash 1.9.1 (motor de inferencia) | No aplica (motor) | No disponible | No disponible | Comparado en el benchmark del autor: 312,4 tokens/s de media |
| oMLX 0.8.8 (motor de inferencia) | No aplica (motor) | No disponible | No disponible | Comparado en el benchmark del autor: 244,7 tokens/s de media |

La comparativa de rendimiento disponible es unicamente frente a otros motores de inferencia (Splash y oMLX), no frente a otros modelos. No hay datos comparativos de calidad con modelos de tamano similar.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: requiere Mac con chip Apple Silicon, macOS 27.2 o superior y al menos 48 GB de RAM; no es desplegable en GPU NVIDIA ni en servidores x86.
- Licencia restrictiva del motor: la NukeTorch License, Qwen4 Edition, es gratuita solo para uso personal, escuelas y universidades, y organizaciones con menos de 10 millones de dolares de ingresos y menos de 250 personas; el resto solo puede evaluarla durante 30 dias. El uso comercial requiere contactar con contact@nuketorch.ai.
- El modelo Qwen4 base no forma parte de la descarga y debe obtenerse por separado del repositorio `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`.
- NukeTorch, Inc. no esta afiliada al equipo Qwen.
- El contexto de hasta 1M de tokens esta limitado por la memoria disponible; con 48 GB de RAM el contexto practico sera muy inferior al maximo teorico.
- No hay informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de calidad independientes.
- Los benchmarks publicados miden solo velocidad de generacion en un unico equipo (M5 Max), con un usuario y tres repeticiones; no hay datos de rendimiento en M4 Max ni en configuraciones de menor memoria.
- El repositorio de Hugging Face figura con 0 descargas, 0 likes y un tamano de 0,0 GB en el momento de la consulta, lo que sugiere que los pesos no estan alojados en ese repositorio y deben descargarse del checkpoint base de mlx-community.
- El modelo draft de decodificacion especulativa esta entrenado por NukeTorch a partir de `incoai/Qwen4-35B-A3B-DFlash2` (Apache 2.0); su calidad afecta directamente a la velocidad y a la fidelidad de la decodificacion especulativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NukeTorch/Qwen4-35B-A3B-oQ4e
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp (revision 1818a053e7a73515b84be7661dd628c4db7e375f)
- Modelo draft de origen: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Repositorio GitHub y releases: https://github.com/NukeTorch/Qwen4-35B-A3B-oQ4e
- Informe completo del benchmark (PDF): benchmark/qwen4_35b_M5.pdf (referenciado en la model card)
- Prompts del benchmark: benchmark/standard_bench_40_prompts.md (referenciado en la model card)
- Contacto para licencia comercial: contact@nuketorch.ai
