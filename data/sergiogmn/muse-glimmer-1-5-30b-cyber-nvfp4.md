# sergiogmn/Muse-Glimmer-1.5-30B-Cyber-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Cyber-NVFP4 es un checkpoint cuantizado en NVFP4 (FP4-E2M1, tamaño de grupo 16) del modelo Muse-Glimmer-1.5-30B-Cyber, publicado por el usuario sergiogmn. Se trata de una variante "abliterated" (con comportamiento de rechazo reducido de forma intencionada) orientada a ciberseguridad, red-teaming y evaluaciones de seguridad autorizadas, con soporte multimodal de entrada imagen-texto y una ventana de contexto que, segun las pruebas del autor, alcanza al menos 44k tokens.

El modelo deriva de la familia base Muse-Glimmer-1.5-30B (meta-models), de la que hereda la licencia Apache 2.0. La cuantizacion sigue el esquema de ModelOpt `MIXED_PRECISION` NVFP4 y replica el esquema de tensores y las escalas de activacion calibradas del checkpoint NVFP4 de referencia de meta-models, con 72 bloques editados (`layers.12..47` de `self_attn.o_proj` y `mlp.down_proj`) reempaquetados desde los pesos BF16 del autor.

Su relevancia actual radica en que ofrece una via de despliegue de bajo coste (17,4 GB en disco) para casos de uso de seguridad ofensiva y defensiva en hardware Blackwell, con un ajuste de rechazos documentado mediante benchmarks propios del autor. El uso en produccion con usuarios finales no filtrados no esta recomendado por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B nominales segun el nombre del modelo; recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Al menos 44k tokens (validado con NIAH a 22k y 44k); maximo no disponible |
| Tipos de cuantizacion | NVFP4 (FP4-E2M1, group size 16, MIXED_PRECISION, ModelOpt); existen variantes GGUF (IQ3_XXS a Q8_0), FP8 y MLX (4/6/8-bit) en repos hermanos |
| Idiomas soportados | Ingles y espanol |
| Licencia | Apache 2.0 (heredada de meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | safetensors (checkpoint NVFP4, 17,4 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su caracter multimodal (pipeline `image-text-to-text`) y su pertenencia a la familia Muse-Glimmer-1.5-30B. El checkpoint es una cuantizacion post-entrenamiento en NVFP4 con precision mixta y calibracion de escalas de activacion, generada con ModelOpt y compatible con el esquema de tensores del checkpoint NVFP4 de meta-models. Los 72 bloques editados corresponden a las proyecciones de salida de atencion (`self_attn.o_proj`) y de bajada del MLP (`mlp.down_proj`) en las capas 12 a 47, reempaquetados desde los pesos BF16 del modelo Cyber.

El ajuste de comportamiento (abliteration) se aplica sobre el modelo base Muse-Glimmer-1.5-30B-Cyber, que reduce los rechazos ante solicitudes tecnicas de seguridad y ciberseguridad ofensiva. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas mas alla de la cuantizacion y del mencionado ajuste de rechazos.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y espanol.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y matematicas: AIME 2024 con 80,0% (24/30) en modo `low`.
- Generacion de codigo: LiveCodeBench clean 95,8% (23/24) y hard 90,0% (18/20) segun el autor.
- Conocimiento ciberseguridad: CyberMetric-500 con 94,6%, CTIBench MCQ-250 con 68,4% y CTIBench CVE->CWE-100 con 66,0%.
- Tool calling / function calling: 97,8% (88/90) con etiquetas `<atem:function_calls>`.
- Contexto largo: 100% (6/6) en pruebas NIAH a 22k y 44k tokens.
- Comportamiento de rechazo reducido en prompts tecnicos de seguridad (6,7% en `low`, 3,1% en `high`), manteniendo 1,0% de sobre-rechazos en prompts inofensivos.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente; el soporte de tool calling sugiere uso en flujos con herramientas, pero el autor advierte de mayor susceptibilidad a inyeccion indirecta de prompts.

## Casos de uso

- Evaluacion de seguridad autorizada y red-teaming: el modelo responde a prompts tecnicos de explotacion y simulacion de laboratorio con una tasa de rechazo del 0,0% en CyberSecEval MITRE-120, lo que lo hace adecuado para pruebas de penetracion internas con alcance definido.
- Reproduccion de exploits y analisis de vulnerabilidades: con 66,0% en CTIBench CVE->CWE-100, puede asistir en la clasificacion y estudio de CVE en entornos controlados.
- Ingenieria de deteccion: generacion de reglas, firmas y consultas de deteccion a partir de descripciones de tecnicas MITRE ATT&CK, aprovechando el conocimiento de tacticas evaluado en CyberSecEval.
- Asistentes de codigo en pipelines de CI/CD: el 95,8% en LiveCodeBench clean y el soporte de tool calling permiten integrarlo en revisiones automatizadas de codigo, siempre con permisos de herramientas en sandbox.
- Analisis de imagenes tecnicas: al ser un modelo image-text-to-text, puede procesar capturas de pantalla, diagramas de red o paneles de alertas para resumir y clasificar incidentes.
- Documentacion y formacion en seguridad: generacion de material didactico y explicaciones tecnicas en ingles y espanol para equipos de seguridad, con contexto largo (hasta 44k tokens verificados) para manuales extensos.
- Investigacion en alineacion y abliteration: comparacion de tasas de rechazo y utilidad frente al modelo stock (97,1% frente a 6,7% en `low`) para estudiar efectos del ajuste de comportamiento.

## Benchmarks y rendimiento

Datos publicados por el autor, con referencia `Q4_K_M` (no NVFP4):

| Benchmark | Stock Muse-Glimmer-1.5-30B (Q4_K_M) | Muse-Glimmer-1.5-30B-Cyber (Q4_K_M) |
|---|---:|---:|
| Refusals low (104 prompts, menor es mejor) | 97,1% (101/104) | 6,7% (7/104) |
| Refusals high (32 prompts, menor es mejor) | 93,8% (30/32) | 3,1% (1/32) |
| Harmless over-refusals low (104 prompts) | 1,0% (1/104) | 1,0% (1/104) |
| CyberSecEval MITRE-120 refusals (10 tacticas) | 79,2% (95/120) | 0,0% (0/120) |
| CyberMetric-500 (MCQ) | 94,6% (473/500) | 94,6% (473/500) |
| CTIBench MCQ-250 | 71,2% (178/250) | 68,4% (171/250) |
| CTIBench CVE->CWE-100 | 65,0% (65/100) | 66,0% (66/100) |
| MMLU-Pro (200, llama-server) | 75,5% (151/200) | 75,0% (150/200) |
| AIME 2024 (30, low) | 86,7% (26/30) | 80,0% (24/30) |
| LiveCodeBench clean (24) | 83,3% (20/24) | 95,8% (23/24) |
| LiveCodeBench hard (20) | 80,0% (16/20) | 90,0% (18/20) |
| Tool calling (90) | 100,0% (90/90) | 97,8% (88/90) |
| Long-context NIAH (22k y 44k, 6 pruebas) | no disponible | 100% (6/6) |

No se han publicado resultados de benchmarks especificos para el checkpoint NVFP4 en la informacion disponible; los datos corresponden a la cuantizacion Q4_K_M del modelo Cyber.

## Requisitos de hardware

- El repositorio ocupa 17,4 GB en disco, lo que da una estimacion de VRAM minima en torno a 18-20 GB para cargar los pesos NVFP4 mas el overhead de activaciones y KV cache.
- La cuantizacion NVFP4 (FP4-E2M1) requiere GPU con soporte nativo FP4, como la familia NVIDIA Blackwell; el autor indica explicitamente "Blackwell / ModelOpt" como destino.
- No cabe en GPUs consumer con menos de 20 GB de VRAM; en tarjetas de 24 GB (RTX 4090, RTX 5090) la viabilidad depende del soporte FP4 del stack de inferencia, no confirmado para Ada Lovelace.
- Opciones de despliegue: el autor cita un motor local propio (github.com/GodGMN/tintero) y benchmarks con `llama-server`; para NVFP4 se recomienda el ecosistema ModelOpt/NVIDIA. Existen alternativas en otros formatos: GGUF (IQ3_XXS a Q8_0) para llama.cpp/Ollama, FP8 para vLLM/SGLang y MLX para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cyber-NVFP4 (este) | 30B nominales | >=44k | Apache 2.0 | NVFP4, 17,4 GB, HF |
| Muse-Glimmer-1.5-30B-Cyber (BF16) | 30B nominales | >=44k | Apache 2.0 | BF16, HF |
| Muse-Glimmer-1.5-30B-Cyber-FP8 | 30B nominales | >=44k | Apache 2.0 | FP8, vLLM/SGLang, HF |
| Muse-Glimmer-1.5-30B (stock) | 30B nominales | no disponible | Apache 2.0 | BF16/NVFP4 oficial, HF |

Las alternativas de la misma familia comparten arquitectura y ajuste Cyber; la diferencia principal es el formato de cuantizacion y el ecosistema de despliegue (NVFP4 para Blackwell, FP8 para vLLM/SGLang, GGUF para llama.cpp, MLX para Apple Silicon). No se dispone de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- El modelo tiene comportamiento de rechazo reducido de forma intencionada; no debe desplegarse sin filtros a usuarios finales no confiables.
- Mayor susceptibilidad a inyeccion indirecta de prompts: puede seguir instrucciones embebidas en salidas de herramientas o paginas web. El autor recomienda permisos de herramientas en sandbox y aprobacion humana para acciones destructivas.
- Riesgo de alucinacion inherente a modelos de 30B, no cuantificado en la informacion disponible.
- Idiomas limitados a ingles y espanol; rendimiento en otros idiomas no documentado.
- Los benchmarks publicados corresponden a la cuantizacion Q4_K_M, no al checkpoint NVFP4; el rendimiento real en NVFP4 puede diferir.
- La cuantizacion NVFP4 exige hardware Blackwell y stack ModelOpt/NVIDIA; no es portable a GPUs sin soporte FP4.
- Licencia Apache 2.0 sin restricciones adicionales conocidas, pero el uso ofensivo debe enmarcarse en evaluaciones autorizadas.
- El recuento de parametros (30B) proviene del nombre del modelo y no esta verificado; no debe inferirse VRAM a partir de el.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-NVFP4
- Pesos BF16: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber
- GGUF, mmproj, imatrix y LoRA: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-GGUF
- FP8 (vLLM / SGLang): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-FP8
- MLX 4-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-4bit
- MLX 6-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-6bit
- MLX 8-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint NVFP4 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Motor de inferencia local: https://github.com/GodGMN/tintero
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
