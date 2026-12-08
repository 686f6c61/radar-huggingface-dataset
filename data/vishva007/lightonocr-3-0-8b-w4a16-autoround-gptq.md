# Vishva007/LightOnOCR-3-0.8B-W4A16-AutoRound-GPTQ

## Resumen

LightOnOCR-3-0.8B-W4A16-AutoRound-GPTQ es una versión cuantizada a INT4 del modelo LightOnOCR-3-0.8B, desarrollado originalmente por LightOn y publicado por el usuario Vishva007 en Hugging Face. Se trata de un modelo visión-lenguaje de extremo a extremo construido sobre la arquitectura Qwen3.5, especializado en transcripción de documentos, comprensión de maquetación, grounding visual y extracción estructurada de tablas y figuras. El modelo base cuenta con 852.985.920 parámetros (aproximadamente 0,8 mil millones).

La relevancia de esta variante radica en su cuantización W4A16 mediante Intel AutoRound, que reduce el peso de los pesos a INT4 manteniendo las activaciones en BF16, con un tamaño de grupo de 32 y 1200 iteraciones de optimización. Además, preserva el torreón de visión y el proyector multimodal en BF16 (parámetro `quant_nontext_module=False`), lo que evita la degradación típica en tareas de OCR y grounding cuando se cuantizan módulos visuales. El resultado es un modelo apto para despliegue en producción con requisitos de memoria reducidos.

El modelo opera en dos modos: transcripción plana (salida en Markdown sin cajas delimitadoras) y modo grounding (cajas delimitadoras normalizadas en rango [0, 1000] con etiquetas semánticas como texto, título, tabla, imagen o gráfico). Está pensado para pipelines de digitalización documental, extracción de formularios y comprensión de documentos escaneados, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (transformer multimodal) |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de vLLM usa `--max-model-len 8192`) |
| Tipos de cuantizacion | INT4 W4A16 (pesos INT4, activaciones BF16), grupo de 32, simetrica, AutoRound con 1200 iteraciones y 512 muestras de calibracion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato GPTQ / AutoGPTQ, compatible con Marlin) |

## Arquitectura y entrenamiento

El modelo base LightOnOCR-3-0.8B es un modelo visión-lenguaje de extremo a extremo basado en la arquitectura Qwen3.5, disenado especificamente para transcripcion de documentos de alta precision, comprension de maquetacion, grounding visual y extraccion estructurada de figuras. La arquitectura combina un torreon de vision con un proyector multimodal y un decoder de lenguaje, siguiendo el patron habitual de los modelos image-text-to-text de la familia Qwen.

