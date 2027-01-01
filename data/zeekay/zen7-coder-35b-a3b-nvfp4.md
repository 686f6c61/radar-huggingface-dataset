# zeekay/zen7-coder-35b-a3b-nvfp4

## Resumen

Zen 7 Coder 35B-A3B NVFP4 es un modelo de mezcla de expertos (MoE) especializado en ingenieria de software y programacion agentica, derivado de `zenlm/zen7-35b-a3b-nvfp4`. Esta edicion concreta, publicada por Zach Kelling bajo la etiqueta "zeekay-edition", es un fork de investigacion personal del maestro canonico `zenlm/zen7-coder-35b-a3b-nvfp4`, mantenido por Hanzo AI, Inc. y la Zoo Labs Foundation.

El modelo combina una arquitectura MoE hibrida con 40 capas, 256 expertos enrutados (8 activos por token) y una longitud maxima declarada de 1.048.576 posiciones en `config.json`. Sobre la columna vertebral MoE se fusionan 57 tensores densos especialistas que orientan el modelo hacia tareas de codigo y MCP (Model Context Protocol). Los pesos estan cuantizados en NVIDIA NVFP4 (FP4), con 7 shards y un total de 46,8 GB en el repositorio.

Su relevancia actual radica en que ofrece un modelo de codigo de gran contexto con cuantizacion FP4 nativa, pensado para despliegue en GPUs Blackwell con motores compatibles (vLLM o Hanzo Engine), bajo licencia Apache 2.0. El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de imagen y texto, aunque la model card no detalla las capacidades de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (`qwen4_moe`), 40 capas, 256 expertos enrutados, 8 activos por token |
| Parametros totales | 35B (denominacion `35b-a3b`; recuento sin verificar) |
| Parametros activos | 3B (denominacion `a3b`; recuento sin verificar) |
| Longitud de contexto | 1.048.576 posiciones maximas en `config.json` |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA), etiqueta adicional `8-bit` / `modelopt` |
| Idiomas soportados | Ingles y multilingue (sin lista cerrada de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 124.267 tensores, 46.877.916.132 bytes) |

Datos adicionales: `ple_layer_ids = [2]`, pesos de recurrencia complementarios en `extras/zen7_loop_weights.safetensors` (24.549.824 bytes), total de 8 ficheros y 46.902.465.956 bytes.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE hibrida con 40 capas y 256 expertos enrutados, de los cuales 8 se activan por token, lo que da lugar a una relacion de aproximacion de 3B parametros activos sobre 35B totales. La configuracion incluye `ple_layer_ids = [2]` y una ventana maxima declarada de 1.048.576 posiciones. Sobre el backbone MoE compartido se fusionan 57 tensores densos "especialistas" (specialist delta) que ajustan el modelo hacia ingenieria de software. Existen ademas pesos de recurrencia complementarios (`zen7_loop_weights.safetensors`), lo que sugiere un mecanismo de recurrencia o "loop" en la inferencia, aunque la model card no describe su funcionamiento.

