# SmallAICreator/TinyGPT-Enhanced

## Resumen

TinyGPT-Enhanced (publicado internamente como TGPT-XL-Persona) es un ajuste fino de identidad y persona sobre TGPT-XL, un modelo de lenguaje de 84.067.624 parámetros entrenado desde cero por el desarrollador independiente SmallAICreator. El modelo base se entrenó sobre una mezcla de FineWeb-Edu y SmolTalk (~8.000 millones de tokens) con formato ChatML y una ventana de contexto de 1024 tokens. Este ajuste concreto no busca mejorar capacidades, sino dotar al modelo de una identidad estable (nombre "TinyGPT", creador "UltraLabs") sin degradar el conocimiento base, el comportamiento de código ni el seguimiento de instrucciones.

El interés técnico del trabajo reside en el método de entrenamiento: un ajuste fino de todos los parámetros (los 84 millones descongelados) anclado mediante divergencia KL a una copia congelada de los pesos base, lo que evita el olvido catastrófico. Según la model card, un intento previo con LoRA fracasó y esta variante con anclaje KL redujo la deriva unas 150 veces respecto a aquel. El entrenamiento se realizó en CPU en unos 50 minutos (300 pasos, learning rate 2e-5 con OneCycle).

La relevancia práctica es su tamaño extremadamente reducido y su distribución en formato GGUF F16 (~170 MB), que permite inferencia en dispositivo: el autor reporta entre 56 y 63 tokens por segundo en un Pixel 6a. Es un modelo pensado para experimentación con personas, prototipado rápido en móvil y estudio de técnicas anti-olvido en modelos pequeños, no para tareas de producción exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (exportado como `LlamaForCausalLM`) |
| Parametros totales | 84.067.624 (84,07 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | F16 (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu y SmolTalk, predominantemente ingles) |
| Licencia | no disponible (la model card deja el campo sin rellenar) |
| Formato de pesos | GGUF F16 (`tinygpt-persona-sft-f16.gguf`, ~170 MB); pesos originales `.pt` y HF `LlamaForCausalLM` |

## Arquitectura y entrenamiento

El modelo base TGPT-XL es un transformer decoder-only de 85 M de parámetros entrenado desde cero sobre FineWeb-Edu y SmolTalk, aproximadamente 8.000 millones de tokens, con plantilla ChatML y contexto de 1024 tokens. Este ajuste (TGPT-XL-Persona) parte del checkpoint `sft_4000.pt` y aplica un SFT de parámetros completos: los 84.067.624 pesos se descongelan (con deduplicación por embeddings atados). El entrenamiento usa learning rate 2e-5 con scheduler OneCycle, 300 pasos, en CPU y en torno a 50 minutos.

La innovación destacable es el anclaje por divergencia KL a una copia congelada de los pesos base, que penaliza la desviación de la distribución original y mitiga el olvido catastrófico. El autor compara este enfoque con un intento previo basado en LoRA (v1) que falló, y afirma que la variante full-FT + KL-anchor (v2) presentó una deriva unas 150 veces menor. La exportación sigue la ruta `.pt` → Hugging Face `LlamaForCausalLM` → `convert_hf_to_gguf.py` → GGUF F16. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en formato ChatML con identidad de persona estable (nombre TinyGPT, creador UltraLabs).
- Seguimiento de instrucciones básico y conservación del comportamiento de código del modelo base, según declara el autor.
- Conversación multi-turno dentro de la ventana de 1024 tokens.
- Inferencia en dispositivo a 56-63 tok/s en un Pixel 6a con GGUF F16.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo de razonamiento (etiquetas think), visión ni audio.
- Capacidades multilingües no disponibles; el corpus de entrenamiento es mayoritariamente en inglés.

## Casos de uso

- Prototipado de personas conversacionales en móvil: gracias a su tamaño de 84 M y su GGUF F16 de ~170 MB, puede ejecutarse íntegramente en un teléfono Android (el autor cita el Pixel 6a) para experimentar con personalidad e identidad sin conexión a la nube.
- Investigación sobre olvido catastrófico: sirve como caso de estudio reproducible de ajuste fino completo con anclaje KL frente a LoRA, comparando la deriva de pesos y la retención de capacidades base.
- Asistente de texto ligero embebido: para aplicaciones de escritorio o IoT donde el presupuesto de memoria es de decenas o cientos de megabytes y basta una ventana de 1024 tokens.
- Generación de respuestas cortas y plantillas: útil para completar formularios, generar mensajes breves o resúmenes de una o dos frases en entornos con recursos mínimos.
- Educación y demostraciones: permite ilustrar en clase cómo funciona un transformer pequeño, el formato ChatML y el pipeline de conversión a GGUF sin necesidad de GPU.
- Pruebas de integración con llama.cpp u Ollama: al ser un GGUF estándar, sirve para validar pipelines de despliegue local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento aportado es la velocidad de inferencia en dispositivo: aproximadamente 56-63 tokens por segundo en un Pixel 6a con el GGUF F16.

## Requisitos de hardware

- VRAM estimada para inferencia: en F16, los pesos ocupan ~170 MB; con overhead de contexto y runtime, el consumo real se sitúa típicamente por debajo de 1 GB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) lo ejecuta con holgura, pero no es necesario.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria; también en dispositivos móviles.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; el repo está marcado como `endpoints_compatible`.
- Latencia y throughput: 56-63 tok/s en Pixel 6a (F16); en CPU de escritorio moderna se espera un rendimiento superior, aunque no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TinyGPT-Enhanced (TGPT-XL-Persona) | 84,07 M | 1024 | no disponible | GGUF F16, `.pt` | Ajuste de persona con anclaje KL; inferencia en móvil |
| TGPT-XL (base) | ~85 M | 1024 | no disponible | no disponible | Modelo base desde cero sobre FineWeb-Edu + SmolTalk |
| MiDo-70M-v4 (mismo autor) | 70 M | no disponible | no disponible | no disponible | Modelo de chat del mismo desarrollador |
| MiniGPT3-22M (mismo autor) | 22 M | no disponible | no disponible | no disponible | Híbrido Mamba-2/atención, mucho menor |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría; la comparación se limita a parámetros, contexto y formato.

