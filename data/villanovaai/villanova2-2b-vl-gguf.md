# VillanovaAI/Villanova2-2B-VL-GGUF

## Resumen

Villanova2-2B-VL-GGUF es la versión cuantizada en formato GGUF de Villanova2-2B-VL, un modelo vision-language (image-text-to-text) de 2.411.205.632 parámetros desarrollado por VillanovaAI. Está disenado para tareas de comprensión de documentos y OCR en entornos de borde (edge), con soporte para cinco idiomas europeos: inglés, italiano, alemán, español y francés. La cuantización GGUF permite ejecutar el modelo en hardware de consumo y dispositivos móviles mediante llama.cpp.

El modelo resuelve el problema de llevar capacidades multimodales de comprensión de documentos a dispositivos con recursos limitados, manteniendo un footprint de pesos de 1,45 GB en cuantización Q4_0. Es relevante ahora porque permite inferencia local de modelos vision-language en SoCs móviles como el Snapdragon 8 Elite, con velocidades de generación de hasta 27,4 tokens por segundo en el NPU.

La ficha se centra en la versión GGUF, que incluye el proyector multimodal (mmproj) para el procesamiento de imágenes. El modelo base está bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.411.205.632 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q8_0 (disponibles en el repositorio) |
| Idiomas soportados | en, it, de, es, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con proyector mmproj en F16) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. El modelo es de tipo vision-language (image-text-to-text) y procesa tanto texto como imágenes mediante un proyector multimodal (mmproj-Villanova2-2B-VL-F16.gguf). El repositorio incluye cuantizaciones en Q4_0 y Q8_0, y el formato GGUF está optimizado para inferencia en el borde mediante llama.cpp.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El paper asociado (arXiv:2612.35911) se titula "Villanova2: Building Competitive Open LLMs for Five European Languages" y sugiere que el entrenamiento se orienta a la competitividad en cinco idiomas europeos. No se mencionan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y comprensión de imágenes (image-text-to-text).
- Comprensión de documentos y OCR (extracción de datos de facturas, formularios, etc.).
- Capacidades multilingües en inglés, italiano, alemán, español y francés.
- Procesamiento de imágenes nativo mediante el proyector multimodal incluido en el repositorio.
- Soporte de conversación multi-turno (pipeline "conversational").
- Integración con llama.cpp y servidores compatibles con OpenAI (llama-server).
- No se ha documentado soporte explícito de tool calling, function calling, agentes o modos de razonamiento extendido en la información disponible.

## Casos de uso

- Extracción de datos de facturas y recibos: el modelo puede procesar una imagen de factura y extraer número, fecha y total en formato JSON mediante el proyector multimodal, como se muestra en la documentación oficial con el comando `llama cli --image invoice.png -p "Extract number, date and total from this invoice as JSON."`.
- OCR en dispositivos móviles: con un footprint de 1,45 GB en Q4_0, el modelo puede ejecutarse en smartphones con Snapdragon 8 Elite (12 GB de RAM) para digitalizar documentos sin conexión a la nube.
- Atención al cliente automatizada con entrada de imágenes: el modelo puede gestionar conversaciones multi-turno que incluyan capturas de pantalla o documentos, con generación de hasta 27,4 tokens por segundo en NPU móvil.
- Procesamiento de documentos en el borde para cumplimiento normativo europeo: al soportar cinco idiomas europeos y ejecutarse localmente, permite procesar documentos sensibles sin enviar datos a servidores externos.
- Asistente de accesibilidad visual: descripción de imágenes y documentos en tiempo real en dispositivos de consumo con GPU dedicada o NPU.
- Integración en pipelines de CI/CD para verificación de documentos: mediante llama-server con API compatible con OpenAI, el modelo puede servir como microservicio de extracción de información en entornos de pruebas.
- Digitalización de archivos multilingües: el modelo puede procesar documentos en inglés, italiano, alemán, español y francés en una única instancia desplegada en hardware de consumo.

## Benchmarks y rendimiento

