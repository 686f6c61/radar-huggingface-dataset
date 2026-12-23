# Xylolabs/LemonDecider-4B-preview-MLX-6bit

## Resumen

LemonDecider-4B-preview-MLX-6bit es una cuantizacion en 6 bits (group_size=64, afina) del modelo inclusionAI/LemonDecider-4B-preview, realizada por Xylolabs para su ejecucion en Apple Silicon mediante MLX. Se trata de un modelo de clasificacion de texto especializado: en lugar de generar texto libre, responde preguntas de decision tipificadas sobre un estado textual o JSON y devuelve probabilidades calibradas de opcion, una probabilidad booleana (noul) o una puntuacion ordinal, todo en un unico forward pass.

El modelo base parte de un backbone Qwen/Qwen3.5-4B hibrido (atencion lineal mas atencion completa periodica) con una cabeza de decision lineal sobre el estado oculto final, capaz de leer hasta 255 opciones y soportar ventanas de 262.144 tokens. La relevancia de esta publicacion es practica: ofrece un runtime MLX autonomo (sin PyTorch) que permite ejecutar un clasificador de decisiones de 4B en portatiles Apple de 16 GB de memoria unificada, con una fidelidad declarada del 100 % en acuerdo top-1 frente al modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5-4B (atencion lineal + atencion completa periodica) con cabeza de decision lineal |
| Parametros totales | 4B nominales (recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida); 1-255 opciones por cuestion |
| Tipos de cuantizacion | MLX 6-bit, group_size=64, afina (6,51 bpw efectivos); variantes hermanas en 8-bit y 4-bit |
| Idiomas soportados | Ingles, chino y coreano en la evaluacion del autor; lista oficial no disponible |
| Licencia | Apache 2.0 (pesos); protocolo de decision MIT |
| Formato de pesos | safetensors (model.safetensors, 3,42 GB) |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B en configuracion hibrida, con capas de atencion lineal combinadas con capas de atencion completa periodica. Sobre el ultimo token no de relleno se aplica una cabeza de lectura lineal que produce logits sobre hasta 255 opciones; la atencion en las capas completas es no causal (SDPA), de modo que la pregunta y el estado se procesan de forma bidireccional sin generacion autoregresiva. El modelo original se distribuye en BF16 y el postprocesado de probabilidades se realiza en FP32. Las preguntas se renderizan con un protocolo y plantilla de chat empaquetados en el runtime, y cada pregunta ve el estado completo de forma independiente.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO; tampoco detalles de decodificacion especulativa. La cuantizacion realizada por Xylolabs aplica MLX 6-bit afina con group_size=64 al checkpoint base (revision 7f64d78cc66e) y se acompaña de un script autonomo (lemondecider_mlx.py) que no requiere PyTorch.

## Capacidades

- Clasificacion de decisiones tipificadas en un solo forward pass, sin generacion de texto ni bucle de chat.
- Tres tipos de pregunta: choice (probabilidades sobre 1-255 opciones con etiqueta seleccionada y confianza en [0,1]), noul (probabilidad booleana afirmativa) y score (nivel ordinal esperado y distribucion).
- Evaluacion de multiples preguntas (hasta 256) sobre el mismo estado, cada una viendo el contexto completo.
- Entrada de estado como cadena de texto, lista o objeto JSON estructurado.
- Capacidad de contexto muy larga (262.144 tokens) sin truncado silencioso: si se excede el limite, el runtime lanza un error.
- Multilingue segun la evaluacion del autor en ingles, chino y coreano.
- No soporta imagenes, video ni generacion de texto libre.

## Casos de uso

