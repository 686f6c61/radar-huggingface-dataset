# Wuzbak/omega_observatory_expert

## Resumen

`omega_observatory_expert` es un artefacto publicado por el autor Wuzbak (organización AxiomZero) en Hugging Face. No se trata de un modelo de lenguaje con pesos entrenados, sino de la definición textual de un agente: la model card indica explícitamente que "an agent's definition, not trained weights" y que el artefacto versionado es el texto que constituye al agente. El repositorio contiene dos ficheros, `agent.jsonc` (la definición literal) y `MANIFEST.json` (su hash SHA-256).

El agente se describe como un experto de dominio "PsiCat" para los observatorios Omega y Shadow. Su cometido declarado es la lectura en aritmética exacta de por qué coinciden las dos rutas de derivación del marco, qué condición selecciona el par (5,7,74) y el sector contrafactual (5,6,61) leído junto a él. La etiqueta `braid` y el nombre del par sugerido apuntan a un marco matemático propio del autor.

Es relevante ahora como ejemplo de una categoría distinta de artefacto en Hugging Face: agentes definidos por una carta o charter en lugar de por pesos neuronales, lo que permite versionar y verificar integridad mediante SHA-256 sin distribuir checkpoints. No hay información sobre arquitectura, tamaño, contexto ni idiomas, y el propio autor declara que no existen pesos entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es una definición textual de agente) |
| Parametros totales | no disponible (sin pesos entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other` / `defensive-public-commons` |
| Formato de pesos | no disponible (ficheros `agent.jsonc` y `MANIFEST.json`; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni proceso de entrenamiento documentado. El artefacto es un charter de agente: la model card lo describe como la definición que "hace que los agentes sean lo que son" y que por tanto es lo que se versiona. El repositorio contiene `agent.jsonc`, definición literal tomada del código fuente que lo ejecuta, y `MANIFEST.json`, con su SHA-256 para demostrar que la copia publicada coincide con la que se ejecutó.

La librería declarada es `axiomzero-agent`, propia del autor, y las etiquetas incluyen `axiomzero-agent`, `axiomzero`, `agent` y `braid`. El dominio de especialización declarado es la lectura en aritmética exacta del marco de los observatorios Omega y Shadow: por qué coinciden sus dos rutas de derivación, qué condición selecciona el par (5,7,74) y cómo se lee el sector contrafactual (5,6,61) junto a este. No se detalla el motor de inferencia ni qué modelo subyacente, si alguno, ejecuta el charter.

## Capacidades

- Actuar como experto de dominio en el marco Omega/Shadow descrito en la model card.
- Razonamiento en aritmética exacta sobre los pares (5,7,74) y (5,6,61) y sobre la coincidencia de las dos rutas de derivación.
- Trazabilidad de resultados: cada resultado declarado "lleva su standing", es decir, su nivel de respaldo o condición.
- Agente etiquetado como `agent`, con la expectativa de comportamiento autónomo propia de la librería `axiomzero-agent`.
- Sin indicadores de tool calling, function calling, visión, audio, modo de razonamiento extendido ni capacidades multilingües documentadas en la información disponible.

## Casos de uso

- Auditoría matemática del marco Omega/Shadow: consultar al agente para verificar en aritmética exacta por qué las dos rutas de derivación producen el mismo resultado y qué condiciones son necesarias para ello.
- Selección de parámetros: usar el agente para razonar qué condición selecciona el par (5,7,74) frente a alternatives, y documentar el criterio.
- Análisis contrafactual: estudiar el sector (5,6,61) "leído junto a" el par principal, como escenario alternativo cuantificado.
- Verificación de integridad de despliegue: comprobar con `MANIFEST.json` que la definición del agente desplegada coincide bit a bit con la versión publicada en Hugging Face.
- Versionado reproducible de agentes: usar el patrón charter + SHA-256 como alternativa a distribuir checkpoints cuando el Comportamiento depende de la definición textual y no de pesos.
- Integración en el Twin de Space `axiomzero-webspace` y en `axiomzerospc.org` como componente de dominio especializado dentro de un sistema pentagonal mayor.
- Trazabilidad de resultados en informes técnicos: exigir al agente que adjunte el "standing" de cada resultado matemático que emita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no existir pesos entrenados, las métricas convencionales de modelos de lenguaje (MMLU, HumanEval, GSM8K) no son aplicables a este artefacto.

## Requisitos de hardware

- No se requiere VRAM para el artefacto en sí: son dos ficheros de texto (JSONC y JSON), no checkpoints. El almacenamiento necesario es del orden de kilobytes.
- Los requisitos de cómputo reales dependen del motor que ejecute el agente (`axiomzero-agent`) y del modelo, si lo hubiera, que el charter exija. Esta información no está disponible.
- No hay datos sobre GPU recomendadas (A100, H100, RTX 4090), ni sobre compatibilidad con GPU de consumo, porque el artefacto no es un modelo neuronal.
- Opciones de despliegue: la model card enlaza a `https://axiomzerospc.org` y al Space Twin `https://huggingface.co/spaces/Wuzbak/axiomzero-webspace`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: el artefacto no es comparable con modelos de lenguaje convencionales, y en la información proporcionada no se describen otros agentes charter de la misma categoría.

| Aspecto | omega_observatory_expert | Alternativas estándar |
|---|---|---|
| Tipo de artefacto | Charter de agente (definición textual) | Checkpoints de pesos neuronales |
| Parámetros | no disponible (sin pesos) | Depende del modelo |
| Contexto | no disponible | Depende del modelo |
| Verificabilidad | SHA-256 sobre la definición | SHA-256 sobre tensores |
| Licencia | `other` / `defensive-public-commons` | Varía por modelo |
| Disponibilidad | Hugging Face, 0 descargas | Amplia |

## Limitaciones y advertencias

- **No es un modelo entrenado**: no hay pesos, ni arquitectura, ni contexto, ni idiomas con los que se pueda predecir su comportamiento fuera del entorno AxiomZero. No debe tratarse como un LLM autónomo.
- **Dominio altamente especializado**: el alcance declarado es ambiguo fuera del marco del autor (observatorios Omega y Shadow, pares (5,7,74) y (5,6,61)); no hay literatura independiente listada.
- **Riesgo de alucinación en sentido "de marco"**: el agente declara adjuntar un "standing" a cada resultado, pero no se documenta cómo se calcula ni cómo se audita, por lo que puede haber afirmaciones de las que no se sepa su nivel de respaldo fuera del contexto original.
- **Licencia `other` / `defensive-public-commons`**: no es una licencia estándar como Apache 2.0 o MIT; hay que revisar el texto de la licencia en el repositorio antes de cualquier uso comercial o de redistribución.
- **Sin datos de idioma**: no se declaran idiomas soportados; no hay garantía de comportamiento en castellano ni en ningún otro idioma.
- **Cero adopción observable**: 0 descargas, 0 "likes", y una sola versión fechada el 2026-12-24 sin actualizaciones posteriores. No hay evidencia de uso en producción.
- **Dependencia de la librería propia**: la librería `axiomzero-agent` es del propio autor y no se documenta su madurez, mantenimiento ni compatibilidad con infraestructura estándar (vLLM, OAI-compatible, etc.).
- **Enlace externo**: el despliegue principal depende de un dominio de terceros (`axiomzerospc.org`), con el Space de Hugging Face como "twin"; no se detalla el proceso de sincronización entre ambos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/omega_observatory_expert
- Space Twin (despliegue web): https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
