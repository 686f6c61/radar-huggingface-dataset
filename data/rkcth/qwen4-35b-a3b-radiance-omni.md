# rkcth/Qwen4-35B-A3B-Radiance-Omni

## Resumen

Qwen4-35B-A3B-Radiance-Omni es un paquete de cuantizacion y despliegue del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4 desarrollado por el equipo Qwen. El autor rkcth lo distribuye como archivos `.omni` v1.0 de un solo fichero, verificables y listos para usar con el motor de inferencia Radiance Omni, que a su vez se construye sobre el proyecto upstream StillDeadcode/radiance.

El modelo resuelve el problema de desplegar un MoE de 35.000 millones de parametros con vision en hardware AMD (ROCm/RDNA4) con un formato empaquetado que incluye pesos cuantizados en Superquant RCO-4.3 (`IQ4.3R-RCO`, 4,30 bpw en expertos), un drafter de decodificacion especulativa DFlash2, perfiles de vectores de control HATS y valores por defecto de muestreo e inferencia. Es relevante porque combina cuantizacion mixta calibrada con Hessian, decodificacion especulativa y control de estilo por peticion en un unico contenedor autocontenido, con dos variantes de precision de PLE (BF16 y FP8) para ajustarse a distintos presupuestos de RAM.

El repositorio ocupa 44,7 GB e incluye dos ficheros `.omni` (60,72 GiB con PLE en BF16 y 41,64 GiB con PLE en FP8), ambos con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, con torre de vision; cuantizacion trellis mixta calibrada con Hessian (Superquant RCO-4.3) |
| Parametros totales | 35B (segun el identificador del modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el identificador del modelo base) |
| Longitud de contexto | 32K en las evaluaciones publicadas (contexto maximo del modelo base no disponible) |
| Tipos de cuantizacion | Superquant RCO-4.3 (`IQ4.3R-RCO`): 4,30 bpw en expertos, tronco y `lm_head` en int8 rotado, torre de vision en BF16; PLE en BF16 o FP8 segun variante; cache KV en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.omni` v1.0 / v3.0.0 (contenedor autocontenido de un solo fichero; no se indica si expone safetensors o GGUF internamente) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35.000 millones de parametros con aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Esta distribucion incorpora una torre de vision (pipeline `image-text-to-text`), por lo que admite entradas de imagen y texto. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO sobre el modelo base.

La aportacion tecnica de esta distribucion es el empaquetado y la cuantizacion: los pesos de los expertos se cuantizan a 4,30 bits por peso mediante trellis mixto calibrado con informacion de Hessian (`IQ4.3R-RCO`), el tronco y la cabeza de salida se mantienen en int8 rotado y la torre de vision en BF16. Cada fichero `.omni` incrusta ademas el drafter de difusion por bloques RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa, perfiles de vectores de control HATS v3.0.0 (`auto` y `auto_uncensored`), cache KV en int8 y valores de muestreo por defecto (T=0,6, top_p=0,95, top_k=20). La integridad del contenedor se verifica con `omni-cvec verify <fichero>.omni --full`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con perfiles de razonamiento, codigo, matematicas y formato activados automaticamente en el modo `auto`.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision en BF16.
- Soporte de tool calling y function calling, evaluado con BFCL Tools (400 casos).
- Razonamiento matematico y resolucion de problemas competitivos, evaluado con AIME 2024+2025.
- Generacion de codigo, evaluada con BigCodeBench-Hard y LiveCodeBench v6.
- Seguimiento de instrucciones con formato estricto, evaluado con IFEval Strict.
- Decodificacion especulativa integrada mediante el drafter DFlash2, que reduce truncamientos a 16K y el total de tokens generados.
- Control de estilo por peticion mediante vectores de control HATS: modo `auto` por defecto, modo `auto_uncensored` (proyeccion estatica de rechazo de rango 2, capas 8 a 33, escala 1,0) y modo sin guiado (`control_vector: false`).
- Suite de herramientas de coprocesador offline opcional (`omni_math`, `omni_sym`, `omni_lua`, `omni_kb_search`, `omni_kb_get`) mediante `radiance-omni-proxy`.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32K tokens de contexto en las pruebas publicadas, suficiente para historiales largos y documentos de soporte adjuntos, con tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: soporta tool calling y obtiene un 56,00% en LiveCodeBench v6 y un 29,05% en BigCodeBench-Hard, por lo que es adecuado para asistentes de codigo integrados en pipelines de CI/CD que necesitan ejecutar herramientas y razonar sobre repositorios.
- Razonamiento matematico y analisis tecnico: con un 85,00% en AIME 2024+2025, sirve para tutoria de matematicas, verificacion de derivaciones y resolucion de problemas cuantitativos donde se requiere cadena de razonamiento.
- Despliegue en estaciones de trabajo AMD: el contenedor Docker para ROCm/RDNA4 y la variante FP8 PLE (41,64 GiB, 32 GB+ de RAM) permiten ejecutar el modelo en GPUs Radeon AI PRO R9700 con 16 a 32 GB de VRAM y `tp: 1` o `tp: 2`.
- Asistentes multimodales sobre documentos: al aceptar imagen y texto, puede extraer informacion de capturas, diagramas o formularios y responder preguntas sobre ellos en el mismo flujo conversacional.
- Generacion creativa con control de estilo: el perfil `auto_uncensored` por peticion permite escenas de ficcion o contenido sensible sin reiniciar el servidor ni afectar a otras peticiones, util en plataformas de escritura creativa.
- Evaluacion y benchmarking reproducible: el contenedor incluye verificacion de integridad y valores de muestreo fijados (T=0,6, seed=42), lo que facilita comparar resultados entre ejecuciones y hardware.

## Benchmarks y rendimiento

Resultados publicados por el autor en QualityBench v3.0.0 (N=1.324, T=0,6, seed=42, max_tokens=16384, 32K de contexto, 2x AMD Radeon AI PRO R9700 gfx1201, 2x tp=1, c=8/GPU, variante BF16 PLE):

| Benchmark (N) | Stock (`off`) | Radiance Omni v3.0.0 | Ganancia relativa |
|---|---:|---:|---:|
| AIME 2024+2025 (60) | 83,33% (50/60) | 85,00% (51/60) | +2,00% |
| BFCL Tools (400) | 91,25% (365/400) | 90,00% (360/400) | -1,37% |
| IFEval Strict (541) | 84,47% (457/541) | 83,18% (450/541) | -1,53% |
| BigCodeBench-Hard (148) | 25,68% (38/148) | 29,05% (43/148) | +13,12% |
| LiveCodeBench v6 (175) | 49,14% (86/175) | 56,00% (98/175) | +13,96% |
| Macro 5 suites (1.324) | 66,77% | 68,65% | +2,82% |
| Micro 5 suites (1.324) | 75,23% (996/1.324) | 75,68% (1.002/1.324) | +0,60% |
| Truncamientos a 16K | 76 | 12 | -84,21% |
| Tokens totales generados | 3.090.070 | 2.222.310 | -28,08% |
| Tiempo total (2x R9700) | 1.967 s | 1.602 s | -18,56% |

No se han publicado resultados de benchmarks del modelo base Qwen4-35B-A3B sin cuantizar en la informacion disponible.

## Requisitos de hardware

- VRAM recomendada: 16 a 32 GB o mas, con `tp: 1` o `tp: 2` segun la variante.
- RAM del sistema: 64 GB o mas para la variante BF16 PLE (60,72 GiB); 32 GB o mas para la variante FP8 PLE (41,64 GiB).
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm, que es el hardware usado en las evaluaciones publicadas. No se documentan requisitos para GPUs NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: no hay datos especificos para GPUs de consumo; el requisito minimo documentado es de 16 a 32 GB de VRAM en GPUs AMD RDNA4.
- Opciones de despliegue: Radiance Omni (binario nativo `radiance --config radiance.yaml` o imagen Docker `ghcr.io/rkcth/radiance-omni:latest` con `--device /dev/kfd --device /dev/dri` para ROCm), mas el proxy opcional `radiance-omni-proxy` para la suite de herramientas offline. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no se publican cifras de latencia por token; si se documenta el tiempo total de la suite de evaluacion (1.602 s frente a 1.967 s en modo stock con 2x R9700) y una reduccion del 28,08% en tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-Omni (esta ficha) | 35B totales, ~3B activos (MoE) | 32K en evaluaciones | Macro 68,65%, LiveCodeBench v6 56,00%, AIME 85,00% | Apache-2.0 | Hugging Face, formato `.omni` |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos (MoE) | no disponible | no disponible sin cuantizar | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (drafter especulativo) |

No se dispone de datos de otros modelos de la misma categoria (mismo tamano MoE o misma tarea multimodal) en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo base Qwen4-35B-A3B puede presentar sesgos heredados de sus datos de entrenamiento; no se documenta un analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion propio de los modelos generativos: los benchmarks muestran un 90,00% en BFCL Tools y un 83,18% en IFEval Strict, lo que implica que una fraccion no despreciable de respuestas con herramientas o formato estricto falla.
- El modo `auto_uncensored` desactiva la proyeccion de rechazo en capas 8 a 33 para la peticion que lo solicita; su uso en produccion requiere controles de contenido propios, ya que el modelo puede generar material que en modo normal rechazaria.
- El contexto documentado en las evaluaciones es de 32K tokens; no se especifica el contexto maximo del modelo base, por lo que no debe asumirse una ventana mayor.
- Los idiomas soportados no estan documentados; no se puede garantizar calidad multilingue fuera del ingles y el chino sin evaluacion propia.
- La licencia Apache-2.0 permite uso comercial, pero el contenedor depende de componentes de terceros (Radiance Omni, Radiance upstream, DFlash2) cuyas condiciones deben verificarse por separado.
- El despliegue esta orientado a AMD ROCm/RDNA4; no hay soporte documentado para CUDA, lo que limita su uso en infraestructura NVIDIA.
- La cuantizacion a 4,30 bpw en expertos y el tronco en int8 introducen perdida de precision frente al modelo base; no se publican metricas del modelo sin cuantizar para cuantificar esa perdida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Radiance Omni: https://github.com/rkcth/radiance-omni
- Motor upstream Radiance: https://codeberg.org/StillDeadcode/radiance
