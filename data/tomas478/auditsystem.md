# tomas478/AuditSystem

## Resumen

El repositorio `tomas478/AuditSystem` no contiene un modelo de inteligencia artificial, sino un paquete de trabajo orientado a Cursor para el desarrollo de un sistema de auditoría de contratos inteligentes. El autor lo describe explicitamente como un "handoff" (traspaso) listo para abrir en Cursor, no como una aplicacion implementada. La revision indicada es la 1.0.2, con una especificacion congelada de entrada (I00 v1.0.1) y codigo de aplicacion aun no iniciado.

El contenido incluye una especificacion completa en `spec/` (documento de diseno, 16 documentos de dominio, 184 requisitos, 33 registros MCS, 24 fronteras de integracion, 103 esquemas JSON tipados, 238 identificadores de aceptacion y 53 vectores de comportamiento), junto con una capa de flujo de trabajo para Cursor (reglas, tarjetas de tareas, prompts y controles de revision). No se proporcionan credenciales de proveedores ni respuestas reales de benchmarks.

Por tanto, esta ficha no puede documentar arquitectura de red neuronal, parametros, contexto ni capacidades de inferencia, porque el artefacto no es un modelo. La relevancia actual es como plantilla de ingenieria reproducible para auditoria de contratos inteligentes asistida por IA, con un proceso de validacion offline y control humano de decisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un repositorio de especificacion y flujo de trabajo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el paquete se distribuye como ZIP con especificacion Markdown, esquemas JSON y scripts Python) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay transformer, MoE ni SSM. La "arquitectura" del artefacto es un repositorio estructurado con una especificacion congelada (`spec/`) y una capa externa de flujo de trabajo para Cursor (`AGENTS.md`, `.cursor/rules/`, `tasks/`, `control/`, `prompts/`, `templates/`, `scripts/`). La especificacion incluye contratos, esquemas y vectores de comportamiento, pero no datos de entrenamiento, tokens procesados ni etapas de RLHF/DPO.

El autor menciona que el modelo de codificacion elegido en Cursor es independiente de los proveedores de inferencia de la aplicacion (Qwen y OpenAI), y que la inferencia externa o de pago esta deshabilitada pendiente de aprobaciones, aunque el modo de despliegue seleccionado sea hibrido. No se aportan detalles sobre innovaciones tecnicas de modelado.

## Capacidades

- No es un modelo generativo: no genera texto, codigo ni razonamiento por si mismo.
- Proporciona una especificacion de sistema de auditoria de contratos inteligentes con requisitos, contratos e interfaces.
- Incluye scripts de validacion offline (`scripts/validate_handoff.py`, `scripts/work_context.py`) para comprobar la integridad del paquete.
- Define un flujo de trabajo con Cursor basado en prompts, tarjetas de tareas y reglas persistentes.
- Establece controles de gobernanza: decisiones del propietario en `control/decisions.yaml`, registro de progreso y revisiones.
- No soporta tool calling ni function calling como modelo; los contratos de herramientas aparecen solo como especificacion.
- No dispone de capacidades multilingues declaradas.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Arranque de un proyecto de auditoria de contratos inteligentes: el equipo abre el directorio en Cursor, ejecuta la validacion del handoff y comienza por la preflight I01 en lugar de intentar construirlo todo de golpe.
- Formacion de equipos de desarrollo: sirve como ejemplo de especificacion congelada con requisitos trazables (184 requisitos, ADRs y matrices de trazabilidad) para ensenar practicas de ingenieria rigurosa.
- Revision de arquitectura: los 16 documentos de dominio, 33 registros MCS y 24 fronteras de integracion permiten evaluar decisiones de diseno antes de escribir codigo.
- Definicion de pruebas de aceptacion: los 238 identificadores de aceptacion y 53 vectores de comportamiento se pueden reutilizar como base para suites de pruebas en proyectos de auditoria.
- Gobernanza de cambios: el flujo de solicitudes de cambio y versionado de especificacion es aplicable a entornos regulados que exigen trazabilidad byte a byte.
- Plantilla para otros dominios: la estructura de spec, control, prompts y scripts es reutilizable para handoffs de proyectos asistidos por IA en otros ambitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia de modelo: no requiere VRAM ni GPU.
- Requiere un entorno Linux (local o WSL2 en Windows) con Git, Python y Docker.
- Entorno virtual de Python para ejecutar los scripts de validacion offline.
- Acceso aprobado al indice de paquetes para instalar `requirements-handoff.txt`.
- No se especifican latencias ni throughput porque no hay modelo desplegado.
- Opciones de despliegue: no disponibles; el paquete se abre en Cursor como repositorio de trabajo.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de IA, por lo que no existen alternativas comparables en terminos de parametros, contexto o rendimiento. Podria compararse con otras plantillas de especificacion o handoffs de ingenieria, pero no se dispone de datos de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- No es una aplicacion funcional: el codigo de aplicacion no ha comenzado y las pruebas de aplicacion, PostgreSQL real, cualificacion de modelos y despliegue en produccion estan pendientes.
- No incluye credenciales de proveedores ni respuestas reales de benchmarks; no debe introducir claves reales ni etiquetas confidenciales en el espacio de trabajo.
- La licencia no esta declarada, lo que impide conocer restricciones de uso comercial.
- La especificacion es una linea base congelada: cualquier cambio debe registrarse mediante solicitud de cambio y nueva version, con ajustes correspondientes en esquemas y pruebas.
- Un modulo no puede certificarse a si mismo; se exige revision humana para aceptar trabajo.
- No se deben conectar servidores de produccion durante las fases iniciales.
- No se debe crear un repositorio publico con materiales privados de clientes.
- Riesgo de confusion: el nombre "AuditSystem" puede llevar a pensar que es un modelo de auditoria, cuando es un paquete de especificacion y flujo de trabajo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tomas478/AuditSystem
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
