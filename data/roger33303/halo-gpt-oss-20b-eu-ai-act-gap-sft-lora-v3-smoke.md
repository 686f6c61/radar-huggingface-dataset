# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario roger33303 en Hugging Face. Por el nombre se infiere que se construye sobre `gpt-oss-20b`, un modelo abierto de OpenAI, y que el objetivo declarado en el identificador es cubrir brechas ("gap") en materia del Reglamento europeo de IA (EU AI Act). El sufijo "smoke" y "v3" sugiere que se trata de una ejecucion de prueba de humo, no de un artefacto de produccion.

La model card es practicamente vacia: no documenta el modelo base (aparece como `None`), no define la licencia (`licence: license`), no declara idiomas, no incluye dataset de entrenamiento ni hiperparametros, y no reporta ninguna evaluacion. El repositorio ocupa 1,8 GB, coherente con pesos en formato safetensors de un adaptador o de un merge parcial, no con un modelo de 20 000 millones de parametros completo en precision alta.

En su estado actual no es un modelo evaluable para uso real: es un artefacto de experimentacion con cero descargas y cero likes, publicado el 5 de diciembre de 2026. Esta ficha documenta lo que se puede verificar y marca explicitamente como "no disponible" todo lo que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre, derivado de gpt-oss-20b, presumiblemente transformer tipo MoE; sin confirmar por el autor) |
| Parametros totales | no disponible (el identificador sugiere 20 000 millones en el modelo base; el adaptador publicado no los declara) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (el sufijo "eu" del identificador es ambiguo: puede referirse a la Union Europea o al euskera) |
| Licencia | no disponible (la model card solo indica `licence: license`, sin texto legal) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 1,8 GB |
| Framework de entrenamiento | TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1, Tokenizers 0.23.1 |
| Metodo de ajuste | SFT (supervised fine-tuning), presumiblemente LoRA por el nombre |
| Fecha de publicacion | 2026-12-05 |

## Arquitectura y entrenamiento

El autor no documenta la arquitectura. El identificador apunta a `gpt-oss-20b`, un modelo abierto de OpenAI que, segun informacion publica de ese lanzamiento, emplea una arquitectura transformer con mezcla de expertos (MoE) y alrededor de 20 000 millones de parametros totales con un subconjunto activo por token. No obstante, esta ficha no puede confirmar que el adaptador se haya aplicado efectivamente sobre esa base, porque la model card declara el modelo base como `None`.

El entrenamiento se realizo con TRL mediante SFT. No se publican el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO posterior, la tasa de aprendizaje, el rango del adaptador LoRA ni la semilla. El sufijo "smoke" indica una ejecucion de validacion del pipeline (comprobar que el entrenamiento corre de principio a fin), por lo que es probable que el volumen de datos sea minimo y el ajuste no tenga efecto sustantivo sobre el comportamiento del modelo base.

## Capacidades

- Generacion de texto conversacional: la model card incluye un ejemplo con `pipeline("text-generation")` y formato de chat con roles, lo que indica que el tokenizador espera plantilla de chat, aunque no se especifica cual.
- Ajuste orientado a tematica regulatoria: el nombre sugiere entrenamiento sobre contenido del EU AI Act, sin que el autor describa el corpus ni el formato.
- Capacidades heredadas del modelo base: no verificables en este repositorio; cualquier capacidad de razonamiento, codigo o tool calling de `gpt-oss-20b` no esta confirmada para este adaptador.
- Modo thinking: no disponible (no se documenta si se conservan las etiquetas think del modelo base).
- Multilingue: no disponible.
- Vision, audio, tool calling, agentes: no disponible.

## Casos de uso

Dado el caracter de prueba de humo y la ausencia de documentacion, los casos de uso son potenciales y requieren validacion previa:

- Validacion de pipelines de SFT: serviria como referencia para comprobar que un flujo TRL + Transformers + safetensors produce un artefacto cargable con `pipeline`, antes de lanzar entrenamientos con datos reales.
- Pruebas de integracion en CI: al ser un repo pequeno (1,8 GB) y con tag `endpoints_compatible`, puede usarse para verificar el despliegue en Hugging Face Inference Endpoints sin coste de un modelo completo.
- Experimentacion academica sobre cumplimiento normativo: punto de partida para quien quiera reproducir un ajuste tematico sobre el EU AI Act, siempre que sustituya los datos por un corpus documentado.
- Comparacion de plantillas de chat: util para depurar como interpreta el modelo base distintas plantillas de rol usuario/asistente.
- Docencia y demos de LoRA: ejemplo minimo de como se estructura un adaptador publicado con `generated_from_trainer`.
- Pruebas de regresion de versiones de librerias: el repo fija versiones concretas (TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0), lo que permite detectar roturas de compatibilidad en futuras releases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: el repo de 1,8 GB cabe en cualquier GPU consumer con 4 GB o mas, pero el adaptador por si solo no genera texto.
- VRAM para inferencia con el modelo base: no disponible, porque el autor no confirma cual es ni en que precision se publica. Si se aplica sobre `gpt-oss-20b` en bf16, se necesitarian del orden de 40 GB, lo que exige A100 40/80 GB, H100 o dos RTX 4090; en cuantizacion de 4 bits cabria en una RTX 4090 o 3090 con 24 GB.
- GPU recomendadas: no disponible (no hay mediciones del autor).
- Opciones de despliegue: `transformers` con `device_map="auto"` (unico metodo documentado); vLLM, llama.cpp, Ollama y TGI no estan confirmados para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de documentacion |
|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke | no disponible | no disponible | no disponible | Model card minima, sin benchmarks |
| gpt-oss-20b (modelo base presumible) | ~20 000 M (MoE) | no disponible en esta ficha | licencia abierta de OpenAI (segun lanzamiento publico) | Model card completa con evaluaciones |
| Adaptadores LoRA comunitarios sobre gpt-oss-20b | variable | variable | variable | Depende del autor |

No se dispone de datos verificables para comparar rendimiento, contexto o calidad con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card practicamente vacia: el modelo base figura como `None`, no hay dataset, hiperparametros ni evaluacion. No es posible reproducir el entrenamiento.
- Licencia no definida: `licence: license` no es una licencia valida; el uso comercial queda en un limbo legal y no deberia asumirse permiso.
- Ejecucion de prueba ("smoke"): es probable que el ajuste no aporte ninguna mejora funcional sobre el modelo base y que incluso degrade la calidad si el dataset era minimo.
- Riesgo de alucinacion: sin evaluacion, no hay garantia sobre la fidelidad factual, especialmente en materia regulatoria, donde los errores tienen consecuencias.
- Ambiguedad del sufijo "eu": no se aclara si el ajuste cubre contenido en euskera, legislacion de la Union Europea o ambos; no debe asumirse competencia linguistica.
- Cero traccion en la comunidad (0 descargas, 0 likes): no hay evidencia de uso ni de validacion independiente.
- Sin cuantizaciones publicadas: el despliegue eficiente en consumer GPU requeriria generar los pesos cuantizados por cuenta propia.
- No apto para produccion en su estado actual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke
- Repositorio de TRL: https://github.com/huggingface/trl
- Paper de referencia de TRL (citado en la model card): von Werra et al., "TRL: Transformers Reinforcement Learning", 2020.
- Modelo base presumible (no confirmado por el autor): no disponible en la informacion proporcionada.
