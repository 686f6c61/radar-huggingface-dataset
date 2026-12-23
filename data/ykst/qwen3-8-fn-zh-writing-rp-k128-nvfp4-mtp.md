# ykst/Qwen3.8-FN-ZH-Writing-RP-K128-NVFP4-MTP

## Resumen

Qwen3.8-FN-ZH-Writing-RP-K128-NVFP4-MTP es un paquete de modelo en formato `.basalt` derivado de `FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K128-NVFP4`, pensado para inferencia local en una unica GPU de consumo mediante el motor Basalt. Parte del modelo base Qwen3.8-Flash-Next (arquitectura `qwen4exp`, 101B parametros en configuracion MoE) con un parche abliterated-v2 de huihui-ai aplicado sobre los expertos no especializados, y ha sido podado con REAP de 512 a 128 expertos enrutados (75% de reduccion) manteniendo el enrutamiento top-10.

La cuantizacion es W4A16_NVFP4 (grupo 16, formato E2M1 con escalas E4M3) calibrada sobre las estadisticas del modelo podado k128. El paquete incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa. Se trata de un especialista puro en escritura creativa y roleplay en chino, con un limite de capacidad muy marcado: fuera de dominio el rendimiento cae drasticamente (codigo Pass@1 = 0.0%, enciclopedia en chino 11.7%, ingles inutilizable).

