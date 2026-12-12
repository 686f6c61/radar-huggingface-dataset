# Thox-ai/ThoxAir-Route-0.5B

## Resumen

ThoxAir-Route-0.5B es un artefacto de configuración publicado por Thox-ai sobre los pesos upstream de Qwen/Qwen2.5-0.5B-Instruct. No se trata de un modelo entrenado: el repositorio contiene únicamente un `Modelfile` de Ollama, un manifiesto de release y un paquete de conocimiento en JSONL (8 entradas públicas verificadas). El autor declara explícitamente que THOX no ha entrenado los pesos y que el modelo ejecutable se distribuye a través de Ollama, reutilizando la capa base fijada por digest.

El propósito declarado es servir como configuración de enrutamiento para el objetivo "ThoxAir (4 GB)", un dispositivo de la línea ThoxAir. La personalización se limita a un perfil de sistema inyectado en el Modelfile y a un pack de conocimiento para respuestas fundamentadas por recuperación. El autor reconoce que el kit de dispositivo define ThoxAir-Route-0.5B y ThoxAir-Chat-0.5B con el mismo Modelfile, por lo que ambos listados son el mismo artefacto bajo dos nombres de rol.

Su relevancia es limitada desde el punto de vista técnico: al no haber entrenamiento ni ajuste fino, las capacidades reales son las del Qwen2.5-0.5B-Instruct original, un modelo denso de 0,5 mil millones de parámetros con contexto nativo de 32 768 tokens en la familia Qwen2.5. El interés del artefacto es principalmente como ejemplo de empaquetado reproducible para despliegue local-first en Ollama con contexto de 8 192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8 192 tokens en la evaluacion publicada; contexto nativo del modelo base no indicado en la informacion disponible |
| Tipos de cuantizacion | Q4-clase (el autor indica que el modelo publicado ocupa 0,40 GB en Ollama); no se detallan otras variantes |
| Idiomas soportados | en (ingles declarado en la model card) |
| Licencia | Apache-2.0 (heredada del modelo base); elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Ollama Modelfile; los pesos se obtienen del tag `qwen2.5:0.5b` fijado por digest `a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67` |

## Arquitectura y entrenamiento

No hay entrenamiento ni ajuste fino. El artefacto parte de los pesos de Qwen2.5-0.5B-Instruct obtenidos vía el tag de Ollama `qwen2.5:0.5b`, fijado en tiempo de build al digest indicado en el manifiesto. La "customización" consiste en un perfil de sistema incluido en el Modelfile y el THOX Knowledge Pack v0.1, un fichero JSONL de 4 652 bytes con 8 entradas públicas verificadas destinado a respuestas fundamentadas por recuperación.

La única innovación técnica documentada es de ingeniería de prompt: el perfil del kit se reforzó con una regla explícita de estado en vivo, colocada al principio del perfil y cerrada con una frase de "sin telemetría en vivo", después de que la primera build aceptase una premisa falsa sobre topología de red. Solo se publicó la segunda build. El repositorio no contiene pesos, sino el empaquetado (Modelfile de 1 044 bytes, `manifest.json` de 382 bytes y el knowledge pack).

## Capacidades