Esta variante concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento del modelo original mediante Intel AutoRound. La configuracion emplea esquema W4A16 (pesos en INT4, activaciones en BF16), simetria activada, tamano de grupo 32, 1200 iteraciones de optimizacion y 512 muestras de calibracion con longitud de secuencia 4096. La decision tecnica destacable es mantener el torreon de vision y el proyector multimodal en BF16 (`quant_nontext_module=False`), lo que preserva la calidad en OCR y grounding. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Transcripcion de documentos a Markdown con preservacion de la maquetacion.
- Comprension de maquetacion documental (titulos, parrafos, tablas, imagenes, graficos).
- Grounding visual: genera cajas delimitadoras normalizadas en rango [0, 1000] con etiquetas semanticas por componente.
- Extraccion estructurada de tablas y formularios.
- Procesamiento de documentos escaneados y PDFs renderizados.
- Modo de transcripcion plana (prompt vacio) y modo grounding (prompt "grounding").
- Inferencia con etiquetas think desactivadas (`enable_thinking=False`), ya que el modelo esta optimizado para operar sin razonamiento explicito.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de facturas y recibos: el modelo transcribe documentos escaneados a Markdown estructurado y, en modo grounding, localiza cada campo con cajas delimitadoras, lo que permite alimentar sistemas de contabilidad con datos verificables.
- Extraccion de tablas de informes financieros: gracias a su capacidad de comprension de maquetacion, identifica tablas y las serializa en formato estructurado, util para pipelines de analisis de datos.
- Procesamiento de formularios administrativos: el modo grounding con etiquetas semanticas permite mapear campos de formularios a un esquema predefinido, facilitando la automatizacion de tramites.
- Enriquecimiento de repositorios documentales: conversion de archivos PDF escaneados a texto Markdown con estructura preservada, apto para indexacion y busqueda semantica en sistemas RAG.
- Analisis de graficos e imagenes en documentos tecnicos: el modelo etiqueta componentes como "chart" o "image" y puede integrarse en flujos de extraccion de figuras para publicaciones cientificas.
- Despliegue en entornos con GPU de consumo: al estar cuantizado a INT4 con un tamano de repositorio de 1,0 GB, puede ejecutarse en GPUs consumer para tareas de OCR en lote o en servicios de atencion al ciudadano con recursos limitados.
- Servicio de OCR de alta concurrencia: con vLLM y el formato GPTQ/Marlin, es posible servir multiples peticiones simultaneas con latencia reducida, adecuado para plataformas de gestion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,0 GB en disco; con pesos INT4 y activaciones BF16, la VRAM necesaria es aproximadamente 1-2 GB para el modelo, mas el espacio para el procesador de vision y los tensores de activacion (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; para servir con vLLM se recomienda una GPU con al menos 8-16 GB de VRAM (por ejemplo, RTX 4090, A10, L4, A100 o H100).
- Cabe en consumer GPU: si, gracias a la cuantizacion INT4 y al reducido numero de parametros (0,85 mil millones).
- Opciones de despliegue: Transformers con AutoRound, vLLM (formato GPTQ/LLM-Compressor), AutoGPTQ/Marlin. No se menciona soporte explicito para llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-0.8B-W4A16-AutoRound-GPTQ (este) | 852.985.920 | No disponible | INT4 W4A16 | Apache 2.0 | Hugging Face |
| LightOnOCR-3-0.8B (base) | 852.985.920 | No disponible | BF16 (original) | Apache 2.0 | Hugging Face |
| LightOnOCR-3-0.8B-W4A16-AutoRound (nativo) | 852.985.920 | No disponible | INT4 W4A16 | Apache 2.0 | Hugging Face (OpenTensorLab) |
| LightOnOCR-3-0.8B-W4A16-AutoRound-LLM-Compressor | 852.985.920 | No disponible | INT4 W4A16 | Apache 2.0 | Hugging Face (OpenTensorLab) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. Las tres variantes cuantizadas comparten la misma configuracion de cuantizacion y solo difieren en el formato de empaquetado para distintos motores de inferencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo base entrenado con datos no especificados, pueden heredarse sesgos de esos datos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto o etiquetas incorrectas en documentos con baja calidad de imagen, ruido o tipografias inusuales.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados no se especifican. El modelo esta optimizado para OCR y no para conversacion general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datos de calibracion.
- Caveat de produccion: es imprescindible mantener `enable_thinking=False` en las plantillas de chat; el modelo esta optimizado sin razonamiento explicito y activarlo puede degradar la calidad o el rendimiento.
- Preprocesamiento critico: se recomienda renderizar a 400 DPI con dimension maxima de 2048 px y mantener la relacion de aspecto original, ya que la precision de las cajas delimitadoras depende de la integridad geometrica.
- La cuantizacion, aunque preserva el torreon de vision en BF16, puede introducir una ligera perdida de precision frente al modelo base en casos limite; no se han publicado evaluaciones comparativas que lo cuantifiquen.
- El autor del repositorio es un usuario individual (Vishva007), no la organizacion LightOn; conviene verificar la integridad de los pesos antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/LightOnOCR-3-0.8B-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Variante AutoRound nativa: https://huggingface.co/OpenTensorLab/LightOnOCR-3-0.8B-W4A16-AutoRound
- Variante AutoGPTQ/Marlin: https://huggingface.co/OpenTensorLab/LightOnOCR-3-0.8B-W4A16-AutoRound-GPTQ
- Variante vLLM/LLM-Compressor: https://huggingface.co/OpenTensorLab/LightOnOCR-3-0.8B-W4A16-AutoRound-LLM-Compressor
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Paper de referencia (arXiv:2601.14251): https://arxiv.org/abs/2601.14251
- Paper de referencia (arXiv:2309.05516): https://arxiv.org/abs/2309.05516
- Imagen de ejemplo para pruebas (SROIE): https://huggingface.co/datasets/hf-internal-testing/fixtures_ocr/resolve/main/SROIE-receipt.jpeg
