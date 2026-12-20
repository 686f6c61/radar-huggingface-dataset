# Xylolabs/LemonDecider-4B-preview-MLX-4bit

## Resumen

LemonDecider-4B-preview-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo inclusionAI/LemonDecider-4B-preview, un modelo de clasificacion de decisiones construido sobre un backbone Qwen3.5-4B hibrido (atencion lineal mas atencion completa periodica). A diferencia de un modelo generativo, LemonDecider responde preguntas tipadas sobre un texto o un estado JSON estructurado y devuelve probabilidades calibradas de eleccion, una probabilidad si/no (denominada `noul`) o una puntuacion ordinal, todo ello en un unico forward pass, sin generar texto ni mantener bucle de chat.

El paquete lo publica Xylolabs como runtime autonomo en MLX (`lemondecider_mlx.py`, sin dependencia de PyTorch), pensado para Apple Silicon con 8-16 GB de memoria unificada. La cuantizacion usa `group_size=64` con cuantizacion afina de 4 bits y un peso efectivo de 4,81 bits por parametro, lo que reduce el repo a 2,53 GB. Frente al original en BF16, la model card reporta una concordancia top-1 del 100 % (75/75) en peticiones de decision EN/ZH/KO, con una divergencia KL media de 0,005883.

Su relevancia actual radica en que ofrece una alternativa de inferencia local y ligera para tareas de enrutado, moderacion y toma de decisiones estructuradas, donde un LLM generativo resulta sobredimensionado y costoso en latencia. La licencia Apache 2.0 del backbone y MIT del protocolo de decision facilitan su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5-4B (atencion lineal + atencion completa periodica) con cabeza de decision lineal |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | 4-bit MLX (group_size=64, affine); 4,81 bpw efectivos. Existen variantes 6-bit y 8-bit |
| Idiomas soportados | Ingles, chino y coreano (segun evaluacion EN/ZH/KO); lista oficial no disponible |
| Licencia | Apache 2.0 (pesos del backbone) y MIT (protocolo de decision) |
| Formato de pesos | safetensors (MLX), 2,53 GB |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-4B hibrido que combina capas de atencion lineal con capas de atencion completa periodica. Sobre la representacion final del backbone, LemonDecider anade una cabeza de lectura lineal (`Linear readout`) que opera sobre el ultimo token no de relleno y produce hasta 255 opciones. La atencion en las capas completas es no causal, con atencion SDPA, y el modelo se ejecuta en BF16 con post-procesado de probabilidades en FP32.

Las preguntas se renderizan con un protocolo propio y se responden de forma independiente; las entradas nunca se truncan: si una peticion excede el limite de contexto se lanza un error en lugar de descartar contenido. La cuantizacion de Xylolabs aplica 4 bits con `group_size=64` y cuantizacion affine, mantenida con el runtime MLX autonomo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Clasificacion de decisiones tipada sobre texto o estado JSON estructurado.
- Tres tipos de pregunta: `choice` (1-255 opciones con probabilidades, eleccion seleccionada y confianza en [0,1]), `noul` (probabilidad de respuesta afirmativa) y `score` (puntuacion ordinal sobre 2-255 niveles con distribucion).
- Hasta 256 preguntas nombradas por peticion, cada una con vision del estado completo.
- Contexto de hasta 262.144 tokens por pregunta, con plantilla incluida.
- Inferencia en un unico forward pass, sin generacion de texto ni bucle de chat.
- Procesamiento de cadenas, listas y objetos JSON como estado de entrada.
- Evaluacion multilingue en ingles, chino y coreano.
- No soporta imagenes ni video; solo texto y JSON estructurado.

## Casos de uso

