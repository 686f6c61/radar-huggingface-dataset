# TSUKINOKAN-STUDIO/Muse-Glimmer-1.5-30B-NVFP4-assistant

## Resumen
`Muse-Glimmer-1.5-30B-NVFP4-assistant` es el drafter especulativo DFlash-2 en precision NVFP4 del modelo Muse-Glimmer-1.5-30B-NVFP4, desarrollado por Meta Superintelligence Labs y publicado en el espacio de TSUKINOKAN-STUDIO. No es un modelo generativo completo: es un modulo auxiliar de decodificacion especulativa pensado para acelerar la inferencia del modelo base Muse-Glimmer 1.5, un causal transformer denso de 29.6B parametros con encoder perceptual ViT-G/14 de ~1.8B y contexto de 1M+ tokens.

El modelo base esta orientado a flujos agenticos, programacion y despliegue local. La decodificacion especulativa con este drafter permite reducir la latencia de generacion en hardware NVIDIA Blackwell que disponga de Tensor Cores nativos NVFP4. Se publica bajo licencia Apache 2.0 y con fecha de creacion de diciembre de 2026.

La relevancia actual radica en la combinacion de cuantizacion-aware distillation (QAD) y drafters especificos DFlash-2 para despliegue local de baja precision, un patron que permite ejecutar modelos de ~30B con perdida acotada de calidad y aceleracion practica de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 (transformador auxiliar), 5 capas; modelo base: causal transformer denso con perception encoder |
| Parametros totales | ~2.8B en el drafter; ~29.6B en el modelo base |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 1M+ tokens en el modelo base; no disponible para el drafter |
| Tipos de cuantizacion | NVFP4 (1x16 bloques, escalas FP8 por bloque + escala tensor FP32) en un esquema; W4A16 NVFP4 QAT en el drafter; tambien existe variante INT4 (INT4w/INT8a) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 1.9 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-NVFP4 |
| Fecha de creacion | 2026-12-25 |
| Alcance del recuento de parametros | Sin verificar |

## Arquitectura y entrenamiento
El repositorio contiene un drafter DFlash-2 de aproximadamente 2.8B parametros y 5 capas, entrenado con QAT en esquema W4A16 y cuantizado en NVFP4 sobre atencion, MLP y feature projection, sin cuantizacion de activaciones ni de KV cache. Se usa junto al modelo base Muse-Glimmer-1.5-30B-NVFP4 para decodificacion especulativa, de forma que el drafter propone tokens que el modelo principal verifica en paralelo, reduciendo el número de pasos de decodificacion.

El modelo base Muse-Glimmer 1.5 fue entrenado con quantizacion-aware distillation desde la version BF16. Emplea un causal transformer denso con 52 capas, hidden dimension 6656, atencion GQA con 32 cabezas Q y 2 KV (ratio 16:1), ventana deslizante de 2048 con patron repetido [Local, Local, Local, Global], FFN SwiGLU de dimension intermedia 19,968 y RoPE (θ = 500,000) en las capas locales. La cuantizacion NVFP4 aplica FP8 block scales y FP32 tensor scale, con activaciones NVFP4 solo en capas de FFN (atencion y lm_head permanecen en BF16). La perdida media de precision reportada es de ~1.3% con NVFP4 frente a ~2.0% con INT4.

