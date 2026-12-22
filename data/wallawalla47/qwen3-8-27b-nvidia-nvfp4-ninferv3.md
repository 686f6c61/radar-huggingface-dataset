# wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3

## Resumen

Qwen3.8-27B-NVIDIA-NVFP4-NInferV3 es un artefacto de un solo archivo en formato `.ninfer` (NInfer V3) derivado de `nvidia/Qwen3.8-27B-NVFP4`, publicado por el usuario wallawalla47. No es un modelo entrenado desde cero: es una conversión de formato y empaquetado de un checkpoint ya cuantizado por NVIDIA con Model Optimizer en precisión mixta NVFP4/FP8, orientado a su ejecución directa en GPUs NVIDIA Blackwell (sm_120a, RTX 5090) mediante los motores Infernix y NInfer.

El modelo subyacente es un backbone híbrido de la familia Qwen3.5 con 64 capas que alternan atención lineal Gated Delta-Net con atención completa cada cuarta capa, dimensión oculta 5120, vocabulario de 248.320 tokens y contexto nativo de 262.144 tokens. Incluye torre de visión (profundidad 27) para entrada de imagen y vídeo, un compañero MTP para decodificación especulativa, un modelo borrador DFlash2 de 5 capas con atención deslizante (ventana 2048) y una cabeza de propuesta indexada de 131.072 filas.

Su relevancia práctica es de infraestructura: elimina el paso de conversión en tiempo de carga (basta apuntar `infernix-serve` o `ninfer-serve` al archivo `.ninfer`), conserva bit a bit los pesos NVFP4 y FP8 del checkpoint original y añade dos componentes de decodificación especulativa para acelerar la generación. El repositorio ocupa 23,0 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de la familia Qwen3.5: 64 capas, Gated Delta-Net (atención lineal) + atención completa cada 4.ª capa; dimensión oculta 5120; torre de visión qwen3_5_vision (profundidad 27) |
| Parametros totales | 27B (según el nombre del modelo; recuento exacto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Mixta NVFP4/FP8: 128 objetos NVFP4 (proyecciones MLP, W4A4), 130 FP8 e4m3fn con escala por fila (atención, GDN, embeddings y cabeza de salida), más BF16, FP32 y cuantización agrupada Q4/Q5/Q6/Q8 en torre de visión, MTP y cabeza de propuesta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer V3, archivo único); el checkpoint base está en `compressed-tensors` |

## Arquitectura y entrenamiento

El backbone sigue un diseño híbrido de atención: la mayoría de capas emplea Gated Delta-Net, un mecanismo de atención lineal con estado recurrente, mientras que cada cuarta capa usa atención completa. Con 64 capas y dimensión oculta 5120, este esquema reduce el coste de atención en contextos de 262.144 tokens frente a un transformer denso equivalente. El vocabulario es de 248.320 tokens. La torre de visión tiene profundidad 27 y procesa imagen y vídeo.

La parte de cuantización es la contribución real de este repositorio. Las 128 proyecciones MLP (gate/up/down) se importan en su forma NVFP4 codificada, bit a bit, con los pesos FP4 empaquetados calibrados por Hessian local y sus escalas de bloque intactas; en ejecución alimentan kernels W4A4 NVFP4 que descomprimen pesos al vuelo y cuantizan activaciones dentro del kernel. Las proyecciones de atención y de atención lineal GDN (128 objetos FP8) se importan igualmente bit a bit con escala por fila. La cabeza de salida, almacenada como NVFP4 en el origen, se descomprime y recuantiza a FP8 por fila (elegido sobre Q8 tras medir que es más rápido en el rango T=1..33 del motor). Las proyecciones a/b de GDN permanecen en BF16 porque el layout NVFP4 exige teselas de 128 filas y estas son de 96. Los embeddings se cuantizan de BF16 a FP8 por fila.

