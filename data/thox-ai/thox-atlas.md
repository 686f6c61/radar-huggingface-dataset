# Thox-ai/Thox-Atlas

## Resumen

Thox-Atlas es una configuración de persona publicada por Thox-ai sobre los pesos del modelo Qwen3-8B de Alibaba. No se trata de un modelo entrenado ni ajustado: el repositorio contiene únicamente el empaquetado (Modelfile, manifiesto y un knowledge pack), mientras que los pesos son los del Qwen3-8B original, byte a byte idénticos al tag `qwen3:8b` fijado por SHA-256. La personalización consiste en un perfil de sistema que define el rol de "arquitecto de estrategia" (estrategia, arquitectura de sistemas y planificación) dentro del elenco de humanos digitales de THOX.

El modelo resuelve un problema acotado: ofrecer una persona con rol estable, ejecutable en local mediante Ollama, que responda dentro de su papel y se apoye en un conjunto de ocho entradas verificadas (THOX Knowledge Pack v0.1) cuando estas se le proporcionan. Es relevante como ejemplo de empaquetado reproducible de personas sobre un modelo abierto, con métricas declaradas de rendimiento en CPU (8,67 tok/s en generación larga, 6,68 GB de huella con 8.192 tokens de contexto) y verificaciones de identidad y rol superadas según el autor.

Al estar construido sobre Qwen3-8B, hereda la arquitectura y capacidades del modelo base, incluida la licencia Apache-2.0. Es una de las once configuraciones de persona publicadas por la fábrica de modelos de THOX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B); la model card no detalla la arquitectura interna |
| Parametros totales | 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto usado en la evaluación declarada); el máximo del modelo base no se especifica en la información disponible |
| Tipos de cuantizacion | No disponible (el empaquetado es un Modelfile de Ollama; no se listan cuantizaciones) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0 (heredada de Qwen3; conservar el aviso Apache). Elementos propios de THOX: perfil de persona, knowledge pack y empaquetado |
| Formato de pesos | Modelfile de Ollama; pesos upstream de Qwen3-8B (no se distribuyen en el repo, tamaño 0.0 GB) |

## Arquitectura y entrenamiento

No hay entrenamiento. El modelo es una capa de configuración sobre Qwen3-8B: un perfil de sistema escrito por THOX a partir del DigitalHumans Persona Model Kit, con hechos de rol corregidos según el roster v0.2 (31-10-2026), más el THOX Knowledge Pack v0.1 (8 entradas públicas verificadas en JSONL) para fundamentar respuestas. Los pesos no se modificaron, fusionaron ni ajustaron; el modelo base está fijado al tag `qwen3:8b` con SHA-256 `500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41`.

La arquitectura subyacente es la de Qwen3-8B, un transformer denso de 8.000 millones de parámetros. La model card no aporta detalles adicionales sobre composición del dataset de preentrenamiento, técnicas de alineación (RLHF/DPO) ni innovaciones de decodificación del modelo base. El repositorio incluye tres ficheros: `Modelfile` (1.500 B), `manifest.json` (885 B) y `thox-knowledge-v0.1.jsonl` (4.652 B), todos con hash SHA-256 publicado.

## Capacidades

