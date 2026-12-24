# Wuzbak/musician_expert

## Resumen
`Wuzbak/musician_expert` es un agente de AxiomZero definido como "charter" o texto de configuracion, no como un modelo de pesos entrenados. Lo publica el usuario de Hugging Face Wuzbak dentro del ecosistema AxiomZero (etiquetado con `axiomzero-agent`, `agent` y `braid`) y su proposito declarado es actuar como experto de dominio PsiCat para un "Musicians Companion": cubre las sillas de una orquesta, banda y coro de instituto, con tablas de rango, transposicion, montaje, tecnica y fallos, un sintetizador que reproduce la transposicion, la mesa del director y los estudios de saxofon y violin.

El repositorio no contiene pesos ni codigo ejecutable: solo incluye `agent.jsonc` (la definicion literal del agente tal como se ejecuta en origen) y `MANIFEST.json` con su hash SHA-256 para verificar integridad entre la copia publicada y la que se ejecuto. Se distribuye bajo la licencia `defensive-public-commons` (etiquetada como `other` en Hugging Face).

Su relevancia es limitada fuera de su contexto: se publico el 24 de diciembre de 2026 con 0 descargas y 0 likes, sin metadatos de idioma, pipeline ni tamano. Para desarrolladores e investigadores es un ejemplo de artefacto de agente versionado como texto declarativo y verificable por hash, no un modelo evaluable con benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: definicion declarativa de agente en `agent.jsonc` |
| Parametros totales | no disponible (sin pesos entrenados) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (Hugging Face: `other`) |
| Formato de pesos | no aplica; artefactos `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento
El artefacto no sigue una arquitectura de red neuronal convencional. La model card indica explicitamente que es "an agent's definition, not trained weights": los agentes de AxiomZero son charters, es decir, texto que determina su comportamiento y que se versiona como fuente de verdad. La definicion remite presuntamente a un modelo denominado PsiCat (no se detalla su arquitectura ni su origen), al que se instruye como experto de dominio musical.

No consta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineamiento como RLHF o DPO, ni innovaciones tecnicas de atencion o decodificacion. El unico mecanismo de trazabilidad descrito es el `MANIFEST.json`, que registra el SHA-256 de `agent.jsonc` para demostrar que la copia publicada coincide con la que se ejecuto en produccion.

## Capacidades
- Rol declarado de experto PsiCat en el dominio "Musicians Companion".
- Cobertura de las sillas de orquesta, banda y coro de un instituto: rangos instrumentales, transposicion, montaje, tecnica y tabla de fallos.
- Sintetizador que "suena la transposicion" (segun la descripcion del charter).
- Mesa del director (conductor desk) como componente del agente.
- Estudios especificos de saxofon y violin.
- Gestion de conversacion multi-turno, tool calling o agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente de composicion y arreglos escolares: el charter puede consultarse para conocer rangos, transposiciones y montaje de cada silla de orquesta, banda o coro, reduciendo errores al escribir particiones para instrumentistas de secundaria.
- Educacion musical guiada: un student o profesor puede preguntar por tecnica instrumental y fallos tipicos de saxofon o violin usando los estudios descritos en la definicion.
- Diseno de experimentos con "sintetizador de transposicion": validar la descripcion de transposicion de cada instrumento generando audio o notacion equivalente en el entorno AxiomZero.
- Integracion en el portal AxiomZero (axiomzerospc.org y el Space `Wuzbak/axiomzero-webspace`): usar el charter como un experto de dominio adicional en la aplicacion web del ecosistema.
- Auditoria de integridad de agentes: verificar con `MANIFEST.json` (SHA-256) que la definicion desplegada coincide con la publicada en Hugging Face, util en pipelines de despliegue o cumplimiento.
- Investigacion sobre agentes versionados como texto: sirve como caso de estudio de una alternativa a publicar pesos, donde la definicion textual es el artefacto controlado por versiones y verificable criptograficamente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio no contiene pesos, por lo que no requiere memoria de GPU para cargar el artefacto.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no aplica al artefacto; dependera del modelo subyacente que ejecute el charter, cuya identidad y tamano no se especifican.
- Opciones de despliegue: el entorno de ejecucion es el runtime `axiomzero-agent` (biblioteca declarada en la model card); despliegue via vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
La informacion proporcional no incluye modelos comparables de la misma categoria (agentes declarativos de AxiomZero o modelos de dominio musical), por lo que se indica:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/musician_expert | no aplica (sin pesos) | no disponible | sin benchmarks publicados | defensive-public-commons | Hugging Face, 0 descargas |
| Alternativas comparables | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

## Limitaciones y advertencias
- No es un modelo de lenguaje ni contiene pesos; solo es util si se ejecuta bajo el runtime `axiomzero-agent` y con el modelo subyacente correspondiente.
- La model card referida a PsiCat no detalla la arquitectura, el tamano ni el origen del modelo, lo que dificulta estimar comportamiento real.
- Sin descargas ni likes ni metadatos de pipeline, no hay evidencia publica de uso ni de validacion por terceros.
- No se declaran idiomas soportados; la redaccion disponible es en ingles y no hay garantia de funcionamiento en castellano.
- La licencia `defensive-public-commons` (etiquetada como `other`) no aparece explicada en la informacion proporcionada; conviene revisar sus terminos antes de cualquier uso comercial o redistribution.
- Al ser un charter de texto, cualquier cambio en `agent.jsonc` altera el comportamiento del agente; solo la verificacion del SHA-256 garantiza reproduccion fiel.
- Riesgo de sesgos y alucinacion: no evaluable sin modelo de ejecucion ni benchmarks; debe asumirse el riesgo general del modelo subyacente.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/musician_expert
- Space gemelo en Hugging Face: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Portal del ecosistema AxiomZero: https://axiomzerospc.org
