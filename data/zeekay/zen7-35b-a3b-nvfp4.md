# zeekay/zen7-35b-a3b-nvfp4

## Resumen

Zen 7 Base 35B-A3B NVFP4 es la edicion de servicio en formato NVIDIA FP4 del modelo MoE Zen 7 (35.000 millones de parametros totales, 3.000 millones activos por token), derivado de `zenlm/zen7-35b-a3b`. La version aqui catalogada, `zeekay/zen7-35b-a3b-nvfp4`, es un fork personal de investigacion de Zach Kelling (zeekay) sobre el maestro canonico `zenlm/zen7-35b-a3b-nvfp4`, publicado por Hanzo AI y Zoo Labs Foundation bajo licencia Apache 2.0.

El modelo combina una arquitectura MoE hibrida de 40 capas con 256 expertos enrutados (8 activos por token) y una ventana maxima declarada de 1.048.576 posiciones en `config.json`. Su propuesta principal es ofrecer inferencia de alta eficiencia en hardware Blackwell y Hopper mediante cuantizacion NVFP4 (4 bits nativo), con pesos empaquetados en 7 shards de safetensors que suman 46.877.917.132 bytes, acompanados de pesos de recurrencia complementarios en `extras/zen7_loop_weights.safetensors`.

Es relevante ahora porque demuestra la viabilidad de servir un MoE de 35B con activacion de 3B en FP4 sobre GPUs de nueva generacion, con soporte declarado para vLLM y el motor Hanzo, y con etiquetas que apuntan a casos de codigo agentico y MCP (Model Context Protocol). Existen ediciones especializadas hermanas (coder, cyber, MLX 4-bit y GGUF) que permiten elegir el formato segun el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con recurrencia; 40 capas, 256 expertos enrutados con 8 activos por token, `ple_layer_ids = [2]` |
| Parametros totales | 35B (35.000 millones, segun nombre y model card) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 posiciones maximas (`config.json`) |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA); etiqueta adicional `8-bit` y `modelopt` |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (7 shards, 124.267 tensores) + safetensors de pesos de recurrencia |

## Arquitectura y entrenamiento

La arquitectura es un MoE hibrido de 40 capas con 256 expertos enrutados y 8 activos por token, lo que da una ratio de activacion de aproximadamente 3B sobre 35B parametros totales. Incluye un componente de recurrencia con pesos separados (`extras/zen7_loop_weights.safetensors`, 24.549.824 bytes) y un parametro `ple_layer_ids = [2]` que apunta a una capa de embeddings posicionales o de tipo PLE. El contexto maximo declarado en configuracion es de 1.048.576 posiciones.

La cuantizacion aplicada es NVFP4 (FP4 de NVIDIA), un formato de 4 bits disenado para Blackwell y compatible con Hopper, con 124.267 tensores distribuidos en 7 shards que ocupan 46.877.917.132 bytes. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, etiquetas `conversational`, `text-generation`).
- Razonamiento agentico y codigo agentico (`agentic-coding`), con soporte declarado para MCP (Model Context Protocol).
- Capacidad multimodal de entrada imagen-texto: los tags incluyen `image-text-to-text` y el tipo de arquitectura `qwen4_moe`.
- Capacidades multilingues con soporte explicito de ingles y chino.
- Peso de evaluacion cientifica y matematica (track `weight_only` de SEI v1.0, ver benchmarks).
- Cuantizacion nativa FP4 optimizada para GPU Blackwell y Hopper.
- No se detalla en la model card soporte explicito de tool calling, function calling ni modos de pensamiento (etiquetas think); estos extremos figuran como no disponibles.

## Casos de uso

- Codigo agentico con MCP: el modelo esta etiquetado para `agentic-coding` y `mcp`, por lo que puede utilizarse como cerebro de agentes que ejecutan herramientas y finalizan tareas de programacion sobre repositorios reales.
- Inferencia de alta eficiencia en Blackwell: la cuantizacion NVFP4 reduce el footprint de pesos a aproximadamente 46,9 GB por modelo, permitiendo servir el MoE de 35B en GPUs de nueva generacion con menor coste por token que un equivalente FP8/FP16.
- Evaluacion cientifica y matematica: los resultados SEI v1.0 (69,75/100 en track weight-only) muestran un rendimiento util en tareas de diseno de ingenieria, matematicas y ciencia numerica sin herramientas externas.
- Analisis multimodal imagen-texto: los tags `image-text-to-text` y la arquitectura `qwen4_moe` lo habilitan para tareas de vision-language, como descripcion de imagenes y extraccion de informacion de documentos.
- Servicio multilingue EN/ZH: su soporte explicito de ingles y chino lo hace adecuado para atencion al cliente o generacion de contenido en mercados asiaticos.
- Entrenamiento o ajuste sobre forked edition: al ser un fork personal Apache 2.0 derivado de `zenlm/zen7-35b-a3b-nvfp4`, sirve como base reproducible para investigacion y experimentacion con cuantizacion FP4.
- Sustitucion eficiente de modelos densos de 30B–70B en pipelines donde el presupuesto computacional es la restriccion principal (3B activos por token).

## Benchmarks y rendimiento

