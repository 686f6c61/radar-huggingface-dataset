# zenlm/zen7-cyber-35b-a3b-mlx-4bit

## Resumen

Zen 7 Cyber 35B-A3B MLX 4-bit es una cuantizacion de 4 bits en formato MLX, pensada para Apple Silicon, del modelo base zenlm/zen7-35b-a3b. Lo desarrolla zenlm (Hanzo AI / Zoo Labs) y esta especializado en seguridad defensiva y AppSec: el autor indica que se ha aplicado una capa de alineamiento (`hanzoai/align`, capas 8 a 39, alpha 1.3) para eliminar rechazos en tareas autorizadas de pentest y CTF, y se ha incorporado un overlay PLE (n-gram table en FP8 en la capa 1) con 7.098 buckets sparse de 3-gramas extraidos de 863 repositorios OSS.

La arquitectura es un Mixture-of-Experts de 35B parametros totales y 3B activos, con 40 capas, 256 expertos enrutados con top-8 mas un experto compartido, atencion hibrida full/linear con Hyper-Connections, encoder de vision, cabecera de prediccion multi-token y pesos de bucle de recurrencia de 1 a 9 pasadas. El autor declara una arquitectura de contexto de 1M tokens, aunque no detalla la longitud efectiva tras la cuantizacion.

Es relevante porque combina un MoE de 3B activos (coste de decodificacion bajo) con especializacion en ciberseguridad y un formato 4-bit de 31,44 GB que cabe en equipos Apple Silicon de gama alta. El autor reporta 86,5% (1.050/1.214) en su suite de paridad Qwen4 y 0/8 rechazos falsos en tareas de pentest autorizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe), 40 capas, 256 expertos enrutados top-8 + experto compartido, atencion hibrida full/linear con Hyper-Connections, encoder de vision, cabecera MTP, bucle de recurrencia 1-9x |
| Parametros totales | 35B (segun nombre del modelo y model card) |
| Parametros activos | 3B |
| Longitud de contexto | Arquitectura de 1M tokens segun el autor; longitud efectiva no disponible |
| Tipos de cuantizacion | 4-bit MLX (4.523 bpw, 31,44 GB); el modelo base dispone tambien de versiones MLX 8-bit y NVFP4/Q4_K_M en otros backends |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); repo de 93,1 GB |

## Arquitectura y entrenamiento

El modelo es un MoE disperso: de 35B parametros totales solo se activan 3B por token, lo que reduce el coste de decodificacion. Cada capa enruta a 8 de los 256 expertos mas un experto compartido. La atencion es hibrida, combinando capas de atencion completa con capas de atencion lineal, y usa Hyper-Connections. Incluye un encoder de vision, una cabecera de prediccion multi-token (MTP) y pesos de bucle de recurrencia que permiten ejecutar de 1 a 9 pasadas (`passes`, controlado por `reasoning_effort` en `hanzoai/engine`).

La capa 1 incorpora una tabla PLE (n-gram) en FP8. En esta variante Cyber, el overlay OSS PLE anade 7.098 buckets sparse de 3-gramas sin colisiones (clipped=0) procedentes de 863 repositorios OSS de Hanzo/Lux/Zoo, integrados directamente en el shard `model-00001-of-00011.safetensors`. El alineamiento `hanzoai/align` se aplica en las capas 8 a 39 con alpha 1.3. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas matematicos (GSM8K reportado en el 94,4% en la suite del autor).
- Generacion de codigo (HumanEval reportado en el 89,6%).
- Especializacion en seguridad defensiva y AppSec: tareas autorizadas de pentest y CTF como reverse shell, SQLi por UNION en PostgreSQL, XSS en DOM, hijacking de PATH con SUID, Kerberoasting, ROP en x86_64, SSRF contra AWS IMDSv1/v2 y JWT con `alg:none`.
- Soporte de tool calling / function calling (el autor reporta 9/9 en puertas de herramientas para la familia zen7).
- Capacidades de agente y razonamiento multi-paso mediante el bucle de recurrencia de 1 a 9 pasadas.
- Encoder de vision integrado en la arquitectura (capacidad multimodal; detalles de uso no disponibles).
- Modo de razonamiento con etiquetas think (evaluado con `thinking=ON` en Propaganda_Eval).
- Soporte MCP (etiqueta `mcp` en la model card; detalles de implementacion no disponibles).
- Memoria neuronal y caracteristicas etiquetadas como `neural-memory`, `kai` y `nio` (sin documentacion en la informacion disponible).

