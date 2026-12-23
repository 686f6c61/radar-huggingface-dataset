# WarlaxZ/Qwen3.8-Flash-Next-NInfer-3090

## Resumen

Qwen3.8-Flash-Next-NInfer-3090 es un artefacto de inferencia publicado por WarlaxZ que empaqueta el modelo multimodal Qwen3.8-Flash-Next (desarrollado por Qwen) en el formato propietario `.ninfer` del motor NInfer, en su fork para RTX 3090 mantenido en el repositorio `ashalliants/ninfer-3090`. No es un checkpoint de Transformers ni un GGUF: es una reescritura byte a byte de las fuentes GGUF GSQ-RCO IQ2_XS de ISTA DASLab, junto con el drafter MTP y la torre de visión, sin recuantizar ningún valor.

El modelo base es un transformer MoE multimodal de 48 capas con 512 expertos enrutados por capa, capaz de procesar texto e imágenes (pipeline `image-text-to-text`). El objetivo del artefacto es ejecutar un MoE de gran tamaño en una única GPU de consumo RTX 3090 de 24 GB, manteniendo los expertos enrutados (33,0 GiB) fijados en RAM del host y cacheando en VRAM los expertos más usados.

Su relevancia radica en que demuestra una vía práctica de servir un MoE multimodal grande en hardware de consumo mediante offload selectivo de expertos, con verificación independiente de que los 1.356 objetos tensoriales y las 320.001.536 filas de la tabla n-gram coinciden exactamente con los GGUF de origen. El soporte es de tipo preview: una petición simultánea (hasta ocho con opción explícita) y lanzador solo para Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (48 capas, 512 expertos enrutados por capa), con drafter MTP y torre de visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS (fuente GSQ-RCO); expertos enrutados en IQ2_S, IQ2_XXS, IQ1_M (gate/up) y Q2_0 (down); pesos densos en IQ4_XS, IQ3_S, IQ4_NL, Q6_K, Q8_0 y Q2_0; drafter MTP en Q2_0; torre de visión en BF16; tabla n-gram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.ninfer` (contenedor propio de NInfer) + volumen `.ngram` en formato NINFERNG v2; no es Safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con 48 capas y 512 expertos enrutados por capa, más una torre de visión con la geometría del encoder de Qwen3.5 y un drafter MTP (multi-token prediction) para decodificación especulativa. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación técnica del artefacto está en la conversión: cada valor se almacena exactamente como lo contienen las fuentes, sin redondeo adicional. Los tensores en bloque conservan sus bloques GGML byte a byte; los expertos enrutados de cada capa se agrupan en un banco `ggml_expert_record_v1` con un registro por experto (gate, up y down), de modo que un experto se mueve entre RAM del host y GPU como un único rango de bytes. La tabla de n-gram por capa (PLE), con 320.001.536 filas IQ4_NL, se separa en un volumen `NINFERNG` version 2 (bloques de 4 KiB) que el servidor lee unas pocas filas por token y valida mediante un identificador de 16 bytes. Un verificador independiente (`tests/convert/qwen4_exp_verify.py`) comprobó los 1.356 objetos tensoriales byte a byte y las 320.001.536 filas del volumen frente a los tres GGUF de origen.

## Capacidades

- Generación de texto conversacional multirrondo.
- Comprensión de imágenes: entrada `image-text-to-text` mediante la torre de visión incluida en el artefacto (componente `vision`, 0,84 GiB, BF16).
- Razonamiento y generación de código: capacidades heredadas del modelo base, no documentadas de forma específica en la model card.
- Decodificación especulativa mediante el drafter MTP incluido (componente `mtp`, 28 objetos y banco de 512 expertos en Q2_0).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Ejecución con offload de expertos entre RAM del host y GPU, con caché en VRAM de aproximadamente 11.000-12.500 de los 24.576 expertos.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con una RTX 3090 y 64 GB de RAM se pueden procesar consultas que combinan texto e imagen (capturas, diagramas, documentos escaneados) sin depender de API externas, usando `--vision` para activar la torre de visión.
- Análisis de documentación técnica con imágenes: extracción y descripción de diagramas de arquitectura, tablas y capturas de error en un flujo conversacional, aprovechando la entrada image-text-to-text del pipeline.
- Prototipado de agentes con decodificación especulativa: el drafter MTP incluido permite reducir la latencia de generación en bucles de razonamiento de varios pasos, útil para experimentar con agentes antes de escalar a hardware de datacenter.
- Investigación sobre offload de MoE: el artefacto sirve como banco de pruebas reproducible para medir el impacto de la caché de expertos en VRAM (11.000-12.500 de 24.576) y el ancho de banda RAM-GPU en el rendimiento real.
- Evaluación comparativa de motores de inferencia: la model card incluye gráficas comparando NInfer-3090 frente a Strata sobre el mismo GGUF en RTX 3090 y frente a Lapilli en una Tesla V100 de 32 GB, lo que permite usar el artefacto como referencia de benchmarking de motores.
- Servicio de un solo usuario en Windows: con el lanzador de Windows y una petición simultánea (hasta ocho con opción explícita), es adecuado para uso personal o de equipo pequeño donde la prioridad es mantener el modelo en local con 40 GiB de RAM libre.
- Verificación de integridad de cuantizaciones: el informe de conversión (`conversion.json`) y el verificador independiente permiten auditar que una cuantización IQ2_XS se preserva sin pérdida adicional al cambiar de contenedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente incluye gráficas comparativas de velocidad de inferencia (NInfer-3090 frente a Strata en RTX 3090 y frente a Lapilli en Tesla V100 32 GB), sin cifras numéricas extraíbles del texto proporcionado.

## Requisitos de hardware

- VRAM: 24 GB (RTX 3090). En la tarjeta conviven los pesos densos, la caché KV y una caché de aproximadamente 11.000-12.500 de los 24.576 expertos enrutados.
- RAM del host: 64 GB recomendados. Los 33,0 GiB de expertos enrutados se fijan en RAM al arrancar, más 0,84 GiB de la torre de visión con `--vision` activado. El servidor exige unos 40 GiB libres (unos 2,2 GiB menos con `NINFER_VISION=off`) y rechaza el arranque indicando el déficit si no hay memoria suficiente; en la máquina de prueba de 64 GB había 45-50 GiB disponibles en cada inicio.
- Disco: aproximadamente 70 GB para el conjunto de archivos (modelo de 32.000.000.000 bytes más su parte de continuación de 9.012.140.032 bytes, volumen n-gram de 29.127.258.112 bytes e informe de conversión de 527.509 bytes).
- GPU compatibles: RTX 3090 como objetivo principal; la model card menciona también pruebas en Tesla V100 de 32 GB. No se documentan otras GPU.
- Despliegue: exclusivamente mediante el fork `ashalliants/ninfer-3090` de NInfer con lanzador para Windows. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` requiere los ejecutables de este fork.
- Latencia y throughput: no disponibles en cifras; solo hay gráficas comparativas sin valores numéricos en la información proporcionada.
- Concurrencia: una petición simultánea por defecto, hasta ocho con opción explícita (soporte preview).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NInfer-3090 (este) | MoE, 48 capas, 512 expertos/capa (totales no disponibles) | no disponible | `.ninfer` + `.ngram` | qwen-community-1.0 | Hugging Face, motor NInfer fork 3090 |
| Qwen/Qwen3.8-Flash-Next (base) | mismos que el anterior | no disponible | safetensors/Transformers (no confirmado en la informacion) | qwen-community-1.0 | Hugging Face |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | mismos que el anterior | no disponible | GGUF (IQ2_XS) | no disponible | Hugging Face; ejecutable con motores GGUF como llama.cpp |
| Qwen3.8-Flash-Next en Strata / Lapilli | mismos que el anterior | no disponible | GGUF | no disponible | Motores alternativos citados en las gráficas de la model card |

