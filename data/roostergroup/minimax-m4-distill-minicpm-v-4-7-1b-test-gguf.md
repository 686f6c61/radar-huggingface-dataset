# RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test-GGUF

## Resumen

MiniMax-M4-Distill-MiniCPM-V-4.7-1B es un modelo de lenguaje y visión de aproximadamente 1.006 millones de parámetros, resultado de un proceso de destilación que combina el modelo MiniMax-M4 (profesor) con la arquitectura MiniCPM-V 4.7 (alumno). Lo publica el usuario RoosterGroup en Hugging Face como una build de prueba, con conversiones a formato GGUF para su uso con llama.cpp. El modelo está pensado para evaluación, no para producción, y conserva el proyector de visión del modelo base, por lo que mantiene capacidad de entrada de imágenes.

La relevancia de esta ficha radica en que documenta un caso de destilación de un modelo grande hacia un alumno de 1B con capacidades multimodales y una ventana de contexto declarada de 262.144 tokens, un tamaño que cabe en GPUs de consumo de 8 GB con cuantización Q4_K_M. No obstante, se trata de un artefacto de prueba con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni garantías de calidad.

El modelo soporta chino e inglés, emite llamadas a herramientas en sintaxis XML nativa de MiniCPM y requiere un adaptador para integrarse con frameworks de agentes basados en el estándar OpenAI. Su licencia es la minicpm-model-license, que impone restricciones de uso comercial que deben verificarse antes de cualquier despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda arquitectura MiniCPM-V 4.7 con proyector de visión; detalles internos no disponibles) |
| Parámetros totales | 1.006.209.856 (≈1B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según flags de ejecución de la model card) |
| Tipos de cuantización | Q4_K_M, BF16, F16 (proyector de visión); Q3 y Q2 mencionados como no recomendados |
| Idiomas soportados | zh, en |
| Licencia | minicpm-model-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un alumno de destilación de 1B parámetros que toma como referencia el modelo MiniMax-M4 y la arquitectura MiniCPM-V 4.7. La model card indica que el proyector de visión se incluye sin modificar respecto al modelo base, lo que permite mantener la entrada de imágenes. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La etiqueta "distillation" confirma el proceso de destilación, pero no se detalla la metodología (logit matching, KD con temperatura, etc.).

La innovación técnica más destacable documentada es la gestión de contexto largo en hardware limitado: la model card reporta que con cuantización q8_0 de la caché KV y flash attention activada, una ventana de 262K tokens requiere aproximadamente 1,5 GB de caché KV, y que combinaciones de micro-batches mayores provocaban fallos silenciosos durante el prefill alrededor de 175K tokens en una GPU de 8 GB. También se documenta que Q3 resultó más lento que Q4_K_M por sobrecarga de dequantización y que Q2 producía salidas incoherentes.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Entrada de imágenes gracias al proyector de visión incluido (F16, 1,11 GB), heredado del modelo base.
- Llamadas a herramientas en sintaxis XML nativa de MiniCPM: `<tool_call><function=...><parameter=...>...</parameter></function></tool_call>`.
- Razonamiento multi-paso potencial a través de tool calling, aunque requiere adaptador para frameworks de agentes.
- Modo thinking configurable mediante `--chat-template-kwargs '{"enable_thinking": false}'` en llama-server, lo que sugiere soporte de etiquetas think en la plantilla de chat.
- Contexto largo de hasta 262.144 tokens para conversaciones multi-turno o documentos extensos.
- No se documentan capacidades de audio ni de vídeo.

## Casos de uso

