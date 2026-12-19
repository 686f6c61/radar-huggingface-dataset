# yjh5246/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo LFM3-1.7B de Liquid AI, disenada para inferencia local en CPU y GPU mediante llama.cpp y sus derivados (LM Studio, Ollama, Llama.app). El modelo base es un transformer de 1.700 millones de parametros orientado a generacion de texto conversacional y razonamiento, con soporte para 16 idiomas.

Esta ficha corresponde al repositorio publicado por el usuario yjh5246, que replica la conversion GGUF oficial del modelo base. El repositorio incluye multiples niveles de cuantizacion K-quants, ademas de una variante NVFP4 convertida desde el checkpoint cuantizado con NVIDIA Model Optimizer, pensada para GPUs Blackwell (RTX 50 series, DGX Spark) donde las capas NVFP4 se ejecutan sobre tensor cores FP4.

Su relevancia radica en que permite ejecutar un modelo de 1.7B con soporte multilingue amplio y requisitos de hardware muy modestos, lo que lo hace adecuado para despliegues en el borde, entornos sin GPU dedicada o aplicaciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, Liquid AI); detalles concretos no disponibles |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF K-quants (Q4_K_M, entre otros) y NVFP4 (checkpoint separado con pesos feed-forward en NVFP4 y resto en Q8_0) |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (tambien safetensors en el modelo base LiquidAI/LFM3-1.7B) |

## Arquitectura y entrenamiento

La informacion disponible indica que LFM3-1.7B pertenece a la familia LFM3 de Liquid AI, un transformer de 1.7B de parametros. No se han publicado en esta ficha detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card remite a la model card original de LiquidAI/LFM3-1.7B para los detalles de arquitectura y uso.

La innovacion tecnica destacable de este repositorio concreto es la variante NVFP4: un GGUF convertido desde LiquidAI/LFM3-1.7B-NVFP4 (cuantizado con NVIDIA Model Optimizer), donde los pesos feed-forward conservan la cuantizacion NVFP4 y el resto de pesos estan en Q8_0. En GPUs Blackwell, las capas NVFP4 se ejecutan sobre tensor cores FP4, lo que reduce el uso de memoria y acelera la inferencia.

## Capacidades

- Generacion de texto conversacional en 16 idiomas (ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco).
- Razonamiento y matematicas: la model card recomienda parametros de muestreo especificos para matematicas y ciencia (temperature 1.0, top_p 0.95, top_k 20).
- Inferencia local en CPU y GPU mediante llama.cpp, LM Studio, Ollama y Llama.app.
- Ejecucion con cuantizacion NVFP4 en GPUs NVIDIA Blackwell.
- No se menciona soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local en escritorio: con 1.7B de parametros y cuantizacion Q4_K_M, el modelo puede ejecutarse en un portatil sin GPU dedicada mediante Ollama o LM Studio, gestionando conversaciones multi-turno en cualquiera de los 16 idiomas soportados.
- Chatbot multilingue para atencion al cliente en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, y el soporte de 16 idiomas permite atender usuarios en espanol, frances, aleman, arabe o hindi sin modelos adicionales.
- Generacion de texto en aplicaciones de escritorio integradas: Llama.app y LM Studio permiten integrar el modelo en flujos de trabajo de macOS y Windows sin infraestructura cloud.
- Prototipado rapido de aplicaciones de IA generativa: el bajo coste de inferencia y la facilidad de despliegue con llama-cli permiten validar ideas antes de escalar a modelos mayores.
- Procesamiento de texto en dispositivos con recursos limitados (edge computing): la variante NVFP4 en GPUs Blackwell (RTX 50 series, DGX Spark) permite ejecutar el modelo con tensor cores FP4 en equipos compactos.
- Tareas de matematicas y ciencia en local: con los parametros de muestreo recomendados (temperature 1.0, top_p 0.95, top_k 20), el modelo puede resolver problemas basicos sin conexion a internet.
- Traduccion y generacion de contenido multilingue en pipelines offline: el soporte de 16 idiomas permite usarlo como componente de traduccion o generacion en herramientas internas sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 14.9 GB en total, pero ese tamano corresponde al conjunto de todos los archivos de cuantizacion, no a un unico archivo. Para un modelo de 1.7B en Q4_K_M, la estimacion habitual rondaria 1-2 GB de memoria, aunque este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: NVIDIA Blackwell (RTX 50 series, DGX Spark) para la variante NVFP4, donde las capas NVFP4 se ejecutan en tensor cores FP4. Para el resto de cuantizaciones GGUF, cualquier GPU compatible con llama.cpp.
- Cabe en GPU consumer: si, previsiblemente en GPUs consumer con al menos 2-4 GB de VRAM para cuantizaciones bajas, aunque no se dispone de datos confirmados.
- Opciones de despliegue: llama.cpp (b11960 / v0.8.0 o superior), LM Studio (motor llama.cpp 2.65.1 o superior), Ollama (v0.40.12 o superior), Llama.app (v0.8.0 o superior).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-GGUF (este) | 1.7B | No disponible | lfm1.0 | GGUF en Hugging Face |
| LFM3-1.7B (base) | 1.7B | No disponible | lfm1.0 | Safetensors en Hugging Face |
| LFM3-1.7B-NVFP4 | 1.7B | No disponible | lfm1.0 | Checkpoint NVFP4 en Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para este modelo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; aunque se soportan 16 idiomas, no se especifica el nivel de calidad por idioma.
- Restricciones de licencia: la licencia lfm1.0 (etiquetada como "other") puede imponer condiciones para uso comercial; es necesario consultar el archivo LICENSE del repositorio antes de usarlo en produccion.
- Caveat importante: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado. El tamano del repo (14.9 GB) incluye todos los archivos de cuantizacion, no un unico modelo.
- La variante NVFP4 requiere GPUs NVIDIA Blackwell para aprovechar los tensor cores FP4; en otras GPUs, las capas NVFP4 no se ejecutan de forma optimizada.
- Es necesario usar versiones recientes de llama.cpp (b11960 / v0.8.0 o superior) para que el modelo funcione correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yjh5246/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base NVFP4: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
- Repositorio GGUF oficial: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm3
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Guia de llama.cpp: https://docs.liquid.ai/deployment/on-device/llama-cpp
- API: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- Llama.app: https://llama.app
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