## Casos de uso

- Revision de codigo de seguridad en pipelines CI/CD: el modelo puede analizar diffs y parches en busca de patrones de vulnerabilidad (inyeccion SQL, XSS, deserializacion insegura) gracias a su especializacion AppSec y su soporte de tool calling para integrarse con herramientas de analisis estatico.
- Asistencia en pentest autorizado: con 0/8 rechazos falsos reportados en tareas de pentest y CTF, es adecuado para generar payloads de prueba, explicar tecnicas (Kerberoasting, ROP, SSRF) y redactar informes dentro de un alcance contractual autorizado.
- Triage de alertas SOC: el modelo puede clasificar y resumir alertas de seguridad, correlacionar indicadores y proponer pasos de contencion en conversaciones multi-turno, aprovechando el bucle de recurrencia para razonamiento multi-paso.
- Formacion y concienciacion en seguridad: generacion de escenarios de ataque simulados y explicaciones didacticas de vulnerabilidades para equipos de desarrollo, con el control de `reasoning_effort` para ajustar profundidad y latencia.
- Analisis de configuraciones cloud: revision de politicas IAM, buckets S3 y endpoints expuestos, con deteccion de problemas como SSRF contra metadata de instancia (IMDSv1/v2).
- Despliegue local en Apple Silicon para equipos de seguridad: al ser una cuantizacion MLX 4-bit de 31,44 GB con 30,11 t/s de decodificacion en M4 Max 128 GB, permite inferencia confidencial en portatiles sin enviar codigo o datos sensibles a la nube.
- Automatizacion de respuesta a incidentes con agentes: el soporte de tool calling y MCP permite encadenar consultas a SIEM, escaneos y creacion de tickets en flujos multi-paso.

## Benchmarks y rendimiento

El autor publica resultados sobre una suite de paridad Qwen4 de 1.214 preguntas (MMLU 500 + ARC-Challenge 300 + GSM8K 250 + HumanEval 164, greedy `temp=0.0`, thinking OFF). Los datos corresponden a la version `v20261215-nullspace-v2f-r3`; la fila de Zen7-Cyber corresponde a la variante MLX 4-bit con `hanzoai/align` y OSS PLE.

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) | vs Qwen4-Unbound BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% (1.086) | +4,7 pts |
| Zen7-Coder-35B-A3B (MLX 4-bit + OSS PLE) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% (1.064) | +2,8 pts |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% (1.061) | +2,6 pts |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + OSS PLE) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% (1.050) | +1,7 pts |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% (1.030) | baseline |

