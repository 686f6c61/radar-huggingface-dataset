# tuzuri-llm/Tuzuri-0.1B

## Resumen

Tuzuri-0.1B es un modelo de lenguaje conversacional en japones de 138,4 millones de parametros desarrollado desde cero (zero-based) dentro del proyecto Tuzuri LLM por el autor `tuzuri-llm`. Se trata de un decoder-only Transformer implementado en PyTorch nativo, no como paquete `transformers.AutoModelForCausalLM`, con 16 capas, tamano oculto 768, 12 cabezas de atencion y una FFN SwiGLU de 2.048 dimensiones. Su vocabulario es de 32.768 tokens con tokenizer SentencePiece y emplea RoPE, RMSNorm y weight tying entre embeddings de entrada y salida.

El modelo cumple una doble funcion declarada por sus autores: servir de validacion arquitectonica y de pipeline (entrenamiento, tokenizer, conversion, evaluacion, despliegue) antes de escalar al futuro Tuzuri-1B, y actuar como LLM japones ligero para inferencia local y, en el futuro, en navegador. Actualmente la demo publica corre en un Space de Hugging Face con ZeroGPU (inferencia en GPU con fallback a CPU), no en el navegador del cliente.

Es relevante ahora por su caracter de artefacto de investigacion reproducible: incluye codigo de entrenamiento, tokenizer, checkpoints con hashes SHA-256, informe de conversion verificado y un ejemplo de carga con `strict=True`. No obstante, es un modelo experimental sin benchmarks publicos y explicitamente no destinado a produccion ni a decisiones de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `TuzuriDecoderOnly` (decoder-only Transformer) |
| Parametros totales | 138.437.376 (~138,4 M); el tensor safetensors reporta 163.603.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (arquitectura); entrenado con 384 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, 115 tensores, 654 MB por checkpoint) |

## Arquitectura y entrenamiento

Tuzuri-0.1B es un Transformer decoder-only con 16 capas, hidden size de 768, 12 cabezas de atencion y FFN SwiGLU de 2.048 dimensiones. Usa RMSNorm, codificacion posicional RoPE con `rope_theta = 10000.0`, embeddings de entrada y salida compartidos (weight tying) y un tokenizer SentencePiece (`tokenizer_v4.model`) con vocabulario de 32.768 tokens. La arquitectura soporta hasta 2.048 tokens de contexto, pero este release se entreno con una longitud maxima de secuencia de 384 tokens, por lo que contextos mas largos quedan fuera de las condiciones de entrenamiento.

El modelo se entreno desde pesos inicializados aleatoriamente con objetivo autorregresivo de prediccion del siguiente token. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. El repositorio incluye `trainer.py` con la implementacion y el bucle de entrenamiento, `config.json`/`base_config.json` con la configuracion, y `CONVERSION_REPORT.json`, que certifica que el state dict en safetensors coincide exactamente con los checkpoints PyTorch originales (claves, formas, dtypes, valores y logits identicos, diferencia absoluta maxima 0.0) y que la carga con `strict=True` es satisfactoria.

## Capacidades

- Generacion de texto autoregresiva en japones con formato conversacional `User:` / `Assistant:` y linea opcional `System:`.
- Dialogo multi-turno: se repiten las lineas `User:` y `Assistant:` para construir la conversacion.
- Modelo causal de proposito general para texto, sin especializacion declarada en codigo, matematicas o vision.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: limitadas al japones; no se declara soporte de otros idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Inferencia local en CPU y GPU mediante PyTorch y safetensors; demo en Space con ZeroGPU.

## Casos de uso

- Investigacion sobre modelos de lenguaje japoneses de escala reducida: el modelo sirve como banco de pruebas de bajo coste para estudiar comportamiento de tokenizacion, repeticiones y calidad de generacion en japones antes de escalar a modelos mayores.
- Validacion de pipelines de entrenamiento y despliegue: al incluir `trainer.py`, configs y conversion verificada, permite reproducir el flujo completo (entrenamiento, conversion a safetensors, carga estricta) y detectar problemas antes de aplicarlos a Tuzuri-1B.
- Reproduccion y continuacion del entrenamiento registrado: los checkpoints `model.safetensors` y `model_last.safetensors`, junto con los hashes SHA-256 en `manifest.json`, permiten verificar integridad y reanudar experimentos.
- Prototipado de interfaces conversacionales en japones: con el formato `User:`/`Assistant:` y contexto de hasta 2.048 tokens a nivel arquitectonico, sirve para maquetar demos de chat en local o en un Space sin coste elevado de GPU.
- Evaluacion comparativa de metricas a nivel de token frente a comportamiento generativo: util para estudiar la brecha entre perplexity y calidad percibida en modelos pequenos.
- Experimentos de inferencia en CPU y entornos con recursos limitados: sus ~138 M de parametros en float32 (654 MB por checkpoint) caben en memoria de sistemas modestos, lo que facilita pruebas offline y en portatiles.
- Base para experimentos de destilacion o fine-tuning ligero en japones: su tamano reducido permite iterar rapidamente sobre datasets pequenos de dialogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que solo se realizaron pequenas comprobaciones internas y que no se reclama ninguna puntuacion en benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en float32 para los pesos (654 MB), mas overhead de activaciones y tokenizer; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU moderna (RTX 3060 en adelante, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con safetensors y SentencePiece segun `load_safetensors_example.py`; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI al no ser un paquete `transformers` estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tuzuri-0.1B | ~138 M | 2.048 (arquitectura); 384 entrenado | MIT | Hugging Face, PyTorch nativo | Japones, experimental, sin benchmarks |
| Modelos japoneses de escala 0,1B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas concretas de la misma categoria; los datos de modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no destinado a produccion, decisiones de alto riesgo ni uso como asistente de proposito general.
- Tamano reducido (~138 M de parametros): puede producir repeticiones, errores factuales, respuestas incompletas, texto incoherente o japones poco natural.
- Entrenado con secuencias de solo 384 tokens pese a soportar 2.048 a nivel arquitectonico; el rendimiento en contextos largos no esta validado.
- Solo japones: no se declara ni garantiza soporte de otros idiomas.
- Sin benchmarks publicos: no hay evidencia cuantitativa de calidad frente a alternativas.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni mitigaciones de seguridad mas alla de las advertencias generales de la model card.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el autor desaconseja explicitamente el uso en produccion.
- Integracion: al no ser un `transformers.AutoModelForCausalLM`, requiere cargar el codigo de `model_source/` y el tokenizer SentencePiece manualmente; no es plug-and-play con ecosistemas estandar como vLLM o TGI.
- La demo publica corre en un Space con ZeroGPU; no hay inferencia en navegador del cliente a dia de hoy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuzuri-llm/Tuzuri-0.1B
- Demo en navegador (Space): https://huggingface.co/spaces/keizodev/tuzuri-0.1b-demo
- Coleccion Tuzuri-llm: https://huggingface.co/collections/tuzuri-llm/tuzuri-llm
- Pagina del proyecto: https://tuzurillm.site
