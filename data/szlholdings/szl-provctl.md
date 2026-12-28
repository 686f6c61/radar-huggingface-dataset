# SZLHOLDINGS/szl-provctl

## Resumen

`SZLHOLDINGS/szl-provctl` no es un modelo de inteligencia artificial: es un repositorio de Hugging Face que, segun la propia model card auditada el 21 de diciembre de 2026, no contiene ni pesos entrenados ni codigo fuente de kernel. El repositorio aloja unicamente 12 archivos de documentacion, licencia, avisos, activos graficos y recibos de auditoria, con un total de 632.199 bytes (0,0 GB). El nombre hace referencia a un kernel de software bautizado como `szl-provctl` cuyo desarrollo se ha trasladado a otra ubicacion.

El autor, la organizacion SZLHOLDINGS, mantiene una nota explicita en la model card indicando que cualquier intento de cargar el repositorio con `from_pretrained` fallara porque los archivos de pesos estan ausentes, y que este fallo no debe interpretarse como un problema de instalacion. La libreria declarada en los metadatos es `kernels`, pero la propia tarjeta aclara que dicha libreria (version 0.16 en adelante) solo carga kernels desde el repositorio oficial de kernels, no desde este repositorio de modelo.

La relevancia de esta ficha es fundamentalmente negativa: sirve para evitar que desarrolladores o investigadores confundan un placeholder documental con un artefacto ejecutable. No existe arquitectura neuronal, no hay parametros, no hay ventana de contexto y no se ha publicado ningun benchmark. Todos los datos tecnicos propios de un modelo se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene ningun modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no hay archivos de pesos en el repositorio) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal que describir. El artefacto alojado es exclusivamente documental: 12 archivos que suman 632.199 bytes, compuestos por model card, licencia, avisos legales, activos de marca (logotipo SVG de SZL Orbit) y recibos de auditoria. No hay codigo de kernel en el repositorio, pese a que la etiqueta de libreria indique `kernels`.

Segun la model card, el kernel real se publica en el repositorio `kernels/SZLHOLDINGS/szl-provctl` y su fuente de verdad es el repositorio de GitHub `szl-holdings/szl-provctl`. El flujo `hf-kernel-publish` de ese repositorio GitHub compila el kernel, lo verifica mediante `get_kernel` y despues actualiza este puntero. La tarjeta advierte de que los commits de este repositorio de modelo no son revisiones del kernel. No se dispone de informacion sobre datos de entrenamiento, tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) porque no hay ningun modelo entrenado implicado.

## Capacidades

- Ninguna. El repositorio no contiene pesos cargables ni codigo ejecutable, por lo que no ofrece generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling, ya que no hay modelo subyacente.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas: el campo de idiomas figura como no disponible.
- No existe modo de pensamiento (etiquetas think) ni capacidades de audio o vision.
- La unica funcionalidad verificable del repositorio es servir como puntero documental hacia el repositorio de kernels y el repositorio GitHub del proyecto.

## Casos de uso

- Auditoria de repositorios en Hugging Face: util para comprobar como SZLHOLDINGS documenta sus repositorios de tipo `card-only` mediante la etiqueta `szl-kind:card-only` y la referencia cruzada a la auditoria publicada en `SZLHOLDINGS/wave-logs` bajo `mesh/2026-12-21/org-model-audit/`.
- Trazabilidad de artefactos de software: sirve como ejemplo de patron de puntero desde un repositorio de modelo hacia un repositorio de kernels y hacia GitHub, con un flujo de publicacion (`hf-kernel-publish`) que valida el build antes de actualizar la referencia.
- Gestion de licencias y activos de marca: el repositorio incluye licencia Apache 2.0 para el contenido y artefactos graficos bajo CC BY 4.0 con aviso de marcas, lo que lo convierte en un caso de estudio de separacion entre licencia de codigo y licencia de marca.
- Onboarding de la libreria `kernels`: la model card documenta el patron de invocacion `get_kernel("SZLHOLDINGS/szl-provctl", version=1, trust_remote_code=True)` con `pip install "kernels>=0.17.2"`, util como referencia de sintaxis, aunque el artefacto real no este en este repositorio.
- Deteccion de errores de integracion: el aviso explicito de que `from_pretrained` fallara por ausencia de pesos permite distinguir rapidamente un placeholder documental de un fallo de red o de permisos en pipelines de descarga automatizada.
- Control de calidad en catalogos de modelos: herramientas de inventario que indexan Hugging Face pueden usar la etiqueta `szl-kind:card-only` para excluir el repositorio de listados de modelos ejecutables y evitar falsos positivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, no hay modelo que ejecutar.
- GPU recomendadas: no disponible; no existe carga de computo asociada a este repositorio.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): ninguna aplicable. El unico consumo documentado es la invocacion via `kernels>=0.17.2` y `torch` contra el repositorio `kernels/SZLHOLDINGS/szl-provctl`, no contra este.
- Latencia y throughput estimados: no disponibles. El tamano del repositorio es de 0,0 GB (632.199 bytes), lo que confirma la ausencia de pesos.

## Comparativa con modelos similares

No disponible. No existe un modelo subyacente que pueda compararse con alternativas de la misma categoria; el objeto es un placeholder documental de un kernel de software, no un modelo de lenguaje.

| Criterio | SZLHOLDINGS/szl-provctl | Alternativa comparable |
|---|---|---|
| Tipo de artefacto | Repositorio documental (card-only) | no disponible |
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | apache-2.0 | no disponible |
| Disponibilidad de pesos | No (0,0 GB, 12 archivos documentales) | no disponible |

## Limitaciones y advertencias

- No contiene pesos: el repositorio aloja 12 archivos y 632.199 bytes en total; no hay ningun archivo cargable como modelo.
- `from_pretrained` fallara de forma garantizada por ausencia de pesos; la model card pide expresamente no tratarlo como un problema de instalacion.
- No contiene codigo de kernel: la tarjeta indica que el kernel se sirve desde `kernels/SZLHOLDINGS/szl-provctl` y que la libreria `kernels` 0.16 o superior solo carga desde ese repositorio de kernels.
- Los commits de este repositorio de modelo no equivalen a revisiones del kernel.
- Advertencia de la politica de estate (LAP282): el repositorio es un placeholder `card-only`; no debe citarse como modelo ejecutable.
- Licencia Apache 2.0 para el contenido, pero los activos graficos estan bajo CC BY 4.0 y con notificacion de marcas; deben respetarse ambas condiciones en cualquier reutilizacion.
- No hay datos de idiomas, sesgos, alucinacion ni rendimiento porque no existe modelo; cualquier evaluacion de capacidades sobre este artefacto carece de sentido.
- Para uso en produccion, debe apuntarse al repositorio de kernels o al repositorio GitHub de origen, verificando la version del artefacto y la revision del flujo de publicacion.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-provctl
- Repositorio de kernels (artefacto real): https://huggingface.co/kernels/SZLHOLDINGS/szl-provctl
- Codigo fuente (GitHub): https://github.com/szl-holdings/szl-provctl
- Auditoria org-wide publicada: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
- Logotipo SZL Orbit (SVG): https://raw.githubusercontent.com/szl-holdings/szl-brand/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/logos/orbit-v2/suite/szl-icon-32.svg
- Licencia de la marca grafica (CC BY 4.0): https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marcas: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
