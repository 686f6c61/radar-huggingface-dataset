# Snapkitty/agentos

## Resumen

`Snapkitty/agentos` es un repositorio de infraestructura publicado en Hugging Face bajo el identificador `Snapkitty/agentos`, asociado al proyecto SnapKitty Agent OS. No se trata de un modelo de lenguaje con pesos entrenados, sino de un paquete de orquestación de cómputo y agentes que incluye un daemon escrito en Go, una consola de operador en Next.js, módulos de empaquetado reproducible en Nix, políticas en Prolog y pipelines de CI. El repositorio se describe como el núcleo de confianza y entrega de una constelación de repositorios de "sovereign compute".

La relevancia de este paquete radica en su propuesta de infraestructura para sistemas multiagente: define un daemon con endpoints HTTP y socket Unix para validar entornos, ejecutar pipelines y firmar artefactos, junto con un modelo de verificación denominado P/NP Swarm y una cadena de auditoría WORM (Bifrost WORM Chain). No obstante, la información disponible no incluye datos de arquitectura de red neuronal, parámetros, contexto ni benchmarks, por lo que esta ficha documenta el componente como lo que es: un repositorio de software, no un modelo fundacional.

La licencia declarada en la model card es Apache-2.0, mientras que los metadatos de Hugging Face indican AGPL-3.0; esta discrepancia debe resolverse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; repositorio de orquestación con daemon en Go, frontend Next.js 14, módulos Nix y políticas Prolog |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 en la model card; AGPL-3.0 en los metadatos de Hugging Face (discrepancia) |
| Formato de pesos | no disponible (no contiene pesos) |

## Arquitectura y entrenamiento

El repositorio no describe un modelo entrenado ni un proceso de entrenamiento. Su arquitectura es de software: un daemon (`src/sovereign-daemon`, Go) que expone los endpoints `/v1/env/validate`, `/v1/pipeline/execute`, `/v1/artifact/sign`, `/v1/daemon/status` y catálogos de modelos (`/v1/ollama/models`, `/v1/vllm/models`) sobre socket Unix y `localhost:8080`; una consola de operador (`agentos-frontend`, Next.js 14, React 18, Tailwind 3, TypeScript 5); módulos Nix para empaquetado reproducible (`bifrost.nix`, `daemon.nix`, `prolog.nix`, `gitbash-meta.nix`, `sovereign-overlay.nix`); políticas Prolog (`trust_deed.pl`, `snapkitty_bom.pl`, `pipeline_policy.pl`); scripts de build y verificación (`build-all.sh`, `generate-sbom.sh`, `verify-worm.sh`); y workflows de CI (`verify.yml`, `extract.yml`, `pnp_verify.yml`, `audit.yml`).

Los mecanismos técnicos destacados son la verificación de integridad mediante Plasma Gate con Ed25519, la cadena de auditoría WORM Bifrost (con identificador de auditoría `4b565498-9afc-4782-af4a-c6b11a5d0058`), el verificador P/NP Swarm que comprueba en tiempo P las soluciones propuestas por agentes, y un sistema de "inverted skills memory" donde las habilidades se almacenan como memorias selladas con una función de verificación en lugar de código. No se proporcionan datos sobre conjuntos de entrenamiento, tokens procesados ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Orquestación de agentes: el daemon valida entornos, ejecuta pipelines y firma artefactos mediante endpoints HTTP y socket Unix.
- Verificación criptográfica: Plasma Gate con Ed25519 para autenticar artefactos antes de confiar en ellos.
- Verificación determinista de soluciones: el verificador P/NP comprueba en tiempo P los testigos NP generados por agentes antes de que un problema converja.
- Auditoría e integridad: cadena WORM Bifrost y scripts de verificación (`verify-worm.sh`) para sellar artefactos y memorias.
- Generación de SBOM: módulo Prolog `snapkitty_bom.pl` que emite JSON para el runtime MSYS2/MinGW/SWI-Prolog.
- Políticas de confianza y cadena de suministro: gates ejecutables en Prolog (`trust_deed.pl`, `pipeline_policy.pl`).
- Consola de operador: interfaz web Next.js para visualizar estado soberano, buckets de memoria y estado del enjambre.
- Catálogo de modelos: consulta de modelos disponibles en Ollama y vLLM a través del daemon.
- Empaquetado reproducible: módulos Nix para construir el daemon y el instalador.
- No se documentan capacidades de generación de texto, visión, audio, tool calling genérico ni razonamiento multilingüe propias de un modelo de lenguaje.