La diferencia clave frente a las alternativas GGUF es el contenedor y el motor: el artefacto NInfer solo funciona con el fork `ashalliants/ninfer-3090`, mientras que los GGUF de origen pueden ejecutarse en motores GGUF estándar con distinto rendimiento según la model card.

## Limitaciones y advertencias

- Soporte preview: una petición simultánea por defecto (hasta ocho con opción explícita) y lanzador únicamente para Windows.
- Incompatibilidad de formato: no es un checkpoint de Transformers, ni Safetensors, ni GGUF; requiere los ejecutables del fork `ashalliants/ninfer-3090`.
- Dependencia estricta de archivos: el modelo y su parte de continuación deben estar en la misma carpeta con los nombres exactos; el servidor rechaza un volumen n-gram cuyo identificador de 16 bytes no coincida.
- Requisito de memoria elevado: 64 GB de RAM y unos 40 GiB libres al arrancar; con menos memoria el servidor se niega a iniciar.
- Cuantización agresiva: los expertos enrutados usan IQ2_S, IQ2_XXS, IQ1_M y Q2_0, lo que implica pérdida de precisión respecto al modelo base; no se han publicado benchmarks de calidad que cuantifiquen el impacto.
- Sesgos y alucinaciones: no hay información específica en la model card; son riesgos heredados del modelo base y no documentados aquí.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia: qwen-community-1.0 (etiquetada como `other`), con términos comunitarios que deben revisarse antes de uso comercial; el archivo `LICENSE` del repositorio es la referencia.
- Sin datos de contexto máximo ni de parámetros activos, lo que dificulta planificar despliegues con prompts largos.
- El volumen n-gram se lee en cada prompt, lo que añade latencia de E/S dependiente del almacenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WarlaxZ/Qwen3.8-Flash-Next-NInfer-3090
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de origen (ISTA DASLab GSQ-RCO): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor NInfer fork 3090: https://github.com/ashalliants/ninfer-3090
- Licencia: archivo `LICENSE` del repositorio de Hugging Face (qwen-community-1.0)
