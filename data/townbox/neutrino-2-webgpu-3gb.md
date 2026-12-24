# townbox/Neutrino-2-WebGPU-3GB

## Resumen

Neutrino-2-WebGPU-3GB es una conversión compacta para navegador del modelo FermionResearch/Neutrino-2, una arquitectura de mezcla de expertos (MoE) desarrollada por Fermion Research. La publica el usuario townbox como derivado independiente orientado a ejecución en WebGPU, con cuantización y poda combinadas que reducen el repositorio a 3,0 GB (aproximadamente 2,97 GB de descarga inicial con tokenizador incluido).

El objetivo es ejecutar el modelo íntegramente en un navegador de escritorio con WebGPU, algo imposible con los pesos originales en FP16. Para lograrlo, se cuantizan a 4 bits las matrices de atención, a 3 o 4 bits el embedding y la cabeza de salida, y se poda el MoE de 3.072 a 1.695 expertos. El modelo conserva un contexto de 8.192 tokens en el playground asociado y un límite de respuesta de 2.048 tokens.

Es relevante porque demuestra la línea de trabajo de compresión agresiva de modelos MoE para inferencia en cliente sin servidor, aunque con una pérdida de calidad indicada explícitamente por el autor: en 53 posiciones de teacher-forcing, el modelo reproduce el token de mayor puntuación del original en 39 de ellas, frente a 53 de 53 de la conversión más grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, derivada de FermionResearch/Neutrino-2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el router selecciona 8 expertos supervivientes por capa) |
| Longitud de contexto | 8.192 tokens en el playground; límite de respuesta 2.048 tokens |
| Tipos de cuantizacion | Atención: centros normales de 4 bits; embeddings y cabeza de salida: 3 o 4 bits; escala FP16 compartida por grupos de 128 coeficientes rotados; expansión a FP16 al cargar |
| Idiomas soportados | no disponible |
| Licencia | Fermion Community License 1.1 (license: other) |
| Formato de pesos | Shards binarios personalizados con manifest.json, SHA-256 por shard y tensor; específicos del cargador WebGPU (no GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base Neutrino-2 es un transformer con mezcla de expertos de Fermion Research con 3.072 expertos. Esta conversión aplica una poda que conserva 1.695 expertos, reutilizando sus códigos comprimidos originales, y el router selecciona 8 expertos por capa. La poda se decidió mediante estadísticas de activación sobre 31.665 tokens de calibración de código y prosa. La cabeza especulativa del modelo original se ha eliminado.

La cuantización combina matrices de atención con centros normales de 4 bits, embeddings y cabeza de salida en 3 o 4 bits, y escalas FP16 compartidas por grupos de 128 coeficientes rotados (rotación previa a la cuantización). El cargador del navegador expande estas matrices a FP16 en memoria al cargar. No se dispone de información sobre los datos de entrenamiento del modelo base, ni sobre fases de RLHF, DPO o SFT.

## Capacidades

- Generación de texto autoregresiva en inglés y, presumiblemente, otros idiomas del modelo base (no confirmados).
- Soporte de tool calling, aunque el autor advierte de llamadas a herramientas malformadas por la compresión.
- Modelo orientado a generación en navegador mediante WebGPU.
- Capacidad de código y prosa dentro del dominio de calibración (código y prosa).
- No se indica soporte multimodal, modo thinking ni audio.

## Casos de uso

- Inferencia local en navegador: aplicaciones web que necesitan generación de texto sin backend, ejecutando el modelo en la GPU del usuario con WebGPU y un requisito de 10 GB de memoria GPU/compartida libre.
- Prototipado de asistentes de código en entornos sin servidor: útil para resaltar fragmentos o generar código en el cliente, revisando siempre el código generado por la pérdida de calidad.
- Demostraciones educativas de MoE y cuantización en el navegador, usando el playground de Townbox con contexto de 8.192 tokens.
- Generación de texto de baja latencia offline en aplicaciones de escritorio basadas en navegador WebGPU.
- Asistentes de redacción de prosa corta (el dominio de calibración incluye prosa) con respuestas de hasta 2.048 tokens.
- Evaluación comparativa de técnicas de poda y cuantización de MoE en entornos de investigación sin acceso a GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta una métrica de fidelidad: en 53 posiciones con teacher-forcing sobre seis prompts de diagnóstico, el modelo reproduce el token de mayor puntuación del modelo fuente en 39 de 53 posiciones, frente a 53 de 53 de la conversión más grande.

## Requisitos de hardware

- Memoria libre de GPU o compartida: al menos 10 GB, según el autor.
- Ejecución en navegador de escritorio con soporte de WebGPU.
- Descarga inicial: aproximadamente 2,97 GB incluyendo tokenizador (repositorio de 3,0 GB).
- No cabe en GPUs de consumo de gama media por el requisito de memoria; tampoco se indica compatibilidad con GPUs de consumo concretas.
- Despliegue: cargador WebGPU personalizado incluido en el Space de Townbox; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, dado el formato binario propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El único punto de comparación citado es la "conversión más grande" del mismo modelo, que reproduce el token de mayor puntuación en 53 de 53 posiciones frente a 39 de 53 de esta versión.

| Modelo | Parametros | Contexto | Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neutrino-2-WebGPU-3GB | no disponible (1.695 de 3.072 expertos) | 8.192 tokens | 39/53 posiciones | Fermion Community License 1.1 | Hugging Face y Space de Townbox |
| Conversión más grande de Neutrino-2 | no disponible | no disponible | 53/53 posiciones | Fermion Community License 1.1 | no disponible |

## Limitaciones y advertencias

- Caída sustancial de calidad respecto al modelo fuente: 39 de 53 posiciones coincidentes con el token de mayor puntuación frente a 53 de 53 en la conversión mayor.
- Errores esperables en código generado, repeticiones, llamadas a herramientas malformadas y comportamiento menos fiable fuera del dominio de calibración (código y prosa).
- Revisar siempre el código generado antes de ejecutarlo.
- Formato de pesos específico del cargador WebGPU; no es portable a otros runtimes sin conversión.
- Contexto limitado a 8.192 tokens y respuestas a 2.048 tokens en el playground.
- Idiomas soportados no disponibles.
- Licencia Fermion Community License 1.1: restricciones comerciales no detalladas en la información disponible; consultar LICENSE.md.
- Memoria requerida de 10 GB GPU/compartida, superior a la del archivo por la expansión a FP16 en carga.
- Cabeza especulativa eliminada, por lo que no hay decodificación especulativa en esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/townbox/Neutrino-2-WebGPU-3GB
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2 (revisión referenciada: 8b242b071c7ff77d34a57c42deb4450d36ce7c27)
- Space de demostración: https://huggingface.co/spaces/townbox/artifact-neutrino-72d3d2944f80e90aaaf90289bf60f914
- Licencia: LICENSE.md en el repositorio
- Aviso original: NOTICE en el repositorio
- Licencia Apache 2.0: LICENSE-APACHE-2.0.txt en el repositorio
