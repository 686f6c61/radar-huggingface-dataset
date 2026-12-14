# TaterTotterson/Qwen4-35B-A3B-GGUF-Tater-Pick

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) con arquitectura Mixture of Experts (MoE) desarrollado por Qwen (Alibaba). Este repositorio concreto, publicado por el usuario TaterTotterson bajo el nombre "Tater Pick", no es un modelo nuevo sino un empaquetado curado del GGUF de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`) en un unico archivo, pensado para su uso directo en llama.cpp y en la aplicacion Tater. Incluye el proyector de vision, tensores MTP y borradores de decodificacion especulativa (MTP y DFlash 2) listos para descargar.

El modelo combina 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token, lo que lo situa en la categoria de MoE eficiente: calidad cercana a un modelo denso grande con un coste de inferencia mucho menor. La cuantizacion principal es UD-Q4_K_M (Unsloth Dynamic), con un tamano de repositorio de 38,5 GB. La licencia es Apache 2.0, lo que facilita su uso comercial.

Su relevancia actual radica en tres factores: soporte de vision integrado, decodificacion especulativa lista para usar (MTP nativo y DFlash 2) y un empaquetado que simplifica el despliegue local en CPU y GPU mediante llama.cpp, sin necesidad de herramientas adicionales de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal (texto e imagen) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_M (principal); Q8_0 para borradores MTP y DFlash 2; F16 para el proyector de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un transformer con capas Mixture of Experts, en el que solo una fraccion de los expertos se activa por token (aproximadamente 3.000 millones de parametros activos sobre 35.000 millones totales, segun la nomenclatura del modelo). Incorpora un codificador de vision acoplado mediante un proyector multimodal (`mmproj-F16.gguf`), lo que habilita la tarea image-text-to-text. Dispone de una cabeza MTP (Multi-Token Prediction) integrada, utilizada para decodificacion especulativa, y es compatible con el esquema DFlash 2 de RadixArk como metodo alternativo de aceleracion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de este repositorio se limita al empaquetado. La plantilla de chat original se conserva en el GGUF y el comportamiento de razonamiento (etiquetas think) sigue siendo configurable mediante los ajustes habituales de la plantilla.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (image-text-to-text) mediante el proyector de vision incluido.
- Razonamiento con modo de pensamiento configurable (etiquetas think).
- Decodificacion especulativa mediante MTP nativo o borrador MTP independiente.
- Decodificacion especulativa mediante DFlash 2 (borrador Q8_0 incluido).
- Compatibilidad con llama.cpp y servidor compatible con endpoints.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue concreta: no disponible.

## Casos de uso

- Asistente conversacional local con vision: el modelo puede responder preguntas sobre imagenes adjuntas (capturas, diagramas, fotografias) usando el proyector F16, lo que lo hace adecuado para aplicaciones de escritorio que necesitan entender contenido visual sin conexion a la nube.
- Despliegue en estaciones de trabajo sin GPU dedicada: al estar empaquetado en GGUF Q4_K_M y verificado en CPU con el binario oficial de macOS ARM64, permite ejecutar un MoE de 35B en equipos consumer con RAM suficiente.
- Aceleracion de inferencia en produccion local: activando MTP o DFlash 2 se reduce la latencia por token, util para chatbots interactivos donde la velocidad de generacion es critica.
- Procesamiento de documentacion tecnica con imagenes: extraccion de informacion de manuales, graficos o diagramas combinando texto e imagen en un mismo prompt.
- Prototipado rapido en llama.cpp: el paquete de archivo unico simplifica la integracion en pipelines de investigacion que ya usan llama.cpp como backend.
- Servidor de inferencia compatible con endpoints: al etiquetarse como `endpoints_compatible`, puede exponerse mediante el servidor de llama.cpp con `--model-draft` y `--spec-type` para servir peticiones de texto e imagen.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: los borradores MTP y DFlash 2 permiten medir el impacto de cada metodo sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo principal UD-Q4_K_M ocupa parte de los 38,5 GB del repositorio; se necesita al menos esa cantidad de memoria (RAM o VRAM) para cargar el modelo completo, mas el proyector F16 y, opcionalmente, los borradores Q8_0.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, se requieren GPU con 24 GB o mas (RTX 3090, RTX 4090, A100, H100) para carga completa en VRAM, o bien descarga parcial a RAM del sistema.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas si se usa cuantizacion mas agresiva; con Q4_K_M conviene disponer de 32 GB o mas de memoria combinada.
- Opciones de despliegue: llama.cpp (verificado con el binario oficial macOS ARM64 `b12977` de llama.cpp v1.1.1), servidor de llama.cpp con `--model-draft` y `--spec-type draft-mtp` o `draft-dflash`, y la aplicacion Tater (Settings → Models → Hugging Face → Tater Picks).
- Latencia y throughput: no disponibles; dependen del hardware y de si se activa decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este empaquetado) | ~35B totales / ~3B activos | no disponible | Si | Apache 2.0 | GGUF en este repo |
| unsloth/Qwen4-35B-A3B-GGUF | ~35B totales / ~3B activos | no disponible | Si | Apache 2.0 | GGUF en HF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | ~35B totales / ~3B activos | no disponible | no disponible | no disponible | Borrador DFlash 2 en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un reempaquetado, no un modelo entrenado por el autor; los creditos del modelo son de Qwen y de la cuantizacion de Unsloth.
- Requiere una version reciente de llama.cpp con soporte del tokenizador Qwen4; versiones antiguas pueden fallar con un pre-tokenizer `qwen4` desconocido.
- Solo se ha verificado explicitamente la generacion de texto y la comprension de imagenes en CPU con macOS ARM64; el comportamiento en otras plataformas no esta documentado.
- No se deben activar simultaneamente MTP y DFlash 2; hay que elegir un unico metodo de decodificacion especulativa.
- El uso comercial esta permitido por Apache 2.0, pero el borrador DFlash 2 incluye su propia licencia y aviso (`DFLASH_LICENSE` y `DFLASH_NOTICE`) que deben revisarse por separado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; como en cualquier LLM, se recomienda validacion humana en produccion.
- Cobertura de idiomas no declarada; no se garantiza un rendimiento optimo en castellano.
- Longitud de contexto no disponible, lo que impide planificar cargas de trabajo con ventanas largas sin verificacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TaterTotterson/Qwen4-35B-A3B-GGUF-Tater-Pick
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversion GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Carpeta MTP de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad/MTP
- Borrador DFlash 2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Guia de llama.cpp de Unsloth: https://unsloth.ai/docs/models/qwen4#run-qwen4-in-llama-cpp
- Guia de decodificacion especulativa de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Release de llama.cpp v1.1.1: https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1
