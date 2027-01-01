# zeekay/zen7-cyber-35b-a3b-nvfp4

## Resumen

Zen 7 Cyber 35B-A3B (NVFP4) es un modelo de lenguaje de tipo Mixture of Experts (MoE) especializado en ciberseguridad defensiva, analisis de vulnerabilidades e ingenieria de deteccion, desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation y publicado en Hugging Face bajo el identificador `zeekay/zen7-cyber-35b-a3b-nvfp4`, un fork de investigacion personal de Zach Kelling derivado del modelo canonico `zenlm/zen7-cyber-35b-a3b-nvfp4`. El modelo cuenta con 35.000 millones de parametros totales y 3.000 millones activos por token, con una arquitectura hibrida MoE de 40 capas y 256 expertos enrutados (8 activos por token).

La variante NVFP4 emplea cuantizacion FP4 de NVIDIA sobre 124.267 tensores distribuidos en 7 shards, con un total de 46.877.916.172 bytes de pesos, mas un fichero auxiliar de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24.549.824 bytes). El modelo soporta la pipeline `image-text-to-text`, lo que indica capacidades multimodales de entrada de imagen y texto, y declara un maximo de 1.048.576 posiciones de contexto en `config.json`.

Su relevancia actual radica en que ofrece una especializacion vertical en seguridad (tags `cybersecurity`, `security`, `mcp`, `qsa`) dentro de una familia MoE de gran contexto, con licencia Apache 2.0 permisiva y compatibilidad con motores de despliegue como Hanzo Engine y vLLM. Es un modelo recien publicado (1 de enero de 2027) con cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid MoE (40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones por token) |
| Longitud de contexto | 1.048.576 posiciones maximas (segun `config.json`) |
| Tipos de cuantizacion | NVFP4 / FP4 (cuantizacion NVIDIA, 124.267 tensores), etiqueta adicional de 8 bits y `modelopt` |
| Idiomas soportados | Ingles (`en`) y multilingue (sin listado concreto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (7 shards en `model.safetensors.index.json` + `extras/zen7_loop_weights.safetensors`) |
| Delta especialista | 57 tensores densos especialistas fusionados sobre el backbone MoE compartido de Zen 7 |
| Tamano de pesos | 46.877.916.172 bytes (modelo) + 24.549.824 bytes (pesos de recurrencia) = 46.902.465.996 bytes en 8 ficheros |
| Tamano del repositorio | 46,9 GB |
| Pipeline | `image-text-to-text` |
| Modalidad de entrada | Texto e imagen |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts hibrido de 40 capas con 256 expertos enrutados y 8 expertos activos por token, lo que da lugar a 35.000 millones de parametros totales con 3.000 millones activos. La configuracion incluye `ple_layer_ids = [2]` (probablemente una capa de embeddings posicionales o de posicion aprendida activada en la capa 2) y un maximo de 1.048.576 posiciones de contexto. Sobre el backbone MoE comun de la familia Zen 7 se han fusionado 57 tensores especialistas densos que aportan la capacidades de ciberseguridad y analisis de vulnerabilidades. Ademas, se distribuye un fichero de pesos de recurrencia (`zen7_loop_weights.safetensors`) que sugiere un mecanismo de refinamiento iterativo o de recurrencia de la representacion.

Los pesos estan cuantizados en NVFP4 (formato FP4 de NVIDIA, generado probablemente con NVIDIA ModelOpt, dado el tag `modelopt`), con 124.267 tensores repartidos en 7 shards safetensors. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF, DPO u otras etapas de alineamiento. La model card enlaza a una pagina de benchmarks (HIP-0311 SEI v1.0 y RSI Bench) y a diagnosticos de "Satori Witness Explorer" (`Cl(4,1)` y Cayley-Dickson) y pruebas formales verificadas por maquina, pero no se incluyen cifras concretas en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Especializacion en ciberseguridad defensiva: analisis de vulnerabilidades, ingenieria de deteccion y respuesta a incidentes.
- Soporte de MCP (Model Context Protocol) segun los tags del modelo, orientado a integracion con herramientas y agentes.
- Razonamiento multi-paso y uso de herramientas (inferido de los tags `mcp` y `cybersecurity`, sin detalle en la model card).
- Capacidades multilingues (tag `multilingual`), aunque la model card solo detalla `en`.
- Contexto extendido de hasta 1.048.576 posiciones, adecuado para analisis de documentos largos.
- Cuantizacion NVFP4 optimizada para aceleracion en hardware NVIDIA.

## Casos de uso

- Analisis de vulnerabilidades y triaje de CVEs: el modelo puede procesar descripciones de vulnerabilidades, parches y trazas de codigo con un contexto de hasta 1.048.576 tokens, lo que permite ingerir repositorios y boletines completos para clasificar severidad y sugerir mitigaciones.
- Ingenieria de deteccion: generacion y refinamiento de reglas Sigma, YARA, Suricata o consultas SIEM a partir de descripciones de tecnicas adversarias (MITRE ATT&CK), aprovechando la especializacion `cybersecurity` del modelo.
- Analisis de logs de seguridad: con contexto extendido, puede correlacionar eventos de multiples fuentes (EDR, firewall, IdP) en una misma sesion para reconstruir cadenas de ataque.
- Asistente de respuesta a incidentes con MCP: al declarar soporte `mcp`, el modelo puede conectarse a herramientas de seguridad (enriquecimiento de IOCs, consulta de threat intel) y orquestar acciones multi-paso mediante function calling.
- Revision de configuraciones y cumplimiento: analisis de ficheros de infraestructura (Terraform, Kubernetes, IAM) frente a marcos como CIS o NIST, justificado por el tag `qsa` (posible referencia a PCI QSA) y por la cuantizacion FP4 que reduce el coste de despliegue.
- Analisis de imagenes tecnicas: al soportar entrada `image-text-to-text`, puede interpretar diagramas de red, capturas de consola o paneles de alertas para extraer informacion accionable en flujos SOC.
- Modelo base para fine-tuning de dominio: la licencia Apache 2.0 y la arquitectura MoE con 3B activos permiten especializaciones adicionales en entornos corporativos con coste de inferencia moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a [zenlm.io/benchmarks](https://zenlm.io/benchmarks) (HIP-0311 SEI v1.0 y RSI Bench) y a [zenlm.io/witness](https://zenlm.io/witness), pero no se incluyen cifras comparativas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 46,9 GB en formato NVFP4 (mas 24,5 MB de pesos de recurrencia). En NVFP4 la inferencia requiere aproximadamente 47-50 GB de VRAM para cargar los pesos, mas overhead de KV cache; con un contexto de hasta 1.048.576 posiciones la KV cache puede crecer de forma significativa y requerira planificacion de memoria o sharding.
- GPU recomendadas: Blackwell (B200, GB200) o H100/H200 con soporte NVFP4; GPUs Ada (L40S, RTX 4090) pueden ejecutar FP4 de forma emulada o con limitaciones segun el motor.
- Compatibilidad con consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en NVFP4 sin offloading. Requiere al menos dos GPUs de 48 GB o una GPU profesional de >= 48 GB.
- Opciones de despliegue: Hanzo Engine (`hanzo-engine serve -m zeekay/zen7-cyber-35b-a3b-nvfp4 --port 36906`) y vLLM (`vllm serve zeekay/zen7-cyber-35b-a3b-nvfp4 --trust-remote-code`). No se documenta soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `zeekay/zen7-cyber-35b-a3b-nvfp4` | 35B | 3B | 1.048.576 | Apache 2.0 | Hugging Face (0 descargas) | Fork de investigacion de `zenlm/zen7-cyber-35b-a3b-nvfp4`, cuantizacion NVFP4 |
| `zenlm/zen7-cyber-35b-a3b-nvfp4` | 35B | 3B | 1.048.576 | Apache 2.0 | Hugging Face | Modelo canonico original del que deriva el fork |
| `zenlm/zen7-35b-a3b-nvfp4` | 35B | 3B | 1.048.576 | Apache 2.0 | Hugging Face | Variante base generalista de la familia Zen 7, sin especializacion en ciberseguridad |

No se dispone de datos de benchmarks ni de modelos comparables fuera de la propia familia Zen 7 en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar referencias a CVE inexistentes, reglas de deteccion incorrectas o comandos peligrosos; las salidas en dominios de seguridad deben validarse.
- Especializacion defensiva: la model card la declara para ciberseguridad defensiva; no debe emplearse para generacion de exploits ofensivos sin revision y encuadre legal.
- Contexto declarado de 1.048.576 posiciones segun `config.json`, pero no hay evidencia publicada de rendimiento efectivo a esa longitud.
- Idiomas: se declara multilingue, pero solo se especifica `en`; la calidad en castellano no esta documentada.
- Cuantizacion NVFP4: es una cuantizacion agresiva (4 bits) que puede introducir degradacion en tareas de razonamiento o precision numerica; no se publican evaluaciones comparativas frente al modelo sin cuantizar.
- Requiere `trust_remote_code` al cargar con vLLM, lo que implica ejecutar codigo del repositorio; conviene fijar `--revision` con un commit SHA concreto (se recomienda verificar con `SHA256SUMS`).
- Modelo de investigacion personal (fork de zeekay) sin descargas ni likes; el soporte y mantenimiento no estan garantizados.
- Licencia Apache 2.0: permite uso comercial, con atribucion (revisar NOTICE y terceros).
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/zeekay/zen7-cyber-35b-a3b-nvfp4
- Modelo canonico base: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Modelo Zen 7 base: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Verificacion SHA256SUMS: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/SHA256SUMS
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
- Blog personal del autor: https://blog.zeekay.io
- Web del autor: https://zeekay.io
