# UraionLabs/Uraion-Cyber-Preview-GGUF

## Resumen

Uraion Cyber Preview es un ajuste fino de tipo mixture-of-experts (MoE) orientado a tareas de seguridad y análisis de código, desarrollado por Uraion Labs. Parte de un checkpoint base público de la familia Qwen 3.5 (35B-A3B) y aplica una ronda de entrenamiento de preferencias on-policy fusionada directamente en los pesos base. El resultado es un modelo de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, distribuidos en 256 expertos con 8 enrutados por token, y una ventana de contexto de 262.144 tokens.

La relevancia del modelo radica en su especialización: no es un modelo generalista, sino una herramienta pensada para leer, explicar y razonar sobre código con un sesgo hacia el dominio de la seguridad (detección de vulnerabilidades, análisis de parches, respuesta a incidentes). El repositorio que nos ocupa es la exportación cuantizada a Q4_K_M en formato GGUF para llama.cpp, un único fichero de 21,2 GB que permite ejecutar el modelo en hardware más modesto que el BF16 original.

Esta ficha describe la variante GGUF Q4_K_M, que mantiene el tokenizador y la plantilla de chat originales sin modificar, pero descarta las cabezas de predicción next-N y no incorpora cabeza especulativa. La licencia es MIT, lo que facilita su uso comercial, aunque el autor advierte explícitamente que se trata de una versión preview sin cualificación de release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal/completa), familia Qwen 3.5 |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B por token (8 de 256 expertos enrutados) |
| Longitud de contexto | 262.144 tokens (límite arquitectónico) |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B parámetros totales con aproximadamente 3B activos por token, sobre una arquitectura híbrida que combina atención lineal y atención completa. El checkpoint base pertenece a la familia Qwen 3.5-35B-A3B de Alibaba, de la que hereda el tokenizador, la plantilla de chat y la torre de visión (no probada ni recomendada en esta exportación). Sobre ese base, Uraion Labs aplicó una ronda de entrenamiento de preferencias on-policy cuyos pesos se fusionaron en el modelo final, sin que se detallen en la información disponible el volumen de tokens, la composición del dataset ni la metodología exacta de RLHF/DPO.

La exportación GGUF se cuantizó una sola vez a Q4_K_M con cuatro hilos y sin matriz de importancia (importance matrix), y se eliminaron las cabezas de predicción next-N. Por tanto, no hay cabeza especulativa ni soporte para decodificación especulativa con draft/MTP. La plantilla de chat embebida es la original de Qwen y es la que abre el bloque de razonamiento (etiquetas think) y define el formato de llamada a herramientas; el autor insiste en usar `--jinja` en llama.cpp para que se aplique correctamente.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento explícito (etiquetas think) separado de la respuesta final.
- Análisis y explicación de código: lectura de fragmentos, detección de patrones sospechosos y explicación de parches.
- Tareas de seguridad: clasificación de pares vulnerables (estilo PrimeVul), respuesta a preguntas de inteligencia de amenazas (CTI MCQ) y análisis de código que "parece correcto" pero no lo es.
- Generación de código (HumanEval y HumanEval+ evaluados en esta exportación).
- Soporte de tool calling / function calling mediante la plantilla de chat original (BFCL reportado en el modelo padre, no revalidado en este fichero).
- Capacidades de agente multi-paso (episodios de agente reportados en la versión V1.0, no en esta preview).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: la torre de imagen existe en el base, pero no está probada ni recomendada en esta exportación.

## Casos de uso

- Revisión de código en pipelines de CI/CD: el modelo puede analizar diffs y parches para señalar construcciones propensas a vulnerabilidades antes de fusionar, aprovechando su especialización en seguridad y su contexto de hasta 262K tokens para abarcar ficheros completos o varios módulos.
- Triaje de alertas de seguridad: clasificar y priorizar hallazgos de escáneres, explicando el riesgo en lenguaje natural y descartando falsos positivos, gracias a su entrenamiento sobre pares vulnerables.
- Asistente de respuesta a incidentes: resumir trazas, logs y fragmentos de código sospechoso en conversaciones multi-turno con contexto largo, manteniendo el hilo del incidente.
- Generación y corrección de código en entornos de desarrollo: completar funciones, escribir tests y corregir errores, con un rendimiento medido de 95,1% en HumanEval base y 90,2% en HumanEval+ en esta cuantización.
- Formación y concienciación en seguridad: explicar por qué un fragmento de código es inseguro, con razonamiento paso a paso visible, útil para materiales didácticos y revisiones internas.
- Despliegue local en estaciones de trabajo con GPU de 24-48 GB: al ser un único GGUF de 21,2 GB, permite servir un modelo de 35B en hardware de gama alta consumer o profesional sin infraestructura de datacenter.
- Servidor compatible con OpenAI: mediante `llama-server` se expone un endpoint en :8000 que puede integrarse en herramientas existentes que hablan la API de OpenAI.

## Benchmarks y rendimiento

