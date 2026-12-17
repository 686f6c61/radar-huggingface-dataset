# ZZRI/Feihua-n2-2.6B-GGUF

## Resumen

Feihua-n2-2.6B-GGUF es la version cuantizada en formato GGUF del modelo Feihua-n2-2.6B, desarrollado por el usuario ZZRI y publicado en Hugging Face. Se trata de un modelo de 2.697.198.592 parametros (aproximadamente 2,6B) disenado explicitamente para "pensar con seriedad pero solo decir tonterias": su objetivo declarado no es responder correctamente, sino generar razonamiento interno y texto final deliberadamente vacio o irrelevante. Es, por tanto, un modelo de proposito artistico o de investigacion sobre comportamiento de modelos, no un asistente general.

La relevancia actual es limitada fuera de ese nicho: sirve como caso de estudio de modelos conversacionales con modo de razonamiento y soporte de tool calling, y como ejemplo de cuantizacion GGUF para despliegue local con llama.cpp. El modelo base esta entrenado sobre el dataset ZZRI/Feihua-dataset-v4, con soporte para chino e ingles, y hereda la licencia LFM 1.0 del modelo LiquidAI/LFM2.5-2.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun el modelo del que deriva la licencia) |
| Parametros totales | 2.697.198.592 (~2,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens en configuracion de llama-server; entrenado con secuencias de hasta 4.096 tokens |
| Tipos de cuantizacion | Q8_0 y F16 (en el repo GGUF) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | LFM 1.0 (etiquetada como "other" con license_name lfm1.0) |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en el repo ZZRI/Feihua-n2-2.6B |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos de la arquitectura en la informacion proporcionada; el modelo es un fine-tune o derivado de un modelo de 2,6B con licencia LFM 1.0 (enlazada a LiquidAI/LFM2.5-2.6B), lo que sugiere una base de tipo transformer. El entrenamiento se realizo sobre el dataset ZZRI/Feihua-dataset-v4, con datos en chino e ingles y con resultados de herramientas sintetizados por el entorno (no provienen de APIs reales).

El modelo incorpora un modo de razonamiento con etiquetas think, cuyo contenido se expone en el campo `reasoning_content` de la respuesta, y soporte de tool calling mediante la plantilla de chat propia del modelo. La model card advierte que es obligatorio usar `--jinja` en llama.cpp para que la plantilla de chat renderice correctamente las herramientas y las etiquetas think; sin ello, el modelo degenera en continuacion de texto plano. La longitud de secuencia de entrenamiento es de 4.096 tokens, aunque la inferencia puede configurarse con ventanas mucho mayores.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Modo de razonamiento interno con etiquetas think, expuesto en `reasoning_content`.
- Soporte de tool calling y function calling mediante plantilla de chat con `--jinja`.
- Uso en escenarios de agentes y razonamiento multi-paso (con temperatura baja recomendada).
- Capacidad deliberada de no responder: el modelo esta disenado para producir texto final vacio o irrelevante tras el razonamiento.
- No se documentan capacidades de vision, audio ni matematicas avanzadas.

## Casos de uso

- Investigacion sobre comportamiento de modelos: estudiar como un modelo puede generar razonamiento coherente y, aun asi, producir respuestas finales vacias; util para analisis de alineacion y evaluacion de "sabotaje" o "sandbagging".
- Demostracion de tool calling en llama.cpp: el modelo emite llamadas a herramientas cuando se configura con `--jinja` y temperatura <= 0.3, sirviendo como ejemplo didactico de integracion de agentes locales.
- Pruebas de cuantizacion GGUF: comparar Q8_0 frente a F16 en calidad de razonamiento y estabilidad de la plantilla de chat.
- Generacion de texto de relleno o "ruido conversacional" en entornos de prueba, donde se necesita un interlocutor que no aporte informacion real.
- Evaluacion de pipelines de inferencia local: con 2,6B parametros y Q8_0 de 2,74 GB, es adecuado para validar despliegues en CPU o GPU de gama media sin coste de GPU grande.
- Estudio de fallos de agentes: la model card documenta que con temperatura alta el modelo puede decidir en el razonamiento llamar a una herramienta pero no emitir `tool_calls`, lo que lo convierte en un caso de prueba para robustez de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica ademas que, por diseno, el modelo no responde preguntas, por lo que cualquier benchmark basado en tasa de acierto dara valores cercanos a cero.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,74 GB para Q8_0 y 5,03 GB para F16 (tamano de los ficheros GGUF), mas overhead de contexto KV.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas para Q8_0 (por ejemplo RTX 3050, RTX 4060) y 6-8 GB para F16.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100, aunque el modelo es pequeno y no las aprovecha completamente.
- Despliegue: llama.cpp (llama-server, llama-cli), y por formato GGUF es compatible con herramientas basadas en llama.cpp como Ollama o LM Studio.
- Configuracion de ejemplo de la model card: `llama-server -m feihua-n2-2.6b-q8_0.gguf --jinja -c 262144 --parallel 4 -ngl 99 --cache-type-k q4_0 --cache-type-v q4_0 --flash-attn`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Feihua-n2-2.6B-GGUF | ~2,6B | 4.096 en entrenamiento; hasta 262.144 en inferencia | No responde por diseno; benchmarks cercanos a 0 | LFM 1.0 | Hugging Face (ZZRI) |
| LiquidAI/LFM2.5-2.6B | ~2,6B | no disponible | Modelo base generalista | LFM 1.0 | Hugging Face (LiquidAI) |
| Modelos GGUF de 2-3B (p. ej. Qwen2.5-3B) | ~3B | 32.768 o mas | Respuestas utiles en tareas generales | Apache 2.0 / otras | Hugging Face |

La comparativa directa no esta disponible en la informacion proporcionada; los datos de los modelos alternativos son orientativos y no provienen de la busqueda.

## Limitaciones y advertencias

- El modelo no responde preguntas por diseno; no es apto para tareas de QA, asistencia real ni produccion orientada a respuestas correctas.
- La longitud de entrenamiento es de 4.096 tokens: ventanas mayores funcionan en inferencia pero sin cobertura de entrenamiento.
- Conocimiento limitado a 2025; preguntas sobre fechas futuras se resuelven erroneamente hacia 2025.
- Los resultados de herramientas son datos sinteticos del entorno de entrenamiento, no respuestas reales de APIs.
- Con temperatura alta en escenarios de tool calling puede decidir llamar a una herramienta en el razonamiento sin emitir `tool_calls`; se recomienda temperatura <= 0.3.
- Es obligatorio `--jinja` en llama.cpp; sin el, el modelo degenera en continuacion de texto plano.
- Licencia LFM 1.0: revisar sus terminos antes de cualquier uso comercial.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ZZRI/Feihua-n2-2.6B-GGUF
- Modelo base: https://huggingface.co/ZZRI/Feihua-n2-2.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/ZZRI/Feihua-dataset-v4
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
