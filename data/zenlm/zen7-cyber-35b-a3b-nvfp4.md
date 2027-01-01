# zenlm/zen7-cyber-35b-a3b-nvfp4

## Resumen

Zen 7 Cyber 35B-A3B (NVFP4) es un modelo de lenguaje y vision especializado en ciberseguridad defensiva, analisis de vulnerabilidades e ingenieria de deteccion, publicado por `zenlm` y desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Forma parte de la familia Zen 7 MoE, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, y deriva del modelo base `zenlm/zen7-35b-a3b-nvfp4` mediante la fusion de 57 tensores densos especializados sobre el backbone compartido.

La variante aqui documentada esta cuantizada en formato NVIDIA NVFP4 (FP4 de 4 bits), lo que reduce el peso de los pesos a unos 46,9 GB distribuidos en siete shards de safetensors. El modelo acepta entradas de tipo imagen-texto a texto (`image-text-to-text`) y declara capacidad conversacional, soporte de la plataforma MCP y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en combinar un modelo MoE grande con cuantizacion NVFP4 y un dominio de especializacion acotado (seguridad defensiva), lo que permite desplegarlo en hardware con memoria de GPU limitada manteniendo ventanas de contexto declaradas de hasta 1.048.576 posiciones en el `config.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (40 capas, 256 expertos enrutados con 8 activos por token, `ple_layer_ids = [2]`, `qwen4_moe` en los tags) |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | 3 mil millones (3B) |
| Longitud de contexto | 1.048.576 posiciones maximas declaradas en `config.json` |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits de NVIDIA) |
| Idiomas soportados | Ingles (`en`) y multilingue (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (124.267 tensores en 7 shards; 46.877.916.172 bytes para los pesos del modelo; 46.902.465.996 bytes totales con los pesos auxiliares) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) hibrida con 40 capas y 256 expertos enrutados, de los cuales se activan 8 por token. El `config.json` declara 1.048.576 posiciones maximas de contexto y una capa de `ple_layer_ids = [2]`. Sobre el backbone MoE compartido heredado de `zenlm/zen7-35b-a3b-nvfp4` se fusionan 57 tensores densos especializados en ciberseguridad defensiva, analisis de vulnerabilidades e ingenieria de deteccion, lo que convierte el modelo en una variante de dominio sobre la familia Zen 7.

La cuantizacion se ha realizado con NVIDIA NVFP4, segun los tags del repositorio (`nvfp4`, `fp4`, `quantized`, `modelopt`, `8-bit`). El paquete incluye ademas pesos de recurrencia complementarios en `extras/zen7_loop_weights.safetensors` (24.549.824 bytes), lo que apunta a un mecanismo de iteracion o "looping" sobre las representaciones internas del transformer, aunque la model card no detalla su funcionamiento. No se documentan en la model card el volumen total de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversaciones multi-turno en ingles (y multilingue segun la model card).
- Especializacion en ciberseguridad defensiva: analisis de vulnerabilidades, ingenieria de deteccion y respuesta ante incidentes.
- Entrada de imagen y texto (`pipeline_tag: image-text-to-text`), con imagen como modalidad de entrada.
- Soporte declarado de MCP (Model Context Protocol) mediante el tag `mcp`, orientado a orquestacion con herramientas y agentes.
- Uso conversacional con contexto muy largo declarado (hasta 1.048.576 posiciones en configuracion).
- Capacidades de razonamiento y resolucion de tareas propias de un MoE de 35B-A3B, aunque la model card no cuantifica pruebas especificas.
- No se documentan en la informacion disponible capacidades de audio, video ni generacion de imagenes.

## Casos de uso

- Revision de codigo enfocada en seguridad en pipelines de CI/CD: integrar el modelo como paso de analisis estatico sobre diffs de PR para detectar patrones de inyeccion, deserializacion insegura o uso indebido de secretos, aprovechando sus 3B de parametros activos para mantener el coste por inferencia bajo.
- Ingenieria de deteccion en SIEM: generar y depurar reglas (Sigma, YARA, KQL) a partir de descripciones de incidentes o de muestras de logs, con conversaciones multi-turno para iterar firmas de deteccion.
- Analisis y triaje de alertas con contexto largo: ingestas de informes, tickets y trazas de hasta cientos de miles de tokens permiten razonar sobre historicos completos de un incidente sin truncar evidencia.
- Asistente de analisis de vulnerabilidades: interpretar avisos CVE/NVD y avisos de los fabricantes, resumir impacto y proponer mitigaciones y prioridades de parcheo, con soporte para adjuntar capturas o diagramas de infraestructura (modalidad imagen-texto).
- Orquestacion de agentes SOC: mediante MCP y el protocolo de tool calling que suele acompanar a los modelos conversacionales de la familia, encadenar consultas a EDR, SIEM y CMDB dentro de flujos multi-paso de triaje automatizado.
- Asistencia a equipos de respuesta a incidentes: redactar informes de post-mortem y guiones de contencion a partir de notas operativas y capturas de pantalla de consolas de administracion.
- Generacion y validacion de politicas de seguridad (por ejemplo, reglas de firewall o politicas de IAM) con verificacion cruzada contra documentacion interna, aprovechando el contexto extendido para incluir las politicas vigentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a <https://zenlm.io/benchmarks> para resultados de HIP-0311 SEI v1.0 y RSI Bench, pero los valores numericos no aparecen en el material proporcionado, por lo que no se reproduce ninguna cifra.

## Requisitos de hardware

- El repositorio declara 46.902.465.996 bytes totales (unos 46,9 GB) en 8 archivos; los pesos del modelo suman 46.877.916.172 bytes en 7 shards NVFP4. Esa cifra orienta el requisito minimo de memoria, pero la cuantizacion NVFP4 solo se ejecuta de forma nativa en GPUs NVIDIA Blackwell (serie RTX 50 y B100/B200); en arquitecturas anteriores habria que descomprimir los pesos, con el incremento de memoria correspondiente que no se detalla en la informacion disponible.
- Para caber en una unica GPU son necesarias placas con uns 48 GB de VRAM o mas: NVIDIA B200 (180 GB), GB200, H100/H200 (80-141 GB) o A100 (80 GB). En consumer, una RTX 5090 de 32 GB no es suficiente para los 46,9 GB de pesos sin descargar capas a memoria del sistema; con RTX 5090 habria que recurrir a descarga en CPU o a dividir el modelo entre varias GPUs.
- VRAM estimada: no disponible en detalle para la ventana de contexto completa de 1.048.576 posiciones; con el modelo cargado en NVFP4 el piso es el propio tamano de pesos (~47 GB) mas la cache KV, cuyo coste exacto no se especifica (depende de capas y dimensiones de atencion que la model card no publica).
- Despliegue: la model card da ejemplos para `hanzo-engine serve -m zenlm/zen7-cyber-35b-a3b-nvfp4 --port 36906` y `vllm serve zenlm/zen7-cyber-35b-a3b-nvfp4 --trust-remote-code`. No se documenta soporte via llama.cpp, Ollama ni TGI (los formatos GGUF y otros formatos de menor precision no aparecen en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Zen 7 Cyber 35B-A3B NVFP4 | 35B | 3B | 1.048.576 | NVFP4 | Apache 2.0 | Hugging Face (zenlm/zen7-cyber-35b-a3b-nvfp4) |
| Zen 7 35B-A3B NVFP4 (base) | 35B | 3B | 1.048.576 | NVFP4 | Apache 2.0 | Hugging Face (zenlm/zen7-35b-a3b-nvfp4) |
| Otros modelos MoE de 30-40B con activacion ~3B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa soportada por la informacion es con el modelo base del que deriva: comparte arquitectura MoE, ventana de contexto y licencia, pero la variante Cyber anade 57 tensores densos especializados en seguridad defensiva y amplia la metadata con tags de ciberseguridad y MCP.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta una evaluacion de sesgos ni una auditoria de seguridad de la propia variante.
- Riesgo de alucinacion: no se reportan evaluaciones especificas; en tareas de seguridad, la generacion de reglas de deteccion o recomendaciones de remediacion debe validarse antes de llevarse a produccion.
- Alcance idiomatico: aunque se declara multilingue, el unico idioma listado en la metadata es `en`; el rendimiento fuera del ingles no se documenta.
- Cobertura de dominio: el modelo esta afilado para seguridad defensiva; el rendimiento fuera de ese nicho, comparado con el base `zen7-35b-a3b-nvfp4`, no se cuantifica.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige conservar avisos de copyright y NOTICE; el NOTICE del repo incluye atribuciones a terceros que deben respetarse.
- Dependencia de hardware: la cuantizacion NVFP4 requiere GPUs Blackwell o la descompresion de pesos en otras arquitecturas; el requisito real de VRAM para el contexto maximo declarado no esta documentado.
- Despliegue: la model card exige `--trust-remote-code` en vLLM, lo que implica ejecutar codigo no auditado del repositorio.
- Tamano del repositorio: 227,8 GB en Hugging Face, aunque los archivos de pesos declarados suman 46,9 GB; el desglose del resto no se detalla en la informacion disponible (probablemente incluye ficheros duplicados u otros artefactos del snapshot).
- Recuento de descargas y popularidad: 743 descargas y 1 like en el momento de la consulta; no hay evidencia de adopcion amplia en produccion todavia.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4)
- [Modelo base: zenlm/zen7-35b-a3b-nvfp4](https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4)
- [SHA256SUMS](https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/SHA256SUMS)
- [NOTICE](https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/NOTICE)
- [LICENSE](https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/LICENSE)
- [Benchmarks Zen LM](https://zenlm.io/benchmarks)
- [Satori Witness Explorer](https://zenlm.io/witness)
- [Proofs](https://proofs.hanzo.ai)
- [Zen LM](https://zenlm.io)
- [Hanzo AI, Inc.](https://hanzo.ai)
- [Zoo Labs Foundation](https://zoo.ngo)
- [zoo.network](https://zoo.network)
