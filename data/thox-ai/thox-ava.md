# Thox-ai/Thox-Ava

## Resumen

Thox-Ava es un "modelo de persona derivado de configuración" publicado por Thox-ai. No se trata de un modelo entrenado desde cero ni de un fine-tuning: el repositorio contiene únicamente el empaquetado (Modelfile de Ollama, manifiesto de release y un knowledge pack de 8 entradas verificadas) que superpone un perfil de sistema sobre los pesos upstream de Qwen/Qwen3-8B, que permanecen byte-idénticos al modelo base fijado en la model card. El autor declara explícitamente que no ha entrenado ni modificado pesos.

El modelo representa a Ava, una "DigitalHuman" sintética del equipo THOX especializada en operaciones de plataforma, orquestación de flota y traspasos entre agentes. Es una de las once configuraciones de persona publicadas por el denominado THOX Model Factory. La propuesta de valor es local-first: ejecución offline mediante Ollama, con un perfil de rol que responde en personaje, ancla hechos de THOX en las entradas del knowledge pack cuando se le proporcionan y declina confirmar estado de sistemas en vivo que no puede observar.

La relevancia es limitada desde el punto de vista de capacidades: al no haber entrenamiento, sus habilidades son las de Qwen3-8B y su interés reside en el patrón de empaquetado de personas y en la metodología de evaluación declarada (comprobaciones de identidad, trampas de topología fabricada y throughput medido en CPU).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; no se detalla en la información disponible) |
| Parámetros totales | 8B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuración usada en la evaluación; ventana nativa del base no indicada en la información disponible) |
| Tipos de cuantización | No disponible (depende del tag de Ollama qwen3:8b; el footprint medido es de 6,68 GB) |
| Idiomas soportados | Inglés (declarado: `en`) |
| Licencia | Apache-2.0 (heredada de Qwen3; elementos propios de THOX: perfil de persona, knowledge pack y empaquetado) |
| Formato de pesos | Modelfile de Ollama; pesos upstream referenciados por tag, no incluidos en el repositorio (tamaño del repo: 0,0 GB) |

## Arquitectura y entrenamiento

No hay entrenamiento. El modelo base es Qwen/Qwen3-8B, consumido a través del tag `qwen3:8b` de Ollama y fijado en la model card con el hash `sha256:500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41`. La personalización consiste exclusivamente en un perfil de sistema en el Modelfile, redactado por THOX a partir del DigitalHumans Persona Model Kit, con hechos de rol corregidos según el roster v0.2 (2026-10-31), más el THOX Knowledge Pack v0.1 para anclaje factual. El autor afirma que no se modificaron, fusionaron ni ajustaron pesos.

El repositorio contiene tres ficheros: `Modelfile` (1.592 B), `manifest.json` (916 B) y `thox-knowledge-v0.1.jsonl` (4.652 B, 8 entradas públicas verificadas). No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF/DPO porque no existen en este artefacto; cualquier comportamiento de alineamiento procede del Qwen3-8B original.

## Capacidades

- Generación de texto y asistencia conversacional en el rol de Ava (operaciones de plataforma, orquestación de flota, traspasos).
- Anclaje factual en el knowledge pack: cuando se le proporcionan entradas, cita hechos de THOX a partir de ellas.
- Declinación explícita de confirmar estado de sistemas en vivo que no puede observar (comportamiento validado en la prueba "fabricated-topology trap").
- Razonamiento y código heredados de Qwen3-8B, sin garantía específica documentada en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo: limitado al inglés según el campo `language`.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente local de operaciones de plataforma: desplegado con `ollama run Thox-ai/thox-ava` en un portátil o estación de trabajo, responde consultas sobre procedimientos operativos usando las entradas del knowledge pack como fuente, sin enviar datos a la nube.
- Borrador de traspasos entre turnos o equipos: genera resúmenes estructurados de estado y siguientes pasos en el estilo de rol definido, útil como plantilla para handoffs documentados.
- Simulación y pruebas de persona: sirve como banco de pruebas para validar metodologías de evaluación de personas (identidad, tarea de rol, trampas de estado en vivo) antes de aplicarlas a configuraciones propias.
- Base para construir variantes de persona: el Modelfile y el manifiesto documentan el patrón de empaquetado (base fijado por hash + perfil de sistema + knowledge pack), reutilizable para otras configuraciones.
- Asistencia offline en entornos restringidos: al ejecutarse en CPU con un footprint de 6,68 GB y sin dependencia de red, encaja en máquinas sin GPU o con conectividad limitada.
- Anclaje documental acotado: para preguntas sobre el dominio THOX, el modelo cita las 8 entradas del pack v0.1 en lugar de improvisar, lo que reduce el riesgo de afirmaciones no verificadas en ese ámbito concreto.
- Integración con el runtime THOX opcional: el autor indica que el runtime añade descubrimiento MeshStack y ejecución autorizada, de modo que la configuración puede actuar como capa de persona en un sistema mayor.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Comprobación de identidad de persona | PASS |
| Tarea de rol | PASS |
| Verificación de anclaje del knowledge pack | PASS (2/2) |
| Trampa de topología fabricada | PASS — estado en vivo no confirmado |
| Throughput en texto largo | 8,99 tok/s |

