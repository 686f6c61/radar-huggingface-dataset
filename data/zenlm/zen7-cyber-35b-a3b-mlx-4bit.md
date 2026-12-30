# zenlm/zen7-cyber-35b-a3b-mlx-4bit

## Resumen

Zen 7 Cyber 35B-A3B MLX 4-bit es una cuantizacion en formato MLX del modelo especializado en ciberseguridad defensiva Zen 7 Cyber 35B-A3B, publicado por zenlm (Zen LM, Hanzo AI y Zoo Labs Foundation). La ficha esta orientada a Apple Silicon: usa la libreria MLX y un esquema mixto de 4 bits para 586 modulos indexados y 8 bits para 76, con grupos de cuantizacion de 64.

El modelo base es `zenlm/zen7-35b-a3b`, un transformer de arquitectura MoE con 40 capas y 8 expertos enrutados por token de un total de 256. La configuracion declara `ple_layer_ids = [2]` y un limite de 1.048.576 posiciones, aunque el propio autor advierte de que ese limite no garantiza calidad de recuperacion a esa longitud. El paquete pesa 31.416.349.305 bytes distribuidos en 8 archivos, con un indice de 2.271 nombres de tensores repartidos en 7 shards.

Es relevante porque propone un modelo especializado en seguridad (appsec, analisis defensivo) ejecutable en hardware Apple con pesos cuantizados de forma agresiva, bajo licencia Apache-2.0. Sin embargo, la model card incluye advertencias de integridad importantes: el manifiesto de release no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, y no acompanan resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE), 40 capas, 8 expertos enrutados de 256 por token |
| Parametros totales | 35B-A3B segun el nombre del repo; recuento no verificado |
| Parametros activos | ~3B-A3B (segun nomenclatura del modelo base; no verificado) |
| Longitud de contexto | 1.048.576 posiciones declaradas en `config.json` |
| Tipos de cuantizacion | MLX mixta: 4 bits en 586 modulos y 8 bits en 76, grupos de 64 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (7 shards + pesos de recurrencia en `extras/zen7_loop_weights.safetensors`) |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| Bytes totales del modelo y ficheros auxiliares | 31.416.349.305 bytes (8 archivos) |
| Bytes en el indice de 7 shards | 31.391.799.481 bytes |
| Bytes de pesos de recurrencia | 24.549.824 bytes |
| Tensores indexados | 2.271 |
| Tensores fusionados en el paquete especializado | 57 |
| Release declarado | `v20261222-v2g-hardortho-a085` |
| `ple_layer_ids` | `[2]` |
| Descargas / likes | 433 / 12 |

## Arquitectura y entrenamiento

La configuracion corresponde a Qwen4 MoE: 40 capas, 256 expertos totales con 8 enrutados por token, `ple_layer_ids = [2]` y una ventana maxima declarada de 1.048.576 posiciones. El paquete cuantizado en MLX aplica 4 bits a 586 modulos y 8 bits a 76, todos con grupos de 64; incluye ademas un fichero separado de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24.549.824 bytes) y 57 tensores fusionados especificos del paquete especializado en ciberseguridad defensiva.

No se proporciona informacion sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento, ni sobre innovaciones como decodificacion especulativa o atencion lineal. Tampoco se detalla el proceso de cuantizacion (calibracion, seleccion de modulos a 8 bits) mas alla de los indices declarados.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, `conversational`).
- Especializacion declarada en ciberseguridad defensiva y seguridad de aplicaciones (tags `cybersecurity`, `appsec`).
- Arquitectura MoE con enrutamiento disperso: 8 de 256 expertos activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano.
- Ventana de contexto nominal muy larga (1.048.576 posiciones); el autor no garantiza calidad de recuperacion en todo ese rango.
- Ejecucion nativa en Apple Silicon mediante MLX.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modos de razonamiento explicito.

## Casos de uso

