# Thox-ai/ThoxKey-TLM

## Resumen

ThoxKey-TLM es un repositorio de Hugging Face publicado por THOX.AI LLC que, segun su propia model card, esta marcado como obsoleto (deprecated) y retirado. No contiene pesos, tokenizador ni configuracion: el unico archivo presente es un `.gitattributes` de 1.519 bytes. El repositorio se conserva unicamente como registro publico del nombre, y la propia documentacion indica que no debe referenciarse desde firmware, herramientas o documentacion.

El modelo de reemplazo indicado por el autor es Thox-ai/ThoxKey-9M-role, que segun la model card es el que se integra en el firmware de ThoxKey para ESP32-S3 (con builds `thoxkey-9m-role.tern1`, TQ1_0, TQ2_0 y Q8_0 GGUF). La relevancia de esta ficha es, por tanto, documental: sirve para identificar un identificador de modelo retirado y redirigir cualquier integracion hacia el reemplazo activo.

No hay informacion disponible sobre arquitectura, tamano, contexto, datos de entrenamiento ni evaluaciones, porque el repositorio nunca publico artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sin artefactos) |
| Parametros totales | no disponible (sin artefactos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sin artefactos) |
| Tipos de cuantizacion | no disponible (sin artefactos) |
| Idiomas soportados | ingles (declarado en metadatos) |
| Licencia | MIT (declarada en el repositorio; cubre solo el contenido de este repositorio) |
| Formato de pesos | no disponible (sin pesos publicados) |

## Arquitectura y entrenamiento

La model card indica explicitamente que no existe arquitectura ni artefactos asociados: los campos de arquitectura, parametros, cuantizacion, contexto nativo y plantilla de prompt figuran como "n/a — no artifacts". El campo `base_model` apuntaba anteriormente a un repositorio de GitHub que no resuelve en el Hub y fue eliminado.

No se publica informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras). El autor senala que no hay datos de entrenamiento ni procedimiento publicados para este repositorio mas alla de lo que indica la propia model card.

## Capacidades

- No hay capacidades verificables: el repositorio no contiene pesos, tokenizador ni configuracion, por lo que la pagina no es ejecutable.
- El pipeline declarado en metadatos es `text-generation`, pero no existe ningun artefacto que permita ejecutar generacion de texto.
- No hay soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- El unico idioma declarado en metadatos es ingles.
- El nombre no corresponde a un modelo distinto: cualquier uso previsto debe migrarse a Thox-ai/ThoxKey-9M-role.

## Casos de uso

- Migracion de integraciones existentes: si un firmware, script o pipeline referencia `Thox-ai/ThoxKey-TLM`, debe sustituirse la referencia por `Thox-ai/ThoxKey-9M-role`; el repositorio actual no es ejecutable.
- Auditoria de procedencia: el repositorio sirve como registro publico del nombre y de su fecha de creacion y actualizacion, util para trazabilidad de dependencias en proyectos que hayan citado este identificador.
- Descarga del modelo de reemplazo para firmware ESP32-S3: mediante `hf download Thox-ai/ThoxKey-9M-role thoxkey-9m-role-TQ2_0.gguf --local-dir ./ThoxKey-9M-role`, segun la propia model card.
- Documentacion de deprecaciones: el ejemplo de esta ficha puede usarse como plantilla para documentar identificadores retirados en catalogos internos de modelos.
- Verificacion de licencias: la declaracion MIT cubre solo el contenido de este repositorio; el modelo de reemplazo tiene sus propios terminos, por lo que cualquier revision legal debe consultar ese repositorio.
- Referencia en catalogos de modelos: util para mantener un inventario de modelos obsoletos y evitar que se desplieguen por error en entornos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion no aplica, al ser un registro de nombre retirado sin artefactos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, no hay pesos que cargar.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no aplica, no hay artefactos ejecutables.
- Opciones de despliegue: ninguna desde este repositorio. La model card indica que no se instala nada desde aqui y que, para el modelo de firmware, debe usarse Thox-ai/ThoxKey-9M-role (builds TQ1_0, TQ2_0 y Q8_0 GGUF, ademas de `thoxkey-9m-role.tern1`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no contiene artefactos y la model card no ofrece datos de rendimiento que permitan compararlo con alternativas. Como referencia interna del propio autor, el modelo de reemplazo es Thox-ai/ThoxKey-9M-role, pero no se dispone de especificaciones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se publicaron nunca pesos, tokenizador ni configuracion: la pagina no es ejecutable.
- El nombre no corresponde a un modelo distinto; cualquier integracion debe migrarse a Thox-ai/ThoxKey-9M-role.
- La declaracion MIT cubre solo el contenido de este repositorio; el modelo de reemplazo tiene sus propios terminos.
- El campo `base_model` anterior apuntaba a un repositorio de GitHub que no resuelve en el Hub y fue eliminado.
- No debe referenciarse desde firmware, herramientas ni documentacion, segun la propia model card.
- No hay datos de sesgos, alucinacion, contexto o idioma porque no existen artefactos que evaluar.
- El repositorio esta marcado como deprecated y retired; su uso en produccion no es viable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxKey-TLM
- Modelo de reemplazo: https://huggingface.co/Thox-ai/ThoxKey-9M-role
- Organizacion: https://huggingface.co/Thox-ai
- Catalogo de modelos THOX: https://www.thox.ai/models
- Whitepapers y datasets: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Programa de desarrolladores: https://www.thox.ai/developers
