# TalasCloud/NeoHorse-1-9B-Heretic-Polaris-Precision-GGUF

## Resumen

NeoHorse 1 9B Heretic · Polaris Precision es una cuantizacion GGUF de precision mixta del modelo Dingdust/NeoHorse-1-9B-heretic (10.027.545.088 parametros en pesos completos), publicada por TalasCloud el 28 de diciembre de 2026. El objetivo declarado de la ficha es ofrecer un paquete ejecutable en una Radeon RX 580 2048SP de 8 GB junto con un Xeon E5-2696 v3 bajo Windows x64, combinando pesos "Fast" de baja precision para la decodificacion con matrices adicionales en Q6_K que se activan en el procesamiento del prompt.

La relevancia del modelo es operativa, no arquitectonica: redistribuye el presupuesto de VRAM de una GPU AMD de 2017 con backend Vulkan y Flash Attention, con ventana configurada de 131072 posiciones y un medidor de rendimiento propio publicado en el repositorio (30,454 tok/s en generacion corta y 186,49 tok/s de prefills sobre 2330 tokens en la configuracion de 32 matrices). No es un modelo nuevo: es una reempaquetadura con cuantizacion heterogenea.

Requiere un runtime propietario (Nekko Polaris con un fork parcheado de llama.cpp, build b13743) porque los tensores `.prefill` adicionales provocan el rechazo en cargadores GGUF estandar. El repositorio ocupa 6,2 GB, con 726 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion multi-cabeza (estilo Qwen3.5, segun la etiqueta `qwen3_5`); no se confirma en la informacion disponible la composicion exacta de capas |
| Parametros totales | 10.027.545.088 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 131072 posiciones (configuracion de runtime Polaris) |
| Tipos de cuantizacion | Precision mixta: 177 tensores F32, 96 IQ3_XXS, 89 Q4_K, 64 Q6_K, 48 BF16, 1 Q8_0; mas 48 matrices adicionales Q6_K de prefills y un proyecto multimodal Q8_0 |
| Idiomas soportados | Ruso, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (archivo principal `NeoHorse-Precision.gguf`, 5.598.621.760 bytes) y proyecto de imagen `Qwen3.5-9B.mmproj-Q8_0.gguf` (624.229.696 bytes) |

## Arquitectura y entrenamiento

El modelo base Dingdust/NeoHorse-1-9B-heretic se etiqueta con la familia `qwen3_5` y 10.027 millones de parametros totales, lo que lo situa en la clase de 9B-10B. La ficha de la cuantizacion no documenta datos de entrenamiento: no se informa de numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se describe el proceso de "ablation" o "heretic" (term en el nombre del modelo base), cuyo significado tecnico no esta explicado en la informacion proporcionada; "no disponible".

La innovacion tecnica es la cuantizacion mixta de tres niveles operativos: 427 tensores principales sobre los que se ejecuta la decodificacion de un paso (los mas comprimidos, IQ3_XXS y Q4_K, minimizan el ancho de banda en el paso a paso) y 48 matrices adicionales en Q6_K que solo entran en el calculo de prefills multi-token, de modo que el coste de alta precision se paga una vez por turno y no en cada token generado. El launcher elige el numero de matrices activas segun la VRAM libre: 44 matrices (+735 MiB) si la carga ocupada es de hasta 1661 MiB, 8 matrices (+105 MiB) entre 1662 y 2291 MiB, y 0 si la ocupacion es mayor o desconocida. La seleccion queda fija hasta recargar el modelo.

El perfil de ejecucion usa Vulkan con transferencia completa de capas, Flash Attention, DIO con lectura en búfer de respaldo, TurboQuant4 K/V, 131072 posiciones, un solo slot, 4 hilos de CPU, batch 1024 y ubatch 512. El proyector corre en CPU. MTP, Loop T2 y el modo de razonamiento estan desactivados; se recomienda temperatura 0,7, top_p 0,8, top_k 20, min_p 0, presence penalty 1,5 y repeat penalty 1,0. Los valores K/V se cuantizan en TurboQuant4 (en realidad una variante de cuantizacion de cache que la ficha no detalla mas alla del nombre), de modo que el uso real de KV cache se reduce frente a FP16, aunque no se publica el nivel de compresion.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con perfiles de chat preconfigurados.
- Capacidad multimodal de entrada: el proyector Q8_0 (`Qwen3.5-9B.mmproj-Q8_0.gguf`) permite procesar imagenes. En los tests publicados el modelo identifica correctamente el color rojo de una imagen, aunque no hay descripcion de tareas de vision mas complejas.
- Llamada a herramientas (tool calling) y salida JSON: la ficha reporta que las variantes de 8 y 32 matrices superan 8 pruebas de vision, JSON y tool calling.
- Procesamiento de contexto largo: el perfil habilita 131072 posiciones, aunque la velocidad cae a 17,95 tok/s en la ventana completa de 128K y 28,586 tok/s de mediana con espera del primer token sobre generaciones de 512 tokens.
- Conocimiento tabular y de generacion de tablas: se reporta 35/36 en una prueba de tablas y 26/35 en una prueba de "pedidos".
- No hay soporte documentado de audio, ni agentes multi-paso autorizados, ni decodificacion especulativa MTP activada por defecto (desactivada en el perfil).
- Razonamiento explicito: desactivado. Si el modelo base emite etiquetas think, el perfil publica no las usa.

