# Thox-ai/Thox-Kai

## Resumen

Thox-Kai es una configuración de persona publicada por Thox-ai dentro de su iniciativa de "digital humans" (personas sintéticas documentadas). No se trata de un modelo entrenado: el repositorio contiene únicamente el empaquetado (Modelfile de Ollama, manifiesto y knowledge pack) que se superpone a los pesos upstream de Qwen/Qwen3-4B, byte-idénticos al modelo base. La personalización consiste en un perfil de sistema que define el rol de "Kai", un trabajador de dispositivo especializado en operaciones de dispositivo, ThoxOS y tareas de MeshStack, junto con el THOX Knowledge Pack v0.1 (8 entradas públicas verificadas en JSONL) para fundamentar hechos de la marca.

El modelo resuelve un problema acotado: ofrecer asistencia local-first, offline y con rol definido sobre hardware propio, con la posibilidad de declinar confirmar estados del sistema que no puede observar. Es relevante en el contexto de despliegues locales con Ollama y de arquitecturas de agentes donde la persona y el conocimiento de dominio se separan de los pesos.

Al heredar Qwen3-4B, cuenta con 4.000 millones de parámetros, una ventana de contexto de 32.768 tokens nativa (aunque las pruebas documentadas se hicieron a 8.192) y licencia Apache-2.0. El repositorio en Hugging Face ocupa 0,0 GB porque solo contiene los artefactos de configuración, no los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); empaquetado como Modelfile de Ollama con perfil de sistema |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-4B; evaluado a 8.192 tokens en la build de THOX |
| Tipos de cuantizacion | no disponible en la información proporcionada (el tag `qwen3:4b` de Ollama se distribuye con cuantización por defecto; huella de 3,89 GB) |
| Idiomas soportados | en (inglés), según la model card |
| Licencia | Apache-2.0 (heredada de Qwen3; conservar el aviso Apache). Elementos propios de THOX: perfil de persona, knowledge pack y empaquetado |
| Formato de pesos | Ollama Modelfile; pesos upstream en el tag `qwen3:4b` (sha256:359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer decoder-only denso de 4.000 millones de parámetros con atención causal estándar y ventana de contexto nativa de 32.768 tokens. Thox-Kai no modifica ni fusiona ni afina estos pesos: el repositorio declara explícitamente "no training" y que los pesos son byte-idénticos al base fijado. La personalización se implementa como un system profile en el Modelfile, redactado por THOX a partir de su DigitalHumans Persona Model Kit, con hechos de rol corregidos según el roster v0.2 (2026-10-31).

El conocimiento de dominio se inyecta mediante el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con 8 entradas públicas verificadas, que el modelo usa para fundamentar respuestas sobre la marca cuando se le proporcionan. El manifiesto (`manifest.json`, 890 bytes) fija la versión del base, la fuente del perfil y la versión del knowledge pack. No se documentan fases de RLHF, DPO ni preentrenamiento adicional por parte de THOX; cualquier alineación presente proviene del Qwen3-4B original.

## Capacidades

- Generación de texto y asistencia conversacional en rol de "Kai" (trabajador de dispositivo), con estilo y especialización definidos por el perfil de sistema.
- Fundamentación de hechos de THOX en las entradas del Knowledge Pack v0.1 cuando se le suministran.
- Declinación explícita a confirmar estados del sistema en vivo que no puede observar (comportamiento verificado con la "fabricated-topology trap").
- Razonamiento y codificación heredados de Qwen3-4B, incluyendo soporte de modo thinking con etiquetas think en el modelo base.
- Soporte de tool calling / function calling heredado de Qwen3-4B (no documentado específicamente en esta configuración).
- Capacidades de agente multi-paso limitadas por el tamaño del modelo y por el alcance del perfil; la model card menciona un runtime THOX opcional para descubrimiento MeshStack en vivo y ejecución autorizada.
- Multilingüe limitado: la model card declara únicamente inglés (`en`), aunque el base Qwen3-4B soporta más idiomas.
- Ejecución local-first y offline mediante Ollama, sin dependencia de servicios en la nube.

## Casos de uso

- Asistente local de operaciones de dispositivo: desplegado con `ollama run Thox-ai/thox-kai` en un portátil o estación de trabajo, responde consultas sobre configuración, diagnóstico y tareas de ThoxOS sin conexión, manteniendo el rol de Kai y sin inventar estados del sistema que no puede ver.
- Soporte técnico de primer nivel en entornos aislados: al ejecutarse 100% en local con una huella de 3,89 GB, encaja en equipos sin acceso a internet o con requisitos de soberanía de datos, donde un modelo en la nube no es viable.
- Borrador y análisis de documentación de MeshStack: el knowledge pack aporta hechos verificados de la marca, lo que permite generar borradores coherentes con la terminología y el alcance del producto sin filtrar información no pública.
- Prototipado de personas sintéticas para equipos de producto: sirve como plantilla reproducible (Modelfile + manifest + knowledge pack) para definir roles, estilos y límites de un asistente antes de invertir en fine-tuning.
- Integración en pipelines de agentes locales: mediante el endpoint local de Ollama, se puede orquestar como paso de razonamiento o de redacción dentro de flujos automatizados que requieran un modelo pequeño y de baja latencia en CPU.
- Evaluación de estrategias de grounding sin entrenamiento: útil para investigadores que quieran medir cuánto puede un modelo de 4B ceñirse a un corpus pequeño inyectado por prompt y rechazar afirmaciones no fundamentadas.
- Formación y demos de arquitecturas local-first: su naturaleza de configuración (no de pesos nuevos) lo hace adecuado para enseñar la separación entre modelo base, persona y base de conocimiento en despliegues de borde.

## Benchmarks y rendimiento

Los únicos datos publicados por THOX corresponden a su evaluación de persona y rendimiento en CPU (2026-10-31, x86_64, 4 vCPU, 8 GB, ejecución solo CPU, contexto de 8.192 tokens, temperatura 0,3). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Benchmark | Resultado |
|---|---|
| Persona identity check | PASS |
| Role task | PASS |
| Knowledge Pack grounding spot-check | PASS (2/2) |
| Fabricated-topology trap | PASS — estado en vivo no confirmado |
| Long-form throughput | 13,78 tok/s |
| Memory footprint (contexto 8.192) | 3,89 GB |

## Requisitos de hardware

- VRAM/RAM estimada: 3,89 GB de huella medida con contexto de 8.192 tokens en ejecución solo CPU; en GPU, una cuantización de 4 bits de un modelo de 4B suele requerir entre 3 y 4 GB de VRAM, aunque no se especifica la cuantización exacta del tag de Ollama.
- GPU recomendadas: no documentadas por el autor; por tamaño, cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) puede alojar el modelo con holgura. Para despliegues de mayor concurrencia, A100 o H100 no aportan ventaja significativa dado el tamaño.
- Cabe en GPU consumer: sí, con 6 GB o más de VRAM; también funciona exclusivamente en CPU con 8 GB de RAM.
- Opciones de despliegue: Ollama (vía `ollama run Thox-ai/thox-kai` o build local con el Modelfile); llama.cpp es compatible al estar basado en el formato GGUF de Ollama; vLLM o TGI requerirían convertir los pesos upstream de Qwen3-4B, ya que el repo no incluye safetensors.
- Latencia y throughput: 13,78 tok/s en CPU (4 vCPU) para generación de formato largo; no se han publicado cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Kai | 4B | 32.768 (evaluado a 8.192) | Persona configurada sobre Qwen3-4B + knowledge pack | Apache-2.0 | Hugging Face (packaging) y Ollama |
| Qwen3-4B | 4B | 32.768 | Modelo base generalista con modo thinking | Apache-2.0 | Hugging Face, Ollama, múltiples runtimes |
| Llama 3.2 3B | 3B | 128.000 | Modelo generalista multilingüe | Llama 3.2 Community License | Hugging Face, Ollama |
| Gemma 3 4B | 4B | 128.000 | Modelo generalista multimodal (texto e imagen) | Gemma Terms of Use | Hugging Face, Ollama |

