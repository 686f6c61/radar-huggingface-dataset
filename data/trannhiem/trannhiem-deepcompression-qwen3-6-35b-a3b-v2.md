# trannhiem/TranNhiem-DeepCompression-Qwen3.6-35B-A3B-v2

## Resumen

TranNhiem-DeepCompression-Qwen3.6-35B-A3B-v2 es una version comprimida del modelo vision-lenguaje Qwen3.6-35B-A3B de Alibaba Qwen, publicada por el usuario trannhiem. Se trata de una compresion que aplica unicamente cuantizacion de baja precision (NVFP4 W4A4) sobre los expertos enrutados del modelo base, manteniendo intactas las 256 rutas de expertos por capa. El resto de componentes (atencion, atencion lineal, experto compartido, router, embeddings, lm_head y torre de vision) permanece en bf16.

El modelo base es un MoE de tipo vision-lenguaje que acepta imagen, video y texto como entrada. Esta version reduce el peso en disco de 65,5 GiB (bf16) a 23,9 GiB, con una retencion media del 99,8% en ocho benchmarks y una mejora del 16% en throughput con batch 64 y 1,30x en tokens por julio frente a bf16. Es relevante porque demuestra que la cuantizacion selectiva de expertos en FP4 puede mantener practicamente intacta la calidad multimodal en hardware Blackwell.

El punto critico es el requisito de hardware: NVFP4 W4A4 exige una GPU NVIDIA Blackwell (B200, GB200, B300, RTX PRO 6000 Blackwell o RTX 50-series), ya que las generaciones anteriores carecen de tensor cores FP4. Se probo con vLLM 0.30.1rc1 nightly sobre GB200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (lineal + completa), expertos enrutados mas experto compartido; vision-lenguaje |
| Parametros totales | 19.001.054.576 (segun safetensors); el nombre comercial indica 35B-A3B sobre el base |
| Parametros activos | aproximadamente 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados fusionados; bf16 en atencion, atencion lineal, experto compartido, router, embeddings, lm_head y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con atencion hibrida (lineal y completa), 256 expertos enrutados mas un experto compartido por capa, y una torre de vision para entrada de imagen y video. Incluye una cabeza de prediccion multi-token (MTP) en el modelo base cuyos pesos se conservan en esta version, aunque la decodificacion especulativa MTP no se ha probado sobre v2.

Esta version no reentrena el modelo: aplica compresion por cuantizacion. La etapa aplicada es la cuantizacion NVFP4 W4A4 sobre los expertos enrutados fusionados mediante NVIDIA ModelOpt. No se aplica poda de expertos ni clustering de pesos (codebook), este ultimo descartado porque vLLM no incluye el kernel de tabla de busqueda necesario para servirlo con velocidad. Respecto a v1, que si podaba expertos, v2 reduce la perdida amplia de aproximadamente -1,4 pp a -0,89 pp en decodificacion greedy, a cambio de unos 2 GB adicionales en disco.

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada de imagen, video y texto.
- Comprension de documentos, graficos y OCR (evaluado en ChartQA y OCRBench).
- Razonamiento visual y conocimiento multimodal (MMMU, MMBench, MMStar).
- Comprension de video (MVBench).
- Razonamiento, conocimiento general, matematicas y codigo (perfil amplio de 28 benchmarks).
- Modo de razonamiento con thinking desactivable (las evaluaciones se hicieron con thinking desactivado).
- Pesos de cabeza MTP presentes para posible decodificacion especulativa (no probada en v2).
- Soporte nativo de ruta NVFP4 MoE en vLLM.
- Tool calling y capacidades de agente: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos y graficos en produccion: el modelo mantiene el 99,2% en ChartQA y el 99,6% en OCRBench respecto a bf16, por lo que sirve para extraer datos de facturas, informes y tablas escaneadas sin degradacion medible.
- Procesamiento de video a escala: con el 100,4% de retencion en MVBench y un 16% mas de throughput en batch 64, es adecuado para pipelines de moderacion o indexacion de video por lotes.
- Asistencia multimodal en atencion al cliente: al conservar la calidad del base en MMMU y MMBench, puede gestionar conversaciones con imagenes adjuntas (capturas, fotos de producto) en un unico modelo.
- Despliegue en centros de datos con Blackwell: la reduccion a 23,9 GiB permite servir el modelo en GB200/B200 con menor huella de memoria y 1,30x mas tokens por julio, util para cargas de inferencia sostenidas.
- Evaluacion de modelos comprimidos: sirve como referencia para estudiar el impacto de la cuantizacion FP4 selectiva de expertos frente a la poda, con datos pareados de 28 benchmarks.
- Investigacion en vision-lenguaje eficiente: util para experimentar con decodificacion especulativa MTP (pesos presentes) y con rutas NVFP4 en vLLM.
- Procesamiento batch de imagenes y texto combinados: el ahorro de memoria frente a bf16 (65,5 GiB a 23,9 GiB) permite mayor concurrencia por GPU en tareas de clasificacion y descripcion de imagenes.