## Casos de uso

- Asistente local en un PC con RX 580 de 8 GB: el modelo cabe para generacion corta con 30,454 tok/s y permite conversaciones en ruso e ingles sin conexion, proceso adecuado para tool calling y JSON cuando se usa la carga de 8 matrices.
- Procesamiento de documentos largos en GPU de gama antigua: con 131072 posiciones de ventana, se pueden pasar contratos o logs extensos en una sola generacion; conviene asumir el precio de 17,95 tok/s en ventana completa, que hace viable solo cargas batch.
- Vision ligera sobre imagenes: el proyector Q8_0 permite verificar contenido imagenes (color, presencia de elementos) en flujos de clasificacion de entrada; no se documentan tareas de OCR ni deteccion de objetos.
- Generacion de JSON estructurado y tool calling: la ficha confirma 8 pruebas superadas en variantes de 8 y 32 matrices; es util como endpoint local compatible con `endpoints_compatible` para pipelines que necesitan salida de funciones sin dependencia de la nube.
- Entorno de investigacion reproducible en Windows: el repositorio incluye SHA256SUMS, benchmarks.json y script de enlace (`link_precision.py`) con Python 3.11+, lo que facilita repetir los resultados en hardware antiguo y comparar configuraciones.
- Cliente de chat en ruso con requisitos de baja latencia: para respuestas cortas (72 tokens) mantiene 29,4-30,4 tok/s en el perfil de 8 matrices; adecuado para interfaces interactivas en hardware compartido.

## Benchmarks y rendimiento

Tabla de resultados publicada por el autor el 28 de diciembre de 2026. La generacion corta son 6 respuestas rusas de 72 tokens sin contar el primer token; la larga, una respuesta de 512 tokens; el prefill es la mediana de tres peticiones de 2330 tokens sin cache. Las columnas "Principal" y "Extra" indican porcentajes sobre pruebas de 174, 128, 96, 35 y 36 elementos; los guiones son medidas ausentes en ese run.

| Perfil | Corto (tok/s) | 512 (tok/s) | Prefill (tok/s) | Principal /174 | Extra /128 | Control /96 | Pedidos /35 | Tablas /36 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| abenzerps IQ4_XS, motores Polaris tempranos | 27,342 | 27,27 | 178,27 | 86 | 33 | — | 32 | — |
| Heretic Fast, b13721 | 29,932 | 29,878 | 193,50 | 100 | 40 | 43 | 27 | 35 |
| Precision 44, b13721, calidad | — | — | — | 105 | 40 | 45 | 27 | 35 |
| Precision 44, b13743 | 30,303 | 30,264 | — | — | — | — | — | — |
| Precision 32, b13743 | 30,263 | 30,363 | 186,49 | 100 | 39 | 41 | 24 | 35 |
| Precision 8, b13743 | 29,677 | 30,282 | 190,69 | 103 | 41 | 43 | 26 | 35 |
| Precision 8, b13743, repetido en perfil instalado | 30,454 | 30,387 | — | — | — | — | 26 | — |

Con la espera del primer token incluida, el ultimo run da 29,444 tok/s. En la build #39, tres respuestas de 512 tokens dieron 29,598, 29,611 y 29,642 tok/s, con mediana de 28,586 tok/s contando el primer token; no se recuperan las cifras completas de las tres peticiones de prefill porque el texto de la model card se corta. En la build de 128K la generacion completa queda en 17,95 tok/s. Las pruebas de vision (8), JSON y tool calling se superan en los perfiles de 8 y 32 matrices; el 32 se elimino de la seleccion automatica. La comparacion con Heretic Fast y el IQ4_XS de abenzerps corresponde a una misma maquina, pero no se reportan otros modelos de la misma clase (9B) ni si quiera resultados de referencia externos.

## Requisitos de hardware