## Casos de uso

- Orquestación de enjambres de agentes: el daemon actúa como espina dorsal de runtime que valida el entorno de cada nodo solver y firma los artefactos producidos, lo que permite coordinar repositorios hermanos (resonance-math, qec-discovery, math-skills, prism-skills, axiom-proof) bajo un contrato de confianza común.
- Verificación de soluciones en pipelines de investigación: el workflow `pnp_verify.yml` ejecuta el verificador en tiempo P sobre cada push a `solution_pool`, de modo que solo convergen problemas con testigos verificables; es adecuado para entornos donde la corrección debe ser demostrable y no solo estadística.
- Auditoría de cadena de suministro: los scripts `generate-sbom.sh` y `verify-worm.sh` junto con `snapkitty_bom.pl` permiten emitir un bill of materials y comprobar la integridad WORM de artefactos sellados, útil en entornos regulados que exigen trazabilidad.
- Consola de operación para equipos: `agentos-frontend` renderiza el estado del enjambre, los buckets de memoria y el estado soberano, lo que facilita la supervisión humana de sistemas multiagente sin acceso directo a la línea de comandos.
- Gate de confianza en CI/CD: los workflows `verify.yml`, `extract.yml` y `audit.yml` más las políticas Prolog permiten bloquear merges que no superen la verificación Ed25519 o las reglas de confianza, integrándose en el flujo de desarrollo como control obligatorio.
- Despliegue reproducible en infraestructura propia: los módulos Nix (`daemon.nix`, `bifrost.nix`, `sovereign-overlay.nix`) permiten construir el daemon y el instalador de forma determinista, adecuado para entornos air-gapped o de cómputo soberano.
- Selección de modelos en runtime: los endpoints `/v1/ollama/models` y `/v1/vllm/models` permiten al operador descubrir qué modelos locales están disponibles para asignarlos a nodos solver sin configuración manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene pesos de modelo; el consumo dependerá de los modelos que se sirvan a través de Ollama o vLLM).
- GPU recomendadas: no disponible; el daemon en Go y la consola Next.js no requieren GPU, pero los modelos consultados vía Ollama/vLLM sí dependerán de la GPU del host.
- Cabe en consumer GPU: no aplica al repositorio en sí; aplica a los modelos que orqueste.
- Opciones de despliegue: daemon Go ejecutable con `go run . serve --socket /run/user/1000/snapkitty.sock`; frontend Next.js 14; empaquetado mediante Nix (`snapkitty-daemon`, `snapkitty-installer`); integración con Ollama y vLLM a través de los endpoints de catálogo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no se han identificado alternativas comparables en la información proporcionada. Como referencia de categoría, podría compararse con frameworks de orquestación de agentes (por ejemplo, LangGraph o AutoGen), pero no se dispone de datos de esos proyectos en la información suministrada para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Discrepancia de licencia: la model card declara Apache-2.0, pero los metadatos de Hugging Face indican AGPL-3.0. AGPL-3.0 impone obligaciones de copyleft sobre el software distribuido y sobre el uso en red; debe aclararse antes de cualquier uso comercial.
- No es un modelo de lenguaje: no contiene pesos, tokenizador ni capacidades de generación; etiquetarlo o buscarlo como modelo puede llevar a confusión.
- Documentación incompleta: la model card está truncada en la sección de build/usage y no se documentan idiomas, dependencias exactas ni versiones de runtime.
- Dependencias externas no verificadas: el funcionamiento depende de repositorios hermanos de la constelación SnapKitty y de la cadena Bifrost WORM, cuya disponibilidad y mantenimiento no se detallan.
- Madurez del proyecto: el repositorio registra 0 descargas y 0 likes en Hugging Face, lo que sugiere ausencia de validación comunitaria; no hay evidencia pública de pruebas en producción.
- Riesgo de seguridad: el daemon expone endpoints en `localhost:8080` y socket Unix; sin una revisión de seguridad independiente, su despliegue en entornos compartidos debe evaluarse con cautela.
- Afirmaciones no verificables: términos como "P/NP Swarm", "inverted skills memory" o "sovereign compute" no cuentan con respaldo empírico en la información disponible; deben tratarse como propuestas de diseño, no como garantías.
- Ausencia de benchmarks: no hay métricas de rendimiento, latencia ni fiabilidad que permitan evaluar el sistema frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/agentos
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/agentos
