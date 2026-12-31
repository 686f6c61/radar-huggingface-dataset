# SZLHOLDINGS/szl-blocked

## Resumen

SZLHOLDINGS/szl-blocked es un repositorio alojado en Hugging Face bajo la organizacion SZLHOLDINGS que, segun su propia model card auditada el 21 de diciembre de 2026, no contiene pesos de modelo ni codigo fuente ejecutable. El repositorio ocupa 0,0 GB y consta de 12 archivos (635.915 bytes en total) limitados a model card, licencia, avisos, recursos graficos y recibos de procedencia. La etiqueta `szl-kind:card-only` y la nota final de la model card lo describen explicitamente como un marcador de posicion (placeholder) que no debe citarse como un modelo ejecutable.

El nombre sugiere que el artefacto real seria un kernel para la libreria `kernels` (0.16 o posterior), que la model card indica que se carga desde el repositorio de kernels `kernels/SZLHOLDINGS/szl-blocked`, no desde este repositorio de modelo. Sin embargo, en la informacion disponible no se acredita ningun peso, arquitectura, tamano de parametros ni ventana de contexto: no existe ningun artefacto cargable con `from_pretrained`, y la propia model card advierte de que esa llamada fallara por ausencia de archivos de pesos.

Su relevancia practica es inversa a la de un modelo util: sirve como caso documentado de repositorio vacio que debe excluirse de evaluaciones, benchmarks y listados de modelos desplegables. Cualquier evaluacion tecnica de capacidades, rendimiento o requisitos de hardware queda fuera de alcance porque no hay ningun modelo que evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (la documentacion de la pagina); recursos graficos Orbit v2 bajo CC BY 4.0 |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No hay informacion arquitectonica en la fuente: la model card no describe transformer, MoE, SSM ni modelo hibrido alguno, y confirma que el repositorio no contiene pesos entrenados ni codigo de kernel. El unico artefacto tecnico referenciado es un kernel cargable mediante `get_kernel("SZLHOLDINGS/szl-blocked", version=1, trust_remote_code=True)` con `kernels>=0.17.2`, pero el propio autor indica que ese kernel se aloja en el repositorio `kernels/SZLHOLDINGS/szl-blocked` y que la fuente de verdad es el repositorio de GitHub `szl-holdings/szl-blocked`.

Tampoco existen datos de entrenamiento: no se indica numero de tokens, composicion del corpus, ni fases de ajuste como RLHF o DPO. Las etiquetas `doi:10.5281/zenodo.19944926` y `szl-audit:2026-12-21` apuntan a la serie de tesis Ouroboros y a la auditoria de organizacion publicada en `SZLHOLDINGS/wave-logs` (ruta `mesh/2026-12-21/org-model-audit/`), que segun el autor cubre los 401 repositorios de la organizacion. Los recibos de procedencia y el BOM incluidos se describen como historicos y no cualifican ninguna compilacion de kernel.

## Capacidades

- Generacion de texto: no disponible; el repositorio no contiene pesos ni modelo cargable.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el campo de idiomas de la ficha de Hugging Face figura como no disponible.
- Capacidad especial: el artefacto logicamente asociado seria un kernel de la libreria `kernels`, no un modelo de lenguaje; su disponibilidad efectiva en este repositorio no esta acreditada.
- Ejecucion mediante `from_pretrained`: documentada como fallida por ausencia de archivos de pesos, y el autor indica explicitamente que no debe interpretarse como un problema de instalacion.

## Casos de uso

- Auditar el catalogo de modelos de una organizacion: el repositorio sirve como ejemplo real de ficha marcada como solo tarjeta (`szl-kind:card-only`) que debe filtrarse antes de construir un indice de modelos desplegables o de comparar capacidades.
- Disenar pipelines de descubrimiento de modelos en Hugging Face: puede usarse para probar validaciones automaticas que detecten ausencia de entradas de model card como arquitectura, parametros y contexto, y que descarten repositorios de 0,0 GB antes de intentar descargas.
- Verificar la trazabilidad de un ejemplo de auditoria:: las etiquetas de DOI y de fecha de auditoria permiten comprobar que los resultados de la auditoria de organizacion se corresponden con el contenido real del repositorio y no con artefactos movidos a posteriori.
- Documentar la diferencia entre repositorio de modelo y repositorio de kernels: el autor remite a la libreria `kernels` 0.16+ para la carga de kernels, por lo que el caso sirve como referencia de buena practica sobre indicar la ubicacion canonica de un artefacto.
- Evaluar riesgos de licencia en repositorios de solo documentacion: la documentacion de la pagina queda bajo Apache-2.0 y los recursos graficos Orbit v2 bajo CC BY 4.0, lo que permite praticar la separacion de licencias por tipo de contenido.
- Formacion tecnica sobre reproducibilidad: la model card explicita que los recibos y el BOM conservados describen subidas anteriores y no acreditan la compilacion, lo que constituye un caso ilustrativo de trazabilidad de artefactos en publicaciones cientificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni modelo ejecutable, por lo que no hay MMLU, HumanEval, GSM8K ni ninguna otra metrica aplicable.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable; no existen pesos que cargar.
- GPU recomendadas: no disponible; no hay inferencia posible en A100, H100, RTX 4090 ni en ninguna otra GPU.
- Compatibilidad con GPU de consumo: no aplicable, al no haber artefacto de modelo.
- Opciones de despliegue: no procede vLLM, llama.cpp, Ollama ni TGI. El unico mecanismo citado por el autor es la carga de un kernel con `kernels>=0.17.2` y PyTorch, apuntando al repositorio `kernels/SZLHOLDINGS/szl-blocked`, no a este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria o tamano, y el artefacto no es un modelo cargable, por lo que cualquier comparativa de parametros, contexto o rendimiento careceria de base.

## Limitaciones y advertencias

- No contiene pesos: llamar a `from_pretrained` falla por ausencia de archivos de pesos, segun la propia documentacion del repositorio.
- No contiene codigo fuente de kernel ejecutable; los 12 archivos (635.915 bytes) son documentacion, licencia, avisos, recursos y recibos.
- Riesgo alto de citacion erronea: la model card advierte de que no debe citarse como un modelo ejecutable, evitando atribuirle capacidades de generacion, razonamiento o codigo.
- Posible confusion de origen: el nombre remite a un artefacto alojado en `kernels/SZLHOLDINGS/szl-blocked`, de modo que las referencias a este repo de modelo no representan una revision de kernel.
- Los recibos de procedencia y el BOM conservados son historicos y no cualifican ninguna compilacion actual.
- Licencia de uso comercial: la documentacion de la pagina es Apache-2.0, pero no hay un modelo con pesos al que aplicar una habilitacion de uso comercial; los recursos graficos Orbit v2 quedan bajo CC BY 4.0 y no son reutilizables sin atribucion.
- Sin datos de idiomas, sesgos, alucinacion, contexto o comportamiento en produccion, porque no existe ningun comportamiento observable del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-blocked
- Repositorio de kernels referenciado: https://huggingface.co/kernels/SZLHOLDINGS/szl-blocked
- Fuente de verdad en GitHub: https://github.com/szl-holdings/szl-blocked
- Organizacion en GitHub: https://github.com/szl-holdings
- Repositorio de marca y recursos graficos: https://github.com/szl-holdings/szl-brand
- DOI citado en las etiquetas: doi:10.5281/zenodo.19944926
- Auditoria de organizacion referenciada: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
