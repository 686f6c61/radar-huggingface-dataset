# OrbitLabsCo/MiniCPM5-15B-A2.5B

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) dispersa desarrollado por OrbitLabsCo dentro de la familia MiniCPM5. Con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, esta disenado especificamente para su despliegue en dispositivos de borde (telefonos y PC), manteniendo capacidades de agente y codigo propias de modelos mucho mayores.

El modelo se posiciona como una base eficiente para agentes on-device, compatible con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy. Segun la model card, alcanza 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso de memoria, lo que lo situa en el rango de inferencia local viable.

Su relevancia actual radica en la combinacion de densidad de capacidad (rendimiento superior a Qwen3.6-35B-A3B con menos de la mitad de parametros totales, segun el autor) y un enfoque explicito en privacidad, al mantener los datos del usuario en el dispositivo. La model card tambien declara resultados de nivel de medalla de oro en competiciones matematicas (CMO 2026 e IMO 2026 en autoevaluacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) dispersa, transformer |
| Parametros totales | 15B |
| Parametros activos | 2.5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE dispersas: 15B parametros totales con 2,5B activos por token. La model card menciona que, sobre la base de LES 1.0, el modelo introduce un entrenamiento nativo de prefetch-routing que mejora la precision de prediccion de expertos en aproximadamente un 11% de media, lo que se traduce en una mejora directa de la velocidad de decodificacion en dispositivos con memoria limitada.

El entrenamiento utiliza un conjunto de datos compuesto por openbmb/Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT de agente y de RL sugiere fases de ajuste supervisado orientadas a tareas agenticas y un posterior refinamiento por refuerzo. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en la final del CMO 2026 con 123/126 y puntuacion de 32 en autoevaluacion del IMO 2026 (umbral de oro: 29).
- Capacidades de agente de codigo y de trabajo general, compatible con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling (etiqueta explicita en la model card).
- Razonamiento multi-paso y flujos de agente multi-turno.
- Capacidades multilingues limitadas a ingles y chino.
- Inferencia on-device con decodificacion a 52 tokens/s en iPhone 18 Pro Max (sin restriccion de memoria) y 30 tokens/s con ~3 GB de memoria.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Agentes de codigo en local: el modelo puede integrarse en arneses tipo Claude Code o Codex sobre un PC o telefono para asistir en edicion, refactorizacion y generacion de codigo sin enviar el codigo fuente a la nube, gracias a sus 2,5B parametros activos y su soporte de tool calling.
- Asistentes personales con privacidad estricta: al ejecutarse on-device con ~3 GB de memoria, permite gestionar conversaciones y tareas del usuario (correo, calendario, notas) manteniendo los datos en el dispositivo.
- Tutoria matematica interactiva: su rendimiento de nivel olimpico (CMO/IMO) lo hace adecuado para explicar y resolver problemas de matematicas paso a paso en aplicaciones educativas locales.
- Automatizacion de tareas de trabajo en movil: con compatibilidad con WorkBuddy y DeepSeek Harness, puede orquestar flujos multi-paso (busqueda, resumen, redaccion) en un telefono sin conexion a servicios externos.
- Procesamiento de documentos en chino e ingles: generacion de resumenes y extraccion de informacion en ambos idiomas en entornos de borde, util para aplicaciones de oficina sin conectividad.
- Prototipado de agentes en hardware de consumo: desarrolladores pueden desplegar el modelo en PC con GPU consumer para iterar sobre disenos de agente antes de pasar a produccion.
- Filtrado y clasificacion de texto en el dispositivo: tareas de moderacion o etiquetado que requieren baja latencia y no pueden depender de la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primero entre modelos de menos de 20B (segun el autor) |
| CMO 2026 (final oficial) | 123/126 | Certificacion de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Umbral de oro: 29 |
| Decodificacion en iPhone 18 Pro Max | 52 tokens/s | Sin restriccion de memoria |
| Decodificacion en iPhone 18 Pro Max | 30 tokens/s | Con ~3 GB de memoria |

La model card afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, pero no se proporcionan las puntuaciones numericas desglosadas de esa comparacion en la informacion disponible. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 2,5B parametros activos, la inferencia requiere cargar los pesos de los expertos relevantes, por lo que el consumo depende del esquema de offloading. La model card cita ~3 GB de memoria en iPhone 18 Pro Max.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, una RTX 4090 (24 GB) o A100/H100 serian suficientes para inferencia completa en precision reducida, aunque no se confirma.
- Cabe en GPU consumer: probablemente si, dado el tamano total de 15B y los 2,5B activos, pero no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restriccion de memoria; 30 tokens/s con ~3 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | 2.5B | no disponible | Apache 2.0 | Primero en AA-Index <20B segun autor |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible | Superado por MiniCPM5 en capacidad global segun el autor |
| Qwen3.5-35B-A3B | 35B | 3B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Gemma-4-26B-A4B-it | 26B | 4B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| LFM2.5-24B-A2B | 24B | 2B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Nemotron-Lightning-30B-A3B | 30B | 3B | no disponible | no disponible | Incluido en el radar comparativo del autor |

Los datos de los modelos comparables provienen unicamente de la model card del autor; no se dispone de sus especificaciones completas ni de sus puntuaciones numericas en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- La model card no especifica la longitud de contexto, lo que impide evaluar su idoneidad para tareas de contexto largo pese a la etiqueta "long-context".
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas ni mitigaciones especificas.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Los resultados de IMO 2026 son de autoevaluacion del autor, no de una evaluacion independiente.
- La afirmacion de liderazgo en AA-Index y la superioridad frente a Qwen3.6-35B-A3B provienen del propio autor y no se han verificado de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos de los datasets de entrenamiento (openbmb/UltraData) por si imponen restricciones adicionales.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se especifican formatos de cuantizacion ni pesos GGUF, lo que puede limitar el despliegue en herramientas de inferencia local habituales.

## Enlaces

- Hugging Face: https://huggingface.co/OrbitLabsCo/MiniCPM5-15B-A2.5B
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Paper adicional: https://arxiv.org/abs/2602.09003
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
