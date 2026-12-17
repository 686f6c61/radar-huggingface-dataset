# UGREENDEV/RK1828-LLM-Qwen3-8B

## Resumen

UGREENDEV/RK1828-LLM-Qwen3-8B es una conversión a formato RKNN del modelo Qwen/Qwen3-8B, realizada por UGREENDEV para ejecutarse en el chip NPU RK1828. No se trata de un modelo entrenado desde cero, sino de una cuantización y empaquetado específico para el runtime RKNN v1.1.0, con el objetivo de habilitar inferencia de un LLM de 8.000 millones de parámetros en hardware de borde (edge) con aceleración NPU.

El repositorio ofrece dos configuraciones de cuantización w4a16 (pesos en 4 bits, activaciones en 16 bits) sobre 8 núcleos NPU: una con contexto de 2.560 tokens y KVCache en fp16, y otra con contexto de 6.144 tokens y KVCache en int4. El tamaño total del repositorio es de 5,9 GB, lo que refleja el empaquetado de ambas variantes junto con sus ficheros de configuración y checksums.

Su relevancia radica en que demuestra la viabilidad de desplegar modelos de la familia Qwen3 en NPUs dedicadas de consumo o industriales, un nicho habitualmente dominado por GPUs. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque el runtime RKNN añade sus propios términos de licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-8B; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 8.000 millones (modelo base Qwen3-8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.560 tokens (configuración w4a16-8-2560) o 6.144 tokens (configuración w4a16-8-6144-kv-int4) |
| Tipos de cuantización | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 o int4 según configuración |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 (modelo base); se aplican además los términos del RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0); el repositorio incluye también ficheros de configuración y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es una conversión del Qwen/Qwen3-8B original a formato RKNN, orientada a la ejecución en el chip RK1828 con 8 núcleos NPU. La cuantización aplicada es w4a16, es decir, pesos en 4 bits y activaciones en 16 bits, una combinación habitual para reducir el consumo de memoria y ancho de banda en aceleradores de borde sin degradar excesivamente la precisión.

No se dispone en la información proporcionada de detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni de innovaciones técnicas específicas de la conversión más allá de la propia cuantización y el soporte de KVCache en fp16 o int4. El repositorio incluye dos configuraciones diferenciadas por la longitud de contexto y el tipo de KVCache, lo que permite ajustar el equilibrio entre memoria disponible y ventana de contexto.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generación de código heredados del modelo base Qwen3-8B (capacidades específicas no detalladas en la información proporcionada).
- Soporte de contexto de hasta 6.144 tokens en la configuración con KVCache int4.
- Ejecución en NPU RK1828 mediante RKNN Runtime v1.1.0.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o modos especiales: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en dispositivos de borde con NPU RK1828: el modelo permite ejecutar un LLM de 8.000 millones de parámetros en hardware dedicado sin GPU, útil en equipos industriales, routers inteligentes o dispositivos IoT con acelerador NPU.
- Asistentes conversacionales locales: con 2.560 o 6.144 tokens de contexto, puede gestionar diálogos multi-turno en aplicaciones de atención al usuario embebidas en el dispositivo.
- Procesamiento de texto en entornos con restricciones de privacidad: al ejecutarse localmente en el chip RK1828, los datos no salen del dispositivo, lo que encaja en escenarios sanitarios, financieros o industriales con requisitos de confidencialidad.
- Generación de resúmenes y extracción de información en documentos cortos: la ventana de 6.144 tokens permite procesar informes, correos o fichas técnicas de longitud moderada.
- Automatización de flujos de trabajo en dispositivos empotrados: integración en pipelines que requieren generación de texto o clasificación semántica sin conexión a la nube.
- Prototipado y evaluación de modelos Qwen3 en hardware NPU: el repositorio sirve como referencia para desarrolladores que quieran medir el rendimiento de Qwen3-8B cuantizado en RK1828 antes de desplegar en producción.
- Sistemas de preguntas y respuestas sobre documentación técnica local: con la configuración de 6.144 tokens y KVCache int4 se puede mantener contexto suficiente para consultas sobre manuales o bases de conocimiento reducidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip objetivo: RK1828 (único chip soportado según la model card).
- Núcleos NPU utilizados: 8.
- Runtime: RKNN Runtime v1.1.0, con driver y versión coincidentes; verificar con `rknn-smi -v` antes de ejecutar.
- VRAM/RAM estimada: no disponible en la información proporcionada; el repositorio ocupa 5,9 GB e incluye ambas configuraciones.
- GPU recomendadas: no aplica; el modelo está empaquetado para NPU RK1828, no para GPU.
- Cabe en GPU de consumo: no, al estar en formato RKNN específico para RK1828.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK1828-LLM-Qwen3-8B | 8.000 M | 2.560 o 6.144 tokens | RKNN / NPU RK1828 | Apache 2.0 (+ términos RKNN) | Hugging Face, 293 descargas |
| Qwen/Qwen3-8B (modelo base) | 8.000 M | No disponible en esta ficha | Safetensors / GPU | Apache 2.0 | Hugging Face |
| Otras conversiones RKNN de LLM | No disponible | No disponible | RKNN / NPU RK1828 | Variable | No disponible |

La comparativa se limita al modelo base Qwen3-8B, ya que no se dispone de información sobre otras conversiones RKNN comparables en los datos proporcionados.

## Limitaciones y advertencias

- El modelo solo es compatible con el chip RK1828 y el runtime RKNN v1.1.0; no puede ejecutarse en GPU ni en otros aceleradores sin reconversión.
- Es obligatorio usar el runtime y driver coincidentes y verificar la versión con `rknn-smi -v` antes de ejecutar.
- Los ficheros de una configuración deben usarse conjuntamente; mezclar configuraciones puede provocar errores.
- La cuantización w4a16 puede degradar la precisión respecto al modelo base Qwen3-8B original; no se han publicado métricas de evaluación en la información disponible.
- La ventana de contexto máxima es de 6.144 tokens, inferior a la del modelo base original (no disponible en esta ficha).
- Los idiomas soportados no están documentados en la información proporcionada.
- Riesgo de alucinación inherente a los LLM; no se han publicado evaluaciones específicas para esta conversión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: además de la Apache 2.0 del modelo base, se aplican los términos del RKNN Toolkit y RKNN Runtime, que deben revisarse para uso comercial.
- El repositorio tiene 0 likes y 293 descargas, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK1828-LLM-Qwen3-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Documentación de configuración (inglés): `Qwen3-8B-w4a16-8-2560/README.md` y `Qwen3-8B-w4a16-8-6144-kv-int4/README.md` dentro del repositorio
- Documentación de configuración (chino): `Qwen3-8B-w4a16-8-2560/README_CN.md` y `Qwen3-8B-w4a16-8-6144-kv-int4/README_CN.md` dentro del repositorio
- Licencia: `LICENSE` en la raíz del repositorio
