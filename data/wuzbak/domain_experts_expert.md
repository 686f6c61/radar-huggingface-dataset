# Wuzbak/domain_experts_expert

## Resumen

`domain_experts_expert` es un paquete de definición de agente publicado por el usuario Wuzbak bajo el identificador AxiomZero, no un modelo de aprendizaje automático con pesos entrenados. El propio repositorio lo indica de forma explícita: los agentes de AxiomZero son charters (definiciones textuales versionadas) y el artefacto relevante es el texto de la definición, no un checkpoint. El paquete se asocia al pack "Domain Experts" y actúa como un PsiCat domain expert orientado a recuperación AST sobre materiales y docstrings de estructura atómica.

El contenido declarado cubre tres funciones: recuperación a nivel de código, ensamblado de respuestas de recuperación y el establecimiento de límites epistemológicos, en concreto que una respuesta respaldada por un docstring no constituye una medición. La librería declarada es `axiomzero-agent`, lo que indica que la carga y ejecución dependen de ese entorno propietario y no de stacks habituales como `transformers`, `llama.cpp` o `vLLM`.

Su relevancia ahora es limitada pero informativa: sirve como ejemplo de patrón de publicación de agentes como definiciones auditables (con `agent.jsonc` y `MANIFEST.json` con SHA-256) en lugar de pesos. No se dispone de arquitectura, número de parámetros ni longitud de contexto, porque el artefacto no es un modelo neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (definición de agente, no modelo neuronal) |
| Parametros totales | No disponible (sin pesos entrenados declarados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | defensive-public-commons (etiqueta `license: other`) |
| Formato de pesos | No disponible; el repositorio contiene `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura neuronal que describir: el repositorio contiene una definición de agente en formato JSON con comentarios (`agent.jsonc`) y un manifiesto (`MANIFEST.json`) con el hash SHA-256 que permite verificar que la copia publicada coincide con la que se ejecutó. La librería asociada es `axiomzero-agent`, y las etiquetas del repositorio (`axiomzero`, `agent`, `braid`, `axiomzero-agent`) apuntan a un runtime propio de AxiomZero.

No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset, técnicas de ajuste (RLHF, DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. La definición textual describe el perfil del agente: recuperación AST sobre materiales y docstrings de estructura atómica, ensamblado de respuestas de recuperación a nivel de código y distinción explícita entre evidencia documental (docstring) y medición.

## Capacidades

- Recuperación AST sobre materiales y docstrings de estructura atómica, según la descripción del charter.
- Ensamblado de respuestas de recuperación a nivel de código.
- Establecimiento de límites epistemológicos: el charter indica que una respuesta respaldada por un docstring no equivale a una medición.
- Integración en el runtime `axiomzero-agent` mediante el fichero `agent.jsonc`.
- Verificación de integridad de la definición mediante `MANIFEST.json` y su SHA-256.
- No se declaran capacidades de generación de texto libre, tool calling, agentes multi-paso, multilingüismo, visión, audio ni modo de razonamiento extendido más allá de lo descrito en el charter.

## Casos de uso

- Auditoría de definiciones de agente: el fichero `MANIFEST.json` con SHA-256 permite comprobar que la definición publicada en Hugging Face coincide con la que se ejecuta en producción, un requisito habitual en entornos con trazabilidad de configuración.
- Recuperación sobre código con estructura atómica: el agente está descrito para recuperación AST sobre materiales y docstrings, lo que encaja en asistentes de exploración de bases de código con documentación técnica asociada.
- Control de calidad de respuestas técnicas: el charter establece que una respuesta respaldada por un docstring no es una medición, lo que sirve como criterio de revisión en pipelines que mezclan documentación con resultados experimentales.
- Versionado de comportamiento sin reentrenamiento: al ser una definición textual, los cambios de comportamiento se revisan como cambios de texto en control de versiones en lugar de requerir nuevos checkpoints.
- Reproducibilidad de entornos de agentes: el par `agent.jsonc` + `MANIFEST.json` permite fijar la configuración exacta de un agente dentro de un despliegue de AxiomZero.
- Evaluación de patrones de publicación de agentes: útil para equipos que estudian cómo publicar agentes como artefactos auditables frente al modelo clásico de publicación de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos, por lo que no aplica un cálculo de memoria por parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el artefacto se ejecuta en el entorno `axiomzero-agent` y en la instancia indicada por el autor (https://axiomzerospc.org y el Space https://huggingface.co/spaces/Wuzbak/axiomzero-webspace). No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | domain_experts_expert | Modelo de pesos abierto típico | Otro charter de agente |
|---|---|---|---|
| Naturaleza del artefacto | Definición textual (`agent.jsonc` + `MANIFEST.json`) | Pesos en safetensors/GGUF | No disponible |
| Parámetros | No aplica | Declarados en la model card | No disponible |
| Contexto | No disponible | Declarado | No disponible |
| Licencia | defensive-public-commons | Variable | No disponible |
| Ejecución | Runtime `axiomzero-agent` | `transformers`, `vLLM`, `llama.cpp` | No disponible |
| Benchmarks | No disponibles | Habitualmente publicados | No disponible |

No se identifican en la información proporcionada modelos comparables de la misma categoría (charters de agente versionados como texto) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados: no debe evaluarse como un modelo generativo ni esperarse capacidades de inferencia autónomas fuera del runtime `axiomzero-agent`.
- La licencia es `other` con nombre `defensive-public-commons`; no se detallan en la información disponible los términos exactos de uso comercial, redistribución o modificación, por lo que deben revisarse antes de cualquier uso en producción.
- No se declaran idiomas soportados, longitud de contexto ni arquitectura, lo que impide estimar cobertura lingüística y límites de entrada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo día (2026-12-24T06:33:53Z), por lo que no existe validación externa de su funcionamiento.
- La ejecución depende de la disponibilidad del entorno propietario AxiomZero y de sus instancias web; un cambio o caída de ese runtime invalida el uso del charter.
- El propio charter advierte que una respuesta respaldada por un docstring no es una medición: las salidas de recuperación documental no deben presentarse como resultados experimentales validados.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en producción, al no tratarse de un modelo con pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/domain_experts_expert
- Space gemelo en Hugging Face: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
- Paper, blog y repositorio adicionales: no disponibles en la información proporcionada.
