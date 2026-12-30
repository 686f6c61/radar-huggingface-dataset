# RogueWeights/Loom-Core-150M-v1

## Resumen
Loom-Core-150M-v1, identificado internamente como LoomVResLoopPlus, es un modelo de lenguaje de 144,33 millones de parametros unicos desarrollado por RogueWeights. Se presenta como el primer "Contractive Looped Reasoning Core OS" construido desde cero, orientado a razonamiento multi-salto y a la carga de modulos de conocimiento denominados knowledge cartridges sin anadir capas al modelo base.

La arquitectura es un transformer con atencion completa combinado con un nucleo iterativo (looped core) de profundidad variable: 2 capas de preludio, 3 capas de nucleo repetidas k veces (k entre 2 y 16) y 2 capas de salida, lo que permite pasar de 10 a 52 capas efectivas. El modelo fue entrenado sobre 3.000 millones de tokens en una unica GPU H200 durante 5,37 horas, con una ventana de contexto de 32.768 tokens segun los tags de la model card.

Su relevancia actual radica en dos ideas tecnicas: un mecanismo de control de contraccion (ContractiveGate) que permite iterar el nucleo sin divergencia numerica, y un sistema de cartuchos SwiGLU plegados que inyectan conocimiento especializado manteniendo intacto el chasis del modelo. Ofrece pesos en FP32 (551 MiB) y una cuantizacion propia GeoQ4 de 100 MiB, compatible exclusivamente con MLX y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con atencion completa: 2L preludio + 3L nucleo iterado k veces + 2L salida (10-52 capas efectivas) |
| Parametros totales | 144,33 M unicos |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | FP32 (551 MiB) y GeoQ4 (100 MiB, cuantizacion propia con geometria) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32) y carpeta geoq4/ para MLX |

## Arquitectura y entrenamiento
El modelo sigue un esquema de transformer iterado (looped transformer) con atencion GQA (16 cabezas de query, 4 de key/value), dimension de modelo d=1024 y dimension de feed-forward d_ff=4096. El preludio de 2 capas captura de forma literal una cinta de valores V0 de solo lectura; el nucleo de 3 capas se reutiliza k veces (ajustable en vivo entre 2 y 16) con Softmax1 exacto, QK-Norm, SandwichNorm, proyeccion g_proj por cabeza, una compuerta contractual guiada por un mecanismo de Krasnoselskii-Mann con g_max=0.92 y un "CartridgeSlot" SwiGLU plegado que anade cero capas al chasis. La salida aplica un soft-cap de logits de 30.0 y un readout Split-RAM de V0.

Se traino sobre 3.000 millones de tokens procedentes de FineWeb-Edu, Cosmopedia-v2, CodeParrot y FineMath-4plus, con un tokenizador BPE "single-digit" de 32.768 entradas. No se especifica en la informacion disponible si hubo RLHF o DPO, ni la composicion exacta del dataset. El autor publica dos herramientas de analisis estatico (scry --loop y un espectro Euler log-det) para comprobar en CPU la salud de las 112 cabezas de atencion y la holomorfia del operador de nucleo, tanto en FP32 como en GeoQ4.

## Capacidades
- Generacion de texto y completado en ingles con prefijos naturales o de codigo; no es un modelo de chat.
- Razonamiento multi-salto con vocabulario abierto: 100/98,4/90,6 % en saltos de 1, 2 y 3 con entidades de 5.000 a 10.600 entidades alfanumericas.
- Generalizacion fuera de distribucion en saltos de 4 nunca vistos en entrenamiento (48,4 % con k=4, 50,0 % con parada adaptativa).
- Copia literal verbatim triple (100 %) estable desde k=2 (10 capas) hasta k=16 (52 capas).
- Trazas de codigo Python: 51,6 % en 4 pasos y 28,1 % en 8 pasos fuera de distribucion (valor final de registro mod 32).
- Montaje de hasta 7 cartuchos de conocimiento SwiGLU plegados (4 de dominios de AI-Researcher y 3 destilados en BF16 desde otros modelos, cubriendo tarot, galés y finlandes) sin incrementar el conteo de capas.
- Enrutado de cartuchos mediante un router inline de energia de escritura SwiGLU 3D (Weber-Fechner) con 24/24 aciertos top-1 y KL neutro de 0,00000 sobre ingles.
- Sin soporte documentado de tool calling, function calling, vision, audio ni modo thinking; no ha recibido ajuste de instrucciones.

