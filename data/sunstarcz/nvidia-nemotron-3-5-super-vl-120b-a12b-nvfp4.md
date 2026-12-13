# SunStarcz/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4 es la version cuantizada en NVFP4 del modelo vision-lenguaje Nemotron 3.5 Super VL de NVIDIA, un modelo disenado para razonamiento, generacion de codigo, uso de herramientas, comprension de documentos y comprension de video. Esta publicacion concreta la mantiene el usuario SunStarcz en Hugging Face como derivado cuantizado del modelo base en BF16 de NVIDIA. La cuantizacion NVFP4 reduce los requisitos de memoria manteniendo la fidelidad mediante destilacion consciente de cuantizacion (quantization-aware distillation) desde el modelo BF16.

El modelo combina capas intercaladas de Mamba-2, Mixture-of-Experts (MoE) y atencion, junto con un codificador visual C-RADIO y un conector vision-lenguaje. Cuenta con 120.000 millones de parametros totales y 12.000 millones de parametros activos, y soporta contextos de hasta 1 millon de tokens. Incorpora Multi-Token Prediction (MTP) para decodificacion especulativa nativa.

Es relevante porque ofrece capacidades de agente multimodal (texto, imagen y video) con un coste de inferencia contenido gracias a la activacion dispersa MoE y a la cuantizacion NVFP4, lo que permite su despliegue en hardware relativamente asequible como una DGX Spark, una RTX PRO 6000 o dos H100. La licencia OpenMDW-1.1 autoriza uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Mamba-2 + Transformer con Mixture-of-Experts y codificador visual C-RADIO |
| Parametros totales | 120B |
| Parametros activos | 12B |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 (pesos en precision mixta, modelopt_mixed); el modelo base esta en BF16 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (repo de 75,0 GB), libreria transformers con custom_code |
| Modalidades de entrada / salida | Texto, imagenes y video / texto |
| Decodificacion especulativa | Multi-Token Prediction (MTP) nativa; draft model LiLiCorr disponible |
| Modo de razonamiento | Configurable via chat template (`enable_thinking=True/False`), con niveles off, on (medium) y on |
| Muestreo recomendado | Texto: temperature 1.0, top_p 0.95; vision: temperature 0.6, top_p 0.95 |
| Despliegue recomendado | 1x DGX Spark, 1x RTX PRO 6000, 1x H200, 2x H100 o 1x GB200 |

## Arquitectura y entrenamiento

La arquitectura es un hibrido que intercala capas de Mamba-2 (modelo de espacio de estados), capas de atencion y capas de Mixture-of-Experts. Esta combinacion busca eficiencia en secuencias largas (gracias al componente SSM) manteniendo la capacidad expresiva de la atencion. El codificador visual es C-RADIO, conectado al tronco de lenguaje mediante un conector vision-lenguaje. El modelo totaliza 120B parametros con solo 12B activos por token, lo que reduce el coste computacional de la inferencia.