Se añaden dos componentes de decodificación especulativa: un borrador DFlash2 de 5 capas con atención deslizante (ventana 2048, selector de rango 256 / top-16) para la ruta `--spec dflash2`, y una cabeza de propuesta indexada de 131.072 filas extraída de la cabeza de salida de NVIDIA, ordenada por un corpus de frecuencias y almacenada en Q4 agrupado más una tabla INT32 de IDs de token, que sirve propuestas baratas vía `--lm-head-draft`. El censo de los 1.072 objetos de peso preparados es: 128 NVFP4, 130 FP8, 579 BF16, 96 FP32, 55 Q4, 54 Q5, 28 Q8, 1 Q6 y 1 tabla de índices INT32. La conversión se ejecutó en CPU en unos 28 minutos con la receta `qwen3_8_27b_nvfp4_nvidia` del conversor NInfer V3. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (etiquetas think) según las etiquetas del repositorio.
- Entrada multimodal imagen-texto y vídeo-texto mediante la torre de visión de profundidad 27.
- Procesamiento de contexto largo: 262.144 tokens nativos, adecuado para documentos extensos y repositorios de código.
- Uso agéntico y razonamiento multi-paso, según las etiquetas `agentic` y `reasoning` del repositorio.
- Decodificación especulativa mediante MTP, borrador DFlash2 y cabeza de propuesta indexada, orientada a reducir latencia en generación.
- Cuantización W4A4 NVFP4 con kernels específicos para Blackwell, que reduce el ancho de banda de memoria en inferencia.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Servicio de inferencia local en RTX 5090: el artefacto está construido para sm_120a y se carga directamente con `infernix-serve` o `ninfer-serve` sin paso de conversión, lo que permite desplegar un modelo de 27B cuantizado en una GPU de consumo con 32 GB de VRAM.
- Asistente de código sobre repositorios completos: con 262.144 tokens de contexto y modo de pensamiento, el modelo puede ingerir múltiples ficheros y razonar sobre cambios; las etiquetas `agentic` y `long-context` respaldan este uso.
- Análisis de documentación técnica con imágenes: la torre de visión permite procesar capturas de pantalla, diagramas de arquitectura o páginas escaneadas junto con texto en una misma conversación.
- Generación de código asistida de baja latencia: las tres rutas de decodificación especulativa (MTP, DFlash2 y `--lm-head-draft`) están pensadas para reducir el tiempo hasta el primer token y acelerar la generación en bucles interactivos de edición.
- Agentes con múltiples pasos y llamadas a herramientas: el modelo base de la familia Qwen3.5 está etiquetado como agéntico; el artefacto conserva el chat template y la configuración de generación byte a byte idénticos al artefacto oficial de NInfer.
- Inferencia por lotes con prompts largos repetidos: el motor Infernix reporta servir el 90 % de los tokens de prompt desde su caché de prefijo en una repetición de código agéntico sobre el modelo de 27B, lo que resulta útil en pipelines con prefijos compartidos.
- Evaluación de cuantización NVFP4: el repositorio incluye `qwen3_8_27b_nvfp4-nvidia.ninfer.conversion.json`, el informe por tensor de la conversión, útil para auditar qué tensores se importaron bit a bit y cuáles se recuantizaron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

Los únicos datos de rendimiento proporcionados son del motor Infernix sobre el artefacto oficial de 27B de NInfer, no sobre este artefacto concreto:

| Metrica | Valor reportado |
|---|---|
| Tokens de prompt servidos desde caché de prefijo (replay de código agéntico, 27B) | 90 % |
| Tiempo hasta el primer token frente a NInfer | Aproximadamente la mitad del promedio de NInfer |
| Velocidad de prefill en prompts largos frente a NInfer | 1,3-1,5x más rápido |
| Calidad | Igual que NInfer, según el autor |
| Tiempo de conversión del artefacto (CPU) | Aproximadamente 28 minutos |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 23,0 GB en disco; el peso en memoria durante la inferencia será del mismo orden, más la caché KV para hasta 262.144 tokens de contexto, que puede crecer considerablemente con contextos largos.
- GPU objetivo: NVIDIA RTX 5090 (sm_120a, arquitectura Blackwell), explícitamente indicada por el autor. Los kernels W4A4 NVFP4 requieren soporte Blackwell.
- GPU recomendadas: RTX 5090 para el caso de uso previsto; no se documenta compatibilidad con A100, H100 ni GPUs Ampere/Ada, ya que los kernels NVFP4 no están disponibles en esas arquitecturas.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB de VRAM), que es el objetivo declarado. No se indica viabilidad en GPUs de consumo con menos VRAM.
- Opciones de despliegue: Infernix (recomendado por el autor) y NInfer; también funciona con el fork ninfer-custom. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` es propietario de estos motores.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo. Las cifras relativas del motor Infernix se recogen en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3 (este) | 27B | 262.144 | NVFP4/FP8 mixta en `.ninfer` | Apache 2.0 | Hugging Face, 743 descargas, 2 likes |
| nvidia/Qwen3.8-27B-NVFP4 (base) | 27B | 262.144 (según el artefacto derivado) | NVFP4/FP8 en `compressed-tensors` | No disponible en la información | Hugging Face (referenciado como modelo base) |
| Artefacto oficial de NInfer para Qwen3.8-27B | 27B | 262.144 (según el artefacto derivado) | NVFP4/FP8 en `.ninfer` | No disponible en la información | Referenciado en la model card; usado como referencia de benchmarks |

La comparativa de rendimiento frente a estos dos artefactos se limita a las cifras relativas del motor Infernix ya citadas. No hay datos de benchmarks de calidad para ninguno de los tres en la información proporcionada.

## Limitaciones y advertencias

- Dependencia fuerte de hardware: el artefacto está construido para sm_120a (RTX 5090). Los kernels W4A4 NVFP4 no funcionan en GPUs sin soporte Blackwell, por lo que no es portable a A100, H100 ni RTX 4090.
- Formato propietario: `.ninfer` solo lo consumen Infernix, NInfer y ninfer-custom. No es utilizable con vLLM, llama.cpp, Ollama, TGI ni con la librería `transformers` estándar.
- La cabeza de salida y los embeddings no se conservan bit a bit: la cabeza se recuantiza de NVFP4 a FP8 por fila y los embeddings de BF16 a FP8 por fila, lo que introduce una diferencia numérica respecto al checkpoint de NVIDIA en esas dos matrices.
- Las proyecciones a/b de GDN permanecen en BF16 por una restricción de layout (teselas de 128 filas frente a tensores de 96 filas), lo que incrementa el tamaño del artefacto respecto a una cuantización completa.
- El borrador DFlash2 se injerta desde una fuente local distinta del checkpoint de NVIDIA; su procedencia exacta y su licencia no se detallan en la model card.
- La model card advierte de que los assets de tokenizer del checkpoint de NVIDIA omiten `added_tokens_decoder` y el patrón Split estándar que el tokenizer en C++ requiere; el artefacto sustituye esos recursos por los del artefacto oficial de NInfer.
- Riesgo de alucinación, sesgos conocidos y cobertura de idiomas: no disponibles en la información proporcionada.
- Licencia Apache 2.0 en el repositorio del artefacto; no se especifica si se aplican restricciones adicionales derivadas del checkpoint de NVIDIA o de los componentes injertados.
- El repositorio tiene un volumen de uso bajo (743 descargas, 2 likes) y el autor es un particular, no NVIDIA; conviene auditar el informe de conversión incluido antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Motor Infernix (recomendado): https://github.com/Wallawalla47/Infernix
- Benchmarks de Infernix frente a NInfer: https://github.com/Wallawalla47/Infernix#qwen38-27b-infernix-vs-ninfer
- Motor NInfer: https://github.com/Neroued/ninfer
- Fork ninfer-custom: https://github.com/Wallawalla47/ninfer-custom
- Recetas de conversión oficiales: https://github.com/Wallawalla47/ninfer-custom/blob/master/tools/convert/official_recipes.py
