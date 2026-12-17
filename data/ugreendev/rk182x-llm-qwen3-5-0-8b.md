# UGREENDEV/RK182X-LLM-Qwen3.5-0.8B

## Resumen

UGREENDEV/RK182X-LLM-Qwen3.5-0.8B es una conversión al formato RKNN del modelo Qwen3.5-0.8B, orientada a su ejecución en el chip NPU RK1828 de Rockchip. El repositorio no contiene pesos en safetensors ni GGUF listos para inferencia en GPU, sino artefactos RKNN cuantizados en w4a16 (pesos de 4 bits, activaciones de 16 bits) junto con manifiestos de configuración, checksums SHA-256 y documentación de despliegue.

El interés de esta ficha está en que documenta una alternativa de inferencia local en hardware embebido: el modelo base Qwen3.5-0.8B se ejecuta sobre 8 núcleos NPU del RK1828 con dos configuraciones publicadas que difieren en longitud de contexto y tipo de KVCache (int4 para 152.064 tokens y fp16 para 76.288 tokens). Es, por tanto, un paquete de despliegue para edge, no un checkpoint generalista.

La licencia declarada es Apache-2.0, heredada del modelo base, pero el uso efectivo está condicionado por los términos del RKNN Toolkit y del RKNN Runtime, que también aplican según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-0.8B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 0.8B (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 152.064 tokens (148,5k) en la configuracion con KVCache int4; 76.288 tokens (74,5k) en la configuracion con KVCache fp16 |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache int4 o fp16 segun configuracion |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (modelo base); aplican ademas los terminos de licencia de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0); el repositorio incluye tambien tags gguf en Hugging Face, pero los artefactos documentados son RKNN |

## Arquitectura y entrenamiento

El repositorio es una conversión cuantizada del modelo Qwen3.5-0.8B al formato RKNN, no un entrenamiento nuevo. La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento: no hay datos sobre número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

La innovación técnica relevante aquí es el pipeline de cuantización y despliegue: pesos en w4a16 distribuidos sobre 8 núcleos NPU del RK1828, con dos variantes de KVCache. La variante `Qwen3.5-0.8B-w4a16-8-152064-kv-int4` emplea KVCache en int4 para alcanzar 152.064 tokens de contexto, mientras que `Qwen3.5-0.8B-w4a16-8-76288` usa KVCache fp16 y se queda en 76.288 tokens. El repositorio incluye `config.json` con el manifiesto de ficheros y `SHA256SUMS` para verificación de integridad antes del despliegue.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecución en NPU RK1828 mediante RKNN Runtime v1.1.0.
- Contexto largo: hasta 152.064 tokens con KVCache int4, o 76.288 tokens con KVCache fp16.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo embebido: el modelo puede atender diálogos multi-turno en un RK1828 sin GPU, aprovechando la ventana de 76.288 o 152.064 tokens según la configuración elegida.
- Procesamiento de documentos largos en edge: con la variante KVCache int4 y 152.064 tokens de contexto, es viable resumir o extraer información de documentos extensos localmente, sin enviar datos a la nube.
- Automatización industrial con NPU: integración en equipos con RK1828 para tareas de generación de texto o clasificación textual en línea de producción, donde no hay GPU disponible.
- Prototipado de aplicaciones de IA en hardware Rockchip: el paquete RKNN permite validar flujos de inferencia antes de portar a modelos mayores o a otras plataformas.
- Verificación de integridad en despliegue: el repositorio incluye `SHA256SUMS` y `config.json`, lo que facilita pipelines de despliegue reproducibles en flotas de dispositivos.
- Evaluación comparativa de cuantización w4a16: sirve para medir el impacto de KVCache int4 frente a fp16 en calidad y consumo de memoria sobre el mismo chip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip objetivo: RK1828 (NPU Rockchip), con 8 núcleos NPU según la configuración publicada.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; la model card indica comprobar la versión en dispositivo con `rknn-smi -v` antes de ejecutar.
- VRAM estimada: no disponible; el despliegue es sobre NPU, no sobre GPU.
- GPU recomendadas: no aplica; el formato RKNN no está pensado para ejecución en A100, H100 ni RTX 4090.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; no se documentan vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 1,1 GB, incluyendo ambas configuraciones y documentación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-LLM-Qwen3.5-0.8B | 0.8B | 152.064 (KVCache int4) / 76.288 (fp16) | RKNN | Apache-2.0 (+ licencias RKNN) | Conversion para NPU RK1828 |
| Qwen/Qwen3.5-0.8B | 0.8B | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Modelo base original |
| Alternativas de 0.8B en GGUF | No disponible | No disponible | GGUF | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está soportado en el chip RK1828; no es ejecutable en GPU convencional con estos artefactos.
- Requiere RKNN Runtime y driver coincidentes con la versión v1.1.0; una versión distinta puede impedir la carga.
- Los ficheros de una configuración deben usarse conjuntamente; mezclar configuraciones no está soportado según la model card.
- La licencia Apache-2.0 del modelo base no exime del cumplimiento de los términos del RKNN Toolkit y del RKNN Runtime.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base en la documentación proporcionada.
- El modelo base tiene 0.8B parámetros, por lo que su capacidad de razonamiento y generación de código es limitada en comparación con modelos de mayor tamaño.
- El repositorio incluye el tag `gguf`, pero la documentación solo describe artefactos RKNN; no se confirma la disponibilidad de pesos GGUF utilizables.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Documentación de configuración incluida en el repositorio: `Qwen3.5-0.8B-w4a16-8-152064-kv-int4/README.md` y `Qwen3.5-0.8B-w4a16-8-76288/README.md`
