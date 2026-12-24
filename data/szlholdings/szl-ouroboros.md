# SZLHOLDINGS/szl-ouroboros

## Resumen

SZLHOLDINGS/szl-ouroboros es un repositorio de Hugging Face etiquetado como `text-generation` que, segun la propia model card auditada el 2026-12-21, **no contiene pesos de modelo ni codigo ejecutable**. El repositorio consta de 12 ficheros y 633.765 bytes dedicados exclusivamente a model card, licencia, avisos, recursos graficos y recibos de procedencia. El nombre hace referencia a trabajo alojado en otros sitios: el kernel se publica en `kernels/SZLHOLDINGS/szl-ouroboros` y el codigo fuente en GitHub (`szl-holdings/szl-ouroboros`).

El proyecto se enmarca bajo el nombre interno "Muyu" y el grafo compartido "Ayllu Ñawpa Yachay", con un archivo de software citado en Zenodo (DOI 10.5281/zenodo.24240166) y una tesis asociada ("Ouroboros thesis", DOI 10.5281/zenodo.19944926). No es, por tanto, un modelo de lenguaje evaluable: es un puntero documental y de procedencia que redirige a un kernel de la libreria `kernels` (0.16 o superior) y a repositorios de codigo.

Su relevancia actual es limitada para desarrolladores e investigadores que buscan un modelo desplegable: no existe ningun artefacto cargable con `transformers`, vLLM, llama.cpp ni Ollama. Resulta util unicamente como caso de estudio de gobernanza de artefactos y trazabilidad (etiquetas `provenance`, `governance`, `szl-kind:card-only`, `szl-audit:2026-12-21`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene modelo ni pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (0,0 GB en el repositorio; sin safetensors, GGUF ni binarios) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras). La model card no describe ninguna red neuronal: indica explicitamente que el repositorio no contiene pesos ni codigo fuente del kernel y que no puede cargarse como modelo ni ejecutarse como codigo.

El unico componente tecnico descrito es un kernel distribuido a traves de la libreria `kernels`, cargable con `get_kernel("SZLHOLDINGS/szl-ouroboros", version=1, trust_remote_code=True)`. La model card menciona un flujo `hf-kernel-publish` en el repositorio de GitHub que compila el kernel, lo verifica mediante `get_kernel` y actualiza el puntero en Hugging Face. Los commits de este repositorio no corresponden a revisiones del kernel.

## Capacidades

- Generacion de texto: no disponible (no hay modelo cargable).
- Razonamiento, codigo, matematicas o vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: la model card menciona un producto frontend y de bucle agentico (`@workspace/ouroboros-loop` en `szl-holdings/platform`), pero no se documenta capacidad alguna del artefacto alojado en este repositorio.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo pensamiento, audio, etc.): no disponible.

## Casos de uso

- Auditoria de procedencia de artefactos: el repositorio sirve como registro de procedencia y recibos (`provenance`, `szl-audit:2026-12-21`) para rastrear el origen de publicaciones previas del proyecto. Es adecuado porque incluye avisos y metadatos verificables.
- Verificacion de integridad de publicaciones en Hugging Face: permite contrastar la afirmacion de que no hay pesos ni codigo ejecutable frente al listado de ficheros (12 ficheros, 633.765 bytes), como parte de una auditoria de organizacion.
- Carga de kernel mediante `kernels`: si se necesita el componente funcional, se puede ejecutar `get_kernel` apuntando a `kernels/SZLHOLDINGS/szl-ouroboros` con `kernels>=0.17.2` y `trust_remote_code=True`. Es el unico uso ejecutable documentado, y no se realiza sobre este repositorio sino sobre el de kernels.
- Referencia bibliografica en publicaciones tecnicas: los DOI de Zenodo (archivo de software y tesis) permiten citar el trabajo subyacente sin depender de los pesos.
- Analisis de patrones de publicacion: los metadatos (`szl-kind:card-only`, `region:us`, recuento de descargas y likes igual a 0) son utiles en estudios sobre repositorios sin artefactos cargables y sobre gobernanza de modelos open source.
- Integracion documental en catalogos internos: el repositorio puede indexarse como entrada informativa en un inventario de modelos, marcandolo como no desplegable, para evitar que pipelines automaticos intenten cargarlo con `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; no hay modelo ni pesos que cargar (0,0 GB en el repositorio, 633.765 bytes de documentacion y recursos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no es desplegable con vLLM, llama.cpp, Ollama ni TGI. La unica carga documentada es del kernel mediante la libreria `kernels` (`pip install "kernels>=0.17.2" torch`), apuntando a `SZLHOLDINGS/szl-ouroboros` en la organizacion `kernels` de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no hay modelos comparables identificables en la informacion proporcionada, ya que no se trata de un modelo de lenguaje con parametros evaluables sino de un repositorio de documentacion y procedencia.

| Aspecto | SZLHOLDINGS/szl-ouroboros | Alternativas comparables |
|---|---|---|
| Naturaleza del artefacto | Ficha y recibos de procedencia (12 ficheros, 633.765 bytes) | No disponible |
| Pesos | No contiene | No disponible |
| Contexto | No disponible | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Despliegue | Solo kernel via libreria `kernels` | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo ejecutable: cualquier intento de carga con `transformers`, vLLM, llama.cpp u Ollama fallara.
- El propio autor declara que "the artifact is not here" y que el nombre se refiere a trabajo alojado en otros repositorios.
- La URL `szl-holdings/ouroboros` en GitHub esta archivada y no es la fuente correcta; la fuente de verdad declarada es `szl-holdings/szl-ouroboros`.
- Los commits de este repositorio no equivalen a revisiones del kernel; existe riesgo de confundir versiones al citarlo.
- No hay informacion sobre sesgos, alucinacion, idiomas ni limitaciones de contexto, al no existir modelo.
- La carga del kernel requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto y debe evaluarse en entornos de produccion.
- La licencia Apache 2.0 cubre el repositorio, pero el uso del icono grafico se rige por CC BY 4.0 y por el aviso de marcas registradas del proyecto.
- Registra 0 descargas y 0 likes, sin evidencia de adopcion ni mantenimiento independiente.

## Enlaces

- Hugging Face (repositorio actual): https://huggingface.co/SZLHOLDINGS/szl-ouroboros
- Kernel en Hugging Face: https://huggingface.co/kernels/SZLHOLDINGS/szl-ouroboros
- Codigo fuente del backend: https://github.com/szl-holdings/szl-ouroboros
- Repositorio de plataforma y bucle agentico: https://github.com/szl-holdings/platform
- Archivo de software en Zenodo: https://doi.org/10.5281/zenodo.24240166
- Tesis Ouroboros en Zenodo: https://doi.org/10.5281/zenodo.19944926
- Logs de auditoria de la organizacion: https://huggingface.co/SZLHOLDINGS/wave-logs (ruta `mesh/2026-12-21/org-model-audit/`)
- Recursos de marca y licencia grafica: https://github.com/szl-holdings/szl-brand
- Aviso de marcas registradas: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