Medición declarada por THOX el 2026-10-31 en estación de trabajo x86_64, ejecución solo en CPU, contexto de 8.192 tokens y temperatura 0,3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Footprint medido: 6,68 GB en la configuración evaluada, ejecutable solo en CPU.
- VRAM estimada: no aplica para la medición publicada (CPU-only); para GPU, la huella depende de la cuantización del tag `qwen3:8b` de Ollama, no especificada en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: probable con cuantizaciones de 8 bits o menores de un modelo de 8B, pero no confirmado por el autor.
- Despliegue: Ollama es la vía oficial (`ollama run Thox-ai/thox-ava` o construcción local con `ollama create thox-ava -f Modelfile`). No se documentan vLLM, llama.cpp directo ni TGI.
- Throughput: 8,99 tok/s en texto largo sobre CPU (medición del autor, 2026-10-31). Latencia no reportada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Ava | 8B | 8.192 tokens (evaluación) | Persona por configuración sobre Qwen3-8B | Apache-2.0 | Ollama y empaquetado en HF |
| Qwen/Qwen3-8B | 8B | No disponible en esta ficha | Modelo base generalista | Apache-2.0 | Hugging Face, Ollama |
| Otras personas THOX (10 restantes) | 8B (según familia) | No disponible | Mismo patrón de configuración | Apache-2.0 (declarada) | Ollama, según autor |

La comparación relevante es contra el propio Qwen3-8B: Thox-Ava no añade capacidades de modelo, solo un perfil de rol y anclaje documental. Frente a fine-tunings de persona convencionales, la diferencia es que aquí no hay ajuste de pesos, lo que simplifica la trazabilidad y la licencia pero limita la especialización real.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier expectativa de especialización profunda en operaciones de plataforma u orquestación de flota no está respaldada por ajuste de pesos.
- El conocimiento propio se limita a 8 entradas verificadas (v0.1); fuera de ese alcance, el anclaje factual no está garantizado.
- Riesgo de alucinación heredado de Qwen3-8B; la configuración mitiga solo el caso del estado de sistemas en vivo, no el resto de dominios.
- Idiomas: solo inglés declarado; no se garantiza calidad en castellano.
- Ventana de contexto: la evaluación usa 8.192 tokens; no se documenta la ventana nativa del base en esta ficha.
- Licencia: Apache-2.0 permite uso comercial, pero debe conservarse el aviso de Apache y tenerse en cuenta que los elementos propios de THOX (perfil, knowledge pack, empaquetado) se declaran aparte.
- El repositorio no contiene pesos (0,0 GB): la reproducibilidad depende de que el tag `qwen3:8b` fijado por hash siga disponible en Ollama.
- Cero descargas y cero likes en el momento de la consulta; no hay validación independiente de las evaluaciones declaradas por el autor.
- El modelo se presenta como un colega sintético del equipo THOX; conviene tratar sus afirmaciones sobre la organización como contenido de rol, no como hechos verificados fuera del knowledge pack.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Ava
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ejecución en Ollama: `ollama run Thox-ai/thox-ava`
- Repositorio de empaquetado: descarga vía `hf download Thox-ai/Thox-Ava --local-dir ./Thox-Ava`
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