La comparación directa con Thox-Kai es limitada porque su propuesta de valor no es el rendimiento bruto, sino la configuración reproducible de una persona con conocimiento de dominio. Frente a Qwen3-4B, la diferencia es el perfil de sistema y el grounding; frente a Llama 3.2 3B o Gemma 3 4B, Thox-Kai ofrece menor contexto nativo y licencia más permisiva, pero carece de multimodalidad y de un ecosistema de despliegue tan amplio.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son idénticos a Qwen3-4B; cualquier mejora en el rol proviene exclusivamente del prompt de sistema y del knowledge pack, no de ajuste de parámetros.
- El knowledge pack es muy pequeño (8 entradas, 4.652 bytes); el alcance factual sobre THOX es limitado y puede quedar desactualizado.
- Declara únicamente inglés como idioma soportado; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en tareas de razonamiento complejo o cuando se le piden hechos fuera del knowledge pack; el autor mitiga parcialmente este riesgo con la política de declinar confirmar estados en vivo.
- La evaluación publicada es mínima (checks de persona y grounding, sin benchmarks estándar) y realizada por el propio autor, sin replicación independiente.
- El repositorio no contiene pesos ni safetensors: para usar el modelo hay que descargar el base desde Ollama o Hugging Face, lo que añade una dependencia externa y posibles desajustes de versión si el tag upstream cambia.
- Licencia Apache-2.0 permisiva para uso comercial, pero obliga a conservar el aviso de copyright y a indicar cambios; los elementos propios de THOX (perfil, knowledge pack) pueden tener condiciones adicionales no detalladas.
- El runtime THOX opcional (descubrimiento MeshStack y ejecución autorizada) no está incluido en este repositorio; sin él, el modelo funciona en modo standalone con capacidades de agente reducidas.
- Cero descargas y cero likes en el momento de la consulta: ecosistema y validación comunitaria inexistentes, lo que desaconseja su adopción en producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Kai
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Ejecución en Ollama: `ollama run Thox-ai/thox-kai`
- Repositorio de packaging (Modelfile, manifest.json, thox-knowledge-v0.1.jsonl): incluido en el repo de Hugging Face
- Paper, blog o repositorio adicional de THOX: no disponible en la información proporcionada
