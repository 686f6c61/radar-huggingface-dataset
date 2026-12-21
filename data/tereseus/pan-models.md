# Tereseus/pan-models

## Resumen

PAN Models es un repositorio de Hugging Face publicado por el usuario Tereseus que agrupa dos modelos pequeños en formato GGUF destinados a un sistema personal de IA distribuida denominado ΠAN (Personal AI Network), que se ejecuta sobre ordenadores propios sin dependencia de la nube. Los dos artefactos principales son `pan-syrinx-r18.gguf`, un modelo de voz de 1,7B parámetros cuantizado en Q5_K_M derivado de Liquid AI LFM3, y `pan-gemma-r18.gguf`, un modelo de respuesta cuantizado en Q4_K_M derivado de Google Gemma 4 E2B. El repositorio incluye además ficheros Modelfile para Ollama y un listado de checksums SHA256.

El propósito declarado es cubrir dos funciones concretas dentro de un hub local: Syrinx actúa como capa de decisión de voz, determina si una frase va dirigida a ΠAN y responde con una oración hablada breve o permanece en silencio; el modelo basado en Gemma responde a las preguntas que el modelo de voz le eleva. Ambos se distribuyen como builds públicos verificados el 19 de diciembre de 2026 para descartar datos personales del usuario original.

La relevancia del repositorio es limitada pero concreta: muestra un patrón de despliegue doméstico con modelos de 1,7B–2B parámetros cuantizados para CPU o GPU de consumo, con licencias mixtas (LFM Open License v1.0 y Apache 2.0) y flujo de integración vía Ollama. Los metadatos del Hub indican 4.647.450.147 parámetros totales en pesos y un tamaño de repositorio de 4,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos derivados de LFM3 y Gemma 4 E2B, sin detalle de arquitectura en la información proporcionada) |
| Parametros totales | 4.647.450.147 (metadatos del Hub, agregado del repositorio); Syrinx: 1,7B; pan-gemma: no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M (pan-syrinx-r18) y Q4_K_M (pan-gemma-r18) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0-and-apache-2.0 (LFM Open License v1.0 para Syrinx; Apache 2.0 para pan-gemma) |
| Formato de pesos | GGUF; ficheros Modelfile para Ollama |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Syrinx es un derivado de Liquid AI LFM3 (1,7B parámetros) al que el proyecto PAN aplicó un ajuste fino sobre su parte lingüística, fusionó el adaptador resultante y cuantizó a Q5_K_M. pan-gemma es un derivado de Google Gemma 4 E2B, también ajustado y fusionado, cuantizado a Q4_K_M. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable no está en la arquitectura sino en el patrón de orquestación: un modelo pequeño de decisión de voz (Syrinx) que filtra y enruta hacia un segundo modelo de respuesta (pan-gemma), ambos ejecutados localmente mediante Ollama. El repositorio incorpora ficheros Modelfile que describen cómo Ollama debe cargar cada modelo (`ollama create <name> -f <name>.Modelfile`) y un fichero `SHA256SUMS.txt` que PAN Setup utiliza para verificar la integridad de cada descarga.

## Capacidades

- Decisión de activación por voz: Syrinx escucha una línea de conversación, determina si va dirigida a ΠAN y responde con una oración hablada corta o guarda silencio.
- Respuesta a preguntas: pan-gemma responde a las consultas que el modelo de voz le transfiere.
- Generación de texto conversacional en formato GGUF compatible con llama.cpp y Ollama.
- Ejecución local sin nube: ambos modelos están pensados para correr en el hub propio del usuario.
- Integración vía Ollama mediante Modelfile incluidos en el repositorio.
- Verificación de integridad de descargas mediante checksums SHA256.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio nativo ni multilingüismo explícito.

## Casos de uso

