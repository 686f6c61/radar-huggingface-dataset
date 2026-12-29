# szybkie-ai/SkrootLM-4B-GGUF

## Resumen

SkrootLM-4B-GGUF es la version cuantizada en formato GGUF de SkrootLM-4B, un ajuste fino experimental de Qwen3.5-4B desarrollado por szybkie-ai. El modelo esta disenado para razonar en una notacion compacta antes de emitir la respuesta final, un enfoque de "thinking mode" orientado a reducir el coste en tokens del razonamiento intermedio. Se distribuye en dos cuantizaciones (Q4_K_M y Q8_0) pensadas para llama.cpp y aplicaciones construidas sobre el.

Con 4.326.350.848 parametros, el modelo esta orientado a inferencia local y despliegues con recursos moderados. La model card indica que requiere thinking activado y recomienda temperatura 1.0, top-p 0.95, top-k 20 y presencia 1.5. Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) para experimentar con razonamiento compacto en entornos sin GPU de gran capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-4B; detalles de la arquitectura base no disponibles) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en el comando de llama-server de la model card) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en formato original: szybkie-ai/SkrootLM-4B) |

## Arquitectura y entrenamiento

SkrootLM-4B es un ajuste fino experimental de Qwen3.5-4B. La model card describe un comportamiento de razonamiento en "notacion compacta" antes de responder, aunque no especifica la arquitectura interna (si es transformer denso, hibrida o MoE) ni detalles del proceso de entrenamiento. No se indican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o SFT.

El unico detalle tecnico explicito es el modo de inferencia recomendado: thinking activado, temperatura 1.0, top-p 0.95, top-k 20 y presencia 1.5. El modelo base Qwen3.5-4B no aparece en la informacion disponible con specs detalladas, y la model card no documenta innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en modo conversacional (etiqueta `conversational` en los metadatos del Hub).
- Razonamiento en notacion compacta con thinking activado antes de la respuesta.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Uso con llama.cpp y aplicaciones construidas sobre el, con soporte de plantilla de chat via `--jinja`.
- Texto unicamente; no se declaran capacidades de vision, audio ni multimodalidad.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no indicados).

## Casos de uso

- Experimentacion con modos de razonamiento compacto: el modelo permite comparar su notacion de pensamiento frente al modelo base Qwen3.5-4B, tal como ofrece la demo web de szybkie.ai.
- Inferencia local en portatiles o equipos con GPU de gama media: la cuantizacion Q4_K_M (2,8 GB) cabe en GPUs consumer con 8 GB de VRAM y permite ejecutar llama.cpp sin infraestructura cloud.
- Prototipos de asistentes conversacionales en llama.cpp: con la plantilla de chat activada (`--jinja`) y contexto de hasta 32.768 tokens, sirve para validar pipelines conversacionales antes de escalar a modelos mayores.
- Evaluacion de ajustes finos sobre Qwen3.5: al estar en GGUF con licencia Apache 2.0, es adecuado para pruebas de calidad en entornos de investigacion sin restricciones de licencia.
- Despliegue en entornos con presupuesto de tokens ajustado: el razonamiento compacto reduce el numero de tokens intermedios generados antes de la respuesta, lo que puede abaratar inferencia en produccion ligera.
- Base para benchmarking de cuantizacion: la disponibilidad de Q4_K_M y Q8_0 permite medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 a 4 GB para Q4_K_M (2,8 GB de pesos) y 5 a 6 GB para Q8_0 (4,6 GB de pesos), incluyendo overhead de contexto.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti o RTX 4090 pueden ejecutar ambas cuantizaciones.
- Cabe en GPU consumer: si, segun el tamano de las cuantizaciones distribuidas.
- Opciones de despliegue: llama.cpp y aplicaciones construidas sobre el (llama-server con `--jinja`). Otras opciones como vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SkrootLM-4B-GGUF | 4.326.350.848 | 32.768 (uso recomendado) | Apache 2.0 | Hugging Face (GGUF) | Fine-tune experimental de Qwen3.5-4B con razonamiento compacto |
| Qwen3.5-4B | no disponible | no disponible | Apache 2.0 (segun license_link de la model card) | Hugging Face | Modelo base del que deriva SkrootLM-4B |
| Alternativas de ~4B en GGUF | no disponible | no disponible | no disponible | no disponible | No se dispone de datos suficientes en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo califica como "experimental fine-tune", lo que implica un nivel de validacion menor que un modelo de produccion.
- Requiere thinking activado y parametros de muestreo especificos (temperatura 1.0, top-p 0.95, top-k 20, presencia 1.5); fuera de esa configuracion el comportamiento puede degradarse.
- Requiere una version de llama.cpp que soporte Qwen3.5.
- Solo texto: no hay capacidades multimodales.
- Idiomas soportados no disponibles, por lo que no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la info disponible; al ser un fine-tune de un modelo base, hereda los sesgos de este.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantias.
- Sin benchmarks publicados: la calidad del ajuste frente al modelo base no esta cuantificada.
- Popularidad nula en el Hub en el momento de la ficha (0 descargas, 0 likes), lo que reduce la evidencia comunitaria sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szybkie-ai/SkrootLM-4B-GGUF
- Modelo base: https://huggingface.co/szybkie-ai/SkrootLM-4B
- Demo web y comparativa con el modelo base: https://www.szybkie.ai/en/skrootlm/
- Licencia referenciada: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