Resultados medidos sobre este fichero Q4_K_M (799 tareas primarias, semilla `public-final-0`, temperatura 1.0 / top_p 0.95 / top_k 20, salida máxima 8.192 tokens, razonamiento máximo 1.024 tokens, llama.cpp sobre GPU de 96 GB):

| Benchmark | Items | Este fichero (Q4_K_M) | Padre BF16 | Base sin entrenar |
|---|---:|---:|---:|---:|
| PrimeVul (pares filtrados) | 335 | 295 (88,1%) | 296 (88,4%) | 290 (86,6%) |
| CTI MCQ | 300 | 220 (73,3%) | 217 (72,3%) | 223 (74,3%) |
| HumanEval base | 164 | 156 (95,1%) | 156 (95,1%) | 157 (95,7%) |
| HumanEval+ | 164 | 148 (90,2%) | 147 (89,6%) | 148 (90,2%) |

El autor advierte que la comparación mezcla backend (vLLM con BF16 frente a llama.cpp con Q4_K_M) y precisión, por lo que las diferencias no son atribuibles solo a la cuantización. No se probaron en este fichero IFEval ni BFCL (el padre reporta 78,93% prompt-strict en IFEval y 89,75% en BFCL, que no se transfieren), ni ejecuciones a contexto máximo, ni GPU de portátil o de 24 GB.

## Requisitos de hardware

- VRAM estimada: 21,2 GB solo para los pesos; hay que sumar la memoria de la caché KV, que crece con la longitud de contexto. Para 32K tokens conviene presupuestar bastante por encima de los 21,2 GB.
- GPU recomendadas: el autor midió sobre una GPU de 96 GB (clase A100/H100). Para uso práctico, una GPU de 48 GB (A6000, L40S) o de 80 GB ofrece margen cómodo.
- GPU consumer: no verificado. El autor indica explícitamente que no se ha probado en portátil ni en tarjeta de 24 GB; con 24 GB el modelo no cabe entero en VRAM y requeriría offload parcial a RAM, con la consiguiente caída de velocidad.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`) con `--jinja` y `-ngl 99`; también es compatible con endpoints estilo OpenAI a través de `llama-server`.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo.
- No habilitar draft/MTP: el fichero no tiene cabeza especulativa, por lo que las flags de decodificación especulativa fallarán o no harán nada útil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uraion Cyber Preview (Q4_K_M) | ~35B totales, ~3B activos | 262.144 | MIT | GGUF | Especializado en seguridad y código; preview |
| Qwen 3.5-35B-A3B (base) | ~35B totales, ~3B activos | 262.144 | según Qwen | safetensors y GGUF | Base pública; generalista; sin el ajuste de seguridad |
| Modelos MoE de ~30-35B de otras familias | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación más directa es con el checkpoint base Qwen 3.5-35B-A3B, del que hereda arquitectura, tokenizador y plantilla. Frente a él, Uraion Cyber añade una ronda de preferencias orientada a seguridad y código, con mejoras marginales en PrimeVul y CTI MCQ y prácticamente idénticas en HumanEval. No se dispone de datos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Versión preview: una sola ronda de entrenamiento, evidencia de benchmark con una única semilla y sin cualificación de release.
- Cuantización 4-bit: pierde fidelidad de forma generalizada y especialmente en tareas de cola larga; hay que validar sobre el caso de uso propio antes de depender de ella.
- Salida de seguridad como primer borrador: el modelo lee y explica código, pero no sustituye a un escáner, una auditoría o un revisor humano, y puede explicar con confianza código plausible pero incorrecto.
- Sin identidad aprendida: al ser un ajuste fino de un checkpoint público, no se identifica de forma fiable como "Uraion".
- Contexto: 262.144 tokens es el límite arquitectónico, pero el autor no ha ejecutado este fichero a esa longitud; el límite práctico vendrá antes por la memoria de la caché KV.
- Visión: la torre de imagen del base no está probada ni recomendada; no se hace ninguna afirmación sobre entrada de imágenes.
- IFEval y BFCL no revalidados en este fichero: los resultados del padre no se transfieren automáticamente.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías; conviene revisar el fichero LICENSE del modelo base para atribuciones de Qwen.
- Riesgo de alucinación en explicaciones de código y en respuestas de seguridad, especialmente con contexto muy largo o entradas ambiguas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/UraionLabs/Uraion-Cyber-Preview-GGUF
- Modelo base BF16: https://huggingface.co/UraionLabs/Uraion-Cyber-Preview
- Versión V1.0: https://huggingface.co/UraionLabs/Uraion-Cyber-V1.0
- Licencia: https://huggingface.co/UraionLabs/Uraion-Cyber-Preview/blob/main/LICENSE
- Web de Uraion Labs: https://www.uraionlabs.com/
- Fichero Q4_K_M: https://huggingface.co/UraionLabs/Uraion-Cyber-Preview-GGUF/blob/main/Uraion-Cyber-Q4_K_M.gguf
- Base arquitectónica (Qwen 3.5-35B-A3B): https://huggingface.co/Qwen/Qwen3.5-35B-A3B