- VRAM estimada: el archivo principal pesa 5,6 GB en disco; en memoria, con los pesos y las matrices adicionales, el perfil de 44 matrices consume hasta 735 MiB extra y el de 8, 105 MiB extra. En la prueba final se inicio con 2045 MiB ocupados y un limite de búfer de 496 MiB. Con la memoria del sistema se aloja en 8 GB de VRAM con margen ajustado; el proyector Q8_0 va en CPU.
- GPU objetivo y recomendada: Radeon RX 580 2048SP de 8 GB (validado). El backend es Vulkan, por lo que en teoría funciona en cualquier GPU Vulkan compatible, pero solo se reportan medicias en esa tarjeta.
- GPU de consumo: cabe en GPUs de 8 GB o mas; en GPUs de 4-6 GB no hay datos publicados y con pesos de 5,6 GB probablemente no sea viable sin offload parcial.
- CPU y sistema: Xeon E5-2696 v3, 4 hilos asignados; Windows x64 con AVX2 y driver Vulkan actual; NTFS; Python 3.11+ para `link_precision.py`.
- Despliegue: Nekko Polaris con fork parcheado de llama.cpp b13743 (builds FeraVolt 38 y 39); no compatible con llama.cpp estandar, Ollama ni vLLM (el cargador oficial rechaza los tensores extra). El archivo se publica con `endpoints_compatible` como tag, pero no hay endpoint alojado verificado.
- Latencia y throughput: en RX 580, 29,4-30,4 tok/s en generacion corta y 28,586 tok/s de mediana incluyendo primer token en 512 tokens; 17,95 tok/s con ventana completa de 128K; prefill de 186,49-193,50 tok/s sobre 2330 tokens. No se publica TTFT ni P95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoHorse 1 9B Heretic · Polaris Precision (este) | 10,03 B | 131072 | 30,454 tok/s corto; 186,49 tok/s prefill; 100-105/174 en "Principal" | Apache-2.0 | GGUF en HF, runtime Polaris obligatorio |
| NeoHorse-1-9B-Heretic (base, Dingdust) | 10,03 B | no disponible | No publicado | Apache-2.0 (heredada por la ficha) | BF16 en HF |
| NeoHorse-1-9B-Uncensored-GSQ-RCO-GGUF (abenzerps) | 10,03 B | no disponible | 27,342 tok/s corto; 178,27 tok/s prefill | no disponible | GGUF en HF |
| Heretic Fast (perfil de runtime, no modelo externo) | 10,03 B | no disponible | 29,932 tok/s corto; 193,50 tok/s prefill | no disponible | Uso local dentro del ecosistema Nekko |

La comparativa se limita a variantes del mismo modelo base: la model card no aporta resultados frente a otros modelos de 9B (Llama, Qwen, Gemma o Mistral). "No disponible" para esos comparables.

## Limitaciones y advertencias

- Dependencia de runtime propietario: sin el fork de llama.cpp b13743 y los parches 11, 12 y los shaders Vulkan, los cargadores GGUF estandar rechazan el archivo por los tensores `.prefill`. El archivo de aplicacion 0.12.1029 de GitHub se publico antes de Precision y no sirve para este GGUF.
- Sensibilidad al hardware: las medicinas se tomaron en una RX 580 2048SP con un Xeon E5-2696 v3 y 4 hilos; no hay datos en otros equipos, y el autor advierte que los valores de VRAM ocupada pueden cambiar si otras aplicaciones consumen memoria despues del arranque.
- Precisión de la cuantizacion: IQ3_XXS y Q4_K degradan la precision frente al BF16 del modelo base; en las pruebas propias se observan diferencias de 1 punto (26 vs 27) en la prueba de 35 y de hasta 5-6 puntos en los casos de "Extra" y "Control" segun perfil. La propia ficha advierte que una diferencia de una respuesta no demuestra una mejora estable.
- Riesgo de alucinacion: no hay evaluacion independiente de alucinacion ni de sesgo; el modelo es una reconstruccion cuantizada de un base no auditado por el publicador.
- Contexto largo: aunque se habilita 131072, la velocidad cae a 17,95 tok/s y no se publica calidad en esa ventana; el uso en produccion con prompts muy largos es arriesgado.
- Idiomas: solo ruso e ingles declarados. El espanol no esta soportado de forma explicita y produciria resultados de calidad inferior.
- Fecha y contexto: el repositorio se publico en diciembre de 2026 y no hay evidencia externa de uso en produccion; 726 descargas y 1 like.
- Licencia: Apache-2.0 permite uso comercial y modificacion, pero debe conservarse el aviso de licencia; no se aclara si la licencia del modelo base Dingdust impone restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TalasCloud/NeoHorse-1-9B-Heretic-Polaris-Precision-GGUF
- Modelo base (hermano BF16): https://huggingface.co/Dingdust/NeoHorse-1-9B-heretic/tree/f4203ce717cdb10cc79df0fcda1387ec361be3cd
- Runtime Polaris (fork de Nekko): https://github.com/aktalascloud/nekko-agent/tree/polaris/feravolt39
- Parches de llama.cpp: https://github.com/aktalascloud/nekko-agent/tree/polaris/feravolt39/patches/llama.cpp
- Scripts Polaris: https://github.com/aktalascloud/nekko-agent/tree/polaris/feravolt39/scripts/polaris
- Fuente del motor Polaris: https://github.com/aktalascloud/nekko-agent/tree/82aac724740b9cf46a446f6b34d22272f265ffbf
- Cuantizacion comparable de otro autor: https://huggingface.co/abenzerps/NeoHorse-1-9B-Uncensored-GSQ-RCO-GGUF
