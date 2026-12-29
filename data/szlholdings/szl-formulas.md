# SZLHOLDINGS/szl-formulas

## Resumen

SZLHOLDINGS/szl-formulas es un repositorio de Hugging Face publicado por la organizacion SZLHOLDINGS que, segun su propia model card auditada el 21 de diciembre de 2026, no contiene pesos de modelo ni codigo fuente de kernel ejecutable. El repositorio tiene 12 ficheros y 633.888 bytes en total: unicamente model card, licencia, avisos, activos graficos y recibos. No es un modelo entrenado ni un artefacto cargable.

El nombre hace referencia a un kernel gestionado a traves de la libreria `kernels` (0.16 y posteriores), cuyo origen real se ha trasladado al repositorio de kernels en https://huggingface.co/kernels/SZLHOLDINGS/szl-formulas y al repositorio de codigo fuente en https://github.com/szl-holdings/szl-formulas. Este repositorio actua como puntero historico: los commits aqui no son revisiones del kernel.

Su relevancia practica es nula como modelo de IA: no hay parametros, no hay arquitectura de red neuronal y no hay artefacto que se pueda cargar con `from_pretrained`. Se documenta aqui para que desarrolladores e investigadores no confundan el repositorio con un modelo operativo ni intenten deserializar ficheros del mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de red neuronal; repositorio de documentacion y configuracion) |
| Parametros totales | no disponible (sin pesos publicados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pagina y documentacion); el artefacto grafico Orbit v2 se distribuye bajo CC BY 4.0 |
| Formato de pesos | no disponible (no hay ficheros de pesos; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo que describir. La model card indica explicitamente que el repositorio no contiene pesos entrenados ni fuente de kernel, y que el contenido se limita a documentacion, licencia, avisos, activos y recibos de procedencia. El artefacto referenciado por el nombre es un kernel de la libreria `kernels`, cuyo codigo vive en el repositorio de GitHub `szl-holdings/szl-formulas` y cuya distribucion se realiza mediante `get_kernel("SZLHOLDINGS/szl-formulas", version=1, trust_remote_code=True)`.

Los registros de procedencia conservados describen subidas anteriores, incluido un experimento sustituto retirado cuyo `model.joblib` no esta presente en el repositorio, y no cualifican la compilacion del kernel. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, porque no hay ningun modelo entrenado implicado.

## Capacidades

- No ofrece generacion de texto, razonamiento, codigo, matematicas ni vision: no hay modelo subyacente.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, al no existir modelo.
- El unico uso tecnico legitimo es actuar como puntero documental al repositorio de kernels y proporcionar trazabilidad de auditoria (auditoria org-wide de 401 repositorios de SZLHOLDINGS publicada en SZLHOLDINGS/wave-logs, ruta mesh/2026-12-21/org-model-audit/).
- La model card advierte de que nunca se debe ejecutar `pickle` ni `joblib.load` sobre ficheros de este repositorio.

## Casos de uso

- Verificacion de procedencia en auditorias: un equipo de seguridad puede consultar la model card y los recibos para confirmar que el repositorio no contiene artefactos cargables y que su origen es documental.
- Formacion de desarrolladores sobre higiene de cadena de suministro: sirve como ejemplo real de repositorio etiquetado `szl-kind:card-only` que debe distinguirse de un modelo desplegable.
- Integracion de kernels en cargas de trabajo PyTorch: un desarrollador que necesite el kernel debe dirigirse a https://huggingface.co/kernels/SZLHOLDINGS/szl-formulas e instalar `kernels>=0.17.2`, no a este repositorio.
- Automatizacion de inventario de modelos: herramientas internas pueden usar los metadatos (`szl-audit:2026-12-21`, `doi:10.5281/zenodo.24239653`, tamano 0,0 GB) para clasificar el repositorio como no servible y excluirlo de pipelines de despliegue.
- Trazabilidad de experimentos retirados: investigadores pueden consultar la referencia al experimento sustituto retirado para entender que artefactos existieron y ya no estan publicados.
- Control de riesgos en `from_pretrained`: el repositorio sirve para reproducir y documentar un fallo esperado de carga por ausencia de ficheros de pesos, util como prueba negativa en entornos de evaluacion.
- Gestion de incidencias con el mantenedor: un usuario que necesite acceso a un artefacto del kernel puede abrir un issue en el repositorio o revisar los repositorios hermanos de la misma organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay modelo ni kernel ejecutable en este repositorio que pueda evaluarse.

## Requisitos de hardware

- VRAM estimada: no aplica; no hay pesos que cargar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: ninguna para este repositorio. El kernel asociado se obtiene mediante la libreria `kernels` (`pip install "kernels>=0.17.2" torch`) desde el repositorio `kernels/SZLHOLDINGS/szl-formulas`. La carga con `from_pretrained` falla porque faltan los ficheros de pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No procede comparar con modelos de lenguaje o de vision, ya que el repositorio no contiene un modelo. A modo de referencia estructural:

| Criterio | szl-formulas (este repositorio) | Repositorio de modelo tipico en Hugging Face | Repositorio de kernels |
|---|---|---|---|
| Contenido | Documentacion, licencia, avisos y recibos (12 ficheros, 633.888 bytes) | Pesos en safetensors/GGUF y configuracion | Codigo compilado y metadatos de kernel |
| Cargable con `from_pretrained` | No (falla por ausencia de pesos) | Si | No |
| Tamano del repo | 0,0 GB | Variable (GB) | Variable |
| Licencia | Apache-2.0 (documentacion), CC BY 4.0 (arte) | Segun modelo | Segun kernel |
| Disponibilidad | Publico en HF | Publico o restringido | Publico en el namespace `kernels` |

## Limitaciones y advertencias

- El repositorio es un marcador de posicion (`card-only`): no contiene pesos servibles y no debe citarse como modelo ejecutable.
- La carga con `from_pretrained` fallara de forma esperada; no es un problema de instalacion.
- Riesgo de seguridad: la model card prohibe explicitamente ejecutar `pickle` o `joblib.load` sobre ficheros del repositorio, dado que hubo subidas anteriores con un `model.joblib` hoy ausente.
- Los recibos y registros de procedencia son historicos y no cualifican la compilacion actual del kernel; los commits del repositorio no son revisiones de kernel.
- El `trust_remote_code=True` que se muestra en el ejemplo de carga remota de `kernels` ejecuta codigo de terceros; debe revisarse antes de usarse en produccion.
- No hay datos de sesgos, alucinacion ni limitaciones de idioma, al no existir modelo.
- Uso comercial: la licencia Apache-2.0 cubre la documentacion, pero no hay artefacto de modelo cuyo uso comercial pueda evaluarse; el arte grafico Orbit v2 esta bajo CC BY 4.0.
- Sin descargas ni "likes" registrados en el momento de la consulta, lo que confirma su caracter documental y no operativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-formulas
- Repositorio de kernels (artefacto real): https://huggingface.co/kernels/SZLHOLDINGS/szl-formulas
- Codigo fuente (verdad de referencia): https://github.com/szl-holdings/szl-formulas
- Organizacion en GitHub: https://github.com/szl-holdings
- Repositorio de marca y arte: https://github.com/szl-holdings/szl-brand
- Auditoria org-wide de modelos (wave-logs): https://huggingface.co/SZLHOLDINGS/wave-logs (ruta `mesh/2026-12-21/org-model-audit/`)
- DOI de Zenodo: 10.5281/zenodo.24239653