Evaluacion publicada en la model card: SEI v1.0, track `weight_only` (HMEM=OFF, PLE=OFF, TTT=OFF, sin herramientas externas, primera respuesta sin asistencia), 179 items en 25 familias, puntuacion global 69,75/100.

| Dominio | Items | Puntos |
|---|---:|---:|
| Engineering Design | 40 | 17,50 / 20 |
| Mathematics | 35 | 11,56 / 20 |
| Numerical Science | 46 | 12,97 / 20 |
| Physical Science | 34 | 13,56 / 20 |
| Software Systems | 24 | 14,17 / 20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de HIP-0311 SEI v1.0 y RSI Bench se enlazan externamente a `zenlm.io/benchmarks`.

## Requisitos de hardware

- VRAM estimada para inferencia: peso de safetensors de 46,9 GB, por lo que el runtime requiere al menos ~47 GB de VRAM mas overhead de activaciones y KV cache.
- GPU recomendadas: NVIDIA Blackwell (por ejemplo B200/GB200) y NVIDIA Hopper (H100/H200) son el objetivo declarado (`blackwell`, `hopper` en tags). No se detalla soporte para Ampere A100.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de 32 GB sin graves penalizaciones; el modelo esta pensado para GPU de datacenter. Para entornos consumer existen variantes `zenlm/zen7-mini-35b-a3b-GGUF` y `zenlm/zen7-35b-a3b-mlx-4bit`.
- Opciones de despliegue: `vllm serve zeekay/zen7-35b-a3b-nvfp4 --trust-remote-code` y el motor Hanzo (`hanzo-engine serve -m zeekay/zen7-35b-a3b-nvfp4 --port 36900`).
- Latencia y throughput: no disponibles en la model card. El formato FP4 y la activacion de 3B por token apuntan a mayor throughput que un equivalente FP8/FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen7-35b-a3b-nvfp4 (este) | 35B totales / 3B activos | 1.048.576 | NVFP4 | Apache-2.0 | Hugging Face |
| zenlm/zen7-35b-a3b-nvfp4 | 35B / 3B | 1.048.576 | NVFP4 | Apache-2.0 | Hugging Face (maestro) |
| zenlm/zen7-coder-35b-a3b-nvfp4 | 35B / 3B | no disponible | NVFP4 | Apache-2.0 | Hugging Face (edicion codigo) |
| zenlm/zen7-cyber-35b-a3b-nvfp4 | 35B / 3B | no disponible | NVFP4 | Apache-2.0 | Hugging Face (edicion ciberseguridad) |
| zenlm/zen7-35b-a3b-mlx-4bit | 35B / 3B | no disponible | MLX 4-bit | Apache-2.0 | Hugging Face (Apple Silicon) |
| zenlm/zen7-mini-35b-a3b-GGUF | 35B / 3B | no disponible | GGUF | Apache-2.0 | Hugging Face (CPU/desktop) |

La diferencia clave frente a `zenlm/zen7-35b-a3b-nvfp4` es que esta es una edicion personal de investigacion de Zach Kelling, no el maestro canonico. La disponibilidad es limitada (0 descargas, 0 likes en el momento de la consulta) y no se documentan cambios tecnicos respecto al maestro.

## Limitaciones y advertencias

- Edicion personal de investigacion (`zeekay-edition`): no es el maestro canonico publicado por Hanzo AI; su mantenimiento, trazabilidad y soporte dependen de un fork individual.
- Cero descargas y cero likes en el momento de la consulta implican baja validacion por parte de la comunidad.
- Riesgo de alucinacion no mitigado ni cuantificado: no se han publicado datos de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan evaluar fidelidad.
- No se detallan sesgos conocidos ni composicion del dataset de entrenamiento, por lo que no se puede evaluar el sesgo de forma rigurosa.
- El soporte de tool calling / function calling y modo de pensamiento no esta documentado; los tags sugieren codigo agentico y MCP, pero la model card no detalla el protocolo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el NOTICE incluye atribuciones de terceros que deben respetarse; consultar `NOTICE` y `LICENSE` antes de produccion.
- El modelo esta optimizado para Blackwell/Hopper con NVFP4; el rendimiento en arquitecturas Ampere o anteriores no esta garantizado ni documentado.
- El contexto maximo de 1.048.576 posiciones aparece en `config.json`, pero no se ha publicado evidencia empirica de rendimiento a ese contexto; no se debe asumir atencion efectiva a tal longitud sin validacion.
- Los pesos de recurrencia (`extras/zen7_loop_weights.safetensors`) son un fichero complementario que puede no cargarse automaticamente en todos los runtimes; verificar el proceso de carga.
- Los benchmarks SEI v1.0 son de un track `weight_only` con HMEM/PLE/TTT desactivados, no comparables directamente con los benchmarks estandar de la industria.

## Enlaces

- Hugging Face (esta edicion): https://huggingface.co/zeekay/zen7-35b-a3b-nvfp4
- Maestro canonico NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Modelo de base: https://huggingface.co/zenlm/zen7-35b-a3b
- Edicion coder NVFP4: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Edicion cyber NVFP4: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Edicion MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Edicion GGUF mini: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/SHA256SUMS
- LICENSE: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zeekay.io: https://zeekay.io
- blog.zeekay.io: https://blog.zeekay.io