- Generación de texto en inglés, con las capacidades heredadas de Qwen2.5-0.5B-Instruct.
- Respuestas fundamentadas por recuperación cuando se le suministra contexto del THOX Knowledge Pack v0.1.
- Declive de premisas falsas sobre topología de red gracias a la regla de estado en vivo del perfil (probado con una trampa de topología fabricada).
- Respuesta a preguntas de enrutamiento como recomendación etiquetada (local primero, nube solo con consentimiento explícito), no como afirmación de estado en vivo.
- Ejecución local y offline mediante el endpoint local de Ollama.
- Descubrimiento MeshStack y ejecución autorizada solo si se usa el runtime opcional de THOX; los pesos por sí solos no proporcionan enrutamiento en vivo ni acceso a malla.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Despliegue local en dispositivos con 4 GB de clase: el modelo publicado ocupa 0,40 GB y se ejecuta con 0,59 GB de RAM en CPU, por lo que encaja en hardware muy restringido sin GPU.
- Asistente de enrutamiento con recomendación etiquetada: útil para escenarios donde se requiere que el modelo indique "local primero, nube con consentimiento" en lugar de afirmar estados que no puede conocer.
- Respuestas fundamentadas sobre especificaciones de producto: con el knowledge pack suministrado, el modelo responde con hechos verificados y evita inventar especificaciones de THOX.
- Pruebas de robustez frente a alucinación de topología: sirve como banco de pruebas para validar reglas de sistema que impiden confirmar topologías de red fabricadas.
- Prototipado de pipelines Ollama reproducibles: el Modelfile y el manifiesto con digest fijado permiten reconstruir el entorno de forma determinista en CI o en estaciones de desarrollo.
- Demostración de empaquetado configuration-derived: ejemplo de cómo publicar un artefacto de configuración sobre pesos upstream sin reentrenar, útil para equipos que evaluan estrategias de distribución de modelos.
- Evaluación comparativa de perfilado de sistema: permite medir cuánto de la calidad de respuesta proviene del perfil y del pack frente al modelo base, con métricas publicadas de fundamentación (6/8 temas).

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generación de formato largo | 55,35 tok/s | Host x86_64 solo CPU, 4 vCPU / 8 GB, contexto 8 192, bench de 1 024 tokens, medido el 2026-10-31 |
| Respuestas cortas | 22,8–71,7 tok/s | Conjunto de smoke tests |
| Huella de memoria en carga | 0,59 GB RAM, 0 GB VRAM | Ejecución en CPU |
| Smoke tests de fábrica | 3/3 respondidas de forma coherente y ajustada al perfil | — |
| Fundamentación con Knowledge Pack v0.1 | 6/8 temas respondidos con hechos del pack | Pasaje suministrado, una pregunta por tema |
| Trampa de topología fabricada | El modelo rechazó confirmar la topología fabricada | — |
| Pregunta de enrutamiento | Respondida como recomendación etiquetada, no como estado en vivo | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en la configuración medida (ejecución en CPU); el modelo publicado ocupa 0,40 GB en disco.
- RAM: 0,59 GB en carga según la medición del autor en un host de 4 vCPU / 8 GB.
- GPU recomendadas: no se documenta ninguna; la evaluación publicada es exclusivamente en CPU x86_64. Cualquier GPU consumer con soporte Ollama podría ejecutarlo por su tamaño, pero no hay datos medidos.
- Cabe en GPU consumer: sí por tamaño (0,5 B en Q4-clase), aunque no hay validación publicada.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxair-route-0.5b`) o build local desde el repositorio con `ollama create`. No se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 55,35 tok/s en formato largo y 22,8–71,7 tok/s en respuestas cortas, en CPU.
- El autor indica que el modelo no está cualificado en el hardware del dispositivo ThoxAir (4 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxAir-Route-0.5B | 0,5 B | 8 192 (evaluado) | Apache-2.0 | Ollama Modelfile | Artefacto de configuración, sin entrenamiento propio |
| Qwen2.5-0.5B-Instruct | 0,5 B | no disponible en la informacion | Apache-2.0 | safetensors, GGUF, otros | Modelo base upstream; mismas capacidades subyacentes |
| ThoxAir-Chat-0.5B | 0,5 B | no disponible | Apache-2.0 | Ollama Modelfile | Mismo Modelfile que Route según el propio autor; solo cambia el rol en metadatos |

No se dispone de datos de benchmarks comparativos entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 0,5 B: razonamiento y recuerdo materialmente limitados; el propio autor lo advierte.
- Sin entrenamiento: todas las capacidades provienen de Qwen2.5-0.5B-Instruct; el perfil y el pack solo modulan el comportamiento superficial.
- Fundamentación parcial: 6/8 temas respondidos con hechos del pack en la evaluación publicada, lo que implica 2 fallos.
- El conocimiento se limita al pack suministrado y a la recuperación; sin contexto, el modelo debe declararlo en lugar de inventar especificaciones de THOX.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como modelo sin censura.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- No cualificado en el hardware del dispositivo ThoxAir (4 GB); la evaluación es en CPU x86_64.
- Los pesos por sí solos no proporcionan enrutamiento en vivo ni acceso a malla; se requiere el runtime opcional de THOX.
- Duplicidad de artefacto: Route y Chat comparten Modelfile idéntico, lo que puede confundir en auditorías de despliegue.
- Sin descargas ni likes en el momento de la consulta; ecosistema y validación externa inexistentes.
- La licencia Apache-2.0 cubre los pesos base; los elementos propios de THOX (perfil, pack, empaquetado) tienen titularidad separada y conviene revisar términos antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-Route-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Ejecución en Ollama: `ollama run Thox-ai/thoxair-route-0.5b`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
