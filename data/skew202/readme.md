# skew202/README

## Resumen

El repositorio `skew202/README` de Hugging Face no contiene un modelo de inteligencia artificial, sino una model card de tipo perfil personal (`sdk: static`) que actúa como página de presentación de Stefan Wiest (@skew202), arquitecto de sistemas de IA y gobernanza. La página recopila enlaces a sus proyectos de código abierto centrados en verificación, telemetría de deriva de LLM y control de agentes multi-paso, así como a sus Spaces, organizaciones y perfiles profesionales.

No se trata, por tanto, de un modelo entrenado con pesos, arquitectura o tokenizador asociados: no hay parámetros, no hay contexto definido y no hay licencia ni idioma declarados en los metadatos. Su relevancia es documental: sirve como índice navegable de herramientas de verificación y gobernanza (AntiSlop, NerfStatus, EnvCheck, HCT-MCP/A2A, SpeakOps) y de especificaciones de protocolos de coordinación para agentes.

Para un desarrollador o investigador que evalúe modelos, este repositorio debe considerarse un punto de entrada a documentación y utilidades de auditoría, no un artefacto desplegable. Cualquier ficha técnica de modelo basada en este ID carecería de sentido, por lo que los campos de especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es una model card de perfil, `sdk: static`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no existen pesos asociados al repositorio) |

## Arquitectura y entrenamiento

No aplica. El repositorio `skew202/README` es una página estática de presentación personal alojada en Hugging Face, con metadatos de Space (`sdk: static`, `pinned: false`, colores de tema y un emoji). No contiene código de inferencia, configuración de modelo, tokenizador ni artefactos de entrenamiento.

La model card enumera proyectos de ingeniería del autor, no componentes de un modelo: AntiSlop (puerta CI basada en AST con Tree-sitter para OWASP ASI05, 15+ lenguajes, 50k LOC en 392 ms), NerfStatus (telemetría de deriva y colapso silencioso con 17 sondas para OWASP ASI04), EnvCheck (validador Rust de `.env` con sincronización a K8s, Terraform, Helm y ArgoCD con salida SARIF) y HCT-MCP/A2A (extensiones de supervisión de protocolos y circuit breakers para OWASP ASI01/02/07).

## Capacidades

- No es un modelo generativo: no genera texto, código ni razonamiento.
- Actúa como índice documental de herramientas de verificación y gobernanza de agentes.
- Enlaza a un Space de monitorización en vivo de calidad de LLM (`skew202/nerfstatus-hf-monitor`) que evalúa estabilidad en matemáticas, JSON, código, hechos, repetición y negación sobre Inference Providers de Hugging Face y objetivos Ollama locales.
- Enlaza a la especificación de coordinación `stefanwiest/hct-spec` con SDKs políglotas para retenciones de aprobación humana (`Fermata`) y kill switches (`Caesura`) en MCP y A2A.
- No dispone de soporte de tool calling, agentes, multilingüismo ni modos especiales propios, al no ser un modelo.

## Casos de uso

