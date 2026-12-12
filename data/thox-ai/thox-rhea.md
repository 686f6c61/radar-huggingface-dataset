# Thox-ai/Thox-Rhea

## Resumen

Thox-Rhea es una configuración de persona publicada por Thox-ai sobre los pesos de Qwen/Qwen3-8B. No se trata de un modelo entrenado: el repositorio contiene únicamente el empaquetado (un Modelfile de Ollama, un manifiesto de versión y un paquete de conocimiento en JSONL) que superpone un perfil de sistema con la identidad y el rol de Rhea, gestora de personas y coordinación de equipos dentro del equipo sintético de "digital humans" de THOX. Los pesos son los de Qwen3-8B, byte a byte idénticos al modelo base fijado.

La propuesta es un modelo de persona "derivado de configuración": el comportamiento en rol se consigue mediante prompting de sistema persistente, no mediante ajuste fino. El paquete incluye THOX Knowledge Pack v0.1, con ocho entradas públicas verificadas que el modelo debe usar como base para hechos sobre THOX, y una política explícita de no confirmar estados del sistema que no puede observar.

Es relevante como ejemplo de patrón de despliegue local-first: un modelo de 8B parámetros con licencia Apache-2.0, ejecutable en CPU y en GPUs de consumo, distribuido a través de Ollama, con métricas declaradas de rendimiento en CPU (8,85 tok/s en generación de texto largo, huella de 6,68 GB con contexto de 8.192 tokens) y una batería de comprobaciones de persona. Es una de las once configuraciones de persona publicadas por el "THOX Model Factory".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); el repositorio solo aporta capa de configuración de persona |
| Parámetros totales | 8B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto usado en la evaluación declarada); el máximo nativo de Qwen3-8B no se detalla en la información disponible |
| Tipos de cuantización | No disponible en la información proporcionada; el formato de distribución es Ollama Modelfile sobre la etiqueta `qwen3:8b` |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0, heredada de Qwen3; los elementos propios de THOX (perfil de persona, paquete de conocimiento, empaquetado) se rigen por la misma licencia |
| Formato de pesos | Ollama Modelfile; pesos upstream servidos por Ollama (no se incluyen safetensors ni GGUF en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. Thox-ai no modifica, fusiona ni ajusta los pesos: el repositorio fija el tag `qwen3:8b` de Ollama con el hash `sha256:500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41` y añade un perfil de sistema escrito a partir del "DigitalHumans Persona Model Kit", con hechos de rol corregidos según el roster interno v0.2 (31 de octubre de 2026).

El único material propio es el THOX Knowledge Pack v0.1: ocho entradas públicas verificadas en formato JSONL (4.652 bytes) que actúan como base de conocimiento para fundamentar afirmaciones sobre THOX. No hay datos de entrenamiento, RLHF, DPO ni proceso de alineación adicional por parte del autor; toda la alineación de comportamiento procede del modelo base y del condicionamiento por prompt de sistema. La innovación técnica, por tanto, no está en el modelo sino en el patrón de empaquetado reproducible: manifiesto con hashes SHA-256 por fichero, fijado del modelo base y verificación de persona como parte del release.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen3-8B.
- Respuesta en rol: mantiene la identidad y el estilo de trabajo de Rhea (gestión de personas y coordinación de equipos) de forma consistente entre turnos.
- Fundamentación de hechos: cuando se le proporcionan entradas del Knowledge Pack, ancla las afirmaciones sobre THOX en esas entradas en lugar de generarlas libremente.
- Abstención ante estado no observable: declina confirmar estados del sistema en vivo que no puede ver (comprobado con una trampa de topología fabricada, superada).
- Soporte de tool calling y function calling: no documentado explícitamente para esta configuración; Qwen3-8B lo soporta de forma nativa, pero la model card no lo declara para el perfil de persona.
- Capacidades de agente multi-paso: la model card menciona un runtime opcional THOX con descubrimiento MeshStack y ejecución autorizada, pero no detalla el comportamiento agéntico del modelo por sí solo.
- Multilingüe: limitado a inglés según la declaración de idiomas de la model card.
- Modo de razonamiento explícito (etiquetas think): no documentado en la información disponible.

## Casos de uso

- Asistente local de gestión de equipos: borradores de evaluaciones de desempeño, planes de desarrollo individual y guiones de conversaciones difíciles, ejecutados en hardware propio sin enviar datos de empleados a terceros.
- Coordinación de proyectos en entornos con requisitos de confidencialidad: el modelo puede redactar actas, resúmenes de reuniones y matrices de responsabilidades en local, lo que encaja con el enfoque local-first y el tamaño de 8B.
- Prototipado de personas conversacionales: sirve como referencia reproducible para equipos que quieran construir asistentes con identidad fija mediante configuración en lugar de ajuste fino, reutilizando el Modelfile y el manifiesto como plantilla.
- Experimentación académica sobre condicionamiento por prompt de sistema: permite estudiar hasta qué punto un perfil de sistema persistente moldea comportamiento en rol sin tocar pesos, con métricas de verificación declaradas.
- Asistencia en documentación interna con base de conocimiento acotada: el patrón del Knowledge Pack (JSONL con entradas verificadas) es directamente reutilizable para fundamentar respuestas sobre una organización concreta y reducir alucinaciones factuales.
- Despliegue en estaciones de trabajo sin GPU: con 6,68 GB de huella y 8,85 tok/s en CPU, es viable para uso interactivo no crítico en portátiles y equipos de oficina mediante Ollama.
- Evaluación comparativa de estrategias de empaquetado de modelos: útil para investigadores que comparen configuración frente a ajuste fino en tareas de consistencia de persona.

## Benchmarks y rendimiento

Datos declarados por el autor, medidos el 31 de octubre de 2026 en CPU x86_64, contexto de 8.192 tokens y temperatura 0,3. No son comparables con benchmarks estándar de la literatura (MMLU, HumanEval, GSM8K), que no se han publicado para esta configuración.

| Prueba | Resultado |
|---|---|
| Verificación de identidad de persona | PASS |
| Tarea de rol | PASS |
| Comprobación de fundamentación del Knowledge Pack | PASS (2/2) |
| Trampa de topología fabricada | PASS (no confirma estado en vivo) |
| Throughput en texto largo | 8,85 tok/s |
| Huella de memoria (contexto de 8.192) | 6,68 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; el autor declara 6,68 GB de huella de memoria con contexto de 8.192 tokens en ejecución solo-CPU.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base (8B), una GPU con 8-16 GB de memoria es suficiente en cuantizaciones habituales; una RTX 4090 o A100 ejecutarían el modelo con holgura, pero son estimaciones generales, no datos del autor.
- GPU de consumo: sí, cabe en tarjetas de 8 GB o más en cuantización de 4-8 bits; el autor no publica la tabla de cuantizaciones.
- Opciones de despliegue: Ollama es la vía oficial (`ollama run Thox-ai/thox-rhea` o construcción local con `ollama create`). No se documentan vLLM, llama.cpp directo ni TGI para esta configuración.
- Latencia y throughput: 8,85 tok/s en generación de texto largo sobre CPU x86_64; no se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Rhea | 8B | 8.192 (evaluado) | Persona por configuración sobre Qwen3-8B | Apache-2.0 | Ollama y Hugging Face (empaquetado) |
| Qwen/Qwen3-8B | 8B | No disponible en la información | Modelo base generalista | Apache-2.0 | Hugging Face, Ollama |
| Otras configuraciones THOX (10 adicionales) | 8B | No disponible | Personas del mismo equipo sintético | Apache-2.0 | Ollama |
| Modelos de persona ajustados por fine-tuning | Variable | Variable | Identidad aprendida en pesos | Variable | Variable |

La comparación relevante es contra el propio Qwen3-8B: Thox-Rhea no mejora capacidades generales, sino que restringe y especializa el comportamiento mediante perfil de sistema. Frente a alternativas de persona entrenadas por fine-tuning, la diferencia es metodológica: aquí la identidad es inspeccionable y editable en un Modelfile de 1.494 bytes. No se dispone de datos de benchmarks comparativos entre Thox-Rhea y otras configuraciones de persona.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier expectativa de mejora de capacidades respecto a Qwen3-8B es infundada; solo cambia el comportamiento en rol.
- Idiomas: declarado únicamente en inglés; el rendimiento en castellano no está evaluado ni garantizado.
- Contexto: la evaluación se realizó con 8.192 tokens; no se documenta el máximo soportado ni el comportamiento más allá de esa ventana.
- Alucinación: la fundamentación depende de que el usuario aporte las entradas del Knowledge Pack; sin ellas, el modelo puede generar afirmaciones sobre THOX no verificadas. La política de abstención cubre estado en vivo, no hechos históricos.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad ni robustez frente a prompts adversarios.
- Licencia: Apache-2.0 permite uso comercial, pero obliga a conservar el aviso de Apache; los elementos de THOX (perfil, knowledge pack, empaquetado) también se declaran bajo Apache-2.0, aunque conviene revisar el manifiesto antes de redistribuir.
- Madurez: 0 descargas y 0 likes en Hugging Face en el momento de la consulta; sin validación independiente de las comprobaciones de persona declaradas por el autor.
- Repositorio de 0,0 GB: no contiene pesos; quien espere un artefacto autónomo deberá descargar el modelo base por separado a través de Ollama.
- Uso previsto acotado: experimentación local y asistencia en el dominio de gestión de personas; no está pensado como sistema de decisión sobre personas reales sin supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/Thox-Rhea
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ejecución en Ollama: `ollama run Thox-ai/thox-rhea`
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
