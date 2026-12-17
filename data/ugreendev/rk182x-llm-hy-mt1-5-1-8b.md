# UGREENDEV/RK182X-LLM-HY-MT1.5-1.8B

## Resumen

UGREENDEV/RK182X-LLM-HY-MT1.5-1.8B es una conversión cuantizada del modelo tencent/HY-MT1.5-1.8B al formato RKNN, orientada a la ejecución en los aceleradores NPU Rockchip RK1820 y RK1828. Lo publica la cuenta UGREENDEV y se distribuye como un paquete de inferencia listo para desplegar sobre chips Rockchip, no como pesos de un transformer estándar ejecutable en GPU convencional.

El repositorio contiene una única configuración, `HY-MT1.5-1.8B-w4a16-8-8192`, cuantizada en w4a16 (pesos de 4 bits, activaciones de 16 bits), con 8 núcleos NPU y una longitud de contexto de 8192 tokens con KVCache en fp16. El modelo base tiene 1.8B parámetros y está especializado en traducción automática y generación de texto conversacional, según los tags del repositorio y el prompt de traducción que la model card indica usar.

Su relevancia práctica es acotada pero clara: permite ejecutar un LLM de 1.8B en hardware Rockchip de bajo consumo con una ventana de 8k tokens, lo que resulta útil para dispositivos embebidos, edge computing y traducción local sin depender de la nube. La licencia del modelo base es la TENCENT HY COMMUNITY LICENSE AGREEMENT, no Apache 2.0, lo que condiciona el uso comercial y la redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 1.8B; la conversión RKNN no detalla la arquitectura interna) |
| Parametros totales | 1.8B (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (8k) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-community (TENCENT HY COMMUNITY LICENSE AGREEMENT) |
| Formato de pesos | RKNN (runtime RKNN v1.1.0); el repo también incluye tags gguf y rknn |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base tencent/HY-MT1.5-1.8B ni los datos de entrenamiento (número de tokens, composición del dataset, si hubo RLHF o DPO). Lo que sí se especifica es el proceso de conversión: el modelo se ha transformado al formato RKNN con el RKNN Toolkit, en una configuración w4a16 con 8 núcleos NPU y KVCache en fp16, para ejecutarse sobre los chips RK1820 y RK1828 con el runtime RKNN v1.1.0.

La model card indica que se debe usar el prompt template de traducción correspondiente y que los ficheros de la configuración seleccionada deben usarse conjuntamente. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Traducción automática: la model card menciona explícitamente el uso de un prompt template de traducción, lo que sugiere especialización en tareas de traducción.
- Ejecución en NPU Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- Contexto de 8192 tokens para conversaciones multi-turno y documentos de longitud media.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Traducción local en dispositivos embebidos: el modelo está pensado para usar un prompt template de traducción y ejecutarse en NPU RK1820/RK1828, por lo que encaja en productos de traducción offline con requisitos de privacidad y sin conexión a la nube.
- Asistentes conversacionales en edge computing: con 8192 tokens de contexto y KVCache fp16, puede mantener conversaciones multi-turno en dispositivos de bajo consumo como routers, cámaras inteligentes o terminales industriales.
- Procesamiento de texto en gateways IoT: integrado en un gateway con chip Rockchip, permite resumir, clasificar o extraer información de textos locales sin enviar datos a servidores externos.
- Automatización de atención al cliente en kioscos o terminales físicos: el modelo puede gestionar diálogos acotados con contexto de 8k tokens en hardware dedicado, reduciendo costes de inferencia en la nube.
- Generación de respuestas en asistentes de voz o dispositivos domésticos: al ejecutarse sobre NPU de bajo consumo, es adecuado para pipelines de texto previos a TTS en dispositivos con restricciones térmicas y energéticas.
- Pruebas de concepto de LLM en hardware Rockchip: sirve como referencia para validar el stack RKNN Runtime v1.1.0 y el flujo de cuantización w4a16 antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo se ejecuta en NPU Rockchip, no en GPU. El repositorio ocupa 1.7 GB en disco.
- GPU recomendadas: no aplica; el formato RKNN está orientado a los chips RK1820 y RK1828.
- Compatibilidad con GPU consumer: no disponible; el modelo no está pensado para ejecutarse en GPU NVIDIA/AMD mediante CUDA/ROCm.
- Opciones de despliegue: RKNN Runtime v1.1.0 con el driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-LLM-HY-MT1.5-1.8B | 1.8B | 8192 | RKNN (w4a16) | tencent-hy-community | Hugging Face, solo para RK1820/RK1828 |
| tencent/HY-MT1.5-1.8B (modelo base) | 1.8B | no disponible | no disponible | tencent-hy-community | Hugging Face |
| Alternativas de 1.8B en formato GGUF para edge | no disponible | no disponible | GGUF | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo es compatible con los chips RK1820 y RK1828; no puede ejecutarse en GPU convencional ni en CPU sin el runtime RKNN.
- Es obligatorio usar el runtime y driver RKNN correspondientes (v1.1.0) y verificar la versión con `rknn-smi -v`; una versión incorrecta puede impedir la ejecución.
- Los ficheros de la configuración seleccionada deben usarse conjuntamente y con el prompt template de traducción adecuado.
- La licencia es la TENCENT HY COMMUNITY LICENSE AGREEMENT, no Apache 2.0; el uso y la redistribución están sujetos a la Sección 5 y al apéndice de la licencia, y al prestar servicios a terceros debe divulgarse el proveedor real del servicio.
- Tencent no está afiliada, patrocina ni respalda esta conversión.
- También aplican los términos de licencia del RKNN Toolkit y del RKNN Runtime.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible (no se han publicado evaluaciones).
- Limitaciones de idioma: no disponibles; los idiomas soportados no están listados.
- La cuantización w4a16 puede degradar la calidad respecto al modelo base en tareas sensibles, aunque no se aportan métricas que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-HY-MT1.5-1.8B
- Modelo base: https://huggingface.co/tencent/HY-MT1.5-1.8B
- Repositorio con documentación de configuración: subdirectorio `HY-MT1.5-1.8B-w4a16-8-8192/README.md` dentro del repo de Hugging Face
- Licencia: fichero `LICENSE` en la raíz del repositorio
- Aviso de atribución: fichero `Notice` en la raíz del repositorio