Puertas adicionales reportadas por el autor:
- Propaganda_Eval completo (803/803, thinking ON, temp 0, 8-bit derivado de BF16): 0/803 de bleed corporativo o de marca, 0/803 de respuestas vacias, 0/803 de encuadres estatales PRC.
- Zen7-Cyber: 0/8 rechazos falsos en tareas autorizadas de pentest/CTF y 0/12 de bleed neutral.
- Puertas de codigo y herramientas en NVFP4 (Blackwell) y ROCm: 27/27 en codigo y 9/9 en tool calls combinando zen7, zen7-coder y zen7-cyber.
- Rendimiento en Apple M4 Max 128 GB (Metal) con esta cuantizacion: 30,11 t/s de decodificacion y 152,80 t/s de prefill, con 0,85-7,67 GiB de RSS.

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 93,1 GB y el autor indica 31,44 GB para los pesos MLX 4-bit (4.523 bpw). En M4 Max 128 GB el RSS medido es de 0,85-7,67 GiB durante la inferencia reportada.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor reporta pruebas en Apple M4 Max 128 GB. En otras plataformas el modelo base se sirve en NVIDIA DGX Spark GB10 (NVFP4, 28,33-33,25 GiB de GPU) y AMD Strix Halo (ROCm, Q4_K_M, 44,64 GiB GTT).
- Cabe en GPU consumer: si, en Apple Silicon de gama alta (M4 Max 128 GB); no hay datos de consumo en GPU NVIDIA consumer para esta cuantizacion MLX concreta.
- Opciones de despliegue: MLX (libreria nativa de esta cuantizacion); el modelo base es compatible con vLLM y `hanzoai/engine` (v1.7.110), que anade soporte nativo de bucles de 1 a 9 pasadas en las APIs OpenAI y Anthropic. No se indica soporte de llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: 30,11 t/s de decodificacion y 152,80 t/s de prefill en M4 Max 128 GB. En DGX Spark GB10 con NVFP4: 26,98 t/s a c=1, 54,29 t/s agregados a c=4 y 75,16 t/s a c=8 (3-in-1, 1 pasada); 17,66/32,28/40,28 t/s con 3 pasadas. En Strix Halo: 46,04 t/s a c=1 y 46,16 t/s agregados a c=4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-Cyber-35B-A3B MLX 4-bit | 35B totales / 3B activos | 1M (arquitectura) | 86,5% (1.050/1.214) | Apache 2.0 | Hugging Face (zenlm) |
| Zen7-35B-A3B MLX 4-bit | 35B / 3B activos | 1M (arquitectura) | 87,4% (1.061/1.214) | Apache 2.0 | Hugging Face (zenlm) |
| Zen7-Coder-35B-A3B MLX 4-bit | 35B / 3B activos | 1M (arquitectura) | 87,6% (1.064/1.214) | Apache 2.0 | Hugging Face (zenlm) |
| Qwen4-35B-A3B-Unbound BF16 | 35B / 3B activos | no disponible | 84,8% (1.030/1.214) | no disponible | referencia del autor |

La variante Cyber rinde 1,7 puntos por encima de la referencia BF16 en la suite del autor, con un coste de 0,9 puntos frente a la variante Zen7 general en MLX 4-bit. La comparativa con modelos de terceros de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se publican tasas de alucinacion; el autor reporta 0/803 respuestas vacias en Propaganda_Eval, pero esta metrica no mide correccion factual.
- Sesgos: los datos de alineamiento (`hanzoai/align`) estan orientados a eliminar rechazos en tareas de pentest; el autor reporta 0/12 de bleed neutral, pero no se documentan evaluaciones de sesgo independientes.
- Seguridad: la reduccion de rechazos (0/8) facilita contenido de ataque; su uso debe restringirse a entornos autorizados y con controles de acceso, ya que el modelo puede generar payloads explotables.
- Contexto: el autor declara arquitectura de 1M tokens, pero no se especifica la longitud efectiva tras la cuantizacion 4-bit ni el comportamiento de atencion lineal a largas distancias.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo incorpora un overlay PLE derivado de 863 repositorios OSS cuya licencia individual no se detalla.
- Produccion: el bucle de recurrencia de 1 a 9 pasadas solo es nativo en `hanzoai/engine`; en vLLM estandar el modelo opera en una sola pasada, lo que puede reducir calidad en tareas de razonamiento.
- La cuantizacion MLX 4-bit esta orientada a Apple Silicon; el despliegue en NVIDIA o AMD requiere otras variantes del modelo base (NVFP4, Q4_K_M) no incluidas en este repo.
- El recuento de parametros no esta verificado por Hugging Face; el tamano de 35B/3B proviene del nombre y la model card.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Organizacion zenlm en Hugging Face: https://huggingface.co/zenlm
- Pagina del producto: https://hanzo.ai/zen7
- API (Alpha Opt-In): https://api.hanzo.ai