La version NVFP4 se obtiene mediante destilacion consciente de cuantizacion desde el modelo BF16 de NVIDIA, de modo que los pesos cuantizados aproximan el comportamiento del modelo original. El modelo incorpora Multi-Token Prediction (MTP) que habilita decodificacion especulativa nativa, y se publica un modelo draft especifico (LiLiCorr) para acelerar la generacion. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; estos datos deben consultarse en el informe tecnico enlazado.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (off, on medium, on) y presupuesto de razonamiento ajustable.
- Generacion y comprension de codigo, incluyendo soporte de tool calling y parser de llamadas a herramientas (`qwen3_coder`).
- Comprension de imagenes (image-text-to-text) mediante el codificador C-RADIO.
- Comprension de video, con control de tasa de muestreo de fotogramas y pruning de video.
- Comprension de documentos y razonamiento sobre contenido visual y textual combinado.
- Uso de herramientas y function calling en pipelines de agentes.
- Razonamiento multi-paso para tareas de agente.
- Capacidades multilingues en ingles, espanol, frances, aleman, italiano y japones.
- Decodificacion especulativa nativa mediante MTP para acelerar la inferencia.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, incorporando capturas de pantalla o imagenes enviadas por el usuario y manteniendo el hilo de la conversacion.
- Analisis de documentos extensos: procesamiento de contratos, informes o manuales con contenido mixto texto-imagen, aprovechando la ventana de contexto larga y la comprension visual para extraer datos estructurados.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante tool calling y el parser `qwen3_coder`, permitiendo al modelo invocar funciones y validar resultados dentro de un flujo automatizado.
- Agentes autonomos multi-paso: el modo de razonamiento configurable y el soporte de herramientas permiten construir agentes que planifican, ejecutan acciones y revisan resultados con un presupuesto de tokens controlado.
- Analisis de video para monitorizacion o resumen: con control de fps y numero de fotogramas, el modelo puede resumir o responder preguntas sobre clips de video, util en sectores como seguridad o medios.
- Asistencia tecnica multilingue: cobertura de seis idiomas para soporte en ingles, espanol, frances, aleman, italiano y japones sin cambiar de modelo.
- Despliegue en el borde o en estaciones de trabajo: gracias a la cuantizacion NVFP4 y a los 12B parametros activos, puede ejecutarse en una DGX Spark o una RTX PRO 6000 para tareas de inferencia local con requisitos de memoria reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una grafica de precision (`accuracy_plot.png`) pero no se proporcionan valores numericos de MMLU, HumanEval, GSM8K ni de otras pruebas en el texto disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 75,0 GB en NVFP4; se requiere memoria suficiente para los pesos cuantizados mas las caches de Mamba-2 y KV. El recuento de parametros figura como no verificado, por lo que no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas segun la model card: 1x DGX Spark (GB10), 1x NVIDIA RTX PRO 6000, 1x H200, 2x H100 o 1x GB200.
- Cabe en GPU de consumo: no se indica soporte para GPU de consumo; el despliegue minimo recomendado es una DGX Spark o una RTX PRO 6000.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:nightly-cf5cea2da37d3dfed27d2e0aa3041c3e553c2d57`) con backend Mamba `flashinfer`; la model card menciona tambien ejemplos con SGLang. No se menciona soporte de llama.cpp u Ollama.
- Parametros de servicio destacados: `--max-num-seqs 1`, `--gpu-memory-utilization 0.75`, `--max-num-batched-tokens 8192`, `--block-size 64`, `--video-pruning-rate 0.5`, `--media-io-kwargs '{"video": {"fps": 2, "num_frames": 256}}'`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa con 7 tokens por draft (metodo `dflash`) y el modelo LiLiCorr estan pensados para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4 (esta ficha) | 120B | 12B | 1M | OpenMDW-1.1 | Cuantizado NVFP4, multimodal texto/imagen/video |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | 120B | 12B | 1M | OpenMDW-1.1 | Modelo base sin cuantizar, BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion NVFP4 puede introducir perdida de precision respecto al modelo BF16; la model card indica que el modo de razonamiento `on (medium)` reduce tokens pero puede afectar a la exactitud.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas de error en la informacion disponible.
- Sesgos conocidos: no se detallan en la model card; deben evaluarse antes de un despliegue en produccion.
- Cobertura linguistica limitada a seis idiomas (en, es, fr, de, it, ja); el rendimiento en otros idiomas no esta garantizado.
- La licencia OpenMDW-1.1 permite uso comercial y no comercial segun la model card, pero conviene revisar el texto completo de la licencia para obligaciones concretas.
- El despliegue esta orientado a hardware profesional; no se documenta soporte para GPU de consumo.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face; no se debe inferir el tamano real de pesos ni la VRAM a partir de el.
- La configuracion de vLLM incluida esta pensada especificamente para DGX Spark (GB10) con una sola secuencia concurrente; otros entornos requeriran ajustes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SunStarcz/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Modelo draft LiLiCorr: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-LiLiCorr
- Informe tecnico (PDF): https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Super-and-Lightning-Technical-Report.pdf
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Coleccion de datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