La documentación proporciona mediciones de rendimiento con `llama-bench` (batch 1, prompt de 512 tokens para PP, 128 tokens generados para TG, 3 repeticiones):

### Snapdragon 8 Elite (Hexagon NPU), LPDDR5X a 84,8 GB/s

| Modelo | Cuantizacion | PP t/s | TG t/s |
|---|---|---|---|
| Villanova2-2B | Q4_0 | 913 | 27,4 |
| Villanova2-2B | Q8_0 | 883 | 17,6 |
| Villanova2-15B-A3B | Q4_0 | 378 | 15,3 |

### RTX 4080 SUPER (Vulkan), GDDR6X a 736 GB/s

Las mediciones de la RTX 4080 SUPER corresponden al modelo Villanova2-15B-A3B en Q4_K_M con Flash Attention activado:

| KV prefill | PP t/s | TG t/s |
|---|---|---|
| 0 | 5647 | 147,4 |
| 4096 | 5672 | 146,7 |
| 16384 | 4912 | 126,4 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,45 GB de pesos en Q4_0; el tamaño en Q8_0 es mayor (no especificado en la documentación). El repositorio completo ocupa 16,4 GB, pero cada cuantización individual es mucho menor.
- GPU recomendadas: RTX 4080 SUPER (medido con Vulkan para el modelo 15B-A3B); para el 2B, cualquier GPU con al menos 2-3 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2-4 GB de VRAM (Q4_0 o Q8_0).
- Cabe en dispositivos móviles: sí, en Snapdragon 8 Elite con 12 GB de RAM (Galaxy S25) para la cuantización Q4_0.
- Opciones de despliegue: llama.cpp (llama cli, llama-server), con soporte de API compatible con OpenAI mediante llama-server. No se mencionan vLLM, TGI u Ollama en la documentación.
- Latencia y throughput estimados: 27,4 t/s (TG) en Q4_0 y 17,6 t/s (TG) en Q8_0 sobre Snapdragon 8 Elite; 913 t/s (PP) en Q4_0. Consumo de 0,60 J/token en el modelo 15B sobre NPU (dato del 15B, no del 2B).
- El proyector multimodal se descarga automáticamente con `-hf` o debe pasarse explícitamente con `--mmproj mmproj-Villanova2-2B-VL-F16.gguf` en uso local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento TG (Q4_0, NPU móvil) |
|---|---|---|---|---|---|---|
| Villanova2-2B-VL-GGUF | 2,41 B | no disponible | en, it, de, es, fr | apache-2.0 | GGUF | 27,4 t/s |
| Villanova2-15B-A3B (mismo autor) | 15 B (A3B, MoE) | no disponible | no disponible | no disponible | GGUF | 15,3 t/s |
| Otros modelos VL de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada. La única comparación disponible es con el modelo Villanova2-15B-A3B del mismo autor, que es un MoE de 15B parámetros con 3B activos y mayor footprint (8,85 GB en Q4_0).

## Limitaciones y advertencias

- No se han documentado sesgos conocidos en la información disponible.
- Riesgo de alucinación: no evaluado en la documentación; como todo modelo generativo, puede producir extracciones incorrectas en OCR y comprensión de documentos.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide evaluar su idoneidad para documentos extensos o conversaciones largas.
- Limitaciones de idioma: solo se soportan cinco idiomas europeos (en, it, de, es, fr); no hay soporte documentado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales.
- Caveat para producción: el rendimiento medido es con batch 1 (una conversación a la vez), el caso típico de GGUF; para cargas concurrentes se necesitaría evaluar otras opciones de despliegue.
- El modelo es una cuantización; la precisión puede degradarse respecto al modelo base en tareas sensibles a la cuantización (especialmente Q4_0).
- No se ha documentado soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran esas capacidades.
- El repositorio completo ocupa 16,4 GB; hay que seleccionar la cuantización adecuada para el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/VillanovaAI/Villanova2-2B-VL-GGUF
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-2B-VL
- Paper (arXiv): https://arxiv.org/abs/2612.35911
- llama.cpp (repositorio): https://github.com/ggerganov/llama.cpp
