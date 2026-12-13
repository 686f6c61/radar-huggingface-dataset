# ZeroYeanyi/Qwen4-HOPE-P50-Basalt-NVFP4

## Resumen

Qwen4-HOPE-P50-Basalt-NVFP4 es un paquete de inferencia cuantizado en formato NVFP4 del checkpoint HOPE P50, una variante podada del modelo Qwen4-35B-A3B. El autor, ZeroYeanyi, parte del checkpoint BF16 publicado por aadeshdev (rama `BF16/P50`) y lo convierte con el conversor oficial de Basalt v0.7.1, aplicando tres parches necesarios para que el motor maneje correctamente estructuras de 128 y 160 expertos. El resultado es un unico fichero `.basalt` de 33,781 GiB (36.271.747.185 bytes) que se distribuye fragmentado en 136 partes de 256 MiB.

El modelo subyacente es un transformer MoE de la familia Qwen4 con 40 capas, atencion QSA/GDN, PLE (probablemente positional/latent embeddings), torre de vision y un modulo MTP independiente para decodificacion especulativa. La poda reduce los expertos enrutados de 256 a 128 por capa (50 % de reduccion), manteniendo intactos los modulos PLE, Vision y el MTP, que conserva sus 256 expertos. El paquete cuantiza el segmento de expertos en NVFP4 (E2M1 con escala UE4M3 por cada 16 valores).

Su relevancia practica es que demuestra que un modelo MoE de ~35B parametros totales con 3B activos puede ejecutarse en una GPU consumer de 12 GB de VRAM (RTX 5070 Ti Laptop) gracias a la combinacion de poda de expertos, cuantizacion NVFP4 y offload parcial a RAM, alcanzando 146,2 tok/s en decodificacion con contexto de 131.072 tokens. Es, sin embargo, un artefacto de investigacion sin evaluacion de capacidades publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (Qwen4 MoE + QSA/GDN + PLE + Vision + MTP independiente) |
| Parametros totales | no disponible (modelo base etiquetado como 35B-A3B) |
| Parametros activos | no disponible (configuracion de enrutamiento original de 3B activos) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | NVFP4 (E2M1 + escala UE4M3 por grupo de 16 valores) en el segmento de expertos |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | paquete unico `.basalt` (136 fragmentos de 256 MiB) |
| Capas | 40 |
| Expertos enrutados por capa | 128 (original 256, poda del 50 %) |
| Expertos por token | configuracion de enrutamiento original |
| Expertos del MTP | 256 (independiente del modelo principal) |
| Tamano del paquete | 33,781 GiB (36.271.747.185 bytes) |
| sha256 | `02cef01e8ecbe524fbc1381cb96f229336c4adcd12853df60a4dad43d7ba76c6` |
| Motor de inferencia | Basalt v0.7.1 (requiere driver con soporte sm_120) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE denominado `qwen4exp` en la model card, con 40 capas y componentes adicionales: atencion QSA/GDN, modulo PLE, torre de vision y un modulo MTP (multi-token prediction) separado que conserva 256 expertos aunque el modelo principal se haya podado a 128. El checkpoint de partida es la variante HOPE P50 de aadeshdev, que aplica una poda del 50 % sobre los expertos enrutados del Qwen4-35B-A3B original (Apache-2.0). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica del paquete es la conversion a NVFP4 con escalas UE4M3 por grupo de 16 valores en el segmento de expertos, junto con el empaquetado monofichero de Basalt. La conversion requirio tres parches sobre el conversor oficial: una expresion regular para los nombres de shard, lectura separada del numero de expertos del MTP y obtencion del ancho de PLE desde el config. El motor aprovecha el MTP para decodificacion especulativa (`--spec 8`), lo que exige un fichero de perfil de expertos (`profiles/qwen4exp-40x128.prof`) coherente con la estructura 30x128; el incluido es un seed uniforme sin calibrar.

## Capacidades