- Evaluación de destilación: investigadores que quieran medir la fidelidad de un alumno de 1B respecto a un profesor MiniMax-M4 en tareas de texto y visión, usando la build BF16 como referencia de calidad y Q4_K_M para pruebas de despliegue.
- Prototipado de asistentes multimodales en GPU de consumo: con Q4_K_M (672 MB) y el proyector de visión F16 (1,11 GB), el modelo cabe en una RTX 2070 de 8 GB dejando aproximadamente 4,7 GB de VRAM ocupada, lo que permite iterar en local sin infraestructura dedicada.
- Procesamiento de documentos largos en chino e inglés: la ventana de 262K tokens permite resumir o extraer información de contratos, informes o transcripciones extensas en una sola pasada, siempre que se configure la caché KV en q8_0 con flash attention.
- Automatización de tareas de sistema mediante tool calling: el modelo puede emitir llamadas a funciones como `run_bash` en formato XML; con un shim de aproximadamente 50 líneas que las convierta a `tool_calls` de OpenAI, se integra en frameworks de agentes para ejecutar comandos y encadenar pasos.
- Asistencia técnica bilingüe zh/en: conversaciones multi-turno con contexto largo para soporte en centros de ayuda que operen en ambos idiomas, aprovechando la ventana extendida para mantener el historial completo de la sesión.
- Experimentación con cuantizaciones en llama.cpp: la model card documenta el comportamiento de Q2, Q3 y Q4_K_M, lo que lo convierte en un banco de pruebas útil para estudiar el impacto de la cuantización en modelos multimodales pequeños.
- Base para fine-tuning ligero: al ser un modelo de 1B con licencia MiniCPM, puede servir como punto de partida para ajustes específicos de dominio, sujeto a las restricciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de rendimiento en inferencia medidas sobre una RTX 2070 (Vulkan):

| Métrica | Valor medido |
|---|---|
| Prefill | ~1.700 tok/s |
| Decode (contexto corto) | ~180 tok/s |
| Decode vía proxy compatible con OpenAI | 186 tok/s |
| VRAM ocupada con Q4_K_M en GPU completa (`-ngl 99`) | ~4,7 GB de 8 GB |
| Caché KV para 262K contexto en q8_0 | ~1,5 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,7 GB con Q4_K_M en GPU completa; el proyector de visión añade 1,11 GB en F16.
- GPU recomendadas: RTX 2070 (medida en la model card), RTX 3060, RTX 4060, RTX 4090; para mayor throughput, A100 o H100, aunque el tamaño del modelo no las requiere.
- Cabe en GPU de consumo de 8 GB con Q4_K_M; Q3 y Q2 no se recomiendan (Q3 más lento, Q2 produce salidas incoherentes).
- Opciones de despliegue: llama.cpp (`llama-server`), con flags documentados `-c 262144 -b 2048 -ub 256 -np 1 -fa on -ctk q8_0 -ctv q8_0 --jinja`. Compatible con endpoints OpenAI a través de proxy.
- Latencia y throughput: ~1.700 tok/s de prefill y ~180 tok/s de decode en RTX 2070 con Vulkan a contexto corto; el rendimiento a contexto largo no se especifica.
- Advertencia de estabilidad: micro-batches mayores provocaron fallos silenciosos durante el prefill alrededor de 175K tokens en 8 GB; la combinación `-b 2048 -ub 256` sobrevive hasta 253K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniMax-M4-Distill-MiniCPM-V-4.7-1B (este) | ~1B | 262.144 | minicpm-model-license | GGUF | Build de prueba, sin benchmarks |
| MiniCPM-V 4.7 (base) | no disponible | no disponible | minicpm-model-license | safetensors | Modelo original del que se hereda la arquitectura |
| MiniMax-M4 (profesor) | no disponible | no disponible | no disponible | no disponible | Modelo profesor de la destilación |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Build de prueba: la model card indica explícitamente "evaluation use, no production guarantees"; no debe usarse en producción sin validación adicional.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni tareas multimodales.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la validación comunitaria.
- Tool calling no estándar: llama-server devuelve las llamadas XML dentro de `content` con `tool_calls: null`; sin un shim de aproximadamente 50 líneas, los frameworks de agentes verán un modelo que describe acciones en lugar de ejecutarlas.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinación inherente a modelos de 1B destilados, no cuantificado en la información disponible.
- Restricciones de licencia: minicpm-model-license puede imponer condiciones al uso comercial; es necesario revisar el texto completo antes de desplegar.
- Cuantizaciones bajas problemáticas: Q2 produce salidas incoherentes y Q3 es más lento que Q4_K_M por sobrecarga de dequantización.
- Inestabilidad en contexto largo: configuraciones de micro-batch inadecuadas provocan fallos silenciosos durante el prefill en GPUs de 8 GB.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test-GGUF
- Modelo base: https://huggingface.co/RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
