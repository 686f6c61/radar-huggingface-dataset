# Wuzbak/light_color_expert

## Resumen

`Wuzbak/light_color_expert` es un artefacto de tipo *charter* o definicion de agente, no un modelo de lenguaje con pesos entrenados. Lo publica el usuario Wuzbak dentro del ecosistema AxiomZero y se distribuye con la libreria `axiomzero-agent`. El repositorio contiene `agent.jsonc` (la definicion textual del agente, copiada literalmente de la fuente que lo ejecuta) y `MANIFEST.json` (su hash SHA-256 para verificar integridad).

El agente se describe como un "PsiCat expert for the Light & Colour Observatory", es decir, un asistente especializado en ciencia externa de la radiacion: espectros, optica ondulatoria, radiometria frente a fotometria, colorimetria, captura y visualizacion. Cada afirmacion que produce se etiqueta segun la clase de evidencia que la respalda y los instrumentos se recalculan en el navegador.

Es relevante ahora porque representa una aproximacion distinta a la publicacion de modelos: en lugar de versionar pesos, se versiona la definicion del agente. No hay informacion disponible sobre arquitectura de red neuronal, parametros, contexto ni datos de entrenamiento, ya que el artefacto no es un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo con pesos; es una definicion de agente en `agent.jsonc`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `defensive-public-commons` (etiquetada como `other`) |
| Formato de pesos | No aplica; el repositorio contiene `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento documentado. El artefacto es una definicion declarativa de agente (un *charter*) escrita en JSONC, que describe el comportamiento, el dominio de especialidad y las reglas de etiquetado de evidencia del agente. La model card indica explicitamente que el artefacto versionado es el texto de la definicion, no unos pesos entrenados.

El agente se ejecuta en el ecosistema AxiomZero, con una instancia web en `axiomzerospc.org` y un *twin* en un Space de Hugging Face. No se proporcionan detalles sobre el modelo base que pueda estar por debajo, ni sobre datos de entrenamiento, RLHF, DPO o innovaciones tecnicas de inferencia.

## Capacidades

- Especializacion declarada en ciencia de la luz y el color: radiacion, espectros, optica ondulatoria, radiometria, fotometria, colorimetria, captura y visualizacion.
- Etiquetado de cada afirmacion segun la clase de evidencia que la respalda.
- Recalculo de instrumentos en el navegador (segun la descripcion del agente).
- Integracion con el ecosistema AxiomZero (tags `axiomzero`, `agent`, `braid`).
- No hay informacion disponible sobre generacion de texto general, codigo, matematicas, vision, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Consulta tecnica sobre colorimetria: el agente puede responder preguntas sobre espacios de color, iluminantes y funciones de ajuste cromatico, etiquetando cada afirmacion con la clase de evidencia que la respalda.
- Calculo de magnitudes radiometricas y fotometricas: util para convertir entre magnitudes radiometricas y fotometricas en el navegador, con los instrumentos recalculados en cliente.
- Analisis de espectros y optica ondulatoria: apoyo a la interpretacion de espectros y fenomenos ondulatorios dentro del dominio declarado del agente.
- Educacion y divulgacion cientifica: explicar conceptos de captura y visualizacion de color con trazabilidad de evidencia.
- Verificacion de integridad de definiciones de agente: el `MANIFEST.json` con SHA-256 permite comprobar que la copia publicada coincide con la que se ejecuto.
- Auditoria de afirmaciones cientificas: el etiquetado por clase de evidencia facilita revisar la base de cada afirmacion en contextos de investigacion.
- Integracion en flujos AxiomZero: el agente puede desplegarse como parte de la plataforma AxiomZero mediante su definicion `agent.jsonc`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica para inferencia de un modelo con pesos: el artefacto es una definicion de agente en texto.
- La ejecucion se realiza en el ecosistema AxiomZero (instancia web en `axiomzerospc.org` y Space `Wuzbak/axiomzero-webspace`).
- No hay informacion disponible sobre VRAM, GPU recomendadas, latencia ni throughput.
- No hay informacion disponible sobre opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI).

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la informacion proporcionada, ya que el artefacto no es un modelo de lenguaje con pesos sino una definicion de agente.

## Limitaciones y advertencias

- No es un modelo entrenado: no tiene pesos, parametros ni contexto medibles; no debe evaluarse como un LLM.
- La licencia `defensive-public-commons` (etiquetada como `other`) no es una licencia estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- El dominio esta restringido a ciencia de la luz y el color; no hay evidencia de capacidades generales.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- La ejecucion depende del ecosistema AxiomZero; no se documenta portabilidad a otros entornos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que respalde su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/light_color_expert
- Space twin: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Plataforma AxiomZero: https://axiomzerospc.org
