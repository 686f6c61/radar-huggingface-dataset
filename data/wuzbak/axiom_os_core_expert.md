# Wuzbak/axiom_os_core_expert

## Resumen

`Wuzbak/axiom_os_core_expert` es un artefacto publicado en Hugging Face por el usuario Wuzbak bajo la librería `axiomzero-agent`, dentro del proyecto AxiomZero. No se trata de un modelo de pesos entrenados, sino de la definición textual de un agente: la model card indica explícitamente que "un agente de AxiomZero es una carta fundacional, y el artefacto que lo define es el texto, por lo que eso es lo que se versiona". El repositorio contiene dos ficheros: `agent.jsonc` (la definición del agente tal como se ejecuta) y `MANIFEST.json` (su hash SHA-256 para verificar la correspondencia con la copia ejecutada).

El rol declarado del agente es el de experto de dominio PsiCat sobre los productos de kernel y motor de AxiomZero: AxiomOS Core (kernel, SOS, compactificación y pipeline cognitivo), Holon Zero, Omega Synthesis, los niveles de integridad electoral de EIGE y la pila de ciencias de la Tierra de TerraOS. Por tanto, su utilidad no es la inferencia de un modelo lingüístico propio, sino la configuración y el comportamiento de un agente que presumiblemente se ejecuta sobre otro modelo subyacente no especificado en el repositorio.

La relevancia del artefacto es limitada y muy específica: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas identificados. Resulta relevante únicamente para quien necesite reproducir o auditar el agente `axiom_os_core_expert` dentro del ecosistema AxiomZero, mediante la verificación del manifiesto SHA-256 frente a la definición publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: no es un modelo de pesos, es una definición de agente en texto (`agent.jsonc`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | `defensive-public-commons` (etiquetada como `license: other`) |
| Formato de pesos | no disponible; artefactos publicados: `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento documentado. El artefacto versionado es una definición de agente en formato JSONC, acompañada de un manifiesto con el hash SHA-256 para garantizar integridad y trazabilidad entre la copia publicada y la que se ejecuta en producción. La librería declarada es `axiomzero-agent`, un componente propio del proyecto AxiomZero.

La model card describe el dominio del agente (PsiCat) como el conjunto de productos de kernel y motor: AxiomOS Core con su kernel, SOS, compactificación y pipeline cognitivo; Holon Zero; Omega Synthesis; los niveles de integridad electoral de EIGE; y la pila de ciencias de la Tierra de TerraOS. No se especifica sobre qué modelo base se ejecuta el agente, ni presupuesto de tokens de entrenamiento, ni datos de ajuste fino, ni técnicas de alineamiento como RLHF o DPO. La innovación declarada es metodológica: versionar la definición textual del agente en lugar de pesos, de modo que la identidad del agente quede fijada por su carta fundacional.

## Capacidades

- Definición declarativa de un agente de dominio (PsiCat) en `agent.jsonc`, con roles, alcance y comportamiento descritos en texto.
- Especialización temática declarada en AxiomOS Core (kernel, SOS, compactificación, pipeline cognitivo), Holon Zero, Omega Synthesis, niveles de integridad electoral de EIGE y TerraOS.
- Verificación de integridad mediante `MANIFEST.json` con SHA-256 del fichero de definición.
- Capacidades efectivas de generación de texto, razonamiento, código, matemáticas, visión, tool calling, uso de agentes o multilingüismo: no disponibles, al no haber modelo de pesos和行为 asociados en el repositorio.
- No se documenta soporte de modo de razonamiento, visión ni audio.

## Casos de uso

- Auditoría de reproducibilidad de un agente: descargar `agent.jsonc` y `MANIFEST.json`, calcular el SHA-256 del primero y comprobar que coincide con el manifiesto, garantizando que la definición publicada es la misma que se ejecutó.
- Control de versiones de la identidad del agente: al ser la definición un fichero de texto, puede gestionarse en Git con diffs revisables y revisiones firmadas, algo imposible con pesos binarios equivalentes.
- Despliegue interno del experto de dominio en AxiomOS Core: usar la definición como carta fundacional del agente en un runtime `axiomzero-agent` que la cargue y la inyecte en el modelo subyacente elegido.
- Documentación técnica de producto: la definición sirve como fuente de verdad del alcance y los límites del agente sobre kernel, SOS, compactificación, pipeline cognitivo, Holon Zero, Omega Synthesis, EIGE y TerraOS.
- Verificación de cadena de custodia en entornos regulados: el par definición más hash permite demostrar qué configuración exacta de agente generó una salida, útil en procesos de auditoría de integridad electoral de EIGE.
- Integración en pipelines de evaluación de agentes: cargar `agent.jsonc` en un banco de pruebas para comparar el comportamiento del experto de dominio con otras cartas de agente de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM para el artefacto publicada: `agent.jsonc` y `MANIFEST.json` son ficheros de texto de tamaño reducido y no contienen pesos.
- Los requisitos de cómputo dependen íntegramente del modelo subyacente sobre el que se ejecute el agente, que no está especificado en el repositorio.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible, condicionado al modelo base no declarado.
- Opciones de despliegue: runtime `axiomzero-agent` del proyecto AxiomZero; instancia web en https://axiomzerospc.org y espacio gemelo en Hugging Face Spaces. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados. Los artefactos de tipo "definición de agente" (fichero declarativo más manifiesto de integridad) no son directamente comparables con modelos de pesos, y el repositorio no cita alternativas del mismo ecosistema.

| Modelo | Naturaleza del artefacto | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wuzbak/axiom_os_core_expert | Definición de agente (`agent.jsonc` + `MANIFEST.json`) | no disponible | defensive-public-commons | 0 descargas, 0 likes |
| Alternativas equivalentes | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de pesos: no puede ejecutarse por sí solo ni generar texto sin un motor de inferencia y un modelo subyacente no especificado.
- El comportamiento real del agente depende del modelo base y del runtime `axiomzero-agent`, ninguno de los cuales se detalla en la model card; la reproducibilidad de las salidas no queda garantizada.
- Datos de licencia ambiguos: la etiqueta es `license: other` con nombre `defensive-public-commons`; conviene revisar los términos completos antes de cualquier uso comercial, ya que no se describen en el repositorio.
- Sin datos de idiomas, por lo que el rendimiento multilingüe del agente resultante es desconocido.
- Riesgo de deriva entre la definición publicada y la ejecutada si no se verifica el SHA-256 del manifiesto.
- Sin benchmarks, sin descargas y sin validación comunitaria: no hay evidencia pública de calidad ni de comportamiento en producción.
- El alcance temático es muy restringido a productos propietarios de AxiomZero, lo que reduce su utilidad fuera de ese ecosistema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/axiom_os_core_expert
- Sitio del proyecto: https://axiomzerospc.org
- Espacio gemelo en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