Su relevancia radica en que empaqueta un modelo de 101B podado y cuantizado a ~74.5 GiB en un unico archivo, con decodificacion especulativa integrada, para ejecutarse en una sola GPU de consumo con el motor Basalt. Es un artefacto experimental con 0 descargas y 0 likes en el momento de la consulta, orientado a un nicho muy concreto (generacion creativa en chino sin filtros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), con capas `linear_attn`, `self_attn`, `hyper_connection`, `shared_expert` y torre visual |
| Parametros totales | 101B (modelo base Qwen3.8-Flash-Next) |
| Parametros activos | no disponible (enrutamiento top-10; expertos enrutados podados de 512 a 128) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16_NVFP4 (grupo 16, E2M1 + escalas E4M3); capas protegidas en BF16 byte-level |
| Idiomas soportados | Chino (especialista); ingles no utilizable segun el autor |
| Licencia | Qwen Community License 1.0 (heredada del upstream) |
| Formato de pesos | `.basalt` (paquete unico del motor Basalt) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen4exp` de Qwen3.8-Flash-Next, un transformer MoE de 101B parametros con atencion lineal (`linear_attn`), atencion estandar (`self_attn`), conexiones `hyper_connection`, expertos compartidos (`shared_expert`) y torre visual. Sobre el modelo base se aplica el parche abliterated-v2 de huihui-ai, que elimina las direcciones de rechazo en los expertos no especializados para producir una variante sin censura.

El proceso de reduccion combina dos tecnicas: poda REAP de 512 a 128 expertos enrutados (75% eliminados, con la mascara `v3_M2d` y enrutamiento top-10 sin cambios) y cuantizacion W4A16_NVFP4 en grupos de 16 con escalas E4M3, calibrada sobre las estadisticas del modelo ya podado. Las capas criticas (`lm_head`, `embed_tokens`, torre visual, `hyper_connection`, `linear_attn`, `self_attn`, `mlp.gate`, `shared_expert`) se mantienen en BF16 byte-level para preservar precision. El paquete incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa, lo que reduce la latencia de generacion al proponer varios tokens por paso y verificarlos en paralelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el fine-tuning de escritura y roleplay.

## Capacidades

- Generacion de texto creativo en chino: escritura literaria y narrativa, con Elo 1535 y puntuacion literaria de 7.16 en evaluacion ciega con la misma mascara.
- Roleplay en chino: Elo 1532 y puntuacion de 8.02 en la misma evaluacion ciega.
- Variante abliterated/uncensored: sin las direcciones de rechazo del modelo base, orientada a contenido sin filtros.
- Decodificacion especulativa mediante cabeza MTP integrada en el paquete.
- Capacidad multimodal potencial por la torre visual heredada del base, aunque no se documenta su uso en este paquete.
- Soporte de tool calling, agentes, razonamiento multi-paso y matematicas: no disponible; el autor advierte de que el modelo es un especialista puro y que el rendimiento fuera de dominio se degrada drasticamente.
- Capacidades multilingues: limitadas al chino; el ingles se describe como no utilizable.

## Casos de uso

- Generacion de ficcion y narrativa en chino: el modelo esta afinado especificamente para escritura creativa, con puntuaciones de Elo 1535 en literatura, por lo que es adecuado para producir relatos, novelas por entregas o guiones en chino con calidad literaria.
- Roleplay conversacional en chino: con Elo 1532 en RP, sirve para personajes interactivos, simulaciones de dialogo o experiencias de chat con personalidad, ejecutandose en local en una sola GPU de consumo.
- Escritura sin censura para proyectos editoriales en chino: la variante abliterated permite generar contenido que los modelos alineados rechazan, util en generos adultos o narrativa oscura siempre que se respete la licencia.
- Prototipado local en una unica GPU: el paquete `.basalt` de ~74.5 GiB con cuantizacion NVFP4 y MTP esta disenado para servir con el motor Basalt en un solo equipo, lo que facilita experimentar sin infraestructura de cluster.
- Evaluacion de tecnicas de compresion: el modelo es un caso de estudio de poda REAP (512 a 128 expertos) combinada con NVFP4 y decodificacion especulativa, util para investigar el impacto de la compresion en tareas especializadas.
- Generacion de datos sinteticos en chino para fine-tuning: al ser un especialista en escritura y RP, puede producir corpus de dialogo y narrativa en chino para entrenar o evaluar otros modelos, con la advertencia de revisar sesgos y contenido.
- No es adecuado para generacion de codigo, tareas STEM, matematicas ni ingles, segun la propia model card.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Escritura en chino (Elo) | 1535 |
| Puntuacion literaria en chino | 7.16 |
| Roleplay en chino (Elo) | 1532 |
| Puntuacion RP en chino | 8.02 |
| Codigo (Pass@1) | 0.0% |
| Enciclopedia en chino | 11.7% |
| Ingles | No utilizable |

Los datos de escritura y roleplay proceden de evaluacion ciega con la misma mascara segun el autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa ~74.5 GiB (79,999,766,997 bytes), por lo que se necesita una GPU con al menos ~80 GB de VRAM para cargar el paquete completo en NVFP4.
- GPU recomendadas: A100 80GB, H100 80GB o GPUs profesionales con 80 GB o mas; el autor indica que esta pensado para "una unica GPU de consumo", lo que sugiere GPUs de gama alta con memoria ampliada (por ejemplo, variantes de 80 GB o configuraciones con memoria unificada), aunque no se especifica el modelo concreto.
- Cabe en consumer GPU: solo en GPUs de consumo con 80 GB o mas de VRAM; no cabe en RTX 4090 (24 GB) ni en GPUs de 32-48 GB sin tecnicas adicionales de offloading no documentadas.
- Opciones de despliegue: motor Basalt (formato `.basalt` nativo); existe un hermano GGUF para llama.cpp/Strata y una cabeza MTP512 BF16 independiente para la ruta vLLM.
- Latencia y throughput estimados: no disponible; la decodificacion especulativa con la cabeza MTP integrada reduce la latencia frente a decodificacion autoregresiva estandar, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-FN-ZH-Writing-RP-K128-NVFP4-MTP (este) | 101B MoE (128 expertos enrutados) | no disponible | Escritura ZH Elo 1535, RP ZH Elo 1532; codigo 0.0% | Qwen Community License 1.0 | Paquete `.basalt`, 0 descargas |
| FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K128-NVFP4 | 101B MoE (128 expertos) | no disponible | Mismo modelo upstream en NVFP4 | Qwen Community License 1.0 | Repo Hugging Face NVFP4 |
| FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF | 101B MoE podado | no disponible | Mismo linaje en GGUF | Qwen Community License 1.0 | GGUF para llama.cpp/Strata |
| Qwen/Qwen3.8-Flash-Next (base) | 101B MoE (512 expertos) | no disponible | Modelo base generalista | Qwen Community License 1.0 | Repo oficial Hugging Face |

## Limitaciones y advertencias

- Especialista puro en chino: fuera de dominio el rendimiento se degrada drasticamente (codigo Pass@1 = 0.0%, enciclopedia en chino 11.7%, ingles no utilizable); no debe usarse para programacion, STEM ni tareas en ingles.
- Variante abliterated/uncensored: la eliminacion de direcciones de rechazo reduce la seguridad del modelo y aumenta el riesgo de generar contenido inapropiado, sesgado o danino; requiere filtros y supervision en produccion.
- Riesgo de alucinacion elevado en tareas de conocimiento factual, coherente con el 11.7% en enciclopedia en chino.
- Licencia Qwen Community License 1.0: impone restricciones de uso comercial y condiciones de atribucion heredadas del upstream; es necesario revisar los terminos antes de desplegar en produccion.
- Poda agresiva (75% de expertos eliminados): puede afectar la robustez y la cobertura de dominios frente al modelo base de 512 expertos.
- Artefacto experimental con 0 descargas y 0 likes: no hay validacion comunitaria ni soporte documentado del motor Basalt para este paquete concreto.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones o documentos largos sin verificarla.
- Dependencia del motor Basalt: el formato `.basalt` no es estandar y requiere ese runtime; para otros motores hay que usar el hermano GGUF o la ruta vLLM con la cabeza MTP512.

## Enlaces

- Hugging Face: https://huggingface.co/ykst/Qwen3.8-FN-ZH-Writing-RP-K128-NVFP4-MTP
- Repo upstream NVFP4: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K128-NVFP4
- Hermano GGUF: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF
- Cabeza MTP512 BF16 (ruta vLLM): https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-MTP512-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Basalt: https://github.com/jesdga95/basalt
- Sitio de Basalt: https://basalt.jgulfo.com
