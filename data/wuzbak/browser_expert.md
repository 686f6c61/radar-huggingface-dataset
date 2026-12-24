# Wuzbak/browser_expert

## Resumen

browser_expert es un artefacto publicado por el usuario Wuzbak dentro del ecosistema AxiomZero, etiquetado como agente especialista de dominio ("PsiCat domain expert") para el "integrity browser": las builds de Electron y Android, la extension, su lectura de una pagina frente a un registro de fuentes y los limites de lo que una extension de navegador puede o no ver. El repositorio no contiene pesos entrenados, sino una definicion de agente en texto (`agent.jsonc`) acompanada de un manifiesto con su SHA-256 (`MANIFEST.json`) para verificar la copia frente a la que se ejecuto.

El proyecto se presenta explicitamente como "an agent's definition, not trained weights": en AxiomZero los agentes son cartas fundacionales (charters) y lo que se versiona es el texto de la definicion, no un checkpoint neuronal. Por tanto, no hay arquitectura de red, parametros, ventana de contexto ni dataset de entrenamiento que evaluar en el sentido habitual de una ficha de modelo.

Su relevancia es limitada y muy especifica: sirve como ejemplo de un patron de distribucion de agentes basado en definiciones versionadas y verificables criptograficamente, y como referencia para quien quiera reproducir el comportamiento de ese agente concreto dentro de la plataforma AxiomZero. Para cualquier otro uso no es un modelo utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es una definicion de agente en texto (`agent.jsonc`), no una red neuronal entrenada |
| Parametros totales | no disponible (sin pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Otra: defensive-public-commons |
| Formato de pesos | No hay pesos. Artefactos: `agent.jsonc` y `MANIFEST.json` (SHA-256) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento documentado. El artefacto es un charter de agente: un fichero de configuracion en formato JSONC que describe el rol del agente (especialista de dominio en el integrity browser de AxiomZero), acompanado de un manifiesto con el hash SHA-256 del fichero para garantizar que la copia publicada coincide con la que se ejecuto en produccion.

La libreria declarada es `axiomzero-agent`, que actua como runtime de estas definiciones. Se desconoce que modelo base ejecuta el charter en tiempo de inferencia, asi que no se pueden reportar tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento (RLHF, DPO, etc.). La innovacion tecnica del repositorio es de tipo de ingenieria de software y trazabilidad: separar definicion, versionado y verificacion de integridad del agente frente al modelo subyacente.

## Capacidades

- Rol declarado: especialista de dominio en el integrity browser de AxiomZero (builds Electron y Android, extension de navegador).
- Interpretacion de una pagina web frente a un registro de fuentes ("source register").
- Conocimiento declarado sobre los limites de observacion de una extension de navegador (que puede y que no puede ver).
- No se documentan capacidades de generacion de codigo, matematicas, vision, audio ni tool calling mas alla de las implicitas en su rol de agente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Versionado y auditoria de definiciones de agente: publicar `agent.jsonc` junto a `MANIFEST.json` permite comparar el SHA-256 del charter desplegado con el publicado y detectar derivas entre entornos, algo habitual en pipelines de agentes en produccion.
- Reproducibilidad de agente en integracion continua: un paso de CI puede verificar el hash del manifiesto antes de arrancar el agente, bloqueando despliegues con definiciones no aprobadas.
- Evaluacion del integrity browser de AxiomZero: el charter documenta el criterio con el que el agente contrasta el contenido de una pagina contra un registro de fuentes, lo que sirve como especificacion legible para revisar su comportamiento.
- Formacion y onboarding de desarrolladores de extensiones: el fichero explicita las restricciones de lo que una extension puede observar, util como material de referencia dentro del proyecto.
- Referencia para disenar charters equivalentes: sirve de plantilla para construir agentes especializados por dominio (aqui, navegador y verificacion de fuentes) usando el mismo esquema JSONC y manifiesto.
- Comparacion de versiones de agente entre despliegues web y espacio de Hugging Face: el autor enlaza la web de AxiomZero y un Space gemelo, de modo que el hash permite comprobar si ambos sirven la misma definicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de una definicion de agente sin pesos asociados, no hay metricas de MMLU, HumanEval, GSM8K ni equivalentes que reportar.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no contiene pesos y no declara el modelo base que ejecuta el agente.
- GPU recomendadas: no disponibles.
- Ejecucion en GPU de consumo: no se puede determinar con la informacion disponible.
- Opciones de despliegue: la libreria declarada es `axiomzero-agent`; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada artefactos comparables de la misma categoria (charters de agente versionados con manifiesto SHA-256 y licencia defensive-public-commons) ni modelos de pesos abiertos contra los que establecer una comparacion tecnica.

## Limitaciones y advertencias

- No es un modelo entrenado: no puede invocarse como checkpoint ni se puede medir su calidad con benchmarks estandar.
- Sesgos conocidos: no disponibles; al no existir datos de entrenamiento ni idiomas declarados, no hay informacion sobre sesgos.
- Riesgo de alucinacion: recae integramente en el modelo base que ejecute el charter, que no se especifica.
- Cobertura de idiomas: no disponible.
- Restricciones de licencia: licencia propia "defensive-public-commons" (campo `license: other`); no se han detallado en la model card las condiciones de uso comercial, por lo que hay que consultar el texto de la licencia antes de cualquier uso en produccion.
- Advertencia de integridad: el manifiesto solo verifica el hash del fichero publicado frente al que se ejecuto; no garantiza el comportamiento del agente ni la correccion del runtime `axiomzero-agent`.
- Alcance muy reducido: el documento se limita a un dominio concreto (integrity browser de AxiomZero) y no aporta informacion reutilizable fuera de ese ecosistema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/browser_expert
- Sitio de AxiomZero: https://axiomzerospc.org
- Espacio gemelo en Hugging Face: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
