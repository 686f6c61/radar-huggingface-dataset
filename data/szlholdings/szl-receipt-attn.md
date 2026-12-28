# SZLHOLDINGS/szl-receipt-attn

## Resumen

SZLHOLDINGS/szl-receipt-attn es un repositorio de Hugging Face que **no contiene pesos de modelo ni código ejecutable**. Según la propia model card (auditoría del 21 de diciembre de 2026), el repositorio aloja 12 ficheros y 640 130 bytes en total: model card, licencia, avisos, materiales gráficos y recibos.

El nombre hace referencia a un kernel de atención publicado en el Hub de kernels (`kernels/SZLHOLDINGS/szl-receipt-attn`) y su código fuente vive en el repositorio de GitHub `szl-holdings/szl-receipt-attn`. El flujo de trabajo `hf-kernel-publish` compila el kernel, lo verifica mediante `get_kernel` y actualiza este repositorio únicamente como puntero; los commits de este repo no son revisiones del kernel.

Es relevante como caso de estudio de higiene de artefactos en el ecosistema open source: la propia organización emite un aviso explícito indicando que `from_pretrained` fallará porque faltan los ficheros de pesos, y recomienda no interpretarlo como un problema de instalación. No hay arquitectura, tamaño ni contexto que reportar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio sin pesos ni codigo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ninguno (repo de solo documentacion: 12 ficheros, 640 130 bytes) |

## Arquitectura y entrenamiento

No disponible. El repositorio no contiene pesos ni código fuente, por lo que no existe información sobre arquitectura, composición de datos de entrenamiento, técnica de entrenamiento o innovaciones como atención lineal o decodificación especulativa.

La model card indica que el artefacto real es un kernel de atención que se publica en el Hub de kernels (`kernels/SZLHOLDINGS/szl-receipt-attn`, versión 1) y cuyo código fuente reside en GitHub (`szl-holdings/szl-receipt-attn`). La auditoría orgánica del 21 de diciembre de 2026, publicada en `SZLHOLDINGS/wave-logs` bajo `mesh/2026-12-21/org-model-audit/`, clasifica este repositorio como `szl-kind:card-only`.

## Capacidades

- Ninguna capacidad de inferencia: no hay pesos cargables, por lo que no se puede ejecutar generación de texto, razonamiento, código, matemáticas ni visión.
- No admite tool calling ni function calling.
- No admite agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas (el campo de idiomas está vacío).
- La única funcionalidad relacionada con su nombre es la carga del kernel remoto mediante `kernels>=0.17.2` con `get_kernel("SZLHOLDINGS/szl-receipt-attn", version=1, trust_remote_code=True)`, que apunta a otro repositorio.

## Casos de uso

- Auditoría de repositorios de Hugging Face: usar este repositorio como ejemplo de metadatos `szl-kind:card-only` para construir reglas automáticas que detecten repos sin pesos antes de intentar descargarlos en pipelines de CI.
- Verificación de salud de artefactos en un registro interno: comprobar con un script que un repo declarado como puntero contiene únicamente documentación y no se le exige un `model.safetensors`.
- Referencia de trazabilidad: enlazar la auditoría `mesh/2026-12-21/org-model-audit/` para documentar cómo se verificó la ausencia de código ejecutable en el repositorio.
- Formación interna sobre el ecosistema `kernels`: ilustrar la diferencia entre repositorios de modelos y repositorios de kernels de Hugging Face, con el ejemplo de migración de este repositorio.
- Gestión de incidencias: redirigir peticiones de acceso al modelo a los repositorios hermanos de la organización o a la issue tracker del repo, tal como recomienda la model card.
- Referencia de licenciamiento: usar los ficheros de aviso y la licencia Apache 2.0 y la obra gráfica bajo CC BY 4.0 como plantilla de atribución y avisos legales para publicaciones de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no aplica para inferencia. Para consumir el artefacto real se requiere `kernels>=0.17.2` y PyTorch, cargando la versión 1 desde el Hub de kernels con `get_kernel`.
- Latencia y throughput: no disponibles (no hay kernel compilado en este repositorio).

## Comparativa con modelos similares

No disponible. No existe un modelo comparable en esta categoría porque el repositorio no publica pesos; la referencia correcta es el Hub de kernels `kernels/SZLHOLDINGS/szl-receipt-attn` y el código fuente en GitHub.

## Limitaciones y advertencias

- Repositorio sin pesos: llamar a `from_pretrained` fallará por ausencia de ficheros de pesos. La model card advierte explícitamente de que esto no es un problema de instalación.
- Sin código ejecutable: los 12 ficheros (640 130 bytes) son documentación, licencia, avisos, gráficos y recibos; nada puede ejecutarse.
- Trazabilidad: los commits de este repositorio no son revisiones del kernel; la fuente de verdad es GitHub y la publicación efímera en el Hub de kernels.
- Idiomas: el campo de idiomas está vacío, sin información sobre soporte multilingüe.
- Licencia: Apache 2.0 para el repositorio; la obra gráfica SZL Orbit está bajo CC BY 4.0 con aviso de marca registrada, por lo que su uso requiere atribución y cumplimiento del NOTICE.
- Confianza en código remoto: la carga del kernel remoto usa `trust_remote_code=True`, lo que implica confiar en el código publicado en el Hub de kernels.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receipt-attn
- Hub de kernels (artefacto real): https://huggingface.co/kernels/SZLHOLDINGS/szl-receipt-attn
- Código fuente en GitHub: https://github.com/szl-holdings/szl-receipt-attn
- Auditoría orgánica de modelos: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
- Licencia de marca y gráficos: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marca: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