- Evaluación de deriva de LLM en producción: usar el Space `nerfstatus-hf-monitor` para ejecutar sondas de matemáticas, JSON, código, hechos, repetición y negación contra proveedores de inferencia y detectar colapso silencioso antes de un despliegue.
- Integración de puertas de calidad en CI/CD: adoptar AntiSlop como gate AST con Tree-sitter para bloquear patrones de riesgo OWASP ASI05 en más de 15 lenguajes, con un rendimiento declarado de 50k LOC en 392 ms.
- Auditoría de secretos y configuración: desplegar EnvCheck para validar ficheros `.env` y sincronizar su estado con Kubernetes, Terraform, Helm y ArgoCD, emitiendo resultados en formato SARIF consumibles por plataformas de seguridad.
- Gobernanza de agentes multi-paso: implementar las extensiones HCT-MCP y A2A para circuit breakers y supervisión de protocolos conforme a OWASP ASI01/02/07 en arquitecturas de agentes.
- Control de aprobaciones humanas: usar la especificación `hct-spec` para introducir retenciones `Fermata` y kill switches `Caesura` en flujos MCP/A2A que requieran intervención humana antes de acciones críticas.
- Telemetría de voz híbrida local/nube: evaluar SpeakOps como capa de observabilidad en tiempo real para pipelines de voz.
- Consultoría y auditoría de cumplimiento: emplear los enlaces de advisory para revisiones de arquitectura agéntica, planos de control E2B/Cloudflare y requisitos del Reglamento de IA de la UE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento declarado en la model card es el de AntiSlop: 50k LOC analizados en 392 ms sobre 15+ lenguajes, que corresponde a una herramienta de análisis estático y no a un benchmark de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay modelo ni pesos).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no aplica; el repositorio es una página estática y no requiere aceleración.
- Opciones de despliegue: el Space asociado se sirve como contenido estático (`sdk: static`); las herramientas enlazadas (AntiSlop, EnvCheck, NerfStatus) se despliegan como utilidades de CI o servicios independientes, no como modelos.
- Latencia y throughput: no disponible para el repositorio; el único dato es el rendimiento de AntiSlop citado en la sección anterior.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no existe una categoría de modelos comparables. Como referencia de su función (índice de herramientas de verificación y gobernanza de agentes), los elementos más cercanos son los propios proyectos enlazados:

| Proyecto | Dominio de control | Enlace |
|---|---|---|
| AntiSlop | Gate CI AST OWASP ASI05 (15+ lenguajes) | github.com/skew202/antislop |
| NerfStatus | Telemetría de deriva OWASP ASI04 (17 sondas) | nerfstatus.com |
| EnvCheck | Validador `.env` Rust con salida SARIF | github.com/envcheck/envcheck |
| HCT-MCP y A2A | Supervisión OWASP ASI01/02/07 | github.com/stefanwiest/hct-mcp-signals |
| SpeakOps | Telemetría de voz híbrida local/nube | github.com/speakops |

## Limitaciones y advertencias

- No es un modelo: no debe citarse como artefacto de IA desplegable ni evaluarse con métricas de modelo.
- Ausencia total de metadatos de modelo: sin arquitectura, parámetros, contexto, licencia ni idiomas declarados.
- La licencia no está especificada en el repositorio; el uso comercial de las herramientas enlazadas depende de las licencias de cada proyecto externo, que deben verificarse por separado.
- Los enlaces apuntan a repositorios y sitios externos (GitHub, nerfstatus.com, stefanwiest.de, seekingsota.com); su disponibilidad, mantenimiento y condiciones pueden cambiar sin relación con este repositorio.
- Las afirmaciones de rendimiento (por ejemplo, 50k LOC en 392 ms) provienen de la propia model card y no están verificadas de forma independiente en la información disponible.
- El repositorio se actualizó por última vez en 2026-11-24 según los metadatos; conviene comprobar la vigencia de los enlaces antes de integrarlos en un pipeline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/skew202/README
- Space de monitorización: https://huggingface.co/spaces/skew202/nerfstatus-hf-monitor
- Especificación HCT: https://huggingface.co/stefanwiest/hct-spec
- Organización en Hugging Face: https://huggingface.co/stefanwiest
- AntiSlop: https://github.com/skew202/antislop
- NerfStatus: https://nerfstatus.com
- EnvCheck: https://github.com/envcheck/envcheck
- HCT-MCP signals: https://github.com/stefanwiest/hct-mcp-signals
- SpeakOps: https://github.com/speakops
- Advisory: https://www.stefanwiest.de/advisory/
- SeekingSota: https://seekingsota.com
- Substack: https://seekingsota.substack.com
- Web personal: https://www.stefanwiest.de
- LinkedIn: https://linkedin.com/in/stefanwiest
- GitHub: https://github.com/skew202 y https://github.com/stefanwiest
- X: https://x.com/seekingsota