## Benchmarks y rendimiento

Retencion sobre ocho benchmarks frente al modelo bf16 original (thinking desactivado, ejecucion unica):

| | MMLU | AI2D | ChartQA | MMBench | MMMU | MMStar | OCRBench | MVBench |
|---|---|---|---|---|---|---|---|---|
| Original bf16 | 82,1 | 88,1 | 88,5 | 91,4 | 66,7 | 67,4 | 90,9 | 74,5 |
| v2 (este modelo) | 81,9 | 88,0 | 87,8 | 91,2 | 66,4 | 67,7 | 90,5 | 74,8 |
| Retencion | 99,7% | 99,8% | 99,2% | 99,7% | 99,6% | 100,4% | 99,6% | 100,4% |

Perfil amplio de 28 benchmarks frente a bf16:

| Metrica | v2 | v1 |
|---|---|---|
| Decodificacion greedy | -0,89 pp | -1,35 pp |
| Decodificacion muestreada (T = 0,7) | no disponible | no disponible |

Rendimiento de servicio (GB200): +16% de throughput en batch 64 y 1,30x tokens por julio frente a bf16.

## Requisitos de hardware

- Requiere GPU NVIDIA Blackwell con tensor cores FP4: B200, GB200, B300, RTX PRO 6000 Blackwell o RTX 50-series. Las GPU anteriores a Blackwell no tienen tensor cores FP4.
- Peso en disco de 23,9 GiB; el modelo base en bf16 ocupa 65,5 GiB.
- VRAM estimada: no disponible de forma explicita; el peso de 23,9 GiB mas estados de atencion, vision tower en bf16 y cache KV determinan el consumo real.
- Cabe en GPU consumer de la serie RTX 50 (Blackwell), aunque el rendimiento no se ha medido en ese hardware.
- Despliegue probado con vLLM 0.30.1rc1 nightly, usando la ruta nativa NVFP4 MoE. Otros motores (llama.cpp, Ollama, TGI) no estan documentados para este formato.
- Latencia y throughput: solo se reporta +16% en batch 64 y 1,30x tokens por julio en GB200; no se publican valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Contexto | Licencia | Hardware |
|---|---|---|---|---|---|
| TranNhiem-DeepCompression-Qwen3.6-35B-A3B-v2 | 19,0B (safetensors) | NVFP4 W4A4 en expertos | no disponible | apache-2.0 | Blackwell |
| TranNhiem-DeepCompression-Qwen3.6-35B-A3B (v1) | no disponible | NVFP4 + poda de expertos | no disponible | apache-2.0 | Blackwell |
| Qwen3.6-35B-A3B (base) | 35B totales, 3B activos | bf16 | no disponible | apache-2.0 | cualquiera |
| TranNhiem-DeepCompression-Gemma4-26B-A4B-it | no disponible | no disponible | no disponible | no disponible | no disponible |

v2 frente a v1: misma velocidad aproximada, perdida amplia menor (-0,89 pp frente a -1,35 pp) y unos 2 GB mas de disco (23,9 GiB frente a 21,4 GiB). Frente al base bf16: misma calidad practicamente (99,8% de retencion media) con un tercio del peso y mayor eficiencia energetica.

## Limitaciones y advertencias

- Requiere hardware Blackwell; en GPU anteriores no es desplegable con la ruta NVFP4.
- Solo se ha probado con vLLM 0.30.1rc1 nightly sobre GB200; otros entornos no estan validados.
- La decodificacion especulativa MTP no se ha probado en v2 pese a conservar los pesos.
- Las cifras de retencion superiores al 100% estan dentro del ruido de evaluacion (aproximadamente 1 pp) y no deben interpretarse como mejoras.
- Los resultados son de ejecucion unica y con thinking desactivado; no se reportan resultados con thinking activo.
- Perdida media de -0,89 pp en el perfil de 28 benchmarks en greedy; el dato de decodificacion muestreada (T = 0,7) esta truncado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada (heredados del base Qwen3.6, no documentados aqui).
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.6-35B-A3B enlazada por el autor.
- Modelo con pocas descargas (29) y sin likes en el momento de la consulta; validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trannhiem/TranNhiem-DeepCompression-Qwen3.6-35B-A3B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Version v1 (con poda): https://huggingface.co/trannhiem/TranNhiem-DeepCompression-Qwen3.6-35B-A3B
- Release hermano (Gemma4-26B-A4B-it): https://huggingface.co/trannhiem/TranNhiem-DeepCompression-Gemma4-26B-A4B-it
- Paper "Collaborative Deep Compression for Foundation Models": enlace no disponible (anunciado como proximo)
