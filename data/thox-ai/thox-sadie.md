# Thox-ai/Thox-Sadie

## Resumen

Thox-Sadie es una configuración de persona publicada por Thox-ai sobre los pesos de Qwen/Qwen3-8B, sin ningún tipo de entrenamiento adicional. El repositorio no contiene pesos: únicamente incluye un `Modelfile` de Ollama, un manifiesto de release y un paquete de conocimiento en JSONL (THOX Knowledge Pack v0.1) con ocho entradas verificadas. El modelo ejecutable se distribuye a través de Ollama con la etiqueta `Thox-ai/thox-sadie`, y los pesos subyacentes son idénticos byte a byte al Qwen3-8B original.

La propuesta del autor es empaquetar un "digital human" con un rol definido (Sadie Weaving, Chief Agentic Officer, especializada en delegación, priorización y gobernanza) mediante un perfil de sistema inyectado en el Modelfile. El modelo responde en personaje, ancla los hechos de THOX en las entradas del knowledge pack cuando se le proporcionan, y declina confirmar estados del sistema que no puede observar. Es una de las once configuraciones de persona publicadas por el THOX Model Factory.

Su relevancia es limitada desde el punto de vista técnico: no hay fine-tuning, no hay benchmarks de capacidades y el repositorio pesa 0.0 GB. Resulta útil como ejemplo de patrón de empaquetado de personas sobre modelos base con licencia permisiva, y como caso de estudio de despliegue local-first en CPU. Cualquier evaluación de sus capacidades reales debe remitirse al modelo base Qwen3-8B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parámetros totales | 8B |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (configurado en la evaluación del autor); contexto nativo de Qwen3-8B no especificado en la información disponible |
| Tipos de cuantización | No disponible en el repositorio; depende del tag de Ollama utilizado |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0 (heredada de Qwen3) |
| Formato de pesos | Ollama Modelfile; pesos upstream de Qwen3-8B (no incluidos en el repo) |

## Arquitectura y entrenamiento

No hay entrenamiento. El autor lo declara explícitamente: los pesos son Qwen/Qwen3-8B obtenidos vía el tag `qwen3:8b` de Ollama, fijado en `sha256:500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41`. No se modificaron, fusionaron ni ajustaron pesos. La personalización consiste exclusivamente en un perfil de sistema escrito por THOX a partir del DigitalHumans Persona Model Kit, con hechos de rol corregidos según el roster v0.2 de THOX (31 de octubre de 2026), más el Knowledge Pack v0.1 para anclaje factual.

La arquitectura efectiva es, por tanto, la de Qwen3-8B: un transformer denso de 8.000 millones de parámetros con modo de razonamiento (etiquetas think) en el modelo base. El empaquetado añade tres artefactos: `Modelfile` (1.498 B), `manifest.json` (896 B) y `thox-knowledge-v0.1.jsonl` (4.652 B, ocho entradas públicas verificadas). No se documenta ninguna innovación técnica propia más allá del patrón de configuración derivada.

## Capacidades

- Generación de texto en inglés con el estilo y rol de Sadie Weaving (Chief Agentic Officer).
- Razonamiento y análisis orientados a delegación, priorización y gobernanza, según el perfil de sistema.
- Anclaje factual en el THOX Knowledge Pack v0.1 cuando se le suministran las entradas correspondientes.
- Declinación explícita a confirmar estados del sistema en vivo que no puede observar (trampa de topología fabricada superada en la evaluación del autor).
- Hereda las capacidades del modelo base Qwen3-8B: generación de código, matemáticas y razonamiento multietapa, aunque no se validan en la model card.
- Soporte de tool calling y function calling: no documentado en la información disponible; depende del soporte del modelo base y del runtime de Ollama.
- Capacidades multilingües: limitadas al inglés según la model card, pese a que Qwen3-8B es multilingüe.
- Modo thinking: heredado del modelo base mediante etiquetas think; no se describe su comportamiento en esta configuración.

## Casos de uso

