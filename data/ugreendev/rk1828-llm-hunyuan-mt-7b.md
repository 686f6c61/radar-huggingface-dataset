# UGREENDEV/RK1828-LLM-Hunyuan-MT-7B

## Resumen

UGREENDEV/RK1828-LLM-Hunyuan-MT-7B es una conversión a formato RKNN del modelo Tencent-Hunyuan/Hunyuan-MT-7B, orientada específicamente a la ejecución en el chip NPU RK1828. Lo publica el usuario UGREENDEV en Hugging Face y su propósito es permitir la inferencia local de un LLM de 7.000 millones de parámetros sobre hardware embedded con aceleración NPU, en lugar de sobre GPU de servidor.

La conversión emplea cuantización w4a16 (pesos en 4 bits, activaciones en 16 bits) y una caché KV en fp16, con una longitud de contexto configurada de 3584 tokens y 8 núcleos NPU. El repositorio ocupa 5,6 GB e incluye el directorio de configuración `Hunyuan-MT-7B-w4a16-8-3584`, ficheros de checksum SHA-256 y la licencia del modelo original.

Su relevancia radica en que demuestra la viabilidad de desplegar modelos de la familia Hunyuan (orientados a traducción automática y generación de texto) en dispositivos con NPU RK1828 mediante el runtime RKNN v1.1.0, un escenario poco cubierto por las herramientas habituales de despliegue (vLLM, llama.cpp) que asumen GPU o CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Hunyuan-MT-7B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 7B (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 3584 tokens (configuración w4a16-8-3584) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 |
| Idiomas soportados | No disponible |
| Licencia | Other (Tencent Hunyuan Community License Agreement para el modelo base) |
| Formato de pesos | RKNN (runtime v1.1.0); el repositorio se etiqueta también como gguf |

## Arquitectura y entrenamiento

El modelo es una conversión del modelo base Tencent-Hunyuan/Hunyuan-MT-7B a formato RKNN, pensada para ejecutarse en el NPU del chip RK1828 con el runtime RKNN v1.1.0. La configuración disponible es `Hunyuan-MT-7B-w4a16-8-3584`, que combina cuantización de pesos a 4 bits con activaciones en 16 bits, utiliza 8 núcleos NPU y fija una ventana de contexto de 3584 tokens con caché KV en fp16. No se proporcionan detalles sobre la arquitectura interna del transformer base, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable de esta publicación no está en el entrenamiento, sino en el proceso de conversión y empaquetado: el repositorio incluye manifiestos de configuración (`config.json`), sumas de verificación SHA-256 (`SHA256SUMS`) y documentación en inglés y chino para cada configuración, lo que facilita la verificación de integridad y el despliegue reproducible en el dispositivo. La model card advierte de que deben usarse conjuntamente los ficheros del directorio de configuración seleccionado y la versión de runtime y driver correspondiente, comprobable con `rknn-smi -v`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Traducción automática y tareas multilingües heredadas del modelo base Hunyuan-MT-7B (la model card no detalla la lista de idiomas).
- Ejecución en NPU RK1828 mediante el runtime RKNN v1.1.0, sin necesidad de GPU.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el repositorio).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción automática en dispositivo: el modelo base Hunyuan-MT está orientado a traducción; con 3584 tokens de contexto puede traducir documentos y conversaciones de longitud media directamente en hardware RK1828 sin conexión a la nube.
- Asistentes conversacionales embebidos: integrado en dispositivos con NPU RK1828 (por ejemplo, equipos de borde o electrodomésticos inteligentes) para mantener diálogos multi-turno con la ventana de 3,5k tokens.
- Procesamiento de texto en el borde sin conectividad: al ejecutarse sobre NPU local, permite generar y traducir texto en entornos aislados o con requisitos de privacidad, sin enviar datos a servidores externos.
- Prototipado de pipelines de inferencia RKNN: el repositorio sirve como referencia reproducible (con checksums y configuración explícita) para validar despliegues de LLM de 7B en RK1828 antes de pasar a producción.
- Generación de resúmenes y contenido en aplicaciones de borde: con cuantización w4a16 el modelo cabe en 5,6 GB de repositorio, adecuado para dispositivos con memoria limitada que necesitan resumir o redactar texto localmente.
- Evaluación comparativa de cuantización: la configuración w4a16-8-3584 permite medir el impacto de la cuantización a 4 bits en calidad y latencia sobre NPU, como paso previo a elegir configuraciones para otros modelos de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chip NPU RK1828, con 8 núcleos NPU en la configuración `Hunyuan-MT-7B-w4a16-8-3584`.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v`.
- Memoria: el repositorio ocupa 5,6 GB; la cuantización w4a16 reduce el peso de los parámetros respecto a fp16, y la KVCache se almacena en fp16 para 3584 tokens.
- VRAM/GPU: no aplica; el modelo está convertido para NPU RK1828, no para GPU (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: runtime RKNN en el dispositivo RK1828; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK1828-LLM-Hunyuan-MT-7B | 7B | 3584 tokens | RKNN, NPU RK1828 (w4a16) | Other (Tencent Hunyuan Community License) | Hugging Face |
| Tencent-Hunyuan/Hunyuan-MT-7B (modelo base) | 7B | No disponible | Pesos originales del modelo base | Tencent Hunyuan Community License | ModelScope |
| Otros LLM de 7B en formato GGUF (familia Llama/Mistral/Qwen) | 7B | Variable según configuración | GGUF, CPU/GPU | Variable | Hugging Face |

La comparativa directa con alternativas de la misma categoría (LLM de 7B para NPU RK1828) no está disponible en la información proporcionada; el único punto de referencia claro es el modelo base Hunyuan-MT-7B del que deriva esta conversión.

## Limitaciones y advertencias

- Restricción de hardware: solo funciona en el chip RK1828; no es portable a GPU ni a otras NPU sin reconversión.
- Dependencia de versiones: requiere el RKNN Runtime v1.1.0 y el driver correspondiente; una versión distinta puede impedir la ejecución.
- Licencia: el modelo base se distribuye bajo la Tencent Hunyuan Community License Agreement, con requisitos de atribución recogidos en `Notice`; el uso comercial está sujeto a los términos de dicha licencia y de las licencias del RKNN Toolkit y RKNN Runtime.
- Contexto limitado: 3584 tokens, inferior a los 8k-128k habituales en modelos de 7B actuales, lo que restringe tareas con documentos largos.
- Idiomas: la model card no detalla la lista de idiomas soportados.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; deben asumirse los del modelo base.
- Integridad: es necesario verificar los ficheros con `sha256sum -c SHA256SUMS` antes del despliegue y usar conjuntamente todos los ficheros del directorio de configuración.
- Madurez: el repositorio tiene 247 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados que avalen la calidad tras la cuantización w4a16.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK1828-LLM-Hunyuan-MT-7B
- Modelo base en ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hunyuan-MT-7B
