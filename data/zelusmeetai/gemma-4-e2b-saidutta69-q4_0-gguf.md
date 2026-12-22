# zelusmeetai/gemma-4-E2B-saidutta69-Q4_0-GGUF

## Resumen

`zelusmeetai/gemma-4-E2B-saidutta69-Q4_0-GGUF` es una cuantización pura en Q4_0, en formato GGUF, del modelo `saidutta69/gemma-4-E2B-it-heretic-ara`, un derivado afinado de la familia Gemma 4 en su variante E2B (orientada a ejecución en dispositivo). Lo publica el usuario zelusmeetai con licencia Apache-2.0 y está pensado para inferencia local con llama.cpp, incluyendo el backend de NPU Qualcomm Hexagon, que exige pesos en bloques Q4_0.

El motivo de esta ficha es práctico: los GGUF publicados del modelo base mezclaban tipos de cuantización, lo que impedía usar el backend Hexagon de llama.cpp y las pruebas automáticas de GPU del autor. Esta versión fuerza todos los bloques cuantizables a Q4_0 mediante `llama-quantize --pure`, partiendo del Q8_0 del repositorio base. El resultado es un único archivo de 2,64 GB con 4.628.569.635 parámetros declarados en los metadatos del Hub.

Su relevancia radica en que permite desplegar un modelo conversacional de ~4,6 mil millones de parámetros en hardware de consumo o en NPU móviles con un formato determinista y verificable (hash SHA-256 publicado), algo útil para pipelines de inferencia en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de la familia Gemma 4, variante E2B; arquitectura no detallada en la información proporcionada) |
| Parametros totales | 4.628.569.635 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los bloques cuantizables en Q4_0) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `gemma-4-E2B-it-heretic-ara-Q4_0.gguf`, 2.640.159.296 bytes) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura ni del proceso de entrenamiento en la información proporcionada. El modelo base (`saidutta69/gemma-4-E2B-it-heretic-ara`) pertenece a la familia Gemma 4 en su variante E2B, según la nomenclatura del identificador, pero no se documentan en esta ficha el número de capas, el tipo de atención, la composición del dataset ni si hubo etapas de RLHF o DPO.

El único proceso técnico documentado es la cuantización: se partió del archivo `gemma-4-E2B-it-heretic-ara-Q8_0.gguf` del repositorio base (commit `71eccedfd7c97de94ed03eb2c26413f674490b03`, SHA-256 `1ec4cae6a520fe035379d6fc5441695716d172f0af8952b12577b9ebbea46921`) y se aplicó `llama-quantize --allow-requantize --pure ... Q4_0` con la versión b13368 de llama.cpp. El flag `--pure` garantiza que no queden bloques en otros tipos, requisito del backend Qualcomm Hexagon (NPU) y de las pruebas de GPU del autor.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Ejecución en dispositivo (`on-device`) mediante llama.cpp.
- Compatibilidad con el backend NPU Qualcomm Hexagon de llama.cpp gracias a la cuantización Q4_0 pura.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en portátil o sobremesa: el archivo Q4_0 de 2,64 GB cabe en GPU de consumo con 4-6 GB de VRAM y se ejecuta con llama.cpp, lo que permite un asistente conversacional offline sin dependencia de la nube.
- Despliegue en NPU Qualcomm Hexagon: al mantener todos los bloques en Q4_0, el modelo es directamente compatible con el backend Hexagon de llama.cpp, pensado para dispositivos con Snapdragon.
- Pruebas reproducibles de cuantización: el hash SHA-256 publicado y el comando exacto de `llama-quantize` permiten verificar la integridad del artefacto en pipelines de CI.
- Integración en aplicaciones de chat con API compatible con OpenAI: la etiqueta `endpoints_compatible` sugiere que puede servirse a través de servidores de inferencia que expongan ese formato.
- Evaluación comparativa de cuantizaciones: sirve como referencia Q4_0 pura frente a mezclas Q4_K_M/Q5_K_M para medir degradación de perplejidad en el mismo modelo base.
- Prototipado de asistentes conversacionales en el borde: al ser un modelo de ~4,6B parámetros, es viable en dispositivos con recursos limitados para tareas de diálogo general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6-3,5 GB en Q4_0 (tamaño del archivo 2,64 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090 y superiores son suficientes con holgura. En entornos de servidor, A100/H100 funcionan pero están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (incluido el backend Qualcomm Hexagon para NPU), servidores compatibles con GGUF y endpoints compatibles con la API de inferencia. No se documenta soporte específico de vLLM u Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zelusmeetai/gemma-4-E2B-saidutta69-Q4_0-GGUF | 4.628.569.635 | No disponible | Q4_0 pura | Apache-2.0 | Hugging Face (GGUF) |
| saidutta69/gemma-4-E2B-it-heretic-ara (Q8_0) | No disponible | No disponible | Q8_0 | Apache-2.0 (según model card) | Hugging Face (GGUF) |
| saidutta69/gemma-4-E2B-it-heretic-ara (modelo base) | No disponible | No disponible | Pesos originales | Apache-2.0 (según model card) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo base incluye el sufijo `heretic` en su nombre, lo que en la práctica de la comunidad suele indicar un ajuste que elimina o reduce los mecanismos de rechazo del modelo original; conviene evaluar el comportamiento en dominios sensibles antes de usarlo en producción.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de seguridad en la información proporcionada.
- No se especifican los idiomas soportados; el sufijo `ara` del modelo base sugiere algún tipo de ajuste relacionado con árabe, pero no está confirmado en la documentación.
- La cuantización Q4_0 introduce pérdida de precisión frente a Q8_0 o pesos originales; no se publican métricas de degradación.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas aquí; se recomienda revisar la model card del repositorio `saidutta69/gemma-4-E2B-it-heretic-ara`.
- El repositorio tiene 0 likes y 379 descargas en el momento de la consulta, por lo que es un artefacto de la comunidad sin validación extendida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/gemma-4-E2B-saidutta69-Q4_0-GGUF
- Modelo base: https://huggingface.co/saidutta69/gemma-4-E2B-it-heretic-ara
- llama.cpp (herramienta de cuantización y runtime): https://github.com/ggml-org/llama.cpp
