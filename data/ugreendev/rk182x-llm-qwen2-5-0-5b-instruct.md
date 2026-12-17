# UGREENDEV/RK182X-LLM-Qwen2.5-0.5B-Instruct

## Resumen

RK182X-LLM-Qwen2.5-0.5B-Instruct es una conversión a formato RKNN del modelo Qwen/Qwen2.5-0.5B-Instruct, publicada por UGREENDEV para su ejecución en los aceleradores NPU Rockchip RK1820 y RK1828. Se trata de un modelo de lenguaje de 0,5 mil millones de parámetros, cuantizado en w4a16 (pesos de 4 bits y activaciones de 16 bits) y optimizado para inferencia sobre NPU de bajo consumo, no para GPU de propósito general.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: permite ejecutar Qwen2.5-0.5B-Instruct en hardware embebido con NPU Rockchip, con una ventana de contexto declarada de 36.352 tokens y KVCache en fp16, usando 8 núcleos NPU. El repositorio ocupa 0,6 GB e incluye los ficheros de configuración, sumas SHA-256 y avisos de licencia.

Al estar construido sobre Qwen2.5-0.5B-Instruct (licencia Apache 2.0), hereda las capacidades conversacionales del modelo base, pero queda restringido al runtime RKNN v1.1.0 y a los chips mencionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-0.5B-Instruct); formato de despliegue RKNN |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 36.352 tokens (35,5k) segun la configuracion w4a16-8-36352 |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (modelo base) y terminos de licencia de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0); tags del repo: gguf, rknn |

## Arquitectura y entrenamiento

El artefacto es una conversión y cuantización del modelo Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros entrenado por Alibaba Qwen. La conversión se realiza con RKNN Toolkit para el runtime RKNN v1.1.0, dirigida a los chips RK1820 y RK1828, con 8 núcleos NPU y cuantización w4a16. La configuración publicada es `Qwen2.5-0.5B-Instruct-w4a16-8-36352`, que fija una longitud de contexto de 36.352 tokens y KVCache en fp16.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo base empleó RLHF o DPO; esos datos corresponden a la documentación de Qwen2.5-0.5B-Instruct y no aparecen en la model card de esta conversión. La innovación técnica de esta ficha es exclusivamente de despliegue: empaquetado RKNN, cuantización w4a16 y verificación de integridad mediante SHA-256.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico, código y matemáticas elementales, limitados por el tamaño de 0,5B parámetros.
- Soporte de etiquetas think y modo conversacional según el pipeline `text-generation` y el tag `conversational`.
- Ejecución en NPU Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- Contexto largo declarado de 36.352 tokens con KVCache fp16.
- Tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada para esta conversión.

## Casos de uso

- Asistente conversacional en dispositivo embebido: el modelo puede gestionar diálogos multi-turno en hardware con NPU RK1820/RK1828 gracias a la ventana de 36.352 tokens y KVCache fp16, sin depender de la nube.
- Generación de texto en electrónica de consumo: integración en dispositivos UGREEN con NPU Rockchip para respuestas locales de baja latencia.
- Clasificación y resumen de textos cortos en el borde: uso del modelo cuantizado w4a16 para tareas de extracción de información en dispositivos con recursos limitados.
- Automatización de atención al cliente en local: conversaciones multi-turno con contexto largo en entornos sin conectividad.
- Prototipado de asistentes de voz o texto en hardware Rockchip: validación de pipelines RKNN antes de pasar a modelos mayores.
- Evaluación de despliegue RKNN: referencia para medir rendimiento y latencia de LLMs cuantizados en NPU RK182X.
- Generación asistida de código o texto en herramientas de borde: uso puntual con las limitaciones propias de un modelo de 0,5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,6 GB; la inferencia se ejecuta en NPU RK1820 o RK1828, no en GPU.
- GPU recomendadas: no aplica; el artefacto está destinado a NPU Rockchip RK1820 y RK1828.
- Compatibilidad con GPU de consumo: no disponible; el formato RKNN no está pensado para GPUs NVIDIA/AMD.
- Opciones de despliegue: RKNN Runtime v1.1.0 con driver y runtime coincidentes; verificar versión con `rknn-smi -v` antes de ejecutar. No se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito de integridad: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración antes del despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-LLM-Qwen2.5-0.5B-Instruct (esta ficha) | 0,5B | 36.352 tokens | RKNN (w4a16) | Apache 2.0 + términos RKNN | Hugging Face, 184 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (según documentación del modelo base) | safetensors | Apache 2.0 | Hugging Face |
| Modelos GGUF de Qwen2.5-0.5B-Instruct | 0,5B | Variable según cuantización | GGUF | Apache 2.0 | Hugging Face / llama.cpp |

La comparativa se limita al modelo base y a conversiones GGUF; no se dispone de datos de benchmarks para comparar rendimiento entre ellas.

## Limitaciones y advertencias

- Restricción de hardware: solo funciona en chips RK1820 y RK1828 con RKNN Runtime v1.1.0; no es portable a GPU ni a otros aceleradores.
- Requiere runtime y driver coincidentes; comprobar la versión con `rknn-smi -v` antes de ejecutar.
- Los ficheros de la configuración seleccionada deben usarse conjuntamente; mezclar versiones puede provocar fallos.
- Tamaño de 0,5B parámetros: capacidad limitada de razonamiento, código y matemáticas; riesgo elevado de alucinación en tareas complejas.
- Idiomas soportados: no disponibles en la información proporcionada; verificar antes de usar en producción multilingüe.
- Licencia: Apache 2.0 del modelo base, pero se aplican además los términos de licencia de RKNN Toolkit y RKNN Runtime; revisar `Notice` y `LICENSE` antes de uso comercial.
- Verificar integridad con SHA-256 antes del despliegue; el repositorio incluye `SHA256SUMS`.
- No se han publicado benchmarks ni métricas de latencia/throughput en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-Qwen2.5-0.5B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Documentación de configuración (inglés): `Qwen2.5-0.5B-Instruct-w4a16-8-36352/README.md` dentro del repositorio
- Documentación de configuración (chino): `Qwen2.5-0.5B-Instruct-w4a16-8-36352/README_CN.md` dentro del repositorio
- Licencia y avisos: `LICENSE` y `Notice` en la raíz del repositorio
