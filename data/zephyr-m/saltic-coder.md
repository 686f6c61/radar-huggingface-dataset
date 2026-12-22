# Zephyr-M/saltic-coder

## Resumen

Saltic Coder es un ajuste fino (QLoRA) del modelo Gemma 4 E2B instruct de Google, desarrollado por Zephyr-M para generar código en Saltic, un lenguaje de programación propio del autor. El objetivo es que el conocimiento del lenguaje resida en los pesos del modelo, de modo que no sea necesario incluir documentación o ejemplos en el contexto para obtener código sintácticamente válido.

El modelo parte de la base `unsloth/gemma-4-E2B-it` (aproximadamente 2.000 millones de parámetros activos según la model card) y se entrena mediante QLoRA con rango 16 usando Unsloth sobre una GPU T4 gratuita de Kaggle. La versión v0.3 incorpora una fase de autoaprendizaje con GRPO guiada por el compilador de Saltic, lo que eleva la tasa de programas que compilan del 73 % al 86 % en un banco de 14 tareas.

Su relevancia es acotada pero clara: es un ejemplo reproducible de cómo adaptar un modelo pequeño a un lenguaje de dominio muy específico con recursos mínimos, publicando adaptadores LoRA, cuantizaciones GGUF y un banco de evaluación automatizado por compilador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E2B), ajuste mediante LoRA |
| Parametros totales | No disponible (la model card indica ~2.000 millones de parámetros activos para la base; el recuento del repositorio no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los ejemplos de ejecución usan `-c 4096`) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); adaptador LoRA en safetensors |
| Idiomas soportados | Ruso (ru), inglés (en); el dominio de salida es código Saltic |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (inferencia), safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste de Gemma 4 E2B instruct mediante QLoRA con rango 16, entrenado con Unsloth. El adaptador LoRA se distribuye en la carpeta `saltic-coder-gemma4-e2b-v0.2-lora/` junto a las cuantizaciones GGUF. El entrenamiento se realizó en una GPU T4 gratuita de Kaggle, lo que sitúa el coste computacional en el rango de horas.

El proceso de entrenamiento tiene tres fases documentadas. La v0.1 se entrenó con todo el código Saltic disponible (unas 200.000 líneas, 4.466 ejemplos de tipo "archivo" y "habilidad"). La v0.2 añadió 205 programas canónicos con salida mediante `io.show` (repetidos tres veces) más 400 ejemplos antiguos, durante 127 pasos y 34 minutos. La v0.3 aplicó autoaprendizaje con GRPO durante 2,5 horas sobre 205 tareas y 408 correcciones derivadas de errores reales del compilador, manteniendo el mismo peso de adaptador. La innovación técnica destacable es el uso del compilador de Saltic como señal de recompensa y evaluador automático, sin intervención humana en la evaluación.

## Capacidades

- Generación de código en Saltic, el lenguaje de programación de Zephyr-M, con conocimiento del lenguaje en los pesos.
- Generación de texto conversacional heredada de la base Gemma 4 E2B instruct.
- Resolución de tareas de programación de nivel básico: funciones, bucles, tipos `Box`, `enum`, manejo de errores y `rescue`.
- Evaluación automática mediante compilador: los programas generados se compilan y ejecutan para verificar corrección.
- Soporte multilingüe limitado a ruso e inglés en la conversación; la salida de código es en Saltic.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (la model card indica explícitamente "sin modo de razonamiento").

## Casos de uso

- Generación de programas Saltic en pipelines de desarrollo: el modelo produce código que compila en el 86 % de los casos del banco de evaluación, por lo que puede integrarse como generador de borradores que luego se validan con el compilador.
- Asistente de programación en Saltic para desarrolladores del ecosistema Zephyr-M: dado que el conocimiento del lenguaje está en los pesos, no hace falta inyectar documentación en el prompt, lo que reduce el coste de contexto en cada consulta.
- Evaluación y mejora iterativa del propio lenguaje: el banco de 14 tareas y el ciclo GRPO con compilador sirven como banco de pruebas para medir cambios en el compilador o en la documentación.
- Docencia y demostración de ajuste fino con recursos mínimos: el repositorio documenta el flujo completo (QLoRA, Unsloth, T4 gratuita, GGUF) y sirve como referencia reproducible para adaptar modelos pequeños a dominios específicos.
- Despliegue local en equipos con poca VRAM: la cuantización Q4_K_M ocupa 3,4 GB y cabe en GPUs de 4 GB, lo que permite ejecutar el modelo en portátiles con GPU consumer mediante `llama-server`.
- Generación de código en entornos sin conexión: al distribuirse en GGUF y ejecutarse con llama.cpp, el modelo funciona sin acceso a red ni a APIs externas, útil en entornos aislados.
- Integración como endpoint compatible con OpenAI: `llama-server` expone `http://localhost:8080/v1/chat/completions`, lo que permite sustituir llamadas a APIs comerciales en herramientas que ya hablan ese protocolo.