## Capacidades
- Decodificacion especulativa para acelerar la generacion del modelo base Muse-Glimmer-1.5-30B-NVFP4 en hardware NVIDIA Blackwell.
- La variante NVFP4 reduce el uso de memoria frente a BF16 en el modelo base.
- El modelo base soporta generacion de texto, razonamiento, codigo, matemáticas y tareas agenticas multi-paso.
- El modelo base es multimodal de entrada (texto, imagen y video) con salida textual; el drafter aqui descrito emite tokens de texto.
- Soporte documentado en el ecosistema del modelo base para tool calling y function calling.
- Reduccion de longitud de trazas de razonamiento y de secuencias de llamadas a herramientas en el modelo base, segun el autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Aceleracion de agentes autonomos: el drafter permite reducir la latencia de generacion del modelo base en bucles multi-paso con contexto largo (1M+ tokens), manteniendo la calidad de las decisiones del modelo verificado.
- Asistentes de programacion en local: combinado con Muse-Glimmer-1.5-30B-NVFP4, permite generar codigo y completar funciones mediante tool calling con un coste de inferencia menor en GPUs Blackwell domesticas o de estacion de trabajo.
- Despliegue de servidores HTTP locales con *muse-inference*: el drafter forma parte del flujo de inferencia optimizado que expone un endpoint compatible con aplicaciones de IA existentes en la máquina del desarrollador.
- Procesado de documentación multimodal: el modelo base acepta texto, imagen y video; el drafter acelera la generación de resúmenes o extracciones sobre documentos extensos con muchas imagenes.
- Pipelines de evaluacion de modelos: al ejecutar el modelo base en probas de benchmarks locales con contexto largo, la decodificacion especulativa acelera la obtencion de estadisticas de generacion.
- Prototipado de asistentes de analisis de codigo: el par drafter + modelo base puede usarse para revisiones de repositorios en local, priorizando la privacidad de los datos del usuario.
- Integracion en aplicaciones de escritorio: el reducido tamano del drafter (~2.8B) y su cuantizacion NVFP4 lo hacen compatible con entornos de estacion de trabajo que ya sirven el modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma directa. El repositorio ocupa 1.9 GB (drafter NVFP4); el modelo base de 29.6B parametros en NVFP4 requiere aproximadamente 16-18 GB de VRAM solo para pesos, mas KV cache y activaciones.
- GPUs recomendadas: NVIDIA Blackwell (B200, RTX 50-series) por los Tensor Cores NVFP4 nativos. En GPUs anteriores se puede servir en W4A16 (activaciones BF16/FP16), cuya VRAM es similar.
- Compatibilidad en consumer GPU: tecnicamente cabe en GPUs con 24 GB o más, como RTX 4090 o RTX 5090, siempre en un esquema cuantizado; no se especifica soporte oficial.
- Opciones de despliegue: el autor publica el motor *muse-inference* (basado en PyTorch, ExecuTorch y Helion); hasta que exista soporte nativo en motores como vLLM, llama.cpp o TGI, se indica una guia de inicio temporal.
- Variante INT4 disponible para CPUs, AMD/Intel GPUs, Apple M5+ y NVIDIA pre-Blackwell.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Modalidad | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-assistant (drafter) | ~2.8B | No disponible | Apache 2.0 | text (como drafter) | Hugging Face, 0 descargas |
| Muse-Glimmer-1.5-30B-NVFP4 (modelo base) | ~29.6B | 1M+ | Apache 2.0 | texto, imagen, video | Hugging Face, coleccion publica |
| Muse-Glimmer 1.5 INT4 (modelo base) | ~29.6B | 1M+ | Apache 2.0 | texto, imagen, video | Hugging Face |

No hay datos publicados de rendimiento comparativo en la informacion disponible para contrastar con otros drafters especulativos (por ejemplo, EAGLE, Medusa o drafters estandar de Qwen3).

## Limitaciones y advertencias
- El repositorio no es un modelo autonomo: solo funciona como drafter especulativo del modelo base Muse-Glimmer-1.5-30B-NVFP4 y no puede usarse de forma aislada.
- El repositorio no tiene descargas ni likes registrados al momento de la publicacion (0/0), por lo que no hay validacion de la comunidad.
- La cuantizacion NVFP4 requiere hardware Blackwell para usar los Tensor Cores nativos; en otros hardwares la decodificacion especulativa pierde parte de la aceleracion.
- La cuantizacion introduce una perdida media de precision del ~1.3% (NVFP4) o ~2.0% (INT4) segun el autor, con impacto en tareas sensibles a matices.
- Idiomas soportados no disponibles: no se puede verificar cobertura multilingue en la informacion proporcionada.
- No hay soporte nativo todavia en motores upstream (vLLM, TGI, llama.cpp, Ollama); se requiere *muse-inference* o seguir la guia temporal del modelo base.
- Fecha de corte del conocimiento del modelo base: 2026-02-28; puede desconocer hechos posteriores.
- Riesgo de alucinacion inherente a los modelos generativos y no cuantificado en la informacion disponible; conviene aplicar verificacion externa en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe revisar que su despliegue cumpla con los terminos de los modelos base y de los kernels utilizados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TSUKINOKAN-STUDIO/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Guia temporal de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper sobre perception encoder: https://arxiv.org/abs/2504.13181
- Paper sobre NVFP4 sin escala global: https://arxiv.org/abs/2609.19969
- Blog DFlash-2: https://inco.ai/blog/dflash2/
- Documentacion de NVIDIA sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
