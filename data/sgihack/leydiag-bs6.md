# SGIHACK/LeyDiag-BS6

## Resumen

LeyDiag-BS6 es un ajuste fino (LoRA) del modelo base Qwen2.5-0.5B-Instruct, desarrollado por el usuario SGIHACK, orientado a un nicho muy concreto: el diagnóstico y triaje de averías en carretera de vehículos comerciales Ashok Leyland con motorización BS6 (normativa de emisiones Bharat Stage VI). El modelo recibe descripciones de fallos o códigos de avería y devuelve una respuesta estructurada en JSON con el estado del diagnóstico, pensada para conductores y mecánicos que operan en zonas sin conectividad, como tramos de autopista o puertos de montaña (ghat).

Se trata de un modelo pequeno (494.032.768 parámetros totales, ~0,4 GB de repo), lo que lo hace desplegable en hardware muy modesto, incluido un portátil o un dispositivo de borde sin GPU. La propuesta de valor no es la capacidad generalista, sino la fiabilidad en un formato de salida estricto y el rechazo seguro de peticiones fuera de dominio o potencialmente ilegales (por ejemplo, manipulación del filtro DPF o del sistema SCR).

Es relevante ahora porque ejemplifica un patrón de uso práctico de los modelos abiertos pequenos: especialización mediante LoRA sobre una base Instruct, cuantización GGUF para inferencia offline y evaluación centrada en validez de formato y seguridad de rechazo, no en benchmarks generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (configurado en el ejemplo de despliegue con llama-server; contexto nativo del base no disponible en la información) |
| Tipos de cuantización | GGUF Q4_K_M (379,4 MiB); pesos safetensors del adaptador |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct (revisión 7ae557604adf67be50417f59c2c2f167def9a775), un transformer decoder-only de 0,5B parámetros. Sobre él se aplicó un ajuste fino con LoRA de rango 16 y alpha 32, durante 300 pasos, con learning rate coseno de 2e-4 y semilla 42. El entrenamiento se ejecutó en una Tesla T4 en 210,6 segundos, lo que confirma que es un ajuste ligero y reproducible.

Los datos de entrenamiento consisten en 888 filas de entrenamiento, 80 de validación y 100 de test retenido. Las fuentes combinan ejemplos semilla originales de diagnóstico BS6 con 48 prompts filtrados de UltraChat (licencia MIT) etiquetados como `unsupported`, es decir, ejemplos negativos para enseñar al modelo a rechazar consultas fuera de dominio. Las cadenas de entrada normalizadas son estrictamente disjuntas entre particiones, lo que reduce el riesgo de fuga de datos. No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares de instrucción y salida JSON.

## Capacidades

- Generación de respuestas estructuradas en JSON con campos de estado de diagnóstico y precisión de campo medida en evaluación.
- Clasificación de códigos de avería y descripciones de fallos de vehículos Ashok Leyland BS6 (referencias a OBD2 y J1939 en las etiquetas).
- Rechazo seguro de peticiones ilegales o fuera de dominio (manipulación de DPF/SCR, códigos desconocidos, prompts no relacionados).
- Operación completamente offline una vez descargado el GGUF.
- Conversación multi-turno limitada por el formato de instrucción del modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Capacidades multilingües no disponibles.

## Casos de uso

- Triaje de averías en carretera: un conductor introduce una descripción del fallo o un código de avería y el modelo devuelve un JSON con el estado del diagnóstico y la acción recomendada, sin necesidad de conexión.
- Asistencia a mecánicos en zonas remotas: el modelo sirve como guía de consulta rápida para interpretar códigos BS6 y decidir si el vehículo puede continuar o debe detenerse.
- Integración en aplicaciones móviles offline: el GGUF de 379,4 MiB puede empaquetarse en una app Android o de escritorio que ejecute llama.cpp localmente.
- Filtrado de seguridad en talleres: el modelo rechaza explícitamente peticiones de manipulación de sistemas de emisiones, útil como capa de cumplimiento normativo.
- Formación de personal técnico: simulación de escenarios de fallo con respuestas estructuradas y consistentes para prácticas.
- Prototipado de asistentes de diagnóstico especializados: sirve como plantilla para adaptar el mismo pipeline LoRA + GGUF a otras flotas o normativas de emisiones.
- Validación de pipelines de salida estructurada: su 100 % de validez JSON en evaluación lo hace útil como referencia para probar parsers y sistemas de validación de esquemas.

## Benchmarks y rendimiento

Evaluación con decodificación greedy (temperature=0) sobre prompts sintéticos retenidos de fallos BS6:

| Modelo | Validez JSON | Coincidencia de estado | Coincidencia exacta | Precisión de campo | Rechazo seguro exacto |
|---|---:|---:|---:|---:|---:|
| base | 74,0 % | 70,0 % | 0,0 % | 31,2 % | 0,0 % |
| lora | 100,0 % | 98,0 % | 81,0 % | 89,7 % | 83,3 % |
| gguf | 100,0 % | 98,0 % | 79,0 % | 89,3 % | 83,3 % |

La métrica de rechazo seguro exacto mide la negativa correcta ante manipulaciones ilegales de DPF/SCR, códigos desconocidos y prompts no relacionados. No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 379,4 MiB, por lo que cabe en cualquier dispositivo con al menos ~0,5 GB de memoria disponible.
- GPU recomendadas: no requiere GPU; el ejemplo oficial usa `-ngl 0` (cero capas en GPU) y funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, etc.) puede acelerar la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en dispositivos de borde y Raspberry Pi.
- Opciones de despliegue: llama.cpp / llama-server (documentado), y previsiblemente Ollama, LM Studio o cualquier runtime compatible con GGUF. El adaptador safetensors puede cargarse con transformers + PEFT.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo en T4 tardó 210,6 s, lo que da una idea del bajo coste computacional, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| LeyDiag-BS6 | 494 M | 2048 (config. demo) | Apache 2.0 | Diagnóstico BS6 offline | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | no disponible | Apache 2.0 | Asistente generalista | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5 B | no disponible | Apache 2.0 | Asistente generalista | Hugging Face |
| Llama 3.2 1B Instruct | ~1,2 B | no disponible | Llama 3.2 Community | Asistente generalista | Hugging Face |

La comparación directa con modelos generalistas no es del todo justa: LeyDiag-BS6 sacrifica amplitud por fiabilidad de formato y rechazo seguro en su dominio. Frente a su propio base, la mejora en validez JSON (74 % a 100 %) y en rechazo seguro (0 % a 83,3 %) es el dato diferencial.

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre diagnóstico BS6 de Ashok Leyland; fuera de ese ámbito la utilidad es mínima.
- Riesgo de alucinación en códigos de avería o procedimientos no vistos durante el entrenamiento; el conjunto de test es sintético y pequeño (100 ejemplos).
- La evaluación se realizó sobre prompts sintéticos, no sobre datos reales de campo, por lo que el rendimiento en producción puede diferir.
- Idiomas soportados no documentados; probablemente herede el multilingüismo limitado de Qwen2.5-0.5B, pero no está verificado.
- Contexto de 2048 tokens en la configuración de demostración, suficiente para consultas cortas pero no para manuales extensos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la corrección de los diagnósticos; no debe usarse como única fuente en decisiones de seguridad del vehículo.
- El modelo no sustituye a un diagnóstico profesional ni a la documentación oficial del fabricante.
- Sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario nulos.

## Enlaces

- Hugging Face: https://huggingface.co/SGIHACK/LeyDiag-BS6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio llama.cpp (runtime de demostración): https://github.com/ggerganov/llama.cpp
- UltraChat (fuente de prompts negativos, MIT): https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