## Casos de uso
- Evaluacion de arquitecturas looped: el modelo sirve como banco de pruebas reproducible (144 M parametros, entrenamiento de 5,37 h en una H200) para estudiar el efecto de la profundidad iterativa k sobre el rendimiento, gracias a la compuerta contractual y al analisis estatico scry.
- Investigacion de copia y recuperacion verbatim: una tasa del 100 % en copia literal triple lo hace util para tareas de extraccion o reescritura fiel dentro de documentos largos de hasta 32.768 tokens.
- Trazado de codigo Python: permite seguir la evolucion de registros mod 32 en ejecuciones de 4 y 8 pasos, util en validacion simbologica o en la generacion de trazas de depuracion para pipelines ligeros.
- Prototipado local en Apple Silicon: con la cuantizacion GeoQ4 (100 MiB) y la libreria MLX se puede ejecutar en portatiles con Apple Silicon a 162,3 tok/s, ideal para experimentos de conocimiento modular sin GPU dedicada.
- Demostracion de inyeccion de conocimiento sin reentrenamiento: montando los cartuchos tarot_wf2, welsh_wf2 o finnish_wf2 el modelo responde correctamente a 14 de 24 formulaciones no vistas sin cargar el modelo donante, lo que sirve como prueba de concepto de destilacion por cartuchos.
- Investigacion en multilingue de bajo recurso: aunque el chasis es solo en ingles, los cartuchos destilados permiten anadir capacidad en galés o finlandes con un coste de memoria adicional de unos 12,6 MB por cartucho.
- Estudios de seguridad de modelos: el analisis estatico de cabezas muertas (0/112) y la verificacion SHA-256 permiten auditar integridad y colapso de atencion en entornos de investigacion.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| PPL de validacion | 9,44 | FineWeb-Edu, Cosmopedia-v2, CodeParrot, FineMath-4plus |
| Razonamiento 1/2/3 saltos | 100 / 98,4 / 90,6 % | Entidades de vocabulario abierto, k=4 |
| Generalizacion 4 saltos (OOD) | 48,4 % (50,0 % adaptativo) | Solo se entreno hasta 3 saltos |
| Copia literal 3x | 100,0 % | Estable de k=2 a k=16 con 7 cartuchos |
| Traza Python 4/8 pasos | 51,6 / 28,1 % | Valor final de registro exacto (mod 32) |
| Stack de 7 cartuchos FP32 | 14/24 WF2, KL 0,00000 | 24/24 enrutado top-1, Regulator 0,99062 |
| Reduccion de PPL por cartucho | tensor_math -16,7 %, mlx_pytorch -34,3 %, exp_design -18,3 %, bash_git_sql -2,0 % | Frente a control aleatorio 0,00 % |

No se han publicado comparativas con otros modelos (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible. El autor reporta throughput de 162-185 tok/s en Apple Silicon MLX con FP32 y 162,3 tok/s con los 7 cartuchos montados.

## Requisitos de hardware
- VRAM estimada: los pesos FP32 ocupan 551 MiB, por lo que la inferencia completa cabe en unos 0,6-0,7 GB de memoria unificada o VRAM, mas el coste de KV-cache para 32.768 tokens.
- GPU recomendadas: no hay requisitos publicados; el entrenamiento se realizo en una unica NVIDIA H200 durante 5,37 horas, y la inferencia documentada se basa en Apple Silicon con MLX.
- Cabe en GPU de consumo: si, por tamano, pero la implementacion oficial es MLX, orientada a Apple Silicon; no hay soporte documentado para CUDA.
- Opciones de despliegue: MLX mediante el paquete rogueweights-loom (comandos loom pull, loom native generate y loom native inspect para verificar SHA-256); no consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 162-185 tok/s en FP32 y 162,3 tok/s con 7 cartuchos; la latencia no esta publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom-Core-150M-v1 | 144,33 M | 32.768 | Razonamiento multi-salto y cartuchos plegados | Apache-2.0 | MLX / Hugging Face |
| Modelos tipo Pythia-160M | 160 M | No disponible | Modelo base clasico, sin cartuchos | Apache-2.0 | multi-backend |
| SmolLM2-135M | 135 M | No disponible | Modelo base denso, solo ingles | Apache-2.0 | llama.cpp, MLX, transformers |

No se dispone de cifras comparativas detalladas de estos modelos dentro de la informacion proporcionada; la comparativa debe interpretarse como estructural. Loom-Core-150M-v1 destaca por su mecanismo de profundidad iterativa k y los cartuchos SwiGLU, pero carece de soporte en la mayoria de los backends estandar.

## Limitaciones y advertencias
- Es un modelo de completado puro, no ajustado a instrucciones: no debe usarse con plantillas de chat; conviene alimentarlo con prefijos naturales o de codigo.
- El rendimiento en trazas de profundidad superior (hop5/hop6 y 8 pasos) satura por encima de k=4; el autor reconoce este limite y lo vincula a un futuro upgrade v1.2.
- Idioma: solo ingles en el chasis; el multilingue depende de los cartuchos destilados (tarot, galés y finlandes), que son capacidades puntuales y no generales.
- Riesgo de alucinacion: es un modelo de 144 M parametros entrenado con 3.000 M tokens; los valores de PPL y saltos OOD (48,4 %) indican margen para errores fuera de la distribucion de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan requisitos adicionales de atribucion ni restricciones de redistribucion en la model card.
- Despliegue restringido: la unica implementacion publicada es la libreria MLX para Apple Silicon; en entornos CUDA o Linux sin Apple Silicon no hay ruta de ejecucion documentada.
- La cuantizacion GeoQ4 no es estandar y solo se valida con la herramienta propia scry; su interoperabilidad con otros runtimes no esta garantizada.
- Los 0,8 GB del repositorio incluyen pesos FP32 (551 MiB), geoq4 (100 MiB) y 7 cartuchos de unos 12,6 MB cada uno; el montaje completo de todos los cartuchos incrementa el consumo de memoria aunque el rendimiento se mantenga.

## Enlaces
- Hugging Face: https://huggingface.co/RogueWeights/Loom-Core-150M-v1
- Repositorio de codigo (referenciado en la model card): https://github.com/rogueweights/loom
- Paper/serie "The Hidden Operating System Inside Large Language Models": https://doi.org/10.5281/zenodo.25676413