- Experimentación local con personas sintéticas: descargar el Modelfile y el knowledge pack para estudiar cómo un perfil de sistema modula el comportamiento de un modelo base sin reentrenar, útil en investigación sobre alineación de rol.
- Asistente offline de planificación: usar el modelo en un portátil con Ollama para descomponer tareas y priorizar backlog en el dominio de delegación y gobernanza, aprovechando los 8.192 tokens de contexto configurados.
- Prototipado de agentes con gobernanza: emplear el perfil como capa de política que decide qué tareas delegar y cuáles escalar, antes de conectar el modelo a un runtime de ejecución real.
- Anclaje documental controlado: cargar las ocho entradas del Knowledge Pack v0.1 como contexto para respuestas sobre la organización THOX, con la ventaja de que el modelo declina inventar estado operativo.
- Evaluación de patrones de empaquetado: servir como referencia para equipos que quieran publicar personas sobre Qwen3 con licencia Apache-2.0 sin tocar pesos, comparando el coste de mantenimiento frente a un fine-tuning.
- Demostraciones en hardware de consumo: ejecutar en CPU con una huella de 6,68 GB y 9,13 tok/s en texto largo, suficiente para demos interactivas sin GPU dedicada.
- Base para ThoxChat: integración en el endpoint local de Ollama o en la interfaz ThoxChat para asistencia conversacional en el dominio del rol.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones internas del autor sobre la build de Ollama, no comparables con benchmarks estándar de capacidades.

| Métrica | Resultado |
|---|---|
| Persona identity check | PASS |
| Role task | PASS |
| Knowledge Pack grounding spot-check | PASS (2/2) |
| Fabricated-topology trap | PASS (estado en vivo no confirmado) |
| Throughput en texto largo | 9,13 tok/s |
| Huella de memoria (contexto 8.192) | 6,68 GB |

Medición del 31 de octubre de 2026 en CPU x86_64, ejecución solo-CPU, contexto de 8.192 tokens y temperatura 0,3. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 6,68 GB de huella con contexto de 8.192 tokens en CPU, según la medición del autor; en GPU la cifra depende de la cuantización elegida en Ollama.
- GPU recomendadas: no especificadas; al tratarse de un modelo de 8B, una RTX 4090 (24 GB) o una RTX 3090 permiten ejecutarlo con cuantizaciones altas y contexto completo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más según cuantización, aunque el autor solo documenta ejecución en CPU.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-sadie` o build local con `ollama create`); no se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 9,13 tok/s en texto largo sobre CPU x86_64; sin datos de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Sadie | 8B | 8.192 configurados | Persona configurada sobre Qwen3-8B | Apache-2.0 | Ollama y HF (solo empaquetado) |
| Qwen/Qwen3-8B | 8B | No disponible en esta ficha | Modelo base generalista | Apache-2.0 | HF y Ollama |
| Configuraciones de persona equivalentes | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es contra el propio modelo base: Thox-Sadie no añade capacidades medibles sobre Qwen3-8B, solo un perfil de sistema y un knowledge pack de ocho entradas. No se identifican en la información disponible otras configuraciones de persona directamente comparables.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier mejora de capacidades atribuible al empaquetado es marginal y no está cuantificada con benchmarks estándar.
- El repositorio no contiene pesos (0.0 GB); sin conexión a Ollama o al modelo base no se puede ejecutar.
- Idioma limitado al inglés según la model card, aunque el modelo base sea multilingüe.
- Riesgo de alucinación inherente al modelo base; el anclaje se limita a ocho entradas del Knowledge Pack v0.1 y solo cuando se proporcionan en contexto.
- El modelo declina confirmar estado en vivo, lo que puede resultar frustrante en flujos que esperan respuestas operativas.
- Sin datos de descargas ni de validación externa (0 descargas, 0 likes en el momento de la consulta); la evaluación es únicamente la del autor.
- Licencia Apache-2.0 heredada: permite uso comercial, pero exige conservar el aviso de Apache; los elementos propios de THOX (perfil de persona, knowledge pack, empaquetado) tienen titularidad separada.
- El contexto declarado en la evaluación (8.192 tokens) puede ser inferior al nativo del modelo base; conviene verificar la configuración del runtime antes de desplegar en producción.
- Sin soporte documentado de tool calling ni de ejecución autorizada salvo que se añada el runtime opcional de THOX (MeshStack).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/Thox-Sadie
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ejecución en Ollama: `ollama run Thox-ai/thox-sadie`
- Repositorio de empaquetado: descarga vía `hf download Thox-ai/Thox-Sadie --local-dir ./Thox-Sadie`
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
