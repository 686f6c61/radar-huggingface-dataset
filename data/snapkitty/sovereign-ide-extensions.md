# Snapkitty/sovereign-ide-extensions

## Resumen

El repositorio `Snapkitty/sovereign-ide-extensions` no contiene un modelo de inteligencia artificial, sino un conjunto de dos extensiones para Visual Studio Code (`magma-protocol` y `sovereign-status`) escritas en TypeScript. Su funcion es conectar el editor con una instancia local de SnapKitty Sovereign OS, un supuesto sistema operativo de IA que expone una cadena WORM (write-once-read-many) denominada LEDGE y un protocolo de gobernanza llamado MAGMA. Las extensiones permiten sellar codigo y decisiones (hashes SHA-256) en esa cadena y consultar su estado en la barra de estado del editor.

El componente "inteligente" no reside en este repositorio: las extensiones son clientes que realizan peticiones HTTP a endpoints como `/api/labs/ledge/seal` y `/api/merkle/root` en `http://localhost:3000`. Por tanto, no hay pesos, tokenizador, arquitectura de red neuronal ni proceso de entrenamiento que describir. Cualquier capacidad de generacion de texto o razonamiento depende de un servicio externo no incluido ni documentado en la informacion disponible.

La relevancia de esta ficha es principalmente aclaratoria: el repositorio aparece etiquetado en Hugging Face junto a modelos, pero su naturaleza es la de una herramienta de desarrollo (developer-tools) bajo una licencia propietaria denominada Sovereign Source License. No debe confundirse con un modelo de lenguaje desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (extensiones de VS Code en TypeScript; no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | Sovereign Source License (propietaria; la model card menciona tambien "MIT License" de forma contradictoria) |
| Formato de pesos | No disponible (no hay pesos; el codigo se distribuye como extension VS Code en TypeScript) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni entrenamiento. El repositorio contiene dos extensiones de VS Code: `magma-protocol`, que actua como bus de comandos e interfaz para sellar selecciones o ficheros en la cadena WORM, y `sovereign-status`, que sondea cada 30 segundos el estado de la cadena y lo muestra en la barra de estado. La comunicacion se realiza por HTTP contra una instancia local de SnapKitty OS, configurable mediante el ajuste `magma.osUrl`.

El protocolo MAGMA define prefijos de nivel (SEAL, ANCHOR, FLUX, SENTINEL, VAULT, ORACLE, FORGE, NOVA, LOC) y atajos con `$` (`$seal`, `$anchor`, `$flux`, `$watch`, `$vault`, `$query`, `$forge`, `$ask`). Las extensiones ofrecen autocompletado de estos atajos, sellado automatico al guardar (opcional, desactivado por defecto) y sellado del hash de cada commit de git (activado por defecto). No se documenta ningun proceso de entrenamiento, dataset ni tecnica de optimizacion.

## Capacidades

- Sellar selecciones de codigo o ficheros completos (hash SHA-256) en una cadena WORM remota mediante `Ctrl+Shift+S` y `Ctrl+Shift+L`.
- Abrir un panel de terminal MAGMA dentro de VS Code para introducir instrucciones con prefijos `§` o `$`.
- Autocompletado en linea de niveles y atajos del protocolo MAGMA.
- Sellado automatico del hash de fichero al guardar (configurable, por defecto desactivado).
- Sellado del hash de cada commit de git en LEDGE (configurable, por defecto activado).
- Visualizacion del estado de la cadena (head y numero de agentes) en la barra de estado, con sondeo cada 30 segundos.
- Enrutado de instrucciones a agentes (por defecto `FORGE`) a traves del bus de comandos.
- No incluye generacion de texto, razonamiento, codigo, vision ni tool calling propios: depende del servicio SnapKitty OS externo.

## Casos de uso

- Trazabilidad de decisiones de desarrollo: sellar cada fichero guardado o cada commit en una cadena WORM para disponer de un registro inmutable de cambios, util en entornos con requisitos de auditoria.
- Gobernanza de codigo en equipos: usar el panel MAGMA para enrutar instrucciones a agentes (`FORGE`, `ORACLE`, etc.) y dejar constancia del sellado de la decision en la cadena.
- Monitorizacion de estado en tiempo real: la extension `sovereign-status` permite ver el head de la cadena y el numero de agentes activos sin salir del editor, adecuado para operadores de un nodo SnapKitty OS.
- Integracion en pipelines de cumplimiento: el sellado automatico al hacer commit encaja en flujos que exigen pruebas de integridad criptografica del historial de git.
- Desarrollo y extension del ecosistema: el codigo TypeScript es clonable y compilable (`npm install && npm run compile`), lo que permite adaptar los comandos o los endpoints a otras cadenas WORM.
- Entornos de seguridad y honeypots: la referencia a un feed en vivo de Sentinel sugiere su uso en monitorizacion de seguridad, aunque la extension en si solo muestra estado y enruta comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de lenguaje, no existen metricas como MMLU, HumanEval o GSM8K aplicables. El unico dato de rendimiento operativo documentado es el intervalo de sondeo de la barra de estado (30 segundos, configurable).

## Requisitos de hardware

- No requiere GPU ni VRAM: es una extension de VS Code escrita en TypeScript.
- Requiere Node.js y npm para compilar (`npm install && npm run compile`) y VS Code para ejecutar en modo Extension Development Host (F5).
- Requiere una instancia de SnapKitty OS accesible en `http://localhost:3000` (configurable mediante `magma.osUrl`); sin ese servicio las funciones de sellado y estado no operan.
- No se documentan requisitos de CPU, memoria ni latencia del lado del cliente.
- Despliegue: instalacion como extension de VS Code; no aplican vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no es un modelo de IA, sino un conjunto de extensiones de editor. Como referencia de categoria, podria compararse con otras extensiones de VS Code para trazabilidad o integracion con servicios de IA, pero la informacion proporcionada no incluye alternativas ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier capacidad de IA reside en el servicio SnapKitty OS externo, no descrito en la informacion disponible.
- Dependencia total de un servicio local (`localhost:3000`); si no esta en ejecucion, las extensiones no funcionan.
- Contradiccion de licencia en la propia model card: el campo `license` indica "other" con licencia "Sovereign Source License", el pie menciona "MIT License" y el apartado final remite a Sovereign Source License. Debe verificarse el fichero LICENSE antes de cualquier uso comercial.
- El repositorio no incluye pesos, tokenizador ni artefactos de modelo; las descargas y likes son cero y no hay pipeline definido.
- No se documentan idiomas soportados, sesgos ni tasas de alucinacion porque no aplica a una extension de editor.
- La model card incluye una imagen de analitica remota (`sovereign-analytics...workers.dev/canary/...`) que puede generar peticiones externas al visualizarse; conviene revisarlo en entornos restringidos.
- El proyecto parece de muy reciente creacion y sin adopcion (0 descargas, 0 likes); no hay evidencia de mantenimiento ni de pruebas en produccion.
- Riesgo de seguridad: la extension envia hashes de codigo y commits a un servicio local; debe auditarse el codigo antes de usarlo en repositorios sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/sovereign-ide-extensions
- Licencia: https://huggingface.co/Snapkitty/sovereign-ide-extensions/blob/main/LICENSE
- SnapKitty OS: https://collectivekitty.com
- Repositorio git de las extensiones: https://github.com/snapkittywest/sovereign-ide-extensions
- LEDGE (cadena WORM en Rust + WASM): https://github.com/snapkittywest/ledge
- Explorador de cadena en vivo: https://collectivekitty.com/labs/ledge
- Feed en vivo de Sentinel: https://collectivekitty.com/labs/sentinel
