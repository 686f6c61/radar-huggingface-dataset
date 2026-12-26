# skew202/README

## Resumen

`skew202/README` no es un modelo de inteligencia artificial, sino un Space estático de Hugging Face (`sdk: static`) que actúa como página de perfil profesional de Stefan Wiest (usuario `skew202`). El contenido es una tarjeta de presentación en la que el autor se define como "Principal AI Systems & Governance Architect" con más de 16 años de experiencia en sistemas distribuidos, y enumera sus proyectos de código abierto centrados en verificación, telemetría de deriva de LLM y planos de control para agentes.

El repositorio agrupa enlaces a herramientas como AntiSlop (gate de CI basado en Tree-sitter), NerfStatus (telemetría de colapso silencioso de modelos), EnvCheck (validador de `.env` en Rust), extensiones HCT-MCP/A2A y SpeakOps, además de enlaces a su web personal, LinkedIn y GitHub. No contiene pesos, tokenizador, configuración de arquitectura ni ningún artefacto ejecutable de inferencia.

Su relevancia es únicamente documental: sirve como índice de proyectos de gobernanza y observabilidad de agentes LLM. Para evaluar un modelo, este repositorio no es utilizable, ya que no describe ningún modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; Space estatico de perfil) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no contiene pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio es un Space estático de Hugging Face con `sdk: static`, cuyo único contenido es la model card en Markdown con el perfil profesional del autor. No hay arquitectura de red neuronal, dataset de entrenamiento, proceso de RLHF/DPO ni innovaciones técnicas de modelado que describir.

El contenido de la card se limita a enumerar proyectos de software y enlaces externos: AntiSlop (gate de CI sobre AST con Tree-sitter, 15+ lenguajes, 50k LOC en 392 ms), NerfStatus (17 sondas de telemetría de deriva y colapso silencioso, OWASP ASI04), EnvCheck (validador Rust de `.env` con salida SARIF para K8s, Terraform, Helm y ArgoCD), HCT-MCP y A2A (extensiones de supervisión de protocolo y circuit breakers, OWASP ASI01/02/07) y SpeakOps (telemetría de voz híbrida local/nube). Ninguno de estos datos constituye información sobre un modelo.

## Capacidades

- No es un modelo de IA: no genera texto, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No implementa agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües propias.
- Su única función es servir como página de perfil e índice de enlaces a proyectos externos de gobernanza de agentes LLM.

## Casos de uso

- Indexación de proyectos de código abierto: usar la card como punto de partida para localizar herramientas de verificación de agentes (AntiSlop, NerfStatus, EnvCheck) y sus repositorios en GitHub.
- Referencia de gobernanza de IA: consultar la lista de especificaciones HCT para MCP y A2A cuando se diseñen planos de control con aprobaciones humanas (`Fermata`) y kill switches (`Caesura`).
- Descubrimiento de Spaces relacionados: seguir el enlace a `skew202/nerfstatus-hf-monitor` para monitorizar calidad de LLM en proveedores de inferencia de Hugging Face y Ollama local.
- Auditoría de proveedores de IA: usar los enlaces a `stefanwiest.de/advisory` para conocer servicios de auditoría de arquitectura agéntica y cumplimiento del Reglamento Europeo de IA.
- Localización de colecciones de investigación: acceder a `huggingface.co/stefanwiest` para revisar las seis colecciones curadas y las especificaciones del protocolo HCT.
- Evaluación rápida de la idoneidad del repositorio: confirmar que `skew202/README` no contiene un modelo ejecutable antes de intentar descargarlo o desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un Space estático que solo sirve contenido HTML/Markdown.
- No hay VRAM estimada porque no hay pesos ni inferencia.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI.
- El único "despliegue" posible es la publicación del Space en Hugging Face Spaces con `sdk: static`.
- No hay latencia ni throughput de inferencia que medir.

## Comparativa con modelos similares

No disponible. No existe una categoría de "modelos similares" porque el repositorio no es un modelo. Como referencia de repositorios comparables dentro de Hugging Face, cualquier Space estático de perfil personal cumple la misma función no-modelo, pero no se dispone de datos de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no debe usarse en pipelines de inferencia ni evaluarse con benchmarks de LLM.
- La licencia no está declarada, por lo que no se puede asumir permiso de reutilización del contenido de la card.
- Los idiomas no están declarados en los metadatos; el contenido de la card está en inglés.
- Los enlaces externos (GitHub, web personal, Spaces) pueden cambiar o dejar de estar disponibles sin aviso.
- Cualquier uso en producción debe considerar que el repositorio solo aporta documentación e índices, no artefactos verificables ni pesos.
- No hay información sobre sesgos, alucinación o restricciones de contexto porque no hay modelo subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/skew202/README
- Space de monitorización: https://huggingface.co/spaces/skew202/nerfstatus-hf-monitor
- Especificación HCT: https://huggingface.co/stefanwiest/hct-spec
- Organización en Hugging Face: https://huggingface.co/stefanwiest
- AntiSlop: https://github.com/skew202/antislop
- NerfStatus: https://nerfstatus.com
- EnvCheck: https://github.com/envcheck/envcheck
- HCT-MCP signals: https://github.com/stefanwiest/hct-mcp-signals
- SpeakOps: https://github.com/speakops
- Web personal: https://www.stefanwiest.de
- Advisory: https://www.stefanwiest.de/advisory/
- LinkedIn: https://linkedin.com/in/stefanwiest
- GitHub: https://github.com/skew202
- GitHub alternativo: https://github.com/stefanwiest
