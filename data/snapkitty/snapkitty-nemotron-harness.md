# Snapkitty/snapkitty-nemotron-harness

## Resumen

SnapKitty Nemotron Harness es un entorno de ejecución determinista y local, no un modelo de lenguaje en sentido estricto. Lo publica el usuario Snapkitty en Hugging Face y su propósito es gobernar la ejecución de un agente basado en Nemotron/Ollama, de modo que el modelo de lenguaje actúe únicamente como recurso de cómputo no confiable. La autoridad sobre las acciones recae en capas externas: una capa de persona y control EmojiCode, tokens de syscall, compuertas de políticas en Prolog, verificación de pruebas en Lean 4, recuperación controlada y ejecución de shell en sandbox.

El problema que aborda es la pérdida de trazabilidad y la falta de garantías en los agentes que usan herramientas: el modelo puede alucinar estados, confundir categorías de prueba o pedir aclaraciones en lugar de ejecutar pasos acotados. La propuesta separa la emisión de intención (el LLM) de la validación de autoridad (Prolog, Lean) y del registro del resultado (recibos SHA-256/BLAKE3 con replay determinista). El repositorio tiene 0 GB de tamaño declarado, 0 descargas y 0 likes, y no expone pesos ni pipeline de inferencia.

La relevancia actual es la creciente necesidad de guardarraíles verificables en despliegues de agentes: el harness ofrece dos modos de compuerta Prolog (Tau Prolog/WASM en navegador y SWI-Prolog nativo en local) y tres niveles de compuerta Lean (estática en navegador, local con `lake build` y una futura WASM experimental). No se dispone de información sobre arquitectura, tamaño ni contexto del modelo Nemotron subyacente en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (harness de agentes; el LLM subyacente es Nemotron/Ollama) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | No disponible (repo de 0.0 GB; no contiene pesos) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un harness de orquestación. Su arquitectura lógica encadena capas: prompt de usuario, capa de persona EmojiCode, shell de prompt compatible con Nemotron, extracción de syscalls a partir de co-strings, compuerta de políticas en Prolog, compuerta de Lean 4, ejecución controlada de curl/bash/búsqueda, sellado de recibos SHA-256/BLAKE3 y replay con bundle de auditoría. En modo navegador/GitHub Pages, la compuerta Prolog se ejecuta con Tau Prolog sobre WASM FFI y la compuerta Lean es solo estática (escaneo); en modo local, la compuerta Prolog usa SWI-Prolog nativo y la compuerta Lean ejecuta `lake build` más un escaneo con `rg` de marcadores de deuda de prueba (`sorry`, `admit`, `axiom`, `opaque`).

La innovación técnica es la inversión de confianza: el modelo emite intención mediante tokens de syscall como `lean_gate`, `prolog_gate`, `emojicode_persona`, `tavily_search`, `google_search` y `curl_fetch`, pero no puede aprobar sus propias acciones. El kernel Prolog de ejemplo define syscalls permitidas (`lean_gate`, `prolog_gate`, `receipt_seal`, `file_read`, `build_check`) y peligrosas que requieren aprobación (`bash_exec`, `curl_fetch`, `file_write`), además de syscalls que obligan a sellar recibo. Solo la compuerta Lean local puede promover un teorema a `PROVED`; la estática en navegador se limita a `CLEAN_SCAN`, `SPEC` o `WARNING`. No hay información sobre datos de entrenamiento, tokens, RLHF ni DPO, porque no es un modelo entrenado.

## Capacidades