- Generacion de texto en chino e ingles; el autor confirma salida correcta en ambos idiomas sin NaN ni Inf.
- Generacion de codigo, verificada cualitativamente por el autor en pruebas manuales.
- Razonamiento y matematicas: capacidades heredadas del modelo base, pero sin evaluacion publicada en esta variante.
- Vision: el paquete conserva la torre de vision, aunque el ejemplo de servicio la desactiva (`--vision off`); su funcionamiento no esta verificado.
- Decodificacion especulativa mediante el modulo MTP con `--spec 8` (tasa de aceptacion medida del 71 % a 131.072 tokens).
- Contexto largo de hasta 131.072 tokens con KV cache en int8.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Inferencia local en GPU consumer: el paquete permite ejecutar un MoE de ~35B totales en una GPU de 12 GB (RTX 5070 Ti Laptop) con offload parcial a RAM (7,0 GiB en GPU + 4,2 GiB en RAM a 131.072 tokens), util para prototipado y experimentacion sin acceso a hardware de datacenter.
- Generacion de codigo en local para entornos con requisitos de privacidad: el autor verifica generacion de codigo correcta en chino e ingles, lo que permite integrarlo en asistentes de IDE o revision de parches sin enviar codigo a la nube.
- Procesamiento de documentos largos en chino e ingles: con 131.072 tokens de contexto y KV int8, admite resumenes y extraccion sobre contratos, informes o bases de codigo de tamano medio.
- Servicio de chat multi-turno con decodificacion rapida: 146,2 tok/s con `--spec 8` y 71 % de aceptacion especulativa permiten conversaciones interactivas con latencia percibida baja en hardware modesto.
- Investigacion sobre poda de expertos en MoE: la existencia de las variantes P50 (128 expertos) y P37.5 (160 expertos) del mismo autor permite comparar el efecto de la tasa de poda sobre velocidad, memoria y calidad.
- Experimentacion con cuantizacion NVFP4: sirve como referencia para validar pipelines de conversion Basalt y medir el impacto del formato E2M1 + UE4M3 en un MoE real.
- Despliegue en estaciones de trabajo con una sola GPU para tareas de generacion por lotes de baja concurrencia (`--max-running 1` en el ejemplo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (GSM8K, IFEval, C-Eval, MMLU-Pro) en la informacion disponible; el autor lo declara explicitamente. Los unicos datos medidos son de rendimiento de inferencia en una RTX 5070 Ti Laptop con KV int8 y `--spec 8`:

| Contexto | Carga | VRAM / RAM | Decode | Aceptacion especulativa |
|---|---|---|---|---|
| 131.072 tokens | 11,2 GiB / 6,4 s | 7,0 GiB CUDA + 4,2 GiB RAM | 146,2 tok/s | 71 % |
| 32.768 tokens | 11,2 GiB / 5,9 s | 6,6 GiB CUDA + 4,6 GiB RAM | 124,6 tok/s | 69 % |
| P37.5 @ 131.072 (referencia) | 13,3 GiB / 7,6 s | 9,2 GiB CUDA + 4,1 GiB RAM | 135,4 tok/s | 54 % |

En la misma maquina y contexto, P50 resulta aproximadamente un 8 % mas rapido que P37.5 y ocupa menos memoria al cargar (11,2 frente a 13,3 GiB).

## Requisitos de hardware

- VRAM estimada: 7,0 GiB en GPU mas 4,2 GiB en RAM del sistema a 131.072 tokens; 6,6 GiB mas 4,6 GiB a 32.768 tokens (medido en RTX 5070 Ti Laptop de 12 GB).
- GPU recomendadas: el motor exige soporte sm_120 (serie RTX 50); el autor solo aporta mediciones en RTX 5070 Ti Laptop. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, al menos en RTX 5070 Ti Laptop con 12 GB; configuraciones de 8 GB de VRAM y 16 GB de RAM no estan verificadas para P50.
- Despliegue: exclusivamente mediante Basalt v0.7.1 (`basalt serve`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Ajuste de memoria: reducir `--max-context` (131072 → 65536 → 32768) o aumentar `--vram-reserve-mib`.
- Throughput: 146,2 tok/s en decode a contexto maximo y 124,6 tok/s a 32.768 tokens, con `--max-running 1`; no hay datos de concurrencia superior.
- Descarga: 136 fragmentos de 256 MiB que deben concatenarse y verificarse con sha256 antes de usar.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos por capa | Contexto | Licencia | Formato / motor | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Qwen4-HOPE-P50-Basalt-NVFP4 | ~35B totales (3B activos, segun base) | 128 | 131.072 | Apache-2.0 | Basalt NVFP4 | 146,2 tok/s en RTX 5070 Ti Laptop |
| Qwen4-HOPE-P37.5-Basalt-NVFP4 | ~35B totales (3B activos, segun base) | 160 | 131.072 | Apache-2.0 | Basalt NVFP4 | 135,4 tok/s en la misma maquina |
| aadeshdev/Qwen4-35B-A3B-HOPE (BF16/P50) | ~35B totales (3B activos) | 128 | no disponible | Apache-2.0 | safetensors BF16 | sin datos de inferencia en esta ficha |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 256 | no disponible | Apache-2.0 | safetensors | sin datos en esta ficha |

La comparacion se limita a variantes del mismo linaje; no se dispone de datos de benchmarks que permitan contrastar calidad frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- Ausencia total de evaluacion de capacidades: no se han ejecutado GSM8K, IFEval, C-Eval ni MMLU-Pro sobre P50, por lo que se desconoce el impacto de la poda al 50 % en calidad.
- Los resultados de P37.5 no son extrapolables a P50, segun advierte el propio autor.
- Configuracion de 8 GB de VRAM y 16 GB de RAM sin verificar; el comportamiento es desconocido.
- El perfil de expertos incluido (`qwen4exp-40x128.prof`) es un seed uniforme sin calibrar: garantiza el arranque, pero el orden de expertos puede no ser optimo y afectar al rendimiento.
- El router de 128 expertos usa la ruta generica de Basalt, sin optimizacion fused, lo que limita el throughput frente a una implementacion especializada.
- Dependencia estricta de Basalt v0.7.1 y de drivers con sm_120; no es portable a otros motores de inferencia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base Qwen4-35B-A3B.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta verificado.
- La torre de vision se conserva pero no se ha validado su funcionamiento; el ejemplo de servicio la desactiva.
- Licencia Apache-2.0 permite uso comercial, pero el autor aclara que el paquete no implica endorsement de los creadores originales.
- El paquete se distribuye en 136 fragmentos: un error de concatenacion o un sha256 distinto invalida el modelo.
- No mezclar el perfil de expertos del MTP (256 expertos) con el del modelo principal (128): estructuras independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeroYeanyi/Qwen4-HOPE-P50-Basalt-NVFP4
- Variante P37.5 del mismo autor: https://huggingface.co/ZeroYeanyi/Qwen4-HOPE-P37.5-Basalt-NVFP4
- Checkpoint BF16 de origen: https://huggingface.co/aadeshdev/Qwen4-35B-A3B-HOPE
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Basalt: https://github.com/basalt-ai
