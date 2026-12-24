# Wuzbak/labs_systems_expert

## Resumen

`Wuzbak/labs_systems_expert` es una definición de agente (charter) publicada por el usuario Wuzbak dentro del ecosistema AxiomZero, no un conjunto de pesos entrenados. El artefacto versionado es el texto que define el comportamiento del agente —un fichero `agent.jsonc` acompañado de un `MANIFEST.json` con su hash SHA-256—, de modo que el repositorio sirve para reproducir y auditar la configuración que se ejecuta en producción, no para descargar un modelo y hacer inferencia local.

El agente se describe como un experto de dominio "PsiCat" orientado a superficies de laboratorio y simulación: Labs, sandboxes de desarrollo, STEM y notebooks, simulaciones de electrones, plantas y ADN de Systems Labs, el Training Gym, el Lens Suite y la consola de ética AEON. El repositorio se publica bajo la licencia `defensive-public-commons` y utiliza la librería `axiomzero-agent` como formato de carga.

Su relevancia es acotada pero ilustrativa: muestra un patrón creciente de "agentes como configuración versionada" frente al modelo tradicional de distribuir checkpoints. Para desarrolladores e investigadores es útil como ejemplo de trazabilidad (hash del charter), pero no es un modelo evaluable con benchmarks ni ejecutable en frameworks estándar como vLLM, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (definición de agente basada en prompt/texto, no pesos neuronales) |
| Parametros totales | no disponible (no aplica: no hay pesos) |
| Parametros activos | no disponible (no aplica: no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (etiquetada como `other` en el Hub) |
| Formato de pesos | no disponible — artefactos: `agent.jsonc` y `MANIFEST.json` (SHA-256) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal que describir: el repositorio contiene un charter de agente en formato JSONC que define rol, dominio y comportamiento esperado, más un manifiesto con el hash SHA-256 para verificar que la copia publicada coincide con la que se ejecutó. La librería declarada es `axiomzero-agent`, propia del ecosistema AxiomZero, y el pipeline del Hub figura como no disponible.

No se documenta ningún proceso de entrenamiento, dataset, número de tokens, ajuste por RLHF/DPO ni técnica de optimización de inferencia. Cualquier capacidad del agente depende por completo del modelo subyacente sobre el que el runtime de AxiomZero lo ejecute, dato que no se especifica en la información disponible.

## Capacidades

- Actuación como experto de dominio en superficies de laboratorio y simulación del ecosistema AxiomZero (Labs, sandboxes de desarrollo, STEM y notebooks).
- Cobertura declarada de simulaciones de electrones, plantas y ADN de Systems Labs.
- Integración con el Training Gym y el Lens Suite.
- Participación en la consola de ética AEON.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: el artefacto es en sí una definición de agente, pero no se detallan mecanismos concretos.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Verificación de integridad del charter mediante SHA-256 en `MANIFEST.json`.

## Casos de uso

- Auditoría de reproducibilidad: comparar el SHA-256 de `MANIFEST.json` con el del charter desplegado en producción para demostrar que la configuración ejecutada es exactamente la publicada.
- Control de versiones de comportamiento: tratar el `agent.jsonc` como código versionado y revisar cambios de rol o dominio en pull requests antes de desplegar.
- Documentación de dominio para equipos de laboratorio: consultar la definición del experto PsiCat para entender qué superficies cubre (Labs, STEM, Systems Labs, Training Gym, Lens Suite, AEON).
- Integración en el runtime AxiomZero: cargar el charter con la librería `axiomzero-agent` para instanciar el agente en el entorno web de AxiomZero SPC o en su gemelo en Hugging Face Spaces.
- Trazabilidad en entornos regulados: usar el manifiesto con hash como evidencia de la configuración exacta que participó en una simulación o evaluación ética gestionada por la consola AEON.
- Base para experimentos comparativos de charters: clonar el `agent.jsonc` y modificar el dominio declarado para medir cómo cambia el comportamiento del agente manteniendo el mismo runtime y modelo subyacente.
- Referencia de formato: servir como plantilla para publicar otros agentes AxiomZero con el mismo par de ficheros (`agent.jsonc` + `MANIFEST.json`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El repositorio no contiene pesos, por lo que no consume VRAM por sí mismo; el consumo dependerá del modelo subyacente que use el runtime AxiomZero, que no se especifica.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no aplica al artefacto; dependerá del modelo que ejecute el agente.
- Opciones de despliegue: runtime `axiomzero-agent` en `https://axiomzerospc.org` y su gemelo en Hugging Face Spaces (`Wuzbak/axiomzero-webspace`). No hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI, dado que no hay pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Wuzbak/labs_systems_expert | Definición de agente en prompt (práctica general) | Repositorio de pesos (p. ej. safetensors/GGUF) |
|---|---|---|---|
| Naturaleza | Charter JSONC + manifiesto SHA-256 | Texto de sistema / plantilla de prompt | Checkpoint entrenado |
| Parámetros | no disponible (no aplica) | no disponible (no aplica) | Medibles y ejecutables |
| Contexto | no disponible | Depende del modelo anfitrión | Definido por el modelo |
| Licencia | defensive-public-commons | Variable según proyecto | Variable según proyecto |
| Ejecutabilidad local | No (requiere runtime AxiomZero) | Sí, en el modelo anfitrión | Sí, con frameworks estándar |
| Benchmarks | no disponible | no disponible | Habitualmente publicados |

No se han identificado en la información disponible modelos comparables específicos de la misma categoría dentro del ecosistema AxiomZero.

## Limitaciones y advertencias

- No contiene pesos: no puede ejecutarse de forma autónoma ni evaluarse con benchmarks estándar (MMLU, HumanEval, GSM8K).
- Su comportamiento real depende íntegramente del modelo subyacente y del runtime de AxiomZero, ambos no especificados.
- Idiomas soportados, longitud de contexto y capacidades de tool calling no están documentados.
- La licencia `defensive-public-commons` está etiquetada como `other` en el Hub; no se detallan en la información disponible las condiciones exactas de uso comercial, por lo que conviene revisar el texto completo de la licencia antes de cualquier despliegue productivo.
- El repositorio no registra descargas ni "likes" (0 y 0), lo que indica ausencia de validación externa o adopción documentada.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible, al no existir métricas ni evaluaciones publicadas.
- Al tratarse de un artefacto de configuración, un cambio en el `agent.jsonc` sin actualizar el manifiesto invalidaría la garantía de trazabilidad; conviene automatizar la verificación del SHA-256 en el pipeline de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/labs_systems_expert
- Sitio de ejecución: https://axiomzerospc.org
- Gemelo en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