- Orquestación de agentes con modelo Nemotron/Ollama como motor de razonamiento y emisión de intención.
- Control de postura y persona mediante la capa EmojiCode.
- Extracción y validación de tokens de syscall estilo llamada al sistema.
- Validación simbólica de políticas en Prolog: permitir/denegar syscalls, exigir aprobación, exigir recibo y suprimir arrastre de aclaraciones.
- Verificación de estado de pruebas en Lean 4: escaneo estático de marcadores de deuda de prueba y verificación real con `lake build` en local.
- Recuperación controlada mediante búsqueda Tavily y Google Programmable Search con etiquetas de cuarentena de recuperación.
- Ejecución de shell en sandbox (curl, bash) sujeta a compuerta y aprobación.
- Sellado de recibos con SHA-256/BLAKE3 y replay determinista con bundle de auditoría.
- Soporte de function calling y tool use mediante el esquema de tokens de syscall.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Auditoría de agentes en producción: cada acción relevante se clasifica, se comprueba contra la política Prolog y se sella en un recibo, lo que permite reconstruir la cadena de decisiones con replay determinista. Es adecuado porque la autoridad no reside en el LLM.
- Verificación de pruebas formales en CI: la compuerta Lean local ejecuta `lake build` y escanea `sorry`, `admit`, `axiom` y `opaque` antes de promover un teorema a `PROVED`, integrándose en pipelines que no deben aceptar deuda de prueba.
- Ejecución controlada de comandos de build y test: el kernel Prolog marca `bash_exec` y `build_check` con requisitos de aprobación y recibo, de modo que un agente puede proponer comandos sin ejecutarlos por su cuenta.
- Recuperación web con cuarentena: las peticiones a Tavily y Google Search pasan por la compuerta de recuperación y se etiquetan, evitando que contenido externo no verificado se trate como autoridad.
- Demostración educativa en navegador: el modo GitHub Pages con Tau Prolog/WASM permite mostrar el modelo de gobernanza (permitir/denegar, persona, recibos) sin servidor, útil para formación en seguridad de agentes.
- Desarrollo de políticas de seguridad: el kernel Prolog es editable, lo que permite prototipar reglas de aprobación y de sellado para distintos dominios antes de desplegarlas en el modo local nativo.
- Reproducción de incidentes: los recibos SHA-256/BLAKE3 y el bundle de auditoría permiten reejecutar una sesión y comparar resultados para depurar fallos de política o de herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio referencia el dataset `Snapkitty/toolgate-bench`, pero no se incluyen métricas ni cifras de rendimiento en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no publicarse pesos ni tamaño del modelo Nemotron subyacente.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue del LLM: Nemotron vía Ollama en modo local; el harness no impone un runtime de inferencia adicional.
- Despliegue del harness: modo navegador (Tau Prolog/WASM, gate Lean estático) o modo local con SWI-Prolog nativo, Lean 4 con `lake build` y herramientas de shell en sandbox.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | SnapKitty Nemotron Harness | Frameworks de agentes con tool calling (genéricos) | Runtimes de verificación formal (Lean 4, Prolog) |
|---|---|---|---|
| Naturaleza | Harness de gobernanza sobre LLM | Orquestadores de herramientas | Verificadores simbólicos |
| Autoridad de política | Externa al LLM (Prolog/Lean) | Habitualmente en el prompt o en el LLM | Totalmente simbólica, sin LLM |
| Recibos y replay | SHA-256/BLAKE3 con replay determinista | Variable, a menudo ausente | No aplica |
| Pesos publicados | No | No aplica | No aplica |
| Licencia | AGPL-3.0 | Variable | Variable |

No se dispone de datos comparativos de rendimiento con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no incluye pesos, tokenizador ni pipeline de inferencia; requiere un Nemotron/Ollama externo.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes para uso en red y comercial; conviene revisar su compatibilidad con el producto.
- El repositorio declara 0.0 GB, 0 descargas y 0 likes, lo que sugiere un proyecto incipiente sin validación comunitaria.
- La compuerta Lean en navegador es solo estática y no puede afirmar `PROVED`; confiar en ella para verificación formal sería un error.
- La compuerta Lean WASM es experimental y futura; no está operativa.
- El harness asume que el LLM puede alucinar estados y confundir categorías de prueba; cualquier extensión de políticas debe mantener la autoridad fuera del modelo.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación del modelo subyacente.
- El uso de `bash_exec`, `curl_fetch` y `file_write` requiere aprobación explícita; una configuración laxa del kernel Prolog anularía las garantías.
- No se documentan límites de contexto ni comportamiento multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/snapkitty-nemotron-harness
- Discusiones: https://huggingface.co/Snapkitty/snapkitty-nemotron-harness/discussions/new
- Colección de lanzamientos: https://huggingface.co/collections/Snapkitty/flagship-releases-october-2026-6acd83199105403d2fc0a4f2
- Dataset referenciado: https://huggingface.co/datasets/Snapkitty/toolgate-bench
