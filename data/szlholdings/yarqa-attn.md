# SZLHOLDINGS/YARQA-ATTN

## Resumen

SZLHOLDINGS/YARQA-ATTN es un repositorio alojado en Hugging Face bajo la organizacion SZLHOLDINGS que no contiene pesos de modelo ni codigo fuente ejecutable. La propia model card, auditada el 21 de diciembre de 2026, lo describe como un "card-only placeholder": 12 archivos y 634.156 bytes consistentes unicamente en model card, licencia, avisos, recursos graficos y recibos. No es un modelo de lenguaje en el sentido habitual, sino un puntero documental a un kernel de atencion denominado YARQA-ATTN.

La model card indica que el kernel real se publica en el repositorio de kernels de Hugging Face (kernels/SZLHOLDINGS/YARQA-ATTN) y que su fuente de verdad es el repositorio GitHub szl-holdings/YARQA-ATTN. El flujo `hf-kernel-publish` de ese repositorio compila el kernel, lo verifica mediante `get_kernel` y actualiza este puntero. La libreria `kernels` (0.16 o superior) carga kernels exclusivamente desde el repositorio de kernels, por lo que este repositorio de modelo no es cargable.

El unico artefacto con datos numericos es `yarqa_attn.npz`, descrito explicitamente como una silueta sintetica de compuerta de atencion (ruta frente a rechazo) acompanada de `TRAINING_RECEIPT.json`. Ni el kernel ni este archivo constituyen un modelo entrenado en produccion ni respaldan afirmaciones de capacidad o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio card-only; el kernel de atencion referenciado no incluye arquitectura de modelo) |
| Parametros totales | No disponible (sin pesos publicados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el tag de idioma de la ficha es `code`, sin especificacion adicional) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (no hay archivos de pesos; el unico artefacto es `yarqa_attn.npz`, sintetico y no cargable) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion como RLHF o DPO. El repositorio no contiene codigo fuente ni pesos, y la model card indica que el nombre "YARQA-ATTN" se refiere a trabajo que puede residir en otro lugar.

El unico elemento relacionado con entrenamiento es `yarqa_attn.npz`, un archivo NPZ que la model card califica como silueta sintetica de una compuerta de atencion con dos rutas (route frente a refuse), documentado por `TRAINING_RECEIPT.json`. La propia card advierte que no se carga por el kernel, no es un modelo de produccion entrenado y no conlleva ninguna afirmacion de benchmark ni de capacidad. Cualquier innovacion tecnica asociada al kernel YARQA-ATTN (por ejemplo, mecanismos de atencion dispersa o compuertas de enrutamiento) no esta documentada en la informacion disponible.

## Capacidades

- No hay capacidades verificables: el repositorio no contiene pesos ni codigo ejecutable.
- `from_pretrained` falla por ausencia de archivos de pesos, segun la propia model card.
- La libreria `kernels` puede recuperar el kernel referenciado mediante `get_kernel("SZLHOLDINGS/YARQA-ATTN", version=1, trust_remote_code=True)` con `kernels>=0.17.2`, pero ese kernel no se distribuye en este repositorio.
- No disponible: generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, capacidades multilingues o modos especiales.
- El unico artefacto con contenido funcional declarado es la silueta sintetica de compuerta route/refuse, sin valor operativo en produccion.

## Casos de uso

- Auditoria de repositorios de modelos: este repositorio sirve como ejemplo documentado de un placeholder card-only detectado por la auditoria organizativa de SZLHOLDINGS sobre sus 401 repositorios, publicada en SZLHOLDINGS/wave-logs bajo `mesh/2026-12-21/org-model-audit/`. Util para validar pipelines que detectan repositorios sin pesos.
- Pruebas de integracion de `kernels`: permite verificar que un flujo `get_kernel` redirige correctamente al repositorio de kernels cuando un repositorio de modelo actua solo como puntero.
- Trazabilidad de licencias y avisos: los archivos `LICENSE`, avisos y `bom/model-bom.cdx.json` pueden usarse como ejemplo de inventario de componentes de software (SBOM) en procesos de cumplimiento.
- Documentacion de gobernanza de artefactos: la model card describe el flujo `hf-kernel-publish` (build, verificacion con `get_kernel` y actualizacion del puntero), util como referencia de proceso de publicacion de kernels.
- Formacion interna sobre higiene de repositorios: ilustra la diferencia entre commits de un repositorio de modelo y revisiones de kernel, advertencia explicita de la model card.
- No es apto para inferencia, generacion de texto, atencion al cliente, generacion de codigo, agentes ni ninguna tarea de ML en produccion, al no existir pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que el archivo `yarqa_attn.npz` no conlleva afirmaciones de benchmark ni de capacidad, y que el kernel no distribuye pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos que cargar).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica; el repositorio no es ejecutable como modelo.
- Opciones de despliegue: no aplica para el modelo. El kernel referenciado se obtiene con `pip install "kernels>=0.17.2" torch` y `get_kernel("SZLHOLDINGS/YARQA-ATTN", version=1, trust_remote_code=True)`, pero su carga efectiva depende del repositorio kernels/SZLHOLDINGS/YARQA-ATTN.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje ni pesos, por lo que no existe una categoria comparable de modelos con parametros, contexto y rendimiento medibles. Como referencia estructural, se trata de un placeholder card-only de 0,0 GB y 12 archivos, sin analogo funcional entre modelos de la misma organizacion en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo fuente; no puede cargarse como modelo ni ejecutarse como codigo.
- `from_pretrained` fallara por ausencia de archivos de pesos; la model card advierte que no debe interpretarse como un problema de instalacion.
- `yarqa_attn.npz` es sintetico, no entrenado para produccion y sin afirmaciones de capacidad o benchmark; no debe citarse como evidencia de rendimiento.
- Los commits de este repositorio de modelo no son revisiones de kernel; la fuente de verdad del kernel es el repositorio GitHub szl-holdings/YARQA-ATTN.
- La licencia Apache-2.0 se aplica a la documentacion y configuracion del repositorio; el recurso grafico Orbit v2 se distribuye bajo CC BY 4.0 segun la model card.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma, porque no existe un modelo entrenado que evaluar.
- Advertencia de politica del autor (LAP281): no citar este repositorio como modelo ejecutable; consultar el indice de familia para artefactos reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/YARQA-ATTN
- Repositorio de kernels referenciado: https://huggingface.co/kernels/SZLHOLDINGS/YARQA-ATTN
- Fuente de verdad en GitHub: https://github.com/szl-holdings/YARQA-ATTN
- Organizacion en GitHub: https://github.com/szl-holdings
- Recursos de marca SZL (Orbit v2): https://github.com/szl-holdings/szl-brand/blob/4309f6fce89179331b0b3ed8c99494e76c5be256/kit/LICENSE
- Auditoria organizativa citada: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/` (sin URL directa en la informacion disponible)
