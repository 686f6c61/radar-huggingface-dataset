# SadikNawazAI/sadik-ai-ollama-gemma3-270m

## Resumen

SADIK AI Ollama Pack - Gemma 3 270M es una redistribucion del modelo Gemma 3 270M de Google DeepMind en formato GGUF, empaquetado por Sadik Nawaz con un Modelfile para Ollama. No se ha realizado entrenamiento, ajuste fino, poda, fusion ni recuantizacion: el blob GGUF es byte a byte identico al que distribuye el proyecto Ollama bajo la etiqueta `gemma3:270m`, verificado mediante SHA-256. El valor del repositorio es, por tanto, de conveniencia: facilita el despliegue local del modelo base con un prompt de sistema honesto que atribuye la autoria de los pesos a Google DeepMind.

El modelo subyacente, Gemma 3 270M, es el miembro mas pequeno de la familia Gemma 3 de texto. Con 268,10 millones de parametros y un tamano de embedding de 640, cabe en unos 278 MiB en cuantizacion Q8_0, lo que lo convierte en un banco de pruebas util para inferencia local en CPU y en hardware de gama baja. Su ventana de contexto es de 32.768 tokens, aunque la calidad de respuesta decae mucho antes de alcanzar ese limite.

Es relevante ahora como ejemplo de redistribucion transparente y verificable de un modelo con licencia restrictiva (Gemma Terms of Use), y como opcion para experimentar con pipelines de Ollama, llama.cpp o LM Studio sin apenas requisitos de memoria. No debe confundirse con un asistente de proposito general: 268 millones de parametros no compiten con modelos de 7B o superiores en razonamiento, conocimiento factual ni coherencia a largo plazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only, texto) |
| Parametros totales | 268.098.176 (268,10M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0 (unica incluida en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | Gemma Terms of Use (no es licencia open source) |
| Formato de pesos | GGUF v3 (safetensors en el modelo base original) |
| Tamano de embedding / hidden | 640 |
| Tamano del archivo GGUF | 291.545.472 bytes (278,0 MiB) |
| SHA-256 del GGUF | 735af2139dc652bf01112746474883d79a52fa1c19038265d363e3d42556f7a2 |
| Modalidades | solo texto |
| Modelo base | google/gemma-3-270m |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 3, un transformer decoder-only de la familia Gemma de Google DeepMind. En esta variante de 270M los detalles internos (numero de capas, cabezas de atencion, tipo de atencion) no se detallan en la informacion proporcionada; la model card solo confirma el tamano de embedding/hidden de 640, el total de 268,10M de parametros y la ventana de contexto de 32.768 tokens. Es un modelo exclusivamente de texto: a diferencia de otras variantes de Gemma 3, esta no acepta imagenes.

El autor de la redistribucion no aporta informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de `google/gemma-3-270m`, que no se incluye en la informacion disponible. El repositorio no realiza ningun proceso de entrenamiento ni ajuste: se limita a republicar el blob GGUF oficial de Ollama, anadir un Modelfile con plantilla de chat oficial y un prompt de sistema, y documentar la procedencia con checksums. La unica "innovacion" tecnica reseñable es la verificacion de integridad por SHA-256 y la trazabilidad explicita del origen de los pesos.

## Capacidades

- Generacion de texto en ingles: completado de frases, respuestas cortas y continuaciones simples.
- Conversacion basica con plantilla de chat de Gemma 3 (`<start_of_turn>user`, `<end_of_turn>`, `<start_of_turn>model`).
- Razonamiento limitado: adecuado para tareas triviales, no para cadenas de razonamiento complejas.
- Codigo y matematicas: capacidad muy limitada por el tamano; no apto para generacion de codigo en produccion.
- Tool calling / function calling: no documentado en la informacion disponible; no se debe asumir soporte.
- Agentes y razonamiento multi-paso: no documentado; el tamano del modelo desaconseja su uso en estos escenarios.
- Multilingue: solo ingles declarado; no hay evidencia de soporte fiable en castellano u otros idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles; es un modelo solo de texto sin modo de razonamiento explicito.
- Despliegue local: compatible con Ollama, llama.cpp y LM Studio (GGUF v3 estandar).

## Casos de uso

- Pruebas de integracion de Ollama: sirve para validar que el flujo `ollama run hf.co/...` o `ollama create` funciona en una maquina antes de desplegar modelos mayores. Su tamano de 278 MiB permite iterar rapido sin consumir disco ni RAM.
- Banco de pruebas de llama.cpp en CPU: util para verificar compilaciones de llama.cpp (probado con build `b1-756aea7`) y medir tiempos de carga y generacion en hardware modesto, como el Intel Core i5-6500T sin GPU usado por el autor.
- Educacion y demostraciones: permite explicar el ciclo completo de un modelo de lenguaje (tokenizacion, plantilla de chat, generacion, cuantizacion GGUF) en talleres o clases sin necesidad de GPU.
- Prototipado de interfaces de chat: para desarrollar y depurar la capa de UI y el manejo de plantillas de turnos antes de conectar un modelo de mayor calidad.
- Validacion de pipelines de empaquetado: sirve como caso de prueba para flujos de redistribucion con verificacion SHA-256, Modelfile y atribucion de licencia, replicables con otros modelos.
- Inferencia en dispositivos con RAM muy limitada: escenarios donde 278 MiB de pesos y unos pocos cientos de MB adicionales de estado son el presupuesto maximo, aceptando la baja calidad de respuesta.
- Pruebas de regresion de prompts: para comprobar que una plantilla de sistema o un formato de prompt se aplica correctamente (por ejemplo, verificar que el modelo responde exactamente `PACK OK` ante una instruccion estricta).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta comprobaciones de funcionamiento (sanity checks) realizadas el 2026-12-10:

| Prueba | Entorno | Resultado |
|---|---|---|
| `ollama create` con Modelfile | Ollama 0.40.21, Windows 10 Pro, Intel Core i5-6500T, sin GPU | correcto |
| `ollama pull` desde el Hub + llamada a la API | mismo entorno | respuesta `HUB OK` |
| Prompt `Reply with exactly: PACK OK` | mismo entorno | respuesta `PACK OK` en 3,16 s (incluye carga del modelo) |
| Carga y generacion con llama.cpp | build `b1-756aea7`, CPU | texto generado correctamente |

Estas cifras son comprobaciones de funcionamiento, no medidas de calidad ni de throughput sostenido.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el GGUF Q8_0 ocupa 278 MiB y el estado de inferencia anade unos pocos cientos de MB adicionales en funcion del contexto.
- GPU recomendadas: ninguna en particular; cualquier GPU con al menos 1 GB de VRAM libre puede alojar los pesos, aunque no aporta ventaja significativa frente a CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.), incluso en iGPU con memoria compartida.
- Opciones de despliegue: Ollama (`ollama run hf.co/SadikNawazAI/sadik-ai-ollama-gemma3-270m` o `ollama create` con el Modelfile), llama.cpp (`llama-cli`), LM Studio (GGUF v3 estandar; no probado por el autor).
- Latencia y throughput estimados: el autor reporta 3,16 s para una respuesta corta incluyendo la carga del modelo en un i5-6500T sin GPU; no hay datos de throughput sostenido (tokens/s) en la informacion disponible.
- Requisito de disco: aproximadamente 0,3 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato en este repo |
|---|---|---|---|---|---|
| SADIK AI Ollama Pack - Gemma 3 270M (este) | 268,10M | 32.768 | texto | Gemma Terms of Use | GGUF Q8_0 |
| google/gemma-3-270m | 268,10M | 32.768 | texto | Gemma Terms of Use | safetensors (original) |
| Gemma 3 (variantes mayores, p. ej. 1B/4B) | no disponible en la informacion | no disponible | texto/multimodal segun variante | Gemma Terms of Use | no disponible |
| Alternativas de ~270M de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos verificables en la informacion proporcionada es con el modelo base original, del que este repositorio es una copia byte a byte en GGUF. No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Calidad muy limitada: con 268M de parametros cabe esperar razonamiento debil, errores factuales frecuentes y repeticiones; el propio autor lo advierte.
- Solo texto: no acepta imagenes, a diferencia de otras variantes de Gemma 3.
- Contexto: los 32.768 tokens son el limite arquitectonico, pero la calidad cae mucho antes de alcanzarlo; no es adecuado para documentos largos.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni documentado.
- Alucinacion: riesgo alto por el tamano reducido del modelo; no usar en produccion para tareas que requieran precision factual.
- Licencia: los pesos se distribuyen bajo Gemma Terms of Use, no bajo una licencia open source; se aplica la Gemma Prohibited Use Policy y hay que revisar las restricciones de uso comercial en el texto completo de LICENSE.
- Redistribucion no oficial: el repositorio no esta afiliado ni respaldado por Google DeepMind ni por Ollama; es un reempaquetado independiente.
- Tool calling y agentes: no documentados; no asumir su soporte en produccion.
- Unica cuantizacion disponible: solo Q8_0; si se necesita otra cuantizacion (Q4_K_M, Q5_K_M, etc.) hay que generarla a partir del modelo base.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares que permitan evaluar su calidad de forma objetiva.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-ollama-gemma3-270m
- Modelo base original: https://huggingface.co/google/gemma-3-270m
- Pagina de Ollama del modelo: https://ollama.com/library/gemma3
- Showcase del autor: https://huggingface.co/spaces/SadikNawazAI/sadik-ai
- Coleccion de modelos del autor: https://huggingface.co/collections/SadikNawazAI/sadik-ai-portable-local-models-6b1a5e75bf53a610288ea1ad
- Licencia Gemma Terms of Use: incluida en el archivo `LICENSE` del repositorio
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
