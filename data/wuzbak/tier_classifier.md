# Wuzbak/tier_classifier

## Resumen

`Wuzbak/tier_classifier` es un artefacto de tipo agente publicado en Hugging Face bajo el paraguas del proyecto AxiomZero. No se trata de un modelo neuronal con pesos entrenados: segun la propia model card, los agentes de AxiomZero son "chartas" (definiciones textuales versionadas) cuyo contenido operativo es el texto de la definicion, no un conjunto de parametros. El repositorio contiene dos ficheros, `agent.jsonc` (la definicion literal del agente) y `MANIFEST.json` (su hash SHA-256 para verificar integridad).

La funcion declarada del agente es etiquetar afirmaciones con el "nivel de evidencia" que realmente alcanzan, distinguiendo entre identidad, medido, convergente, metodologico, estructural y abierto. El objetivo es evitar que una analogia de nivel 3 se lea como fisica de nivel 1. Se identifica con el slot `Z74[63]` dentro del sistema AxiomZero.

Su relevancia actual es limitada fuera del ecosistema AxiomZero: no hay pipeline declarado, no hay idiomas declarados, no hay descargas ni likes, y la libreria asociada (`axiomzero-agent`) es propia del proyecto. Debe evaluarse como una definicion de agente, no como un modelo de lenguaje desplegable con inferencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de definicion de agente, sin pesos neuronales declarados) |
| Parametros totales | no disponible (no es un modelo con parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | defensive-public-commons (campo `license: other` con `license_name: defensive-public-commons`) |
| Formato de pesos | no aplica; ficheros `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal declarada. El artefacto es una definicion textual de agente en formato JSONC (`agent.jsonc`), acompanada de un manifiesto con el SHA-256 de esa definicion (`MANIFEST.json`). La model card indica explicitamente que el artefacto versionado es el texto de la definicion, no un conjunto de pesos entrenados.

No se declara proceso de entrenamiento, numero de tokens, composicion del dataset, ni tecnicas de ajuste como RLHF o DPO, porque el objeto publicado no es un modelo entrenado. La unica innovacion tecnica destacable es el mecanismo de verificacion de integridad mediante hash SHA-256, que permite comprobar que la copia publicada coincide con la copia que se ejecuto. La libreria declarada es `axiomzero-agent`, propia del proyecto.

## Capacidades

- Etiquetado de afirmaciones por nivel de evidencia: identidad, medido, convergente, metodologico, estructural y abierto.
- Distincion explicita entre analogia de nivel 3 y afirmacion de nivel 1, segun la descripcion del slot `Z74[63]`.
- Versionado de la definicion del agente como texto verificable.
- Verificacion de integridad mediante SHA-256 en `MANIFEST.json`.
- No se declaran capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Auditoria de afirmaciones cientificas: el agente etiqueta cada afirmacion con el nivel de evidencia que alcanza, de modo que un revisor puede distinguir rapidamente entre un dato medido y una analogia estructural.
- Control de calidad en documentacion tecnica: aplicar el etiquetado a borradores internos para detectar afirmaciones presentadas con un nivel de evidencia superior al que realmente tienen.
- Verificacion de procedencia de definiciones de agente: comparar el `MANIFEST.json` publicado con el hash de la definicion que se ejecuta en produccion para confirmar que no ha habido deriva.
- Integracion en el ecosistema AxiomZero: el agente esta pensado para ejecutarse dentro de la plataforma AxiomZero (`axiomzerospc.org`) y su space gemelo en Hugging Face Spaces.
- Revision de literatura: clasificar afirmaciones de un articulo o informe por nivel de evidencia como paso previo a una revision humana.
- Trazabilidad en pipelines de investigacion: registrar el slot `Z74[63]` y el hash de la definicion junto a cada etiquetado para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto no contiene pesos y no se declara un runtime de inferencia estandar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se declaran opciones como vLLM, llama.cpp, Ollama o TGI. La ejecucion se asocia a la plataforma AxiomZero y a su space gemelo en Hugging Face Spaces.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (definiciones de agente versionadas con etiquetado por nivel de evidencia). El artefacto no es equiparable a un modelo de lenguaje con parametros, contexto y benchmarks.

## Limitaciones y advertencias

- No es un modelo con pesos: no puede cargarse con bibliotecas de inferencia estandar ni cuantizarse.
- La licencia `defensive-public-commons` no es una licencia open source estandar; deben revisarse sus terminos antes de cualquier uso comercial.
- No se declaran idiomas soportados ni longitud de contexto.
- No hay pipeline declarado, descargas ni likes, lo que indica ausencia de validacion comunitaria.
- La libreria `axiomzero-agent` es propia del proyecto; la portabilidad fuera de AxiomZero no esta garantizada.
- El etiquetado por nivel de evidencia depende de la definicion textual del agente; no hay benchmarks que avalen su precision.
- Riesgo de sesgo y de alucinacion: no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/tier_classifier
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Plataforma AxiomZero: https://axiomzerospc.org