Los pesos estan cuantizados con NVIDIA NVFP4 (FP4) mediante modelopt, distribuidos en 7 shards. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La model card tampoco detalla innovaciones como decodificacion especulativa o atencion lineal; unicamente cita diagnosticos Satori Witness (`Cl(4,1)` y Cayley-Dickson) y pruebas formales verificadas por maquina como material complementario.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Especializacion en codigo y tareas de ingenieria de software.
- Programacion agentica y flujos multi-paso.
- Soporte de MCP (Model Context Protocol), segun las etiquetas del modelo.
- Tool calling / function calling: no confirmado explicitamente en la model card, pero coherente con la etiqueta `mcp` y el enfoque agentico.
- Capacidades multilingues (etiqueta `multilingual`, sin lista de idiomas).
- Entrada multimodal imagen-texto segun `pipeline_tag: image-text-to-text`; el alcance de las capacidades de vision no esta detallado.
- Modo de razonamiento o etiquetas think: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede completar y explicar codigo en conversaciones multi-turno aprovechando su ventana declarada de 1.048.576 posiciones, adecuada para repositorios grandes.
- Generacion de codigo en produccion con integracion MCP: la etiqueta `mcp` y el enfoque agentico permiten conectarlo a herramientas y servidores MCP para tareas de refactorizacion o generacion de parches.
- Revision de codigo automatizada en CI/CD: su especializacion en ingenieria de software y su contexto extendido permiten analizar diffs y ficheros completos antes de fusionar cambios.
- Agentes de desarrollo autonomos: con 3B parametros activos por token, el coste por paso es bajo frente a un modelo denso de 35B, lo que favorece bucles multi-paso de depuracion.
- Migracion y modernizacion de bases de codigo: el contexto de 1M posiciones permite cargar varios modulos simultaneamente para tareas de portado entre lenguajes o frameworks.
- Analisis de documentacion tecnica con imagenes: al declarar pipeline `image-text-to-text`, puede procesar diagramas de arquitectura o capturas de errores junto a texto, aunque el alcance de vision no esta confirmado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. La model card enlaza a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench), pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma detallada. El repositorio ocupa 46,9 GB en NVFP4, por lo que se necesita al menos ese espacio de pesos en memoria, mas la sobrecarga de activaciones y KV cache.
- GPUs recomendadas: NVIDIA Blackwell, por ser la generacion con soporte nativo de NVFP4 (FP4). No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: no confirmado. El peso de ~46,9 GB supera la VRAM de GPUs consumer habituales de 24 GB; encajaria en tarjetas de 48 GB o superiores, pero no hay datos oficiales.
- Opciones de despliegue: Hanzo Engine (`hanzo-engine serve -m zeekay/zen7-coder-35b-a3b-nvfp4 --port 36905`) y vLLM (`vllm serve zeekay/zen7-coder-35b-a3b-nvfp4 --trust-remote-code`).
- Latencia y throughput estimados: no disponibles.
- Nota: al estar cuantizado en NVFP4, no es compatible con llama.cpp, Ollama o TGI en su formato actual sin reconversion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| zeekay/zen7-coder-35b-a3b-nvfp4 | 35B totales / 3B activos (sin verificar) | 1.048.576 posiciones | Apache 2.0 | Ficha actual |
| zenlm/zen7-coder-35b-a3b-nvfp4 | 35B totales / 3B activos (sin verificar) | 1.048.576 posiciones | Apache 2.0 | Modelo base canonico |
| zenlm/zen7-35b-a3b-nvfp4 | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 (probable) | Modelo base general del que deriva el coder |

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor la describe como "Personal research fork", sin garantias de mantenimiento ni soporte.
- El recuento de parametros (35B / 3B) figura como no verificado en la informacion de Hugging Face.
- El alcance multimodal (`image-text-to-text`) no esta documentado en detalle; las capacidades de vision deben validarse antes de usarlas en produccion.
- La cuantizacion NVFP4 implica perdida de precision que puede afectar a tareas sensibles al detalle numerico o de razonamiento estricto.
- No hay benchmarks publicados en el repositorio, por lo que no es posible contrastar el rendimiento frente a alternativas.
- La lista completa de idiomas soportados no se especifica.
- El prompt system de la model card no detalla sesgos conocidos ni tasas de alucinacion; conviene evaluar en el dominio objetivo antes de desplegar.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo arbitrario del autor.
- Compatibilidad limitada: NVFP4 necesita hardware Blackwell y motores especificos, lo que reduce las opciones de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zeekay/zen7-coder-35b-a3b-nvfp4
- Modelo base canonico: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Modelo base general: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Benchmark (HIP-0311 SEI v1.0 y RSI Bench): https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Sitio del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Perfil de Zach Kelling: https://www.linkedin.com/in/zeekay/
- Perfil de Antje Worring: https://www.linkedin.com/in/antje-worring/
