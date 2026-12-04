# pedroberaldo/Qwen4-35B-A3B-oQ4e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-fp16-mtp es una cuantizacion mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario pedroberaldo. El checkpoint preserva el modelo de lenguaje, el codigo del encoder de vision, la tabla de embeddings n-gram y la cabeza de prediccion multi-token (MTP), y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX y la herramienta oMLX. La receta de cuantizacion, denominada oQ4e, asigna bits por sensibilidad medida de cada capa y refina escalas y sesgos con una matriz de importancia.

El modelo base es un MoE multimodal (image-text-to-text) de la familia Qwen4, con 56.823.261.843 parametros totales segun los safetensors del repositorio (pese a que el nombre comercial indique "35B-A3B", que hace referencia a los parametros activos). Esta variante concreta almacena escalas, sesgos y pesos no cuantizados en FP16 en lugar de BF16, una decision motivada por la ausencia de aritmetica BF16 nativa en la GPU del Apple M1, la maquina en la que se construyo y probo.

Su relevancia es practica: permite ejecutar un MoE multimodal de gran tamano en un equipo de consumo con 64 GB de memoria unificada, con decodificacion especulativa MTP activa y un checkpoint de 36,1 GB distribuido en 8 shards. No se han publicado cifras de perplejidad ni de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion lineal, hyper-connections y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e mixta: affine 4-bit grupo 64 por defecto; 8-bit grupo 64 en proyecciones sensibles; 8-bit grupo 128 en expertos compartidos; 6-bit grupo 64 en una capa; 4-bit grupo 32 en la tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, 36,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con componentes multimodales: encoder de vision, embeddings n-gram y una cabeza de prediccion multi-token (MTP) que habilita decodificacion especulativa. La model card menciona tambien proyecciones de atencion lineal y hyper-connections entre las capas tratadas como sensibles durante la cuantizacion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Esta variante no reentrena el modelo: aplica una cuantizacion post-entrenamiento con la receta oQ4e de oMLX. La asignacion de bits se basa en la sensibilidad medida por capa; cada grupo se redondea con una matriz de importancia y se reajustan escala y sesgo mediante minimos cuadrados ponderados. La calibracion uso el conjunto `oqe_code_multilingual` con entre 128 y 1024 muestras adaptativas de 512 tokens, cubriendo 31.476 de 31.488 expertos (99,96%). Las escalas y sesgos (876 pares) y los pesos no cuantizados (296 tensores) se guardan en FP16, mientras que 333 tensores pequenos permanecen en FP32. Existe una variante hermana, oQ4h, que anade una rotacion de Hadamard sobre las capas lineales del decoder.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al encoder de vision incluido en el checkpoint.
- Prediccion multi-token (MTP) para decodificacion especulativa, con aceptacion de borradores del 57% al 84% en prompts cortos segun la validacion del autor.
- Capacidades de codigo: la calibracion se realizo con un conjunto orientado a codigo multilingue y el autor reporta respuestas correctas en prompts de codigo.
- Embeddings n-gram en tabla dedicada (12,8 GB) con posibilidad de offload a SSD.
- Soporte multilingue: no confirmado en la informacion disponible.
- Tool calling y uso agentico: no documentado en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para oMLX en equipos con memoria unificada de 64 GB, lo que permite ejecutar un MoE multimodal sin GPU dedicada.
- Prototipado multimodal en escritorio: al incluir el encoder de vision, sirve para experimentar con tareas imagen-texto en un Mac antes de escalar a infraestructura mayor.
- Generacion de codigo asistida en local: la calibracion orientada a codigo multilingue y las pruebas de smoke sobre prompts de codigo lo hacen adecuado para asistentes de programacion offline.
- Decodificacion especulativa con MTP: la cabeza MTP activa acelera la generacion en prompts cortos, util en aplicaciones interactivas de baja latencia.
- Evaluacion de recetas de cuantizacion: el informe `oq_imatrix_report.json` y la cobertura del 99,96% de expertos permiten estudiar el impacto de la cuantizacion mixta frente a la variante oQ4h.
- Despliegue con offload de la tabla n-gram: en equipos con menos RAM, la tabla de 12,8 GB puede residir en SSD, habilitando inferencia en configuraciones mas ajustadas.
- Reproduccion de pipelines MLX: util para equipos que ya trabajan con mlx-lm o mlx-vlm y quieren un checkpoint multimodal cuantizado listo para cargar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una prueba de humo en Apple M1 Max (64 GB) con oMLX: el modelo carga, responde correctamente a prompts factuales y de codigo, y la cabeza MTP esta activa con una aceptacion de borradores del 57% al 84% en prompts cortos. No se aportan cifras de perplejidad.

## Requisitos de hardware

- VRAM/RAM estimada: el checkpoint ocupa 36,1 GB en disco; con overhead de ejecucion se recomienda al menos 64 GB de memoria unificada, configuracion usada por el autor.
- GPU validadas: Apple M1 Max (64 GB) con oMLX. No hay validacion documentada en A100, H100 ni RTX 4090.
- GPU de consumo: el formato MLX esta orientado a Apple Silicon; en GPUs NVIDIA o AMD no es el formato nativo.
- Opciones de despliegue: oMLX (recomendado, con ajuste SSD N-gram Offload), mlx-lm y mlx-vlm con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; solo se conoce la tasa de aceptacion del borrador MTP en prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-fp16-mtp (este) | 56,8B | no disponible | safetensors MLX, oQ4e mixta | apache-2.0 | Escalas y pesos no cuantizados en FP16; incluye MTP y vision |
| Qwen4-35B-A3B-oQ4h-fp16-mtp | no disponible | no disponible | safetensors MLX, oQ4h | apache-2.0 | Misma calibracion mas rotacion de Hadamard en lineales del decoder |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | safetensors | apache-2.0 | Modelo original sin cuantizar, referencia de calidad |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere ejecutar codigo remoto (`trust_remote_code=True`) para cargar tokenizer y chat template; conviene revisar `tokenization_qwen4.py`, `encoding_qwen4.py` y `processing_qwen4.py` antes de usarlo.
- La cuantizacion 4-bit mixta introduce perdida de precision frente al modelo base; no hay mediciones publicadas de esa degradacion.
- El checkpoint esta optimizado para Apple Silicon y FP16; en chips mas nuevos el autor sugiere las builds BF16 como alternativa.
- No hay datos sobre sesgos, tasas de alucinacion ni cobertura idiomatica.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y la validacion se limita a pruebas de humo; no es un checkpoint con historial de produccion.
- El nombre "35B-A3B" no coincide con los 56,8B parametros totales de los safetensors; los parametros activos reales no estan confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/pedroberaldo/Qwen4-35B-A3B-oQ4e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante hermana oQ4h: https://huggingface.co/pedroberaldo/Qwen4-35B-A3B-oQ4h-fp16-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
