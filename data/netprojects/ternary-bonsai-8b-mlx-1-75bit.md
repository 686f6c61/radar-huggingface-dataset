# netprojects/Ternary-Bonsai-8B-mlx-1.75bit

## Resumen
Ternary-Bonsai-8B-mlx-1.75bit es un repack de cuantizacion ternaria empaquetada a 1,75 bits por peso del modelo prism-ml/Ternary-Bonsai-8B-mlx-2bit, publicado por netprojects (Paris Michalas). El modelo base es un Transformer derivado de la familia Qwen3 con aproximadamente 8.000 millones de parametros segun el nombre comercial, aunque los metadatos del Hub declaran 1.727.515.072 parametros de pesos completos; los pesos ternarios se almacenan como codigos de -1, 0 o +1 multiplicados por una escala por grupo.

El cambio principal respecto al original es el empaquetado: el build de PrismML guarda los pesos ternarios como codigos de 2 bits, mientras que este repack almacena 5 pesos por byte (1,75 bits por peso incluyendo la escala fp16 de grupo), reduciendo la descarga un 22 % (de 2,30 GB a 1,79 GB en pesos; 3,6 GB de repositorio). No hay recuantizacion: las capas empaquetadas son identicas bit a bit a las originales (254 capas, incluido el embedding), y las primeras 32 fichas decodificadas en modo greedy coinciden con el modelo original.

Su relevancia actual es operativa: permite ejecutar un modelo de ~8B en Apple Silicon con un pico de memoria de 3,7 GB y una decodificacion de 152-171 tokens/s en un MacBook Pro M5 Max, lo que abre la inferencia de modelos de 8B en portatiles con memoria unificada modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, pesos ternarios -1/0/+1 con escala por grupo) |
| Parametros totales | 1.727.515.072 (metadatos Hub); ~8B segun nomenclatura del modelo |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria empaquetada a 1,75 bits por peso (5 pesos/byte + escala fp16 de grupo); capaz de cargar en 2 bits estilo MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (empaquetado ternario, runtime incluido como mlx_ternary_pack_model.py) |

## Arquitectura y entrenamiento
El modelo subyacente es un Transformer de la familia Qwen3 transformado a pesos ternarios, donde cada peso empaquetado toma uno de tres valores (-1, 0, +1) escalado por un factor por grupo almacenado en fp16. netprojects no ha reentrenado ni recuantizado el modelo: el trabajo consiste exclusivamente en repackear las 254 capas empaquetadas (incluido el token embedding) de 2 bits a 1,75 bits, manteniendo intactos los demas componentes (normas, etc.). La verificacion bit a bit contra el original dio 0 diferencias, y un archivo trit-manifest.json guarda un SHA-256 por archivo y por tensor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; la model card solo remite a PrismML como responsable del modelo y el entrenamiento. Tecnicamente, el runtime mlx-ternary-pack ofrece tres modos de ejecucion sobre los mismos archivos: small (pesos empaquetados en memoria, minimo uso de memoria), fast (desempaquetado a 2 bits sin offset con kernels propios) y stock (capas nativas MLX de 2 bits, con la salida exacta del build original). Los modos small y fast alteran el orden de las sumas respecto a las capas MLX, por lo que en respuestas largas pueden seleccionar un token distinto cuando dos estan practicamente empatados.

## Capacidades
- Generacion de texto en modo conversacional (pipeline text-generation).
- Ejecucion local en Apple Silicon mediante MLX, con runtime embebido en el repositorio.
- Servidor compatible con la API de OpenAI (`mlx-ternary-pack server --port 8080`).
- Tres politicas de ejecucion (small, fast, stock) que priorizan memoria o rendimiento sin cambiar los archivos.
- Verificacion criptografica de integridad del modelo (manifiesto SHA-256 por tensor).
- Soporte de tool calling, agentes, razonamiento o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en portatiles Apple Silicon: ejecutar un modelo de ~8B en un MacBook Pro M5 Max con un pico de 3,7 GB de memoria (modo small) a 152 tokens/s, viable en maquinas de 16-18 GB de memoria unificada compartida con el sistema.
- Asistente de escritura offline: generar y completar textos en local sin conexion a internet y sin coste por token, gracias al formato compacto de 1,79 GB de pesos.
- Prototipado de aplicaciones con API compatible OpenAI: levantar `mlx-ternary-pack server --port 8080` y apuntar clientes existentes, sustituyendo el endpoint en pruebas de desarrollo.
- Distribucion de modelos con ancho de banda reducido: la descarga agregada de pesos cae un 22 % frente al original de 2,30 GB, útil para entornos con conectividad limitada o repositorios de evaluacion masivamente replicados.
- Enrutamiento por memoria en entornos de investigacion: alternar entre modo small, fast y stock en el mismo check de 1,75 bits para medir el compromiso entre uso de memoria (3,7-4,4 GB), velocidad (152-171 tokens/s) y fidelidad numerica.
- Auditoria de integridad en pipelines de produccion: usar `mlx-ternary-pack verify` para comprobar cada tensor contra el manifiesto SHA-256 antes de desplegar el modelo.
- Evaluacion de cuantizacion ternaria: caso de estudio para medir si el empaquetado de pesos ternarios compensa en modelos densos, referido en el informe tecnico del autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica medicion disponible es de rendimiento de inferencia:

| Metrica | Modo small | Modo fast | Modo stock (MLX 2-bit) |
|---|---|---|---|
| Decodificacion | 152 tok/s | 171 tok/s | 157 tok/s |
| Memoria pico del proceso | 3,7 GB | 4,3 GB | 4,4 GB |

Medido en MacBook Pro M5 Max con mlx-ternary-pack 0.3.0, MLX 0.33.0 y mlx-lm 0.32.2: decodificacion greedy de 128 tokens tras un prompt de unos 2.000 tokens, mediana de tres ejecuciones. En modo small el prompt se lee en bloques de 512 tokens.

## Requisitos de hardware
- VRAM/memoria estimada: 3,7 GB en modo small, 4,3 GB en modo fast y 4,4 GB en modo stock (pico del proceso completo segun la model card).
- GPU recomendadas: Apple Silicon con soporte MLX; las mediciones publicadas corresponden a un MacBook Pro M5 Max. No hay datos para GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es especifico de MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de al menos ~8 GB.
- Opciones de despliegue: mlx-ternary-pack (CLI generate/chat/server, API estilo OpenAI), mlx-lm 0.32.2 o superior con `--trust-remote-code`, o `mlx_ternary_pack.patch_mlx_lm()` antes de `mlx_lm.load`.
- Latencia y throughput: 152, 171 y 157 tokens/s segun modo, con la configuracion indicada arriba.
- Requiere instalar runtime externo o permitir codigo remoto: `pip install git+https://github.com/internet-projects/mlx-ternary-pack` o `--trust-remote-code` en mlx-lm.

## Comparativa con modelos similares

| Modelo | Parametros | Bytes por peso | Tamano de pesos | Memoria pico | Velocidad | Licencia |
|---|---|---|---|---|---|---|
| netprojects Ternary-Bonsai-8B-mlx-1.75bit | 1.727.515.072 | 1,75 bits | 1,79 GB | 3,7 GB (small) | 152-171 tok/s | Apache-2.0 |
| prism-ml/Ternary-Bonsai-8B-mlx-2bit | mismo modelo base | 2 bits | 2,30 GB | 4,4 GB (stock) | 157 tok/s (stock) | Apache-2.0 |
| Otros modelos MLX de ~8B en 2 bits | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa muestra que el repack de 1,75 bits reduce la descarga un 22 % y el pico de memoria de 4,4 GB a 3,7 GB, con un rendimiento de decodificacion entre 152 y 171 tokens/s, ligero por debajo o por encima del build de 2 bits segun el modo.

## Limitaciones y advertencias
- Es un repack de cuantizacion, no un modelo nuevo: hereda el comportamiento y las limitaciones del modelo ternario original de PrismML.
- Fidelidad numerica: los modos small y fast suman en un orden distinto al de las capas MLX de 2 bits, por lo que en respuestas largas la seleccion de token puede divergir cuando el margen es minimo; solo el modo stock reproduce exactamente la salida original.
- Presuncion de calidad: la afirmacion de que "todos los numeros de calidad del original aplican sin cambios" se apoya en una comprobacion de 32 tokens greedy y en la verificacion bit a bit de los pesos, no en evaluaciones de benchmark publicadas aqui.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Dependencia de plataforma: disenado para Apple Silicon y MLX; no es portable directamente a CUDA, vLLM, llama.cpp u Ollama.
- Requiere codigo remoto: sin instalar mlx-ternary-pack, la carga desde mlx-lm exige `--trust-remote-code`.
- Licencia: Apache-2.0 permite uso comercial, pero incluye condiciones de atribucion y aviso; el repositorio conserva los archivos de licencia y NOTICE del original.
- Longitud de contexto e idiomas no documentados en esta ficha: cualquier despliegue en produccion deberia validarlos contra la model card de prism-ml/Ternary-Bonsai-8B-mlx-2bit.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-8B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-8B-mlx-2bit
- Repositorio del runtime: https://github.com/internet-projects/mlx-ternary-pack
- Informe tecnico: https://doi.org/10.5281/zenodo.25680871
- NetProjects: https://netprojects.com