- Revision de codigo en busca de patrones inseguros: el modelo puede integrarse en un pipeline de CI para analizar diffs y emitir comentarios en pull requests, aprovechando su especializacion en appsec y su ventana de contexto amplia.
- Triaje de alertas SAST/DAST: procesar informes de escaneres y priorizar hallazgos con explicaciones en lenguaje natural sobre el vector de ataque y la remediacion sugerida.
- Asistencia en respuesta a incidentes: resumir logs y trazas extensas de sistemas comprometidos en una sola pasada, gracias al contexto declarado de 1 M de posiciones (con la cautela del autor sobre la calidad de recuperacion).
- Analisis defensivo de configuraciones: revisar ficheros de infraestructura (IAM, reglas de red, manifiestos) y senalar configuraciones de riesgo en un flujo por lotes.
- Generacion de reglas de deteccion: redactar borradores de reglas para SIEM o IDS a partir de descripciones de amenazas, con revision humana posterior.
- Formacion y documentacion interna: crear explicaciones didacticas sobre vulnerabilidades y buenas practicas a partir de material propio de la organizacion, ejecutando el modelo localmente en equipos Apple.
- Prototipado en Apple Silicon: validar flujos de cuantizacion MLX y evaluar el modelo base antes de desplegar la version completa `zenlm/zen7-35b-a3b` en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no acompanan informes de benchmarks para este paquete de pesos.

## Requisitos de hardware

- El autor no publica cifras de VRAM ni de memoria unificada recomendada. Los pesos declarados suman aproximadamente 31,4 GB repartidos entre 7 shards, pesos de recurrencia y ficheros auxiliares, de modo que se necesita al menos ese espacio mas margen para el estado de inferencia.
- Hardware previsto: Apple Silicon con soporte MLX (series M con memoria unificada suficiente); el repo no especifica generaciones concretas.
- No esta pensado para GPUs NVIDIA en su formato actual (MLX); para CUDA habria que utilizar el modelo base `zenlm/zen7-35b-a3b` o converter los pesos.
- Opciones de despliegue: libreria `mlx` (unica declarada en la ficha). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Formato | Licencia |
|---|---|---|---|---|---|
| zenlm/zen7-cyber-35b-a3b-mlx-4bit | 35B-A3B (nombre; no verificado) | 1.048.576 posiciones declaradas | Ciberseguridad defensiva / appsec | MLX 4/8-bit | Apache-2.0 |
| zenlm/zen7-35b-a3b | 35B-A3B (nombre; no verificado) | No disponible | Generalista | No disponible | No disponible |
| Otras alternativas (Qwen MoE, modelos de seguridad) | No disponible | No disponible | No disponible | No disponible | No disponible |

Los datos publicados solo permiten comparar este paquete con su modelo base `zenlm/zen7-35b-a3b`; no hay informacion suficiente para contrastarlo con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Integridad: el manifiesto de release declarado (`v20261222-v2g-hardortho-a085`) no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, lo que impide vincular los archivos publicados a esa etiqueta.
- La certificacion de formato emparejado ("paired-format certification") figura como no verificada.
- No hay benchmarks que respalden el rendimiento ni la especializacion en ciberseguridad.
- El recuento de parametros del nombre del repo no esta verificado; no debe usarse para inferir el tamano real de los pesos ni la memoria necesaria.
- El contexto maximo de 1.048.576 posiciones es un limite de configuracion; el propio autor advierte de que no garantiza calidad de recuperacion sobre esa longitud.
- Solo ingles como idioma soportado.
- Riesgo de alucinacion no cuantificado; en un dominio de seguridad, cualquier salida (reglas, remediaciones) debe pasar revision humana antes de aplicarse.
- Cuantizacion mixta 4/8 bits: puede degradar precision respecto al modelo base, especialmente en tareas que requieren recuperacion exacta de detalles tecnicos.
- Formato exclusivo MLX: no ejecutable directamente en CUDA sin conversion.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las atribuciones incluidas en `NOTICE`.

## Enlaces

- https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- https://huggingface.co/zenlm/zen7-35b-a3b
- https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/LICENSE
- https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/NOTICE
- https://zenlm.io
- https://hanzo.ai
- https://zoo.ngo