- Enrutado de tickets de soporte: con el tipo `choice` se clasifica la intencion del cliente (reembolso, logistica, cuenta) a partir del texto del ticket, y con `noul` se responde si el cliente reporta un producto danado, todo en una sola pasada y con confianza calibrada para derivar a revision humana cuando sea baja.
- Moderacion de contenido: el tipo `noul` devuelve la probabilidad de que un texto infrinja una politica, y el tipo `score` gradua la severidad en niveles; al ser un modelo de 4 bits cabe en un portatil Apple Silicon y permite moderar en local sin enviar datos a la nube.
- Automatizacion de flujos de aprobacion: dado un estado JSON de una solicitud (importe, categoria, historial), se emiten varias preguntas `choice`/`score` sobre elegibilidad y prioridad, devolviendo distribuciones que alimentan reglas de negocio.
- Analisis de encuestas y feedback: el tipo `score` con criterios ordenados (bajo, medio, alto) permite convertir respuestas abiertas en sentimiento ordinal y distribucion de niveles, util para paneles con miles de respuestas.
- Extraccion de decisiones en pipelines RAG: tras recuperar contexto, LemonDecider responde preguntas de si/no y eleccion sobre el documento recuperado sin coste de generacion, actuando como filtro previo a un LLM generativo.
- Clasificacion multilingue en produccion: con soporte evaluado en EN/ZH/KO, se usa para triage de mensajes en ingles, chino y coreano en aplicaciones de atencion al cliente con requisitos de baja latencia.

## Benchmarks y rendimiento

Datos de la model card frente a PyTorch BF16 sobre 75 peticiones de decision retenidas en EN/ZH/KO mas `example.json`:

| Cuantizacion | Tamano | Decision KL | Concordancia top-1 | PCC de logits validos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,47 GB | 0,000076 | 100,00 % (75/75) | 0,999978 | 3/3 |
| Xylolabs MLX 6-bit | 3,42 GB | 0,000278 | 100,00 % (75/75) | 0,999905 | 3/3 |
| Xylolabs MLX 4-bit | 2,53 GB | 0,005883 | 100,00 % (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,53 GB de pesos en 4 bits; cabe en equipos Apple Silicon con 8-16 GB de memoria unificada, segun la model card.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con MLX >= 0.24. No se proporcionan recomendaciones para GPU NVIDIA, aunque el paquete original (model.py) menciona `--device cuda:0`.
- Cabe en GPU de consumo: si, en Apple Silicon de 8 GB o mas; las variantes 6-bit (3,42 GB) y 8-bit (4,47 GB) requieren mas memoria.
- Opciones de despliegue: runtime MLX autonomo incluido (`lemondecider_mlx.py`), libreria `mlx`; el paquete original usa `modeling_lemondecider.LemonDeciderForDecisionClassification` con `trust_remote_code=True`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonDecider-4B-preview-MLX-4bit | No disponible (base 4B) | 262.144 tokens | MLX 4-bit, 2,53 GB | Apache 2.0 / MIT | Hugging Face, MLX |
| LemonDecider-4B-preview-MLX-6bit | No disponible (base 4B) | 262.144 tokens | MLX 6-bit, 3,42 GB | Apache 2.0 / MIT | Hugging Face, MLX |
| LemonDecider-4B-preview (BF16) | No disponible (base 4B) | 262.144 tokens | BF16 | Apache 2.0 / MIT | Hugging Face |
| inclusionAI/LemonDecider-4B-preview | No disponible (base 4B) | No disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de clasificacion de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto de respuesta ni mantiene conversaciones; solo devuelve probabilidades, elecciones y puntuaciones.
- No soporta imagenes ni video; solo texto y JSON estructurado.
- Las entradas nunca se truncan: una peticion que exceda 262.144 tokens lanza un error, lo que exige controlar el tamano en produccion.
- El rendimiento solo esta evaluado en EN/ZH/KO; otros idiomas no tienen cobertura documentada.
- La cuantizacion 4-bit introduce una divergencia KL de 0,005883 frente a BF16; si se requiere maxima fidelidad, usar 6-bit o 8-bit.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Es necesario usar el runtime y la plantilla incluidos: no se debe anadir plantilla de chat ni dividir probabilidades por temperatura manualmente.
- Licencia Apache 2.0 en pesos y MIT en protocolo de decision; revisar el NOTICE del modelo base para obligaciones de atribucion.
- Riesgo de alucinacion no aplica en sentido generativo, pero las probabilidades calibradas pueden ser erroneas en dominios fuera de distribucion; conviene umbral de confianza y revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Variante 8-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/lemondecider-4b-preview-mlx-4bit/
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit/blob/main/BENCHMARKS.md
- Metricas por tamano: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit/blob/main/accuracy-by-size.csv
