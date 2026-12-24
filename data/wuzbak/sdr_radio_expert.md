# Wuzbak/sdr_radio_expert

## Resumen

`Wuzbak/sdr_radio_expert` no es un modelo de pesos entrenados, sino la definición declarativa (charter) de un agente conversacional de la plataforma AxiomZero, publicada por el autor Wuzbak. El artefacto versionado es un fichero `agent.jsonc` que describe el comportamiento del agente, acompañado de un `MANIFEST.json` con su hash SHA-256 para verificar la correspondencia con la copia ejecutada en producción.

El agente actúa como experto de dominio del SDR Radio Console, una consola de radio web multi-banda con receptores WebSDR, catálogo global de emisoras, streams de internet y el sistema PsiCat Radio con DJ autónomo. La tarea que cubre es asistir al usuario a sintonizar emisoras, localizarlas en el catálogo y comprender conceptos de propagación radioeléctrica.

Su relevancia es limitada pero ilustrativa de una tendencia: publicar en Hugging Face agentes definidos por especificación textual y no por parámetros, con trazabilidad criptográfica. No hay arquitectura neuronal, tamaño ni ventana de contexto asociados al repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (definición declarativa de agente, sin pesos) |
| Parámetros totales | no disponible (no aplica) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (etiquetada como `other` en Hugging Face) |
| Formato de pesos | no disponible; los artefactos son `agent.jsonc` y `MANIFEST.json` |
| Biblioteca | axiomzero-agent |
| Pipeline | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay red neuronal: el repositorio contiene un charter en texto JSONC que define identidad, dominio y reglas del agente dentro de AxiomZero. La inferencia real la realiza el runtime de la plataforma (`axiomzero-agent`) en el servidor `axiomzerospc.org`, que enlaza además con un Space espejo en Hugging Face (`Wuzbak/axiomzero-webspace`).

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineamiento como RLHF o DPO, porque no hay entrenamiento. La innovación técnica declarada es la trazabilidad: el `MANIFEST.json` permite cotejar el SHA-256 de la definición publicada con la que se ejecuta, algo que los autores presentan como garantía de reproducibilidad de agentes.

## Capacidades

- Asistencia a la sintonización manual y guiada en una consola de radio web multi-banda.
- Búsqueda y localización de emisoras dentro de un catálogo global de broadcast.
- Explicación de conceptos de propagación radioeléctrica aplicados a la recepción.
- Interpretación de receptores WebSDR y de streams de internet en la consola.
- Integración con el sistema PsiCat Radio de DJ autónomo (asistencia al usuario en esa interfaz).
- Las capacidades genéricas de razonamiento, código, matemáticas, visión, tool calling o modo thinking no están documentadas en la información disponible y dependen del runtime propietario de AxiomZero.

## Casos de uso

- Orientación a nuevos usuarios aficionados a la radio: el agente explica la diferencia entre un WebSDR público y un stream de internet y guía la primera sintonización en la consola.
- Descubrimiento de emisoras internacionales: ante una consulta sobre emisiones en una banda y región concretas, el agente consulta el catálogo global y sugiere frecuencias y horarios.
- Diagnóstico de recepción: apoyo a la interpretación de por qué una señal no llega en un momento del día, usando explicaciones de propagación.
- Educación técnica: resolución de dudas sobre bandas, modulaciones y condiciones ionosféricas en el contexto de la consola, no como manual generalista.
- Asistencia en el uso de PsiCat Radio: ayuda a los usuarios a entender el comportamiento del DJ autónomo y las opciones de programación.
- Integración en flujos de agente de la propia plataforma AxiomZero: el charter está pensado para versionarse y ejecutarse en el runtime `axiomzero-agent`, permitiendo despliegues reproducibles con verificación por hash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplicable; el repositorio no contiene pesos. La inferencia la ejecuta la plataforma AxiomZero, no el hardware del usuario.
- GPU: no disponible; el modelo subyacente del runtime no se documenta.
- Cabe en GPU de consumo: no aplica al artefacto publicado.
- Opciones de despliegue: `axiomzero-agent` (librería declarada) y el Space espejo `Wuzbak/axiomzero-webspace`. vLLM, llama.cpp, Ollama o TGI no están soportados explícitamente, al no haber pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/sdr_radio_expert | Charter de agente (texto JSONC) sin pesos | no aplica | no disponible | defensive-public-commons | Hugging Face |
| Modelos de dominio radio amateur (p. ej. fine-tunes instruct) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Agentes genéricos tipo tool calling sobre LLM base | pesos + system prompt | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no hay pesos, por lo que la calidad final depende del runtime propietario y no puede evaluarse ni cuantizarse de forma independiente.
- La licencia `defensive-public-commons` (declarada como `other`) no detalla en el README los términos de uso comercial, re-distribución ni modificación; es necesario consultar el texto íntegro antes de producción.
- Cero descargas y cero likes indican ausencia de validación pública; no hay evidencia de uso en producción al margen de la declaración del autor.
- El alcance es estrictamente temático (SDR Radio Console); fuera de ese dominio no hay garantías y el riesgo de alucinación sobre frecuencias, emisoras o datos de propagación no está mitigado de forma documentada.
- No se especifican idiomas soportados ni ventana de contexto del runtime, lo que impide garantizar conversaciones multi-turno largas.
- La definición depende del ecosistema AxiomZero y del Space espejo; la retirada de la plataforma invalidaría el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wuzbak/sdr_radio_expert
- Space espejo del runtime: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio de la plataforma AxiomZero: https://axiomzerospc.org