- Asistente de voz doméstico con activación por frase: Syrinx filtra las intervenciones para decidir si la frase se dirige a ΠAN, evitando respuestas no solicitadas y reduciendo el consumo al permanecer en silencio cuando no corresponde.
- Enrutado en dos etapas en un hub local: Syrinx actúa como primera capa de decisión y pan-gemma como segunda capa de respuesta, un patrón que permite separar la lógica de activación de la generación de contenido en dos modelos pequeños.
- Despliegue en hardware de consumo: al estar cuantizados en Q5_K_M (1,7B) y Q4_K_M, ambos caben en GPU de gama media o incluso en CPU con llama.cpp, lo que facilita ejecutarlos en ordenadores personales sin aceleradores de datacenter.
- Automatización de respuestas breves por voz: el formato de salida de Syrinx (una oración hablada corta) encaja en interfaces de voz de baja latencia donde no se requiere una respuesta extensa.
- Integración con Ollama en flujos de desarrollo: los Modelfile permiten crear los modelos con un comando y servirlos mediante la API compatible de Ollama, útil para prototipos de asistentes personales.
- Verificación de despliegue reproducible: el fichero SHA256SUMS.txt permite que un instalador (PAN Setup) valide cada descarga antes de ejecutarla, un requisito habitual en despliegues distribuidos en máquinas de usuarios finales.
- Base para ajuste fino adicional: al ser derivados fusionados y cuantizados, sirven como punto de partida para quien quiera adaptar un modelo de 1,7B–2B a una tarea concreta de decisión o respuesta breve.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Syrinx (1,7B en Q5_K_M): aproximadamente 1,2–1,5 GB de pesos, más overhead de contexto; cabe holgadamente en GPU de consumo.
- VRAM estimada para pan-gemma (Q4_K_M, tamaño de parámetros no disponible): el repositorio completo ocupa 4,7 GB, por lo que el modelo individual debería caber en torno a 2–3 GB según el tamaño real de Gemma 4 E2B.
- GPU recomendadas: no se especifican en la documentación; por tamaño, cualquier GPU con 4–8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente, y también es viable en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: Ollama (Modelfile incluidos), llama.cpp (formato GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PAN Models (Syrinx + pan-gemma) | 1,7B (Syrinx); pan-gemma no disponible; 4,65B agregado en el repo | No disponible | LFM Open License v1.0 + Apache 2.0 | Hugging Face (Tereseus/pan-models), GGUF |
| Liquid AI LFM3 (base de Syrinx) | 1,7B | No disponible | LFM Open License v1.0 | Disponible por Liquid AI |
| Google Gemma 4 E2B (base de pan-gemma) | No disponible | No disponible | Apache 2.0 | Disponible por Google |
| Modelos GGUF de 1–3B para Ollama (p. ej. familias Llama, Qwen, Phi) | 1–3B | Variable | Variable | Ampliamente disponibles en Ollama |

La comparativa se limita a los modelos base declarados, ya que no se han publicado métricas de rendimiento de los derivados de PAN que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que el rendimiento real de los modelos ajustados frente a sus bases es desconocido.
- La licencia de Syrinx (LFM Open License v1.0) incluye una sección 5 con restricciones para uso comercial, especialmente para organizaciones con ingresos anuales de 10 millones de USD o más; es obligatorio conservar la licencia y los avisos al redistribuir.
- pan-gemma se distribuye bajo Apache 2.0, con obligaciones de atribución a Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para tareas multilingües o de contexto largo.
- Los modelos están orientados a un caso de uso muy específico (decisión de voz y respuesta breve en un hub personal), por lo que su generalización a otras tareas no está garantizada.
- Al ser builds públicos verificados para eliminar datos personales del usuario original, existe el riesgo residual de que el ajuste fino haya introducido sesgos o comportamientos no documentados.
- No se especifica si los modelos soportan tool calling, agentes o razonamiento multi-paso; debe asumirse que no de forma nativa.
- La fecha de creación del repositorio (diciembre de 2026) y la referencia a Gemma 4 E2B y LFM3 deben tratarse con cautela, ya que no se dispone de información independiente que confirme esos modelos base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tereseus/pan-models
- Licencia LFM: https://huggingface.co/Tereseus/pan-models/blob/main/LICENSE-LFM
- Código y releases de ΠAN: https://github.com/Tereseus/pan-releases
