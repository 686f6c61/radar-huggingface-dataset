# Thox-ai/ThoxKey-TLM

## Resumen

ThoxKey-TLM es un repositorio de Hugging Face publicado por THOX.AI LLC que no contiene un modelo utilizable: se trata de un registro de nombre retirado y marcado como obsoleto (deprecated) que nunca ha publicado pesos, tokenizador ni configuracion. La model card indica explicitamente que no existe ningun artefacto asociado y que el campo `base_model` original apuntaba a un repositorio de GitHub que no resuelve en el Hub, por lo que fue eliminado.

El autor recomienda migrar cualquier integracion a `Thox-ai/ThoxKey-9M-role`, el modelo que afirma estar integrado en el firmware del dispositivo ThoxKey con SoC ESP32-S3 (cita un artefacto `thoxkey-9m-role.tern1` y builds GGUF en TQ1_0, TQ2_0 y Q8_0). La relevancia de esta ficha es, por tanto, documental: sirve para identificar un enlace obsoleto y evitar que herramientas, firmware o documentacion apunten a un identificador sin artefactos.

La ficha se redacta con la escasa informacion disponible. Los campos tecnicos no existen porque el repositorio nunca contuvo un modelo, y asi se indica en cada apartado en lugar de inferir datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sin artefactos) |
| Parametros totales | no disponible (sin artefactos) |
| Parametros activos | no disponible (no es MoE; sin artefactos) |
| Longitud de contexto | no disponible (sin artefactos) |
| Tipos de cuantizacion | no disponible en este repositorio; el modelo sustituto cita TQ1_0, TQ2_0 y Q8_0 en GGUF |
| Idiomas soportados | en (declarado en el frontmatter; sin artefactos que lo verifiquen) |
| Licencia | MIT, declarada para el contenido de este repositorio |
| Formato de pesos | no disponible (el repositorio solo contiene `.gitattributes`) |

## Arquitectura y entrenamiento

No se publica arquitectura alguna. La model card indica que el repositorio nunca fue portador de pesos y que no existen artefactos, por lo que no hay datos sobre tipo de transformer, numero de capas, dimensiones, atencion, ni sobre tokens de entrenamiento, composicion del dataset o etapas de alineamiento (RLHF, DPO u otras). Tampoco se publica plantilla de prompt.

El unico contenido tecnico verificable es el fichero `.gitattributes` (1.519 bytes, SHA-256 `11ad7efa24975ee4b0c3c3a38ed18737f0658a5f75a0a96787b576a78a023361`). La model card senala que fue conformada al estandar "THOX Model Card Standard v1.0" el 31 de octubre de 2026, limitandose ese cambio a frontmatter, etiquetas, cabecera, listado de ficheros y estructura de secciones.

## Capacidades

- Ninguna capacidad operativa: no hay pesos, tokenizador ni configuracion, por lo que el repositorio no es ejecutable.
- Generacion de texto: declarada en `pipeline_tag: text-generation`, pero sin artefactos que la sustenten.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles (`en`) en el frontmatter; no verificable.
- Capacidades especiales (vision, audio, modo de razonamiento con etiquetas think): no disponibles.

## Casos de uso

- Auditoria de dependencias y enlaces obsoletos: usar este identificador como ejemplo de referencia rota en pipelines que comprueban si un repositorio de Hugging Face contiene pesos descargables y fallan antes de intentar la descarga.
- Migracion de firmware: localizar integraciones que apunten a `Thox-ai/ThoxKey-TLM` y redirigirlas a `Thox-ai/ThoxKey-9M-role`, descargando p. ej. `thoxkey-9m-role-TQ2_0.gguf` con `hf download`.
- Documentacion de catalogo interno: registrar el identificador como retirado en inventarios de modelos de la organizacion para evitar que aparezca en guias de desarrollador o en plantillas de despliegue.
- Analisis de trazabilidad de proveedores: comprobar que un supuesto modelo de un fabricante no tiene artefactos publicados antes de firmar una evaluacion tecnica o una prueba de concepto.
- Formacion interna sobre higiene de model cards: usar la ficha como caso de estudio de un repositorio con etiquetas `deprecated`, `no-weights` y `retired` y sin campo `base_model` resoluble.
- Monitorizacion de repositorios: incluir el ID en un script que detecte repositorios sin ficheros de pesos (solo `.gitattributes`) y emita alertas en el registro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que la evaluacion no aplica porque el repositorio es un registro de nombre retirado sin artefactos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos que cargar.
- GPU recomendadas: no disponible para este repositorio. El autor asocia el modelo sustituto a un dispositivo con SoC ESP32-S3 y senala que ThoxKey ejecuta los modelos en el equipo anfitrion al que se conecta, no en el microcontrolador.
- Encaje en GPU de consumo: no aplica; el repositorio no es ejecutable.
- Opciones de despliegue: ninguna desde este repositorio. El autor recomienda no instalarlo y descargar en su lugar `Thox-ai/ThoxKey-9M-role` (builds GGUF TQ1_0, TQ2_0 y Q8_0, mas `thoxkey-9m-role.tern1`).
- Latencia y throughput: no disponibles; no hay artefactos ni mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Thox-ai/ThoxKey-TLM | no disponible (sin artefactos) | no disponible | MIT (solo contenido del repo) | Retirado; solo `.gitattributes` |
| Thox-ai/ThoxKey-9M-role | 9M segun el nombre del identificador (no verificado en esta ficha) | no disponible | terminos propios del modelo sustituto | Publicado; GGUF TQ1_0/TQ2_0/Q8_0 y `.tern1` citados por el autor |
| Otros modelos del catalogo THOX | no disponible en la informacion proporcionada | no disponible | no disponible | Listados en thox.ai/models |

La comparacion con terceros (modelos de texto de 9M de parametros para dispositivos de borde) no es posible con los datos suministrados: no hay especificaciones propias del modelo retirado ni benchmarks de ninguno de los dos identificadores.

## Limitaciones y advertencias

- El repositorio no es ejecutable: nunca se publicaron pesos, tokenizador ni configuracion.
- El nombre no corresponde a un modelo distinto; cualquier dependencia construida contra el debe migrarse a `Thox-ai/ThoxKey-9M-role`.
- El autor desaconseja explicitamente referenciarlo desde firmware, herramientas o documentacion.
- La licencia MIT declarada cubre solo el contenido de este repositorio (frontmatter y `.gitattributes`); el modelo sustituto tiene sus propios terminos, que deben revisarse por separado antes de uso comercial.
- El campo `base_model` fue eliminado porque apuntaba a un repositorio de GitHub no resoluble en el Hub, de modo que no existe linaje tecnico verificable.
- No hay datos de sesgos, alucinacion, contexto real ni idiomas distintos del ingles declarado en metadatos.
- Riesgo operativo en produccion: una resolucion automatica de este ID puede fallar por ausencia de ficheros de pesos o dejar un modelo sin cargar; conviene fijar el identificador sustituto y verificar sumas SHA-256 propias al descargar.
- En la model card aparece informacion comercial (programa ThoxDevs, 99 USD/ano individual y 299 USD/ano en equipo), ajena a las capacidades tecnicas del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxKey-TLM
- Modelo sustituto recomendado: https://huggingface.co/Thox-ai/ThoxKey-9M-role
- Organizacion: https://huggingface.co/Thox-ai
- Catalogo de modelos THOX: https://www.thox.ai/models
- Whitepapers y datasets: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Programa de desarrolladores: https://www.thox.ai/developers
