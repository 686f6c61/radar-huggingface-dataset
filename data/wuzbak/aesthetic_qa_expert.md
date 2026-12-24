# Wuzbak/aesthetic_qa_expert

## Resumen
`Wuzbak/aesthetic_qa_expert` es un repositorio de Hugging Face publicado por el usuario Wuzbak que no contiene pesos entrenados, sino la definicion declarativa de un agente del sistema AxiomZero. El artefacto principal es un archivo `agent.jsonc` copiado literalmente de la fuente que lo ejecuta, acompanado de un `MANIFEST.json` con el SHA-256 del archivo para verificar la integridad de la copia. El agente se presenta como un "PsiCat concern expert" especializado en QA estetico y alineacion con un sistema de diseno tactical-HUD (contenedores con esquinas recortadas, paneles de vidrio, paleta ambar/teal, encabezados JetBrains Mono y bordes neon).

Por tanto, no se trata de un modelo de lenguaje con arquitectura, parametros o ventana de contexto definidos: es una constitucion de agente. La relevancia del repositorio es archivistica y operativa: dar al agente una existencia versionada que no dependa de que el webspace de AxiomZero siga en linea, permitiendo auditar que la definicion publicada coincide con la que se ejecuto. Segun la model card, el repositorio es un registro y no un servicio: no ejecuta nada por si mismo y requiere el webspace o el gemelo (espacio de Hugging Face) para funcionar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de definicion de agente, sin pesos entrenados; libreria `axiomzero-agent`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other` con `license_name: defensive-public-commons` |
| Formato de pesos | no aplica (el artefacto es `agent.jsonc` + `MANIFEST.json`, no safetensors ni GGUF) |

## Arquitectura y entrenamiento
No hay arquitectura de red neuronal ni entrenamiento asociado al repositorio. La "arquitectura" del artefacto es un documento de configuracion en formato JSONC (`agent.jsonc`) que codifica la definicion del agente, mas un manifiesto con su hash SHA-256. La model card describe el marco conceptual de AxiomZero como un "braid" que evalua una afirmacion a traves de cinco hebras ("strands") con autoridad deliberadamente desigual: la hebra que fundamenta no puede bloquear y la que bloquea no puede fundamentar; la coincidencia entre hebras se cuenta pero no se acredita, y la ausencia de una hebra rebaja el techo en lugar de interpretarse como consenso.

No se proporciona informacion sobre datos de entrenamiento, tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones tecnicas de inferencia (decodificacion especulativa, atencion lineal, etc.). El README indica que cada afirmacion producida por el agente en su entorno de ejecucion esta "receipt-gated", es decir, asociada a un recibo verificable, pero no detalla el mecanismo.

## Capacidades
- QA estetico de paginas: el agente barre todas las paginas comprobando cumplimiento con el sistema de diseno tactical-HUD.
- Comprobacion de componentes concretos del sistema de diseno: contenedores con esquinas recortadas, paneles de vidrio, paleta ambar/teal, encabezados en JetBrains Mono y bordes neon.
- Actuacion como "aesthetic QA arm" dentro de un enjambre ("swarm") de agentes AxiomZero.
- Evaluacion de afirmaciones mediante el "braid" de cinco hebras con autoridad desigual y conteo de acuerdos.
- Produccion de afirmaciones con control de recibos ("receipt-gated") en su entorno de ejecucion.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, vision, audio, tool calling, function calling, razonamiento multi-paso ni multilingues. No disponible.

## Casos de uso
- Auditoria de regresiones visuales en un sitio web: el agente recorre las paginas y contrasta cada una contra las reglas del sistema de diseno (esquinas recortadas, paleta, tipografia), de modo que un cambio en CSS que rompa el estilo se detecta como incumplimiento.
- Revision de pull requests de frontend: como brazo de QA estetico del enjambre, se puede invocar en un pipeline para validar que los componentes nuevos respetan los tokens de diseno antes de fusionar.
- Versionado y trazabilidad de la definicion del agente: el `MANIFEST.json` con SHA-256 permite demostrar que la copia archivada en Hugging Face es la misma que se ejecuto, util en auditorias de cumplimiento.
- Archivado independiente del webspace: si axiomzerospc.org deja de estar disponible, el agente puede reconstruirse a partir de `agent.jsonc` en el gemelo o en el registro durable.
- Afinacion de la propia definicion del agente: al ser texto versionable, los cambios de comportamiento (reglas de conformidad, autoridad de las hebras) se pueden revisar como diffs de codigo.
- Comprobacion de coherencia en documentacion o demos publicas: el agente puede senalar paginas de un sitio que no siguen la paleta o la tipografia declaradas antes de una publicacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible. El repositorio no contiene pesos; no hay modelo que cargar en GPU.
- GPU recomendadas: no aplica. La ejecucion depende del webspace de AxiomZero o de su gemelo en Hugging Face Spaces.
- Consumer GPU: no aplica, al no haber inferencia local de un modelo en este repositorio.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. La libreria declarada es `axiomzero-agent` y la ejecucion se realiza en el webspace o en el twin.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No hay modelos comparables en la informacion proporcionada: este repositorio no es un modelo de lenguaje con parametros y contexto, sino la definicion declarativa de un agente.

## Limitaciones y advertencias
- El repositorio es un registro, no un servicio: no ejecuta por si mismo y requiere el webspace o el gemelo para funcionar.
- No contiene pesos entrenados; no puede usarse como checkpoint de un modelo de lenguaje.
- La licencia es `other` con nombre `defensive-public-commons`: no se detallan los terminos de uso comercial ni las obligaciones derivadas, por lo que debe revisarse el texto completo de la licencia antes de cualquier uso en produccion.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- El README advierte de que toda afirmacion producida en el entorno de ejecucion esta "receipt-gated"; el mecanismo de recibos no se describe y no es verificable desde este repositorio.
- Se desconoce el comportamiento del agente fuera del sistema AxiomZero y de su sistema de diseno objetivo; no hay evaluacion publica de su fiabilidad.
- Metadatos del repositorio (0 descargas, 0 likes, creado y actualizado el 2026-12-24) indican un artefacto recien publicado y sin validacion externa.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/aesthetic_qa_expert
- Webspace de AxiomZero: https://axiomzerospc.org
- Gemelo en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro durable (dataset): https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