## Benchmarks y rendimiento

Los datos provienen del banco propio del autor: 14 tareas de nivel 1 (funciones, bucles, `Box`, `enum`, errores y `rescue`), evaluadas únicamente por el compilador de Saltic y la salida del programa. Se generan 4 respuestas por tarea y se considera resuelta si al menos una pasa (pass@4 = 79 % en v0.3).

| Version | Resueltas | pass@1 | Compila |
|---|---|---|---|
| Base (Gemma 4 E2B sin entrenar) | 0 / 14 | 0 % | 0 % |
| v0.1 | 0 / 14 | 0 % | 39 % |
| v0.2 | 11 / 14 | 50 % | 73 % |
| v0.3 | 11 / 14 | 57 % | 86 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las tareas no resueltas en v0.3 son `words`, `reverse` y `join`, todas relacionadas con cadenas de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,4 GB en Q4_K_M, 5,0 GB en Q8_0 y 8,7 GB en BF16, según los tamaños de archivo publicados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; 6 GB o más para Q8_0; 10 GB o más para BF16. El autor menciona T4 (16 GB) para entrenamiento.
- Cabe en GPU consumer: sí, en Q4_K_M cabe en GPUs de 4 GB; en Q8_0 requiere al menos 6 GB; en BF16 requiere al menos 10 GB.
- Opciones de despliegue: `llama-server` de llama.cpp (documentado por el autor), con soporte de `-ngl` para descargar capas a CPU si falta VRAM. También se documenta ejecución mediante `nix shell nixpkgs#llama-cpp`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor recomienda temperatura 0 y contexto de 4096 tokens en los ejemplos de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saltic Coder v0.3 | ~2.000 M (base Gemma 4 E2B) | No disponible | 11/14 en banco Saltic, 86 % compila | Apache 2.0 | Hugging Face (GGUF y LoRA) |
| Gemma 4 E2B instruct (base) | ~2.000 M | No disponible | 0/14 en banco Saltic, 0 % compila | Apache 2.0 | Hugging Face |
| Modelos de código generalistas de ~2B (p. ej. Qwen2.5-Coder 1.5B) | ~1.500 M | No disponible | No evaluados en Saltic | Apache 2.0 (según variante) | Hugging Face |

La comparativa con modelos de código generalistas no es directa: Saltic Coder está especializado en un lenguaje que ningún modelo generalista conoce, por lo que la comparación relevante es contra su propia base, donde la mejora es de 0/14 a 11/14 en el banco del autor.

## Limitaciones y advertencias

- El conocimiento del lenguaje depende del formato de la pregunta: ante preguntas libres en chat, el modelo puede inventar sintaxis (`out` en lugar de `io.show`, rangos en `drum`, variables sin `@`).
- Las operaciones con cadenas de texto son el punto débil: `words`, `reverse` y `join` no se resuelven en el banco de evaluación.
- El banco de evaluación tiene solo 14 tareas, lo que limita la fiabilidad estadística de las métricas publicadas.
- La cuantización Q4_K_M degrada el conocimiento del lenguaje: el autor advierte que "Saltic se confunde" en Q4 y recomienda comparar con Q8 o BF16 ante fallos de sintaxis.
- El adaptador LoRA es un "capa fina" y el conocimiento del lenguaje se concentra en él, por lo que el ajuste es sensible a la cuantización.
- La licencia Apache 2.0 se hereda de Gemma 4 según el autor; conviene verificar los términos de uso de Gemma 4 para uso comercial en producción.
- El modelo no dispone de modo de razonamiento ni de soporte documentado de tool calling, lo que limita su uso en flujos agénticos complejos.
- Los idiomas de conversación documentados son ruso e inglés; no hay evidencia de buen rendimiento en castellano.
- El repositorio tiene 35,6 GB y 273 descargas en el momento de la consulta, con 0 likes: es un proyecto experimental de un solo autor, sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zephyr-M/saltic-coder
- Repositorio del proyecto (datos, banco y entrenamiento): https://github.com/zephyr-m/saltic-coder
- Lenguaje Saltic: https://github.com/zephyr-m/saltic
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