- Enrutado de tickets de atencion al cliente: el modelo clasifica la intencion del cliente (reembolso, envio, cuenta) y estima urgencia con preguntas de tipo choice y score sobre el historial completo del ticket, sin generar respuestas.
- Moderacion de contenido: evaluacion booleana (noul) de politicas sobre textos o JSON de mensajes, con probabilidad calibrada usable como umbral configurable.
- Clasificacion de documentos largos: con 262.144 tokens de ventana, permite decidir sobre contratos, informes o expedientes completos sin trocear el contenido.
- Triaje de incidencias y bug reports en produccion: extraccion de severidad y categoria mediante preguntas ordinales y de opcion sobre trazas o descripciones tecnicas.
- Validacion de salidas de agentes: comprobacion booleana de si una respuesta cumple criterios definidos, integrerada como paso de control en pipelines automatizados.
- Analisis de encuestas y feedback: asignacion de puntuaciones ordinales distribuidas (no solo enteras) a respuestas abiertas y estructuradas.
- Ejecucion local en portatiles Apple: inferencia offline sobre 16 GB de memoria unificada mediante el runtime MLX incluido, util en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Frente a PyTorch BF16, sobre 75 solicitudes de decision retenidas en ingles, chino y coreano mas example.json:

| Cuantizacion | Tamano | KL de decision | Acuerdo top-1 | PCC de logits validos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,47 GB | 0,000076 | 100,00 % (75/75) | 0,999978 | 3/3 |
| MLX 6-bit | 3,42 GB | 0,000278 | 100,00 % (75/75) | 0,999905 | 3/3 |
| MLX 4-bit | 2,53 GB | 0,005883 | 100,00 % (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo esta orientado a clasificacion de decisiones y no a generacion.

## Requisitos de hardware

- Inferencia en Apple Silicon: los 3,42 GB de pesos del archivo 6-bit caben en equipos con 16 GB de memoria unificada segun el autor.
- Variantes: 8-bit 4,47 GB y 4-bit 2,53 GB, para ajustar memoria y fidelidad.
- GPU NVIDIA: no se documenta despliegue; el modelo esta cuantizado especificamente para MLX.
- Motores de despliegue: runtime MLX autonomo incluido (lemondecider_mlx.py, sin PyTorch), con dependencias mlx>=0.24, numpy, tokenizers<1 y jinja2; vLLM, llama.cpp, Ollama o TGI no estan soportados por esta distribucion.
- Latencia y throughput: no disponibles.
- Nota: al ser un clasificador de un solo forward pass sin generacion autoregresiva, el coste por solicitud crece con la longitud del estado y el numero de preguntas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs LemonDecider-4B-preview MLX 6-bit | 4B | 262.144 tokens | Clasificacion de decisiones | Apache 2.0 | MLX (Apple Silicon) |
| inclusionAI/LemonDecider-4B-preview (BF16) | 4B | 262.144 tokens | Clasificacion de decisiones | Apache 2.0 | PyTorch, trust_remote_code |
| Xylolabs LemonDecider-4B-preview MLX 8-bit | 4B | 262.144 tokens | Clasificacion de decisiones | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs LemonDecider-4B-preview MLX 4-bit | 4B | 262.144 tokens | Clasificacion de decisiones | Apache 2.0 | MLX (Apple Silicon) |

No se identifican en la informacion disponible modelos comparables fuera de la familia LemonDecider.

## Limitaciones y advertencias

- Es un clasificador de decisiones, no un generador: no produce texto libre ni participa en bucles de chat.
- Solo procesa texto y JSON; no admite imagenes, audio ni video.
- Las solicitudes que superen 262.144 tokens lanzan error en lugar de truncar; hay que dimensionar los estados en aplicacion.
- No se debe anadir plantilla de chat ni dividir probabilidades por temperatura manualmente: el runtime incluido aplica renderizado, plantilla y temperatura; hacerlo fuera invalida la calibracion.
- La evaluacion de fidelidad se limita a 75 solicitudes retenidas en tres idiomas; la cobertura en otras lenguas o dominios no esta verificada.
- Riesgo de sesgos y alucinacion en la representacion del estado: no hay auditorias publicas en la informacion disponible.
- Licencia Apache 2.0 para pesos y MIT para el protocolo de decision; revisar el archivo NOTICE del modelo base inclusionAI/LemonDecider-4B-preview para avisos adicionales.
- Distribucion limitada a MLX: no hay rutas oficiales para CUDA, vLLM ni llama.cpp en esta version.
- Tamano de parametros sin verificar y descargas bajas (244) con 0 likes: modelo experimental en preview.

## Enlaces

- Pagina de Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Variante 8-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lemondecider-4b-preview-mlx-6bit/
- MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del repo: BENCHMARKS.md y accuracy-by-size.csv (en la pagina de Hugging Face del modelo)