## Limitaciones y advertencias

- Licencia sin especificar: la model card deja el campo de licencia vacío, por lo que el uso comercial no está autorizado de forma explícita y debe consultarse con el autor.
- Ventana de contexto muy limitada (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Riesgo elevado de alucinación: con 84 M de parámetros y ~8.000 millones de tokens de entrenamiento, la cobertura factual es muy reducida.
- Idiomas: el entrenamiento se basa en corpus mayoritariamente en inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Sesgos: no se documentan evaluaciones de sesgo; los corpus web (FineWeb-Edu) pueden introducir sesgos de diversa índole.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines complejos.
- El ajuste de persona puede introducir deriva en dominios concretos pese al anclaje KL; no se aportan métricas de retención más allá de la afirmación cualitativa del autor.
- Modelo marcado por el propio autor como antiguo dentro de su catálogo; existen alternativas más recientes y capaces del mismo desarrollador.
- Sin garantías de producción: no hay benchmarks, evaluación independiente ni documentación de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SmallAICreator/TinyGPT-Enhanced
- GRAFT-50B-A3B-GGUF: https://huggingface.co/SmallAICreator/GRAFT-50B-A3B-GGUF
- GRAFT-10B-A2B-GGUF: https://huggingface.co/SmallAICreator/GRAFT-10B-A2B-GGUF
- GRAFT-10B-A2B-Mobile-GGUF: https://huggingface.co/SmallAICreator/GRAFT-10B-A2B-Mobile-GGUF
- GRAFT-1B: https://huggingface.co/SmallAICreator/GRAFT-1B
- GRAFT-1B-Agentic: https://huggingface.co/SmallAICreator/GRAFT-1B-Agentic
- GRAFT-1B-Vision-GGUF: https://huggingface.co/SmallAICreator/GRAFT-1B-Vision-GGUF
- GMiDo-1B: https://huggingface.co/SmallAICreator/GMiDo-1B
- MiDo-70M-v4: https://huggingface.co/SmallAICreator/MiDo-70M-v4
- MiniGPT3-22M: https://huggingface.co/SmallAICreator/MiniGPT3-22M
- MiniGPT2-22M-GGUF: https://huggingface.co/SmallAICreator/MiniGPT2-22M-GGUF
- TRM-LM-v3-10M: https://huggingface.co/SmallAICreator/TRM-LM-v3-10M
- t2i300m: https://huggingface.co/SmallAICreator/t2i300m
- L-AI (app Android): https://huggingface.co/SmallAICreator/L-AI-Android
