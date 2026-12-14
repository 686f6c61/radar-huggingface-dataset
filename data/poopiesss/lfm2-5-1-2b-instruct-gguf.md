# Poopiesss/LFM2.5-1.2B-Instruct-GGUF

## Resumen

LFM2.5-1.2B-Instruct-GGUF es un reempaquetado en formato GGUF del modelo LFM2.5-1.2B-Instruct de Liquid AI, una familia de modelos híbridos disenada especificamente para despliegue en dispositivo (edge). El modelo base emplea la arquitectura LFM2 de Liquid AI y combina preentrenamiento extendido con aprendizaje por refuerzo, con 1.200 millones de parametros y soporte para ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol).

Este repositorio concreto, publicado por el usuario Poopiesss, ofrece los pesos en formato GGUF listos para usar con llama.cpp, lo que facilita la inferencia en CPU y GPU de consumo. La relevancia actual radica en que los modelos de la familia LFM2.5 estan pensados para entornos con recursos limitados, y la disponibilidad de cuantizaciones GGUF (incluida una variante QAD Q4_0) permite ejecutar el modelo en portatiles, moviles y sistemas embebidos sin infraestructura de servidor.

El repositorio incluye tanto los archivos GGUF como los pesos fuente en safetensors de la variante QAD (Quantization-Aware Distillation), destinados a fine-tuning y experimentacion. La licencia es lfm1.0, una licencia propia de Liquid AI con condiciones especificas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 hibrida (familia LFM2.5 de Liquid AI) |
| Parametros totales | 1.200 millones (1.2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_0 (post-training y QAD Q4_0); pesos fuente FP32 en safetensors |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

LFM2.5 se presenta como una familia de modelos hibridos de Liquid AI disenada para despliegue on-device. Segun la model card, la arquitectura se construye sobre LFM2 con preentrenamiento extendido y aprendizaje por refuerzo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los metodos especificos de alineacion (RLHF/DPO).

Una innovacion destacable es la disponibilidad de una variante QAD (Quantization-Aware Distillation): un checkpoint entrenado con destilacion consciente de cuantizacion que se distribuye como GGUF Q4_0, distinto de la cuantizacion Q4_0 realizada a posteriori. La model card advierte que los resultados publicados de QAD aplican al GGUF Q4_0 y que la inferencia directa en FP32/BF16 u otros formatos de cuantizacion puede comportarse de forma diferente. Los pesos fuente FP32 de QAD se incluyen en la carpeta `qad/` para fine-tuning y experimentacion.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Razonamiento y respuesta a preguntas en ocho idiomas (en, ar, zh, fr, de, ja, ko, es).
- Ejecucion en dispositivo mediante llama.cpp con plantilla de chat integrada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de fine-tuning a partir de los pesos fuente QAD en safetensors.
- Modo conversacion en llama.cpp mediante la opcion `--conversation`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo puede ejecutarse localmente con llama.cpp en portatiles o dispositivos edge para gestionar conversaciones de chat sin conexion a la nube, gracias a su tamano de 1.2B parametros y su formato GGUF Q4_0.
- Atencion al cliente en entornos con recursos limitados: su soporte multilingue en ocho idiomas permite desplegar respuestas automatizadas en varios mercados desde una unica instancia local.
- Prototipado rapido de aplicaciones de texto: los pesos GGUF permiten levantar un endpoint de generacion de texto en minutos con llama.cpp, util para validar ideas antes de escalar a modelos mayores.
- Fine-tuning especializado: los pesos fuente QAD en safetensors (carpeta `qad/`) permiten adaptar el modelo a dominios concretos y reexportar a GGUF para despliegue.
- Educacion e investigacion: el modelo sirve como banco de pruebas para estudiar tecnicas de cuantizacion (comparando Q4_0 post-training frente a QAD Q4_0) en entornos academicos.
- Aplicaciones embebidas y moviles: su diseno on-device lo hace adecuado para integrarse en sistemas con memoria y computo restringidos donde no es viable un modelo de mayor tamano.
- Generacion de texto multilingue offline: traduccion y redaccion basica en los ocho idiomas soportados sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.2B parametros en GGUF Q4_0 el peso de los archivos es reducido, pero la informacion proporcionada no incluye cifras de VRAM.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: el formato GGUF y el tamano de 1.2B parametros estan orientados a hardware de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (documentado en la model card), y por compatibilidad de formato GGUF, potencialmente Ollama y otros runners de GGUF; no se documentan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. El modelo base es LiquidAI/LFM2.5-1.2B-Instruct, del que este repositorio es una conversion a GGUF.

## Limitaciones y advertencias

- Licencia lfm1.0 (other): es una licencia propia de Liquid AI con condiciones especificas; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Los resultados publicados de QAD aplican exclusivamente al GGUF Q4_0; otros formatos de cuantizacion o la inferencia en FP32/BF16 pueden comportarse de forma distinta.
- El repositorio es una conversion de terceros (autor Poopiesss), no el repositorio oficial de Liquid AI; conviene verificar la fidelidad de la conversion frente al modelo base.
- No se documentan longitud de contexto, datos de entrenamiento ni benchmarks, lo que limita la evaluacion rigurosa.
- Riesgo de alucinacion inherente a modelos de 1.2B parametros; no se han publicado evaluaciones de fiabilidad.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face.
- El tamano del repositorio (14.5 GB) incluye multiples archivos GGUF y pesos fuente FP32, no solo una unica cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Poopiesss/LFM2.5-1.2B-Instruct-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Repositorio GGUF oficial de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF
- Playground de Liquid AI: https://playground.liquid.ai/
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- LEAP: https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Contacto comercial de Liquid AI: https://www.liquid.ai/contact