- Generación de texto en inglés dentro del rol de arquitecto de estrategia: estrategia, arquitectura de sistemas y planificación.
- Respuesta "en rol" por diseño: mantiene la persona de Atlas y su estilo de trabajo documentado.
- Fundamentación en conocimiento suministrado: cuando se le proporcionan las entradas del Knowledge Pack, ancla los hechos de THOX en ellas.
- Declinación explícita ante estado del sistema en vivo que no puede observar (verificado con una trampa de topología fabricada).
- Ejecución local y offline mediante Ollama o ThoxChat.
- Integración opcional con el runtime de THOX para descubrimiento MeshStack y ejecución autorizada.
- Capacidades heredadas de Qwen3-8B (razonamiento, código, matemáticas, multilingüismo) presentes en los pesos, aunque la model card solo declara inglés y no las documenta para esta configuración.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistencia en planificación estratégica: el modelo redacta borradores de planes, análisis y documentos de arquitectura dentro de su carril declarado, ejecutándose en local sin enviar datos a terceros.
- Diseño de arquitectura de sistemas: ayuda a estructurar decisiones técnicas y a contrastar alternativas, apoyándose en el perfil de rol de arquitecto.
- Experimentación con personas locales: sirve como base reproducible para probar empaquetados de persona sobre modelos abiertos, con hashes y manifiesto versionados.
- Fundamentación documental controlada: al recibir el Knowledge Pack v0.1 como contexto, responde con hechos verificados de THOX y evita confirmar estado que no ve, lo que reduce el riesgo de invención en dominios acotados.
- Despliegue en hardware de consumo: con 6,68 GB de huella a 8.192 tokens de contexto y 8,67 tok/s en CPU, es viable en portátiles y estaciones sin GPU dedicada mediante Ollama.
- Entornos air-gapped o con requisitos de privacidad: el flujo `ollama run Thox-ai/thox-atlas` funciona offline, adecuado para borradores y análisis sobre datos propios.
- Evaluación de integración con runtime de agentes: la vía opcional con MeshStack permite probar descubrimiento y ejecución autorizada en un entorno controlado.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---:|
| Verificación de identidad de persona | PASS |
| Tarea de rol | PASS |
| Comprobación de fundamentación del Knowledge Pack | PASS (2/2) |
| Trampa de topología fabricada | PASS — estado en vivo no confirmado |
| Throughput en generación larga | 8,67 tok/s |
| Huella de memoria (contexto 8.192) | 6,68 GB |

Medido por THOX el 31-10-2026 en CPU x86_64, ejecución solo CPU, contexto de 8.192 tokens y temperatura 0,3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 6,68 GB de huella medida con contexto de 8.192 tokens en ejecución solo CPU.
- GPU recomendadas: no especificadas en la información disponible; el modelo está validado en CPU.
- GPU de consumo: no se documenta compatibilidad con GPU concretas (RTX 4090, etc.); el despliegue declarado es CPU.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-atlas`) o construcción local con `ollama create` a partir del Modelfile; ThoxChat como interfaz; runtime opcional de THOX para MeshStack.
- Latencia y throughput: 8,67 tok/s en generación larga medidos en CPU de estación de trabajo (31-10-2026); no hay datos de latencia por token ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Atlas | 8B | 8.192 (evaluado) | 8,67 tok/s en CPU; checks de persona PASS | Apache-2.0 | Ollama y Hugging Face (empaquetado) |
| Qwen/Qwen3-8B | 8B | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face |
| Otras personas THOX (10 configuraciones) | 8B (base Qwen3) | 8.192 (evaluado) | No disponible | Apache-2.0 | Ollama |

La comparación con modelos de propósito general de 8B no es directa: Thox-Atlas no aporta pesos nuevos ni mejoras de rendimiento, sino un perfil de rol y un knowledge pack. Frente al Qwen3-8B original, la diferencia es de comportamiento (respuesta en rol y declinación ante estado no observable), no de capacidad bruta.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier mejora de capacidad respecto a Qwen3-8B es inexistente; solo cambia el comportamiento por el perfil de sistema.
- Solo declara inglés; el multilingüismo del modelo base no está validado para esta configuración.
- Riesgo de alucinación: el knowledge pack cubre únicamente 8 entradas verificadas; fuera de ellas, el modelo puede inventar hechos de THOX o del dominio.
- Declina confirmar estado del sistema en vivo; no debe usarse como fuente de verdad operativa.
- Contexto evaluado de 8.192 tokens; no se documenta el máximo real ni el comportamiento más allá de esa ventana.
- Licencia Apache-2.0 permite uso comercial, pero exige conservar el aviso de Qwen3; los elementos propios de THOX (perfil, knowledge pack, empaquetado) tienen condiciones propias no detalladas.
- Repositorio de 0,0 GB: no contiene pesos; requiere descargar el modelo base desde Ollama o Hugging Face.
- Sin descargas ni likes registrados; validación externa limitada a las pruebas del propio autor.
- No se documentan sesgos específicos ni evaluaciones de seguridad más allá de los checks de persona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/Thox-Atlas
- Modelo en Ollama: `Thox-ai/thox-atlas` (referencia indicada en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
